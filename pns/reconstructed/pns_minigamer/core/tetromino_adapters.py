"""Локальные метаданные Windows-интерфейсов без запуска программ и захвата."""

from __future__ import annotations

import ctypes
import ipaddress
import os
import re
from collections.abc import Sequence
from dataclasses import dataclass
from uuid import UUID


_AF_INET = 2
_IF_OPER_STATUS_UP = 1
_IF_TYPE_SOFTWARE_LOOPBACK = 24
_GAA_FLAGS = 0x0002 | 0x0004 | 0x0008
_INITIAL_BUFFER_SIZE = 15 * 1024
_MAX_BUFFER_SIZE = 16 * 1024 * 1024
_MAX_LIST_ENTRIES = 1024
_MAX_TEXT_LENGTH = 1024
_INTERFACE_PATTERN = re.compile(
    r"\\Device\\NPF_\{([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\}",
    re.IGNORECASE | re.ASCII,
)


def _normalize_interface_id(value: str) -> str:
    """Проверяет полный Npcap-путь и приводит реальный GUID к единому виду."""
    match = _INTERFACE_PATTERN.fullmatch(value) if isinstance(value, str) else None
    if match is None or UUID(match[1]).int == 0:
        raise ValueError(
            "Выберите Npcap-интерфейс вида \\Device\\NPF_{GUID}; обновите список интерфейсов."
        )
    return "\\Device\\NPF_{" + str(UUID(match[1])).upper() + "}"


def _normalize_ipv4(value: str) -> str:
    """Принимает только конкретный IPv4, исключая loopback и служебные адреса."""
    try:
        if not isinstance(value, str):
            raise ValueError
        address = ipaddress.IPv4Address(value)
        if address.is_loopback or address.is_unspecified or address.is_multicast or int(address) == 0xFFFFFFFF:
            raise ValueError
    except ValueError:
        raise ValueError("Нужен корректный IPv4 локального клиента, отличный от loopback и служебных адресов.") from None
    return str(address)


@dataclass(frozen=True, slots=True)
class CaptureAdapter:
    """Проверенные имя, GUID и IPv4 одного локального интерфейса."""

    interface_id: str
    name: str
    description: str
    ipv4_addresses: tuple[str, ...]

    def __post_init__(self) -> None:
        """Нормализует GUID и адреса, не сохраняя небезопасные подписи интерфейса."""
        object.__setattr__(self, "interface_id", _normalize_interface_id(self.interface_id))
        for field in ("name", "description"):
            value = getattr(self, field)
            if not isinstance(value, str) or len(value) > _MAX_TEXT_LENGTH or any(not char.isprintable() for char in value):
                raise ValueError("Некорректное имя или описание интерфейса; обновите список интерфейсов.")
            object.__setattr__(self, field, value.strip())
        if not self.name:
            raise ValueError("Нужно непустое имя локального интерфейса.")
        if not isinstance(self.ipv4_addresses, (tuple, list)) or not 1 <= len(self.ipv4_addresses) <= _MAX_LIST_ENTRIES:
            raise ValueError("Нужен непустой ограниченный список IPv4 локального интерфейса.")
        addresses = tuple(dict.fromkeys(_normalize_ipv4(value) for value in self.ipv4_addresses))
        object.__setattr__(self, "ipv4_addresses", addresses)


