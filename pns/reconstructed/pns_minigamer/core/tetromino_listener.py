from __future__ import annotations

import ctypes
import ipaddress
import os
import re
import socket
import struct
from ctypes import wintypes
from dataclasses import dataclass
from pathlib import PureWindowsPath


@dataclass(frozen=True, slots=True)
class GameConnection:
    local_ip: str
    local_port: int
    remote_ip: str
    remote_port: int
    process_id: int
    source: str = "pc"
    process_name: str = "game.exe"

    def __post_init__(self) -> None:
        for address in (self.local_ip, self.remote_ip):
            parsed = ipaddress.IPv4Address(address)
            if parsed.is_unspecified or parsed.is_multicast or parsed.is_loopback:
                raise ValueError("Нужен IPv4-поток игры на физическом интерфейсе")
        if type(self.local_port) is not int or not 1 <= self.local_port <= 65535:
            raise ValueError("Некорректный клиентский TCP-порт")
        if type(self.remote_port) is not int or self.remote_port not in (8013, 8085):
            raise ValueError("Разрешены только игровые порты 8013 и 8085")

    @property
    def bpf_filter(self) -> str:
        return (
            f"ip and tcp and src host {self.remote_ip} and src port {self.remote_port} "
            f"and dst host {self.local_ip} and dst port {self.local_port}"
        )

    @property
    def bidirectional_bpf_filter(self) -> str:
        return (
            "ip and tcp and (("
            f"src host {self.remote_ip} and src port {self.remote_port} "
            f"and dst host {self.local_ip} and dst port {self.local_port}"
            ") or ("
            f"src host {self.local_ip} and src port {self.local_port} "
            f"and dst host {self.remote_ip} and dst port {self.remote_port}"
            "))"
        )


def capture_arguments(
    interface: str,
    connection: GameConnection,
    *,
    bidirectional: bool = False,
) -> list[str]:
    if not re.fullmatch(
        r"\\Device\\NPF_\{[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\}",
        interface,
    ):
        raise ValueError("Выберите один локальный Npcap-интерфейс")
    return [
        "-n", "-p", "--disable-protocol", "tls", "--disable-protocol", "quic",
        "-i", interface, "-f",
        connection.bidirectional_bpf_filter if bidirectional else connection.bpf_filter,
        # Reset dissector state, not the capture. Raw sequence numbers remain stable.
        "-M", "10000", "-s", "65535", "-l", "-T", "fields",
        "-E", "header=n", "-E", "separator=/t", "-E", "quote=n", "-E", "occurrence=f",
        "-e", "frame.number", "-e", "frame.time_epoch", "-e", "ip.src", "-e", "ip.dst",
        "-e", "tcp.srcport", "-e", "tcp.dstport", "-e", "tcp.seq_raw", "-e", "tcp.payload",
    ]


def classify_capture_owner(path: str) -> str | None:
    parsed = PureWindowsPath(path)
    name = parsed.name.lower()
    parts = {part.lower() for part in parsed.parts}
    if name == "game.exe" and (
        "puzzles & survival" in parts
        or "puzzles & conquest" in parts
        or "37games" in parts
    ):
        return "pc"
    if name in {"ld9boxheadless.exe", "ldvboxheadless.exe", "dnplayer.exe", "ldplayer.exe"} and (
        any("ldplayer" in part for part in parts) or "ldplayer9box" in parts
    ):
        return "ldplayer"
    return None


def select_game_connection(
    connections: tuple[GameConnection, ...], source: str, remote_port: int = 8013,
) -> GameConnection:
    if source not in {"auto", "pc", "ldplayer"}:
        raise ValueError("Неизвестный источник захвата")
    if type(remote_port) is not int or remote_port not in (8013, 8085):
        raise ValueError("Разрешены только игровые порты 8013 и 8085")
    selected = tuple(item for item in connections if item.remote_port == remote_port
                     and (source == "auto" or item.source == source))
    if len(selected) != 1:
        raise ValueError(
            f"Нужен один активный поток {source} на порту {remote_port}; найдено: {len(selected)}. "
            "Откройте игру или выберите источник явно. Фильтр не расширен."
        )
    return selected[0]


