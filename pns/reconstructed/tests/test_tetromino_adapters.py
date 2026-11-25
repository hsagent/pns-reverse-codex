"""Проверки выбора и синтетических Windows-метаданных без native-перечисления."""

from __future__ import annotations

import ctypes
import ipaddress
import unittest
from collections.abc import Sequence
from dataclasses import FrozenInstanceError
from unittest.mock import Mock, patch

from pns_minigamer.core import tetromino_adapters as native
from pns_minigamer.core.tetromino_adapters import CaptureAdapter, list_capture_adapters, select_capture_adapter


_ETHERNET = CaptureAdapter(
    r"\Device\NPF_{01234567-89AB-CDEF-0123-456789ABCDEF}", "Ethernet", "Intel",
    ("192.0.2.10", "198.51.100.10"),
)
_VIRTUAL = CaptureAdapter(
    r"\Device\NPF_{12345678-9ABC-DEF0-1234-56789ABCDEF0}", "Ethernet4", "VirtualBox",
    ("192.0.2.20",),
)
_STALE_ID = r"\Device\NPF_{23456789-ABCD-EF01-2345-6789ABCDEF01}"


def _fill_metadata(buffer: ctypes.Array, adapters: Sequence[CaptureAdapter]) -> None:
    """Заполняет только собственную память фиктивными структурами Windows ABI."""
    base = ctypes.addressof(buffer)
    adapter_size = ctypes.sizeof(native._AdapterAddresses)
    cursor = adapter_size * len(adapters)

    def put(data: bytes, alignment: int = 1) -> int:
        """Резервирует выровненные байты внутри тестового буфера."""
        nonlocal cursor
        cursor = (cursor + alignment - 1) // alignment * alignment
        start = cursor
        cursor += len(data)
        if cursor > ctypes.sizeof(buffer):
            raise AssertionError("Тестовый буфер слишком мал")
        ctypes.memmove(base + start, data, len(data))
        return base + start

    for index, item in enumerate(adapters):
        adapter = native._AdapterAddresses.from_buffer(buffer, index * adapter_size)
        adapter.Length = adapter_size
        adapter.Next = base + (index + 1) * adapter_size if index + 1 < len(adapters) else None
        adapter.IfType = 6
        adapter.OperStatus = 1
        adapter.AdapterName = put(item.interface_id.removeprefix("\\Device\\NPF_").encode("ascii") + b"\0")
        adapter.FriendlyName = put(item.name.encode("utf-16-le") + b"\0\0", 2)
        adapter.Description = put(item.description.encode("utf-16-le") + b"\0\0", 2)
        previous: native._UnicastAddress | None = None
        for address in item.ipv4_addresses:
            pointer = put(bytes(ctypes.sizeof(native._UnicastAddress)), ctypes.alignment(native._UnicastAddress))
            unicast = native._UnicastAddress.from_buffer(buffer, pointer - base)
            unicast.Length = ctypes.sizeof(native._UnicastAddress)
            if previous is None:
                adapter.FirstUnicastAddress = pointer
            else:
                previous.Next = pointer
            sockaddr_pointer = put(bytes(ctypes.sizeof(native._SockaddrIn)), ctypes.alignment(native._SockaddrIn))
            sockaddr = native._SockaddrIn.from_buffer(buffer, sockaddr_pointer - base)
            sockaddr.sin_family = 2
            sockaddr.sin_addr[:] = ipaddress.IPv4Address(address).packed
            unicast.Address.lpSockaddr = sockaddr_pointer
            unicast.Address.iSockaddrLength = ctypes.sizeof(native._SockaddrIn)
            previous = unicast


def _metadata_buffer(adapters: Sequence[CaptureAdapter] = (_ETHERNET, _VIRTUAL)) -> ctypes.Array:
    """Создает синтетический буфер без чтения метаданных операционной системы."""
    buffer = ctypes.create_string_buffer(native._INITIAL_BUFFER_SIZE)
    _fill_metadata(buffer, adapters)
    return buffer