def select_capture_adapter(
    adapters: Sequence[CaptureAdapter],
    local_ip: str,
    selected_interface: str | None = None,
) -> CaptureAdapter:
    """Выбирает только точный IPv4; явный неверный выбор никогда не заменяется AUTO."""
    address = _normalize_ipv4(local_ip)
    interface_id = _normalize_interface_id(selected_interface) if selected_interface is not None else None
    if not isinstance(adapters, Sequence) or any(not isinstance(item, CaptureAdapter) for item in adapters):
        raise ValueError("Нужен актуальный список локальных интерфейсов; обновите список интерфейсов.")
    if interface_id is not None:
        matches = [item for item in adapters if item.interface_id == interface_id]
        if not matches:
            raise ValueError("Выбранный интерфейс отсутствует в актуальном списке; обновите список и выберите его заново.")
        if len(matches) != 1:
            raise ValueError("Выбранный интерфейс указан неоднозначно; обновите список интерфейсов.")
        if address not in matches[0].ipv4_addresses:
            raise ValueError("Выбранному интерфейсу не принадлежит IPv4 клиента; проверьте источник и выберите интерфейс заново.")
        return matches[0]
    matches = [item for item in adapters if address in item.ipv4_addresses]
    if not matches:
        raise ValueError("Не найден активный интерфейс с IPv4 клиента; обновите список и проверьте локальный адрес.")
    if len(matches) != 1:
        raise ValueError("IPv4 клиента принадлежит нескольким интерфейсам; выберите Npcap-интерфейс явно.")
    return matches[0]


class _LengthFields(ctypes.Structure):
    """Общий заголовок Length и IfIndex/Flags из двух 32-битных полей."""

    _fields_ = [("Length", ctypes.c_uint32), ("IndexOrFlags", ctypes.c_uint32)]


class _AlignedHeader(ctypes.Union):
    """ULONGLONG сохраняет обязательное восьмибайтное выравнивание заголовка."""

    _anonymous_ = ("Fields",)
    _fields_ = [("Alignment", ctypes.c_uint64), ("Fields", _LengthFields)]


class _SocketAddress(ctypes.Structure):
    """SOCKET_ADDRESS с указателем размерности процесса и 32-битным INT."""

    _fields_ = [("lpSockaddr", ctypes.c_void_p), ("iSockaddrLength", ctypes.c_int32)]


class _UnicastAddress(ctypes.Structure):
    """Общий префикс IP_ADAPTER_UNICAST_ADDRESS до поля Address включительно."""

    _anonymous_ = ("Header",)
    _fields_ = [("Header", _AlignedHeader), ("Next", ctypes.c_void_p), ("Address", _SocketAddress)]


class _AdapterAddresses(ctypes.Structure):
    """Префикс IP_ADAPTER_ADDRESSES до OperStatus со всеми промежуточными полями."""

    _anonymous_ = ("Header",)
    # Сырые указатели не дают ctypes автоматически разыменовать строки или списки.
    _fields_ = [
        ("Header", _AlignedHeader), ("Next", ctypes.c_void_p), ("AdapterName", ctypes.c_void_p),
        ("FirstUnicastAddress", ctypes.c_void_p), ("FirstAnycastAddress", ctypes.c_void_p),
        ("FirstMulticastAddress", ctypes.c_void_p), ("FirstDnsServerAddress", ctypes.c_void_p),
        ("DnsSuffix", ctypes.c_void_p), ("Description", ctypes.c_void_p), ("FriendlyName", ctypes.c_void_p),
        ("PhysicalAddress", ctypes.c_ubyte * 8), ("PhysicalAddressLength", ctypes.c_uint32),
        ("Flags", ctypes.c_uint32), ("Mtu", ctypes.c_uint32), ("IfType", ctypes.c_uint32),
        ("OperStatus", ctypes.c_int32),
    ]


class _SockaddrIn(ctypes.Structure):
    """IPv4 sockaddr_in: адрес хранится четырьмя байтами в сетевом порядке."""

    _fields_ = [
        ("sin_family", ctypes.c_uint16), ("sin_port", ctypes.c_uint16),
        ("sin_addr", ctypes.c_ubyte * 4), ("sin_zero", ctypes.c_ubyte * 8),
    ]