def find_game_connections(remote_port: int = 8013) -> tuple[GameConnection, ...]:
    """Read local TCP ownership only; no network requests or process injection."""
    if type(remote_port) is not int or remote_port not in (8013, 8085):
        raise ValueError("Разрешены только игровые порты 8013 и 8085")
    if os.name != "nt":
        raise OSError("Npcap-прослушивание доступно только в Windows")

    class TcpRow(ctypes.Structure):
        _fields_ = [
            ("state", wintypes.DWORD), ("local_address", wintypes.DWORD),
            ("local_port", wintypes.DWORD), ("remote_address", wintypes.DWORD),
            ("remote_port", wintypes.DWORD), ("pid", wintypes.DWORD),
        ]

    iphlp = ctypes.WinDLL("iphlpapi", use_last_error=True)
    query = iphlp.GetExtendedTcpTable
    query.argtypes = [ctypes.c_void_p, ctypes.POINTER(wintypes.DWORD), wintypes.BOOL,
                      wintypes.ULONG, ctypes.c_int, wintypes.ULONG]
    query.restype = wintypes.DWORD
    size = wintypes.DWORD()
    status = query(None, ctypes.byref(size), False, socket.AF_INET, 5, 0)
    if status not in (0, 122):
        raise OSError("Не удалось прочитать локальную таблицу TCP")
    for _ in range(3):
        if size.value > 16 * 1024 * 1024:
            raise OSError("Локальная таблица TCP превышает допустимый размер")
        table = ctypes.create_string_buffer(max(size.value, 4))
        status = query(table, ctypes.byref(size), False, socket.AF_INET, 5, 0)
        if status != 122:
            break
    if status:
        raise OSError("Не удалось прочитать локальную таблицу TCP")

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    kernel.OpenProcess.restype = wintypes.HANDLE
    kernel.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD,
                                                wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD)]
    kernel.QueryFullProcessImageNameW.restype = wintypes.BOOL
    kernel.CloseHandle.argtypes = [wintypes.HANDLE]
    kernel.CloseHandle.restype = wintypes.BOOL
    matches: list[GameConnection] = []
    count = struct.unpack_from("<I", table)[0]
    if 4 + count * ctypes.sizeof(TcpRow) > len(table):
        raise OSError("Некорректная локальная таблица TCP")
    for index in range(count):
        row = TcpRow.from_buffer_copy(table, 4 + index * ctypes.sizeof(TcpRow))
        if row.state != 5 or socket.ntohs(row.remote_port & 0xFFFF) != remote_port:
            continue
        handle = kernel.OpenProcess(0x1000, False, row.pid)
        if not handle:
            continue
        try:
            name = ctypes.create_unicode_buffer(32768)
            length = wintypes.DWORD(len(name))
            if not kernel.QueryFullProcessImageNameW(handle, 0, name, ctypes.byref(length)):
                continue
            source = classify_capture_owner(name.value)
            if source is None:
                continue
            matches.append(GameConnection(
                socket.inet_ntoa(struct.pack("<I", row.local_address)),
                socket.ntohs(row.local_port & 0xFFFF),
                socket.inet_ntoa(struct.pack("<I", row.remote_address)), remote_port, int(row.pid),
                source, PureWindowsPath(name.value).name,
            ))
        finally:
            kernel.CloseHandle(handle)
    return tuple(sorted(matches, key=lambda item: (item.source, item.process_id, item.local_port)))


def find_game_connection(source: str = "auto", remote_port: int = 8013) -> GameConnection:
    connections = find_game_connections() if remote_port == 8013 else find_game_connections(remote_port)
    return select_game_connection(connections, source, remote_port)