def _success_query(adapters: Sequence[CaptureAdapter]) -> Mock:
    """Подменяет GetAdaptersAddresses заполнением переданного тестового буфера."""
    def query(family: int, flags: int, reserved: object, buffer: ctypes.Array, size_pointer: object) -> int:
        """Проверяет AF_INET и отсутствие запроса лишних списков, затем пишет фикстуру."""
        if (family, flags, reserved) != (2, 0x000E, None):
            raise AssertionError("Неверные аргументы локального metadata API")
        _fill_metadata(buffer, adapters)
        return 0
    return Mock(side_effect=query)


class CaptureAdapterTests(unittest.TestCase):
    """Проверки неизменяемой модели и точного выбора интерфейса."""

    def test_normalizes_guid_labels_and_duplicate_addresses(self) -> None:
        """Нормализация сохраняет все IPv4 и канонический Npcap GUID."""
        adapter = CaptureAdapter(_ETHERNET.interface_id.lower(), " Ethernet ", " Intel ",
                                 ["192.0.2.10", "192.0.2.10", "198.51.100.10"])
        self.assertEqual(adapter, _ETHERNET)
        self.assertIsInstance(adapter.ipv4_addresses, tuple)

    def test_model_is_frozen_and_slotted(self) -> None:
        """После проверки модель нельзя изменить или дополнить произвольными полями."""
        self.assertFalse(hasattr(_ETHERNET, "__dict__"))
        with self.assertRaises(FrozenInstanceError):
            _ETHERNET.name = "Changed"

    def test_rejects_invalid_and_loopback_interface_ids(self) -> None:
        """Имена Qt, Loopback, пустой GUID и дополнительные аргументы не являются ID."""
        for interface_id in (
            "ethernet_32769", r"\Device\NPF_Loopback", "", None, 1,
            "{01234567-89AB-CDEF-0123-456789ABCDEF}",
            r"\Device\NPF_{00000000-0000-0000-0000-000000000000}",
            _ETHERNET.interface_id + " -i any", _ETHERNET.interface_id + "\n",
        ):
            with self.subTest(interface_id=interface_id), self.assertRaises(ValueError):
                CaptureAdapter(interface_id, "Ethernet", "Intel", ("192.0.2.10",))

    def test_rejects_invalid_loopback_and_service_ipv4(self) -> None:
        """IPv6, loopback, multicast, wildcard и некорректные типы отклоняются."""
        for address in ("127.0.0.1", "127.12.34.56", "0.0.0.0", "224.0.0.1", "255.255.255.255",
                        "::1", "192.0.2.010", "192.0.2.10/24", "192.0.2.10 ", "invalid", None, 1, True):
            with self.subTest(address=address), self.assertRaises(ValueError):
                CaptureAdapter(_ETHERNET.interface_id, "Ethernet", "Intel", (address,))
            with self.subTest(local_ip=address), self.assertRaises(ValueError):
                select_capture_adapter((_ETHERNET,), address)

    def test_rejects_unsafe_labels_and_invalid_address_lists(self) -> None:
        """Подписи не содержат управляющих символов, а адреса всегда ограничены."""
        for name, description in (("", "Intel"), (" ", "Intel"), ("Ethernet\n", "Intel"),
                                  ("Ethernet", "Intel\x00"), (None, "Intel"), ("Ethernet", 1),
                                  ("A" * (native._MAX_TEXT_LENGTH + 1), "Intel")):
            with self.subTest(name=name, description=description), self.assertRaises(ValueError):
                CaptureAdapter(_ETHERNET.interface_id, name, description, ("192.0.2.10",))
        for addresses in ((), None, "192.0.2.10", {"192.0.2.10"}, ("192.0.2.10",) * (native._MAX_LIST_ENTRIES + 1)):
            with self.subTest(address_type=type(addresses).__name__), self.assertRaises(ValueError):
                CaptureAdapter(_ETHERNET.interface_id, "Ethernet", "Intel", addresses)
        self.assertEqual(CaptureAdapter(_ETHERNET.interface_id, "Ethernet", "", ("192.0.2.10",)).description, "")

    def test_explicit_selection_uses_id_and_exact_ip(self) -> None:
        """Явный выбор возвращает нужный объект, включая нормализованный регистр GUID."""
        self.assertIs(select_capture_adapter((_ETHERNET, _VIRTUAL), "192.0.2.20", _VIRTUAL.interface_id.lower()), _VIRTUAL)

    def test_auto_selection_matches_any_exact_ipv4_of_unique_adapter(self) -> None:
        """AUTO учитывает вторичный IPv4 и не зависит от порядка интерфейсов."""
        self.assertIs(select_capture_adapter((_VIRTUAL, _ETHERNET), "198.51.100.10"), _ETHERNET)
        self.assertIs(select_capture_adapter((_ETHERNET, _VIRTUAL), "192.0.2.20"), _VIRTUAL)

    def test_auto_rejects_no_match_instead_of_subnet_or_first_adapter(self) -> None:
        """Адрес из той же подсети не разрешает выбирать первый интерфейс."""
        for adapters in ((), (_ETHERNET, _VIRTUAL)):
            with self.subTest(count=len(adapters)), self.assertRaisesRegex(ValueError, "Не найден"):
                select_capture_adapter(adapters, "192.0.2.11")

    def test_stale_explicit_guid_never_falls_back_to_auto(self) -> None:
        """Отсутствующий сохраненный GUID не заменяется интерфейсом с подходящим IP."""
        with self.assertRaisesRegex(ValueError, "отсутствует"):
            select_capture_adapter((_ETHERNET, _VIRTUAL), "192.0.2.10", _STALE_ID)

    def test_mismatched_explicit_ip_never_falls_back_to_auto(self) -> None:
        """Явно выбранный интерфейс обязан владеть локальным IPv4 клиента."""
        with self.assertRaisesRegex(ValueError, "не принадлежит"):
            select_capture_adapter((_ETHERNET, _VIRTUAL), "192.0.2.10", _VIRTUAL.interface_id)

    def test_ambiguous_auto_requires_explicit_interface(self) -> None:
        """Два интерфейса с одинаковым IP требуют явного выбора GUID."""
        duplicate_ip = CaptureAdapter(_STALE_ID, "Other", "Other", ("192.0.2.10",))
        with self.assertRaisesRegex(ValueError, "явно"):
            select_capture_adapter((_ETHERNET, duplicate_ip), "192.0.2.10")
        self.assertIs(select_capture_adapter((_ETHERNET, duplicate_ip), "192.0.2.10", _ETHERNET.interface_id), _ETHERNET)

    def test_duplicate_explicit_id_is_rejected(self) -> None:
        """Повторяющийся GUID в метаданных не разрешает произвольный выбор записи."""
        with self.assertRaisesRegex(ValueError, "неоднозначно"):
            select_capture_adapter((_ETHERNET, _ETHERNET), "192.0.2.10", _ETHERNET.interface_id)

    def test_invalid_explicit_id_or_metadata_is_rejected(self) -> None:
        """Только None означает AUTO; пустое имя или список без моделей не разрешены."""
        for interface_id in ("", "ethernet_32769", r"\Device\NPF_Loopback", 1):
            with self.subTest(interface_id=interface_id), self.assertRaises(ValueError):
                select_capture_adapter((_ETHERNET,), "192.0.2.10", interface_id)
        for adapters in (None, "interfaces", {}, (object(),)):
            with self.subTest(metadata_type=type(adapters).__name__), self.assertRaises(ValueError):
                select_capture_adapter(adapters, "192.0.2.10")

    def test_errors_do_not_echo_raw_inputs(self) -> None:
        """Ошибки не раскрывают сырые значения IP, ID или подписи интерфейса."""
        secret = "synthetic-private-value"
        for local_ip, interface_id in ((secret, None), ("192.0.2.10", secret), ("192.0.2.10", _STALE_ID)):
            with self.subTest(local_ip=local_ip), self.assertRaises(ValueError) as raised:
                select_capture_adapter((_ETHERNET,), local_ip, interface_id)
            for value in (secret, local_ip, interface_id):
                if value:
                    self.assertNotIn(value, str(raised.exception))
        with self.assertRaises(ValueError) as raised:
            CaptureAdapter(_ETHERNET.interface_id, secret + "\n", "Intel", ("192.0.2.10",))
        self.assertNotIn(secret, str(raised.exception))