def _check_native_layout() -> None:
    """До вызова DLL проверяет известные размеры и смещения ABI Win32/Win64."""
    expected = {
        4: (8, 8, 8, 12, 16, 36, 40, 68, 72, 8, 4, 12, 24, 4, 16),
        8: (8, 8, 8, 16, 24, 64, 72, 104, 112, 16, 8, 16, 32, 4, 16),
    }.get(ctypes.sizeof(ctypes.c_void_p))
    actual = (
        ctypes.sizeof(_AlignedHeader), ctypes.alignment(_AlignedHeader), _AdapterAddresses.Next.offset,
        _AdapterAddresses.AdapterName.offset, _AdapterAddresses.FirstUnicastAddress.offset,
        _AdapterAddresses.Description.offset, _AdapterAddresses.FriendlyName.offset,
        _AdapterAddresses.OperStatus.offset, ctypes.sizeof(_AdapterAddresses), ctypes.sizeof(_SocketAddress),
        _SocketAddress.iSockaddrLength.offset, _UnicastAddress.Address.offset, ctypes.sizeof(_UnicastAddress),
        _SockaddrIn.sin_addr.offset, ctypes.sizeof(_SockaddrIn),
    )
    if expected is None or actual != expected:
        raise OSError("Неподдерживаемое расположение структур Windows; перечисление интерфейсов остановлено.")


def _buffer_offset(buffer: ctypes.Array, size: int, pointer: int | None, length: int) -> int:
    """Разрешает чтение только диапазонов внутри собственного native-буфера."""
    base = ctypes.addressof(buffer)
    if pointer is None or length <= 0 or pointer < base or pointer - base > size - length:
        raise OSError("Некорректные границы метаданных Windows; обновите список интерфейсов.")
    return pointer - base


def _read_native_text(buffer: ctypes.Array, size: int, pointer: int | None, *, wide: bool) -> str:
    """Читает ограниченную ASCII/UTF-16LE строку без разыменования внешних указателей."""
    if pointer is None:
        return ""
    width = 2 if wide else 1
    offset = _buffer_offset(buffer, size, pointer, width)
    if wide and pointer % 2:
        raise OSError("Некорректное выравнивание имени интерфейса Windows.")
    raw = bytes(buffer[offset:offset + min(size - offset, (_MAX_TEXT_LENGTH + 1) * width)])
    for end in range(0, len(raw) - width + 1, width):
        if raw[end:end + width] == b"\0" * width:
            try:
                return raw[:end].decode("utf-16-le" if wide else "ascii")
            except UnicodeDecodeError:
                raise OSError("Некорректная кодировка метаданных интерфейса Windows.") from None
    raise OSError("Имя интерфейса Windows не завершено или превышает допустимый размер.")


def _adapters_from_buffer(buffer: ctypes.Array, size: int) -> tuple[CaptureAdapter, ...]:
    """Обходит ограниченные списки API и возвращает только UP-интерфейсы с IPv4."""
    if not ctypes.sizeof(_AdapterAddresses) <= size <= min(ctypes.sizeof(buffer), _MAX_BUFFER_SIZE):
        raise OSError("Некорректный размер метаданных интерфейсов Windows.")
    result: list[CaptureAdapter] = []
    seen: set[int] = set()
    pointer: int | None = ctypes.addressof(buffer)
    while pointer is not None:
        if pointer in seen or len(seen) >= _MAX_LIST_ENTRIES:
            raise OSError("Список интерфейсов Windows зациклен или превышает допустимый размер.")
        seen.add(pointer)
        offset = _buffer_offset(buffer, size, pointer, ctypes.sizeof(_AdapterAddresses))
        adapter = _AdapterAddresses.from_buffer_copy(buffer, offset)
        if adapter.Length < ctypes.sizeof(_AdapterAddresses):
            raise OSError("Слишком короткая структура интерфейса Windows.")
        _buffer_offset(buffer, size, pointer, adapter.Length)
        pointer = adapter.Next
        if adapter.OperStatus != _IF_OPER_STATUS_UP or adapter.IfType == _IF_TYPE_SOFTWARE_LOOPBACK:
            continue
        adapter_name = _read_native_text(buffer, size, adapter.AdapterName, wide=False)
        try:
            guid = adapter_name if adapter_name.startswith("{") else "{" + adapter_name + "}"
            interface_id = _normalize_interface_id("\\Device\\NPF_" + guid)
        except ValueError:
            continue
        addresses: list[str] = []
        seen_unicast: set[int] = set()
        unicast_pointer = adapter.FirstUnicastAddress
        while unicast_pointer is not None:
            if unicast_pointer in seen_unicast or len(seen_unicast) >= _MAX_LIST_ENTRIES:
                raise OSError("Список IPv4 Windows зациклен или превышает допустимый размер.")
            seen_unicast.add(unicast_pointer)
            offset = _buffer_offset(buffer, size, unicast_pointer, ctypes.sizeof(_UnicastAddress))
            unicast = _UnicastAddress.from_buffer_copy(buffer, offset)
            if unicast.Length < ctypes.sizeof(_UnicastAddress):
                raise OSError("Слишком короткая структура адреса Windows.")
            _buffer_offset(buffer, size, unicast_pointer, unicast.Length)
            unicast_pointer = unicast.Next
            length = unicast.Address.iSockaddrLength
            offset = _buffer_offset(buffer, size, unicast.Address.lpSockaddr, length)
            if length < 2:
                raise OSError("Слишком короткий sockaddr интерфейса Windows.")
            family = int.from_bytes(bytes(buffer[offset:offset + 2]), "little")
            if family != _AF_INET:
                continue
            if length < ctypes.sizeof(_SockaddrIn):
                raise OSError("Слишком короткий IPv4 sockaddr интерфейса Windows.")
            sockaddr = _SockaddrIn.from_buffer_copy(buffer, offset)
            try:
                address = _normalize_ipv4(str(ipaddress.IPv4Address(bytes(sockaddr.sin_addr))))
            except ValueError:
                continue
            if address not in addresses:
                addresses.append(address)
        if addresses:
            description = _read_native_text(buffer, size, adapter.Description, wide=True)
            name = _read_native_text(buffer, size, adapter.FriendlyName, wide=True) or description or interface_id
            try:
                result.append(CaptureAdapter(interface_id, name, description, tuple(addresses)))
            except ValueError:
                raise OSError("Некорректные метаданные интерфейса Windows; обновите список интерфейсов.") from None
    return tuple(result)


def list_capture_adapters() -> tuple[CaptureAdapter, ...]:
    """Читает локальный GetAdaptersAddresses(AF_INET); не запускает TShark или захват."""
    if os.name != "nt":
        raise OSError("Перечисление Npcap-интерфейсов доступно только в Windows.")
    _check_native_layout()
    try:
        # LOAD_LIBRARY_SEARCH_SYSTEM32 исключает поиск DLL рядом с GUI.
        library = ctypes.WinDLL("iphlpapi.dll", use_last_error=True, winmode=0x00000800)
        query = library.GetAdaptersAddresses
    except (AttributeError, OSError):
        raise OSError("Не удалось загрузить системный API метаданных интерфейсов Windows.") from None
    query.argtypes = [ctypes.c_uint32, ctypes.c_uint32, ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint32)]
    query.restype = ctypes.c_uint32
    size = ctypes.c_uint32(_INITIAL_BUFFER_SIZE)
    for _ in range(3):
        if not ctypes.sizeof(_AdapterAddresses) <= size.value <= _MAX_BUFFER_SIZE:
            raise OSError("Размер метаданных интерфейсов Windows превышает допустимые границы.")
        buffer = ctypes.create_string_buffer(size.value)
        capacity = ctypes.sizeof(buffer)
        status = query(_AF_INET, _GAA_FLAGS, None, buffer, ctypes.byref(size))
        if status == 232:  # ERROR_NO_DATA: IPv4-интерфейсов нет.
            return ()
        if status == 111:  # ERROR_BUFFER_OVERFLOW: API сообщает новый требуемый размер.
            if not capacity < size.value <= _MAX_BUFFER_SIZE:
                raise OSError("API Windows сообщил некорректный размер метаданных интерфейсов.")
            continue
        if status != 0:
            raise OSError(f"Не удалось прочитать локальные интерфейсы Windows (код {status}); обновите список интерфейсов.")
        return _adapters_from_buffer(buffer, size.value)
    raise OSError("Размер списка интерфейсов Windows продолжает изменяться; повторите обновление списка.")