class WindowsMetadataTests(unittest.TestCase):
    """Проверки ABI и API только на mock-объектах и собственных memory-буферах."""

    def _enumerate(self, query: Mock) -> tuple[CaptureAdapter, ...]:
        """Гарантированно подменяет загрузку системной DLL до вызова публичного API."""
        library = Mock()
        library.GetAdaptersAddresses = query
        with patch.object(native.os, "name", "nt"), patch.object(native.ctypes, "WinDLL", return_value=library, create=True) as loader:
            result = list_capture_adapters()
        loader.assert_called_once_with("iphlpapi.dll", use_last_error=True, winmode=0x00000800)
        self.assertEqual(query.argtypes, [ctypes.c_uint32, ctypes.c_uint32, ctypes.c_void_p,
                                         ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint32)])
        self.assertIs(query.restype, ctypes.c_uint32)
        return result

    def test_native_layout_has_windows_pointer_offsets(self) -> None:
        """Префиксы соответствуют Win32/Win64, а DWORD не расширяется до 64 бит."""
        native._check_native_layout()
        self.assertEqual(ctypes.sizeof(ctypes.c_uint32), 4)
        self.assertEqual(ctypes.sizeof(native._AlignedHeader), 8)
        self.assertEqual(ctypes.alignment(native._AlignedHeader), 8)
        self.assertEqual(ctypes.sizeof(native._SockaddrIn), 16)
        offsets = (native._AdapterAddresses.AdapterName.offset, native._AdapterAddresses.FirstUnicastAddress.offset,
                   native._AdapterAddresses.Description.offset, native._AdapterAddresses.FriendlyName.offset,
                   native._AdapterAddresses.OperStatus.offset, ctypes.sizeof(native._AdapterAddresses),
                   ctypes.sizeof(native._SocketAddress), ctypes.sizeof(native._UnicastAddress))
        self.assertEqual(offsets, (16, 24, 64, 72, 104, 112, 16, 32) if ctypes.sizeof(ctypes.c_void_p) == 8
                         else (12, 16, 36, 40, 68, 72, 8, 24))

    def test_non_windows_fails_before_dll_loading(self) -> None:
        """На другой ОС возвращается явная ошибка без попытки загрузки DLL."""
        with patch.object(native.os, "name", "posix"), patch.object(native.ctypes, "WinDLL", create=True) as loader:
            with self.assertRaisesRegex(OSError, "только в Windows"):
                list_capture_adapters()
        loader.assert_not_called()

    def test_mocked_api_reads_guid_utf16_names_and_all_ipv4(self) -> None:
        """Настоящий API не вызывается; linked-list и UTF-16 читаются из фикстуры."""
        ethernet = CaptureAdapter(_ETHERNET.interface_id, "Локальная сеть", "Intel I219-V", _ETHERNET.ipv4_addresses)
        query = _success_query((ethernet, _VIRTUAL))
        self.assertEqual(self._enumerate(query), (ethernet, _VIRTUAL))
        self.assertEqual(query.call_count, 1)

    def test_uuid_adapter_name_without_braces_is_normalized(self) -> None:
        """UUID без фигурных скобок также дает полный канонический Npcap-путь."""
        buffer = _metadata_buffer((_VIRTUAL,))
        base = ctypes.addressof(buffer)
        adapter = native._AdapterAddresses.from_buffer(buffer)
        ctypes.memmove(adapter.AdapterName, _VIRTUAL.interface_id.removeprefix("\\Device\\NPF_{").removesuffix("}").lower().encode("ascii") + b"\0", 37)
        self.assertGreaterEqual(adapter.AdapterName, base)
        self.assertEqual(native._adapters_from_buffer(buffer, ctypes.sizeof(buffer)), (_VIRTUAL,))

    def test_down_loopback_and_non_guid_adapters_are_excluded(self) -> None:
        """Исключение основывается на OperStatus, IfType и AdapterName, не на имени Qt."""
        for excluded in ("down", "loopback", "qt_name", "missing_guid"):
            buffer = _metadata_buffer()
            adapter = native._AdapterAddresses.from_buffer(buffer)
            if excluded == "down":
                adapter.OperStatus = 2
            elif excluded == "loopback":
                adapter.IfType = 24
            elif excluded == "qt_name":
                ctypes.memmove(adapter.AdapterName, b"ethernet_32769\0", 15)
            else:
                adapter.AdapterName = None
            with self.subTest(excluded=excluded):
                self.assertEqual(native._adapters_from_buffer(buffer, ctypes.sizeof(buffer)), (_VIRTUAL,))

    def test_only_non_loopback_unicast_ipv4_are_returned(self) -> None:
        """Служебные IPv4, другой address family и пустой список не создают адаптер."""
        for excluded in ("127.0.0.1", "0.0.0.0", "224.0.0.1", "255.255.255.255", "ipv6", "empty"):
            buffer = _metadata_buffer((_VIRTUAL,))
            base = ctypes.addressof(buffer)
            adapter = native._AdapterAddresses.from_buffer(buffer)
            unicast = native._UnicastAddress.from_buffer(buffer, adapter.FirstUnicastAddress - base)
            sockaddr = native._SockaddrIn.from_buffer(buffer, unicast.Address.lpSockaddr - base)
            if excluded == "ipv6":
                sockaddr.sin_family = 23
            elif excluded == "empty":
                adapter.FirstUnicastAddress = None
            else:
                sockaddr.sin_addr[:] = ipaddress.IPv4Address(excluded).packed
            with self.subTest(excluded=excluded):
                self.assertEqual(native._adapters_from_buffer(buffer, ctypes.sizeof(buffer)), ())

    def test_null_names_fall_back_to_actual_description_or_guid(self) -> None:
        """Отсутствующая подпись заменяется только метаданными того же интерфейса."""
        buffer = _metadata_buffer((_VIRTUAL,))
        adapter = native._AdapterAddresses.from_buffer(buffer)
        adapter.FriendlyName = None
        result = native._adapters_from_buffer(buffer, ctypes.sizeof(buffer))
        self.assertEqual(result[0].name, "VirtualBox")
        adapter.Description = None
        result = native._adapters_from_buffer(buffer, ctypes.sizeof(buffer))
        self.assertEqual(result[0].name, _VIRTUAL.interface_id)

    def test_full_native_length_may_extend_beyond_minimal_prefix(self) -> None:
        """Безопасное чтение префикса не требует определения всего хвоста Windows LH."""
        buffer = _metadata_buffer((_VIRTUAL,))
        adapter = native._AdapterAddresses.from_buffer(buffer)
        adapter.Length = ctypes.sizeof(native._AdapterAddresses) + 256
        unicast = native._UnicastAddress.from_buffer(buffer, adapter.FirstUnicastAddress - ctypes.addressof(buffer))
        unicast.Length = ctypes.sizeof(native._UnicastAddress) + 32
        self.assertEqual(native._adapters_from_buffer(buffer, ctypes.sizeof(buffer)), (_VIRTUAL,))

    def test_linked_list_cycles_and_out_of_buffer_pointers_fail_closed(self) -> None:
        """Ни циклы, ни внешние указатели не разыменовываются через ctypes."""
        for corruption in ("adapter_cycle", "adapter_pointer", "unicast_cycle", "unicast_pointer", "sockaddr_pointer", "name_pointer"):
            buffer = _metadata_buffer((_VIRTUAL,))
            base = ctypes.addressof(buffer)
            adapter = native._AdapterAddresses.from_buffer(buffer)
            unicast = native._UnicastAddress.from_buffer(buffer, adapter.FirstUnicastAddress - base)
            outside = base + ctypes.sizeof(buffer) + 8
            if corruption == "adapter_cycle":
                adapter.Next = base
            elif corruption == "adapter_pointer":
                adapter.Next = outside
            elif corruption == "unicast_cycle":
                unicast.Next = adapter.FirstUnicastAddress
            elif corruption == "unicast_pointer":
                adapter.FirstUnicastAddress = outside
            elif corruption == "sockaddr_pointer":
                unicast.Address.lpSockaddr = outside
            else:
                adapter.FriendlyName = outside
            with self.subTest(corruption=corruption), self.assertRaises(OSError):
                native._adapters_from_buffer(buffer, ctypes.sizeof(buffer))

    def test_record_and_sockaddr_length_bounds_are_checked(self) -> None:
        """Неполные и выходящие за буфер записи отклоняются до чтения адреса."""
        for target in ("adapter", "unicast", "sockaddr"):
            for length in (-1, 0, 1, ctypes.sizeof(native._SockaddrIn) - 1, native._INITIAL_BUFFER_SIZE + 1):
                buffer = _metadata_buffer((_VIRTUAL,))
                adapter = native._AdapterAddresses.from_buffer(buffer)
                unicast = native._UnicastAddress.from_buffer(buffer, adapter.FirstUnicastAddress - ctypes.addressof(buffer))
                if target == "adapter":
                    adapter.Length = length
                elif target == "unicast":
                    unicast.Length = length
                else:
                    unicast.Address.iSockaddrLength = length
                with self.subTest(target=target, length=length), self.assertRaises(OSError):
                    native._adapters_from_buffer(buffer, ctypes.sizeof(buffer))

    def test_native_string_bounds_alignment_encoding_and_labels_are_checked(self) -> None:
        """UTF-16 ограничен по размеру, выравниванию, кодировке и управляющим символам."""
        for corruption in ("unterminated", "unaligned", "surrogate", "oversized", "control"):
            buffer = _metadata_buffer((_VIRTUAL,))
            base = ctypes.addressof(buffer)
            adapter = native._AdapterAddresses.from_buffer(buffer)
            if corruption == "unterminated":
                adapter.FriendlyName = base + ctypes.sizeof(buffer) - 2
                ctypes.memmove(adapter.FriendlyName, b"AB", 2)
            elif corruption == "unaligned":
                adapter.FriendlyName += 1
            else:
                adapter.FriendlyName = base + 2048
                text = (b"\0\xd8\0\0" if corruption == "surrogate" else
                        b"A\0" * (native._MAX_TEXT_LENGTH + 1) + b"\0\0" if corruption == "oversized" else
                        "private-value\n".encode("utf-16-le") + b"\0\0")
                ctypes.memmove(adapter.FriendlyName, text, len(text))
            with self.subTest(corruption=corruption), self.assertRaises(OSError) as raised:
                native._adapters_from_buffer(buffer, ctypes.sizeof(buffer))
            self.assertNotIn("private-value", str(raised.exception))

    def test_linked_lists_have_node_count_bounds(self) -> None:
        """Ограничение длины действует отдельно для адаптеров и unicast-адресов."""
        for adapters in ((_VIRTUAL, _VIRTUAL), (_ETHERNET,)):
            buffer = _metadata_buffer(adapters)
            with self.subTest(count=len(adapters)), patch.object(native, "_MAX_LIST_ENTRIES", 1), self.assertRaises(OSError):
                native._adapters_from_buffer(buffer, ctypes.sizeof(buffer))

    def test_buffer_overflow_retries_with_reported_size(self) -> None:
        """ERROR_BUFFER_OVERFLOW увеличивает только собственный буфер по данным API."""
        capacities: list[int] = []
        def query(family: int, flags: int, reserved: object, buffer: ctypes.Array, size_pointer: object) -> int:
            """Первый mock-ответ требует больше памяти, второй возвращает метаданные."""
            capacities.append(ctypes.sizeof(buffer))
            if len(capacities) == 1:
                ctypes.cast(size_pointer, ctypes.POINTER(ctypes.c_uint32)).contents.value = capacities[-1] * 2
                return 111
            _fill_metadata(buffer, (_VIRTUAL,))
            return 0
        mocked = Mock(side_effect=query)
        self.assertEqual(self._enumerate(mocked), (_VIRTUAL,))
        self.assertEqual(capacities, [native._INITIAL_BUFFER_SIZE, native._INITIAL_BUFFER_SIZE * 2])

    def test_buffer_growth_is_bounded_by_size_and_retry_count(self) -> None:
        """Неверный размер и непрерывный рост не создают бесконечные повторы."""
        for reported in (0, 1, native._INITIAL_BUFFER_SIZE, native._MAX_BUFFER_SIZE + 1):
            def query(family: int, flags: int, reserved: object, buffer: ctypes.Array, size_pointer: object) -> int:
                """Сообщает заведомо недопустимый размер без вызова native API."""
                ctypes.cast(size_pointer, ctypes.POINTER(ctypes.c_uint32)).contents.value = reported
                return 111
            mocked = Mock(side_effect=query)
            with self.subTest(reported=reported), self.assertRaises(OSError):
                self._enumerate(mocked)
            self.assertEqual(mocked.call_count, 1)
        def growing(family: int, flags: int, reserved: object, buffer: ctypes.Array, size_pointer: object) -> int:
            """Каждый mock-ответ требует новый буфер, проверяя лимит трех вызовов."""
            ctypes.cast(size_pointer, ctypes.POINTER(ctypes.c_uint32)).contents.value = ctypes.sizeof(buffer) * 2
            return 111
        mocked = Mock(side_effect=growing)
        with self.assertRaisesRegex(OSError, "продолжает изменяться"):
            self._enumerate(mocked)
        self.assertEqual(mocked.call_count, 3)

    def test_success_cannot_report_size_outside_allocated_buffer(self) -> None:
        """Даже успешный mock-ответ не разрешает читать за границами выделенной памяти."""
        for reported in (0, 1, native._INITIAL_BUFFER_SIZE + 1):
            def query(family: int, flags: int, reserved: object, buffer: ctypes.Array, size_pointer: object) -> int:
                """Заполняет фикстуру, но возвращает некорректный размер результата."""
                _fill_metadata(buffer, (_VIRTUAL,))
                ctypes.cast(size_pointer, ctypes.POINTER(ctypes.c_uint32)).contents.value = reported
                return 0
            with self.subTest(reported=reported), self.assertRaises(OSError):
                self._enumerate(Mock(side_effect=query))

    def test_no_data_and_api_errors_are_handled(self) -> None:
        """ERROR_NO_DATA означает пустой список, а ошибки API не маскируются под AUTO."""
        self.assertEqual(self._enumerate(Mock(return_value=232)), ())
        with self.assertRaisesRegex(OSError, "код 5"):
            self._enumerate(Mock(return_value=5))

    def test_dll_loading_errors_are_sanitized(self) -> None:
        """Внешний текст исключения загрузчика не попадает в публичную ошибку."""
        with patch.object(native.os, "name", "nt"), patch.object(native.ctypes, "WinDLL", side_effect=OSError("private-value"), create=True):
            with self.assertRaises(OSError) as raised:
                list_capture_adapters()
        self.assertNotIn("private-value", str(raised.exception))

    def test_unsupported_layout_stops_before_dll_loading(self) -> None:
        """Проверка ABI останавливает вызов до загрузки DLL при неверном размере указателя."""
        real_sizeof = ctypes.sizeof
        def wrong_sizeof(value: object) -> int:
            """Имитирует неподдерживаемую архитектуру без изменения настоящих структур."""
            return 16 if value is ctypes.c_void_p else real_sizeof(value)
        with patch.object(native.os, "name", "nt"), patch.object(native.ctypes, "WinDLL", create=True) as loader, patch.object(native.ctypes, "sizeof", side_effect=wrong_sizeof):
            with self.assertRaisesRegex(OSError, "расположение структур"):
                list_capture_adapters()
        loader.assert_not_called()


if __name__ == "__main__":
    unittest.main()
