from __future__ import annotations

import hashlib
import ipaddress
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Mapping, Sequence


NPCAP_INTERFACE = re.compile(r"^\\Device\\NPF_(?:\{[0-9A-Fa-f-]{36}\}|Loopback)$")
FIELD_NAMES = (
    "frame_number",
    "timestamp",
    "original_length",
    "captured_length",
    "ipv4_source",
    "ipv4_destination",
    "ipv6_source",
    "ipv6_destination",
    "tcp_source_port",
    "tcp_destination_port",
    "udp_source_port",
    "udp_destination_port",
    "tcp_flags",
)


@dataclass(frozen=True, slots=True)
class CaptureInterface:
    ordinal: int
    interface_id: str
    description: str


@dataclass(frozen=True, slots=True)
class CaptureSettings:
    tshark_path: Path
    interface_id: str
    local_ip: str
    remote_ip: str
    local_port: int
    remote_port: int
    protocol: str = "tcp"
    duration_seconds: int = 10
    packet_limit: int = 200
    snaplen: int = 96

    def __post_init__(self) -> None:
        path = self.tshark_path
        if not path.is_absolute() or path.name.lower() != "tshark.exe":
            raise ValueError("tshark_path must be an absolute tshark.exe path")
        if not NPCAP_INTERFACE.fullmatch(self.interface_id):
            raise ValueError("Only one local Npcap interface GUID is allowed")
        if self.interface_id.endswith("Loopback"):
            raise ValueError("Loopback capture requires a separate plan")
        local = ipaddress.ip_address(self.local_ip)
        remote = ipaddress.ip_address(self.remote_ip)
        if local.version != remote.version:
            raise ValueError("Capture endpoints must use the same IP version")
        if self.protocol not in {"tcp", "udp"}:
            raise ValueError("protocol must be tcp or udp")
        if not 1 <= self.local_port <= 65535 or not 1 <= self.remote_port <= 65535:
            raise ValueError("Ports must be between 1 and 65535")
        if not 1 <= self.duration_seconds <= 60:
            raise ValueError("duration_seconds must be between 1 and 60")
        if not 1 <= self.packet_limit <= 5000:
            raise ValueError("packet_limit must be between 1 and 5000")
        if not 64 <= self.snaplen <= 256:
            raise ValueError("snaplen must be between 64 and 256")


@dataclass(frozen=True, slots=True)
class CapturePlan:
    executable: Path
    arguments: tuple[str, ...]
    bpf_filter: str
    approval_fingerprint: str
    writes_raw_capture: bool = False

    def command_preview(self) -> str:
        return " ".join([f'"{self.executable}"', *(json.dumps(value) for value in self.arguments)])


@dataclass(frozen=True, slots=True)
class PacketMetadata:
    frame_number: int
    timestamp: float
    original_length: int
    captured_length: int
    source_ip: str
    destination_ip: str
    source_port: int
    destination_port: int
    transport: str
    tcp_flags: str | None

    def to_json_line(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False, separators=(",", ":"))


def parse_interfaces(output: str) -> tuple[CaptureInterface, ...]:
    interfaces: list[CaptureInterface] = []
    for line in output.splitlines():
        match = re.match(r"^\s*(\d+)\.\s+(\\Device\\NPF_(?:\{[0-9A-Fa-f-]{36}\}|Loopback))\s+\((.*)\)\s*$", line)
        if match:
            interfaces.append(CaptureInterface(int(match.group(1)), match.group(2), match.group(3)))
    return tuple(interfaces)


def _endpoint_clause(protocol: str, source_ip: str, source_port: int, destination_ip: str, destination_port: int) -> str:
    address_family = "ip6" if ipaddress.ip_address(source_ip).version == 6 else "ip"
    return (
        f"({address_family} and {protocol} and src host {source_ip} and src port {source_port} "
        f"and dst host {destination_ip} and dst port {destination_port})"
    )


def build_capture_plan(settings: CaptureSettings) -> CapturePlan:
    outbound = _endpoint_clause(
        settings.protocol,
        settings.local_ip,
        settings.local_port,
        settings.remote_ip,
        settings.remote_port,
    )
    inbound = _endpoint_clause(
        settings.protocol,
        settings.remote_ip,
        settings.remote_port,
        settings.local_ip,
        settings.local_port,
    )
    bpf_filter = f"{outbound} or {inbound}"
    arguments = (
        "-n",
        "-p",
        "--disable-protocol",
        "tls",
        "--disable-protocol",
        "quic",
        "-i",
        settings.interface_id,
        "-f",
        bpf_filter,
        "-a",
        f"duration:{settings.duration_seconds}",
        "-c",
        str(settings.packet_limit),
        "-s",
        str(settings.snaplen),
        "-l",
        "-T",
        "fields",
        "-E",
        "header=n",
        "-E",
        "separator=/t",
        "-E",
        "quote=n",
        "-E",
        "occurrence=f",
        "-e",
        "frame.number",
        "-e",
        "frame.time_epoch",
        "-e",
        "frame.len",
        "-e",
        "frame.cap_len",
        "-e",
        "ip.src",
        "-e",
        "ip.dst",
        "-e",
        "ipv6.src",
        "-e",
        "ipv6.dst",
        "-e",
        f"{settings.protocol}.srcport",
        "-e",
        f"{settings.protocol}.dstport",
        "-e",
        "tcp.flags",
    )
    canonical = json.dumps(
        {
            "executable": str(settings.tshark_path),
            "arguments": arguments,
            "writes_raw_capture": False,
        },
        sort_keys=True,
        separators=(",", ":"),
    )
    return CapturePlan(
        executable=settings.tshark_path,
        arguments=arguments,
        bpf_filter=bpf_filter,
        approval_fingerprint=hashlib.sha256(canonical.encode("utf-8")).hexdigest(),
    )


def parse_metadata_fields(line: str, protocol: str) -> PacketMetadata:
    if protocol not in {"tcp", "udp"}:
        raise ValueError("protocol must be tcp or udp")
    if len(line) > 2048 or "\x00" in line:
        raise ValueError("TShark output line is malformed or oversized")
    fields = line.rstrip("\r\n").split("\t")
    if len(fields) != len(FIELD_NAMES):
        raise ValueError(f"Expected {len(FIELD_NAMES)} fields, got {len(fields)}")
    values = dict(zip(FIELD_NAMES, fields, strict=True))
    source_ip = values["ipv4_source"] or values["ipv6_source"]
    destination_ip = values["ipv4_destination"] or values["ipv6_destination"]
    source_port = values[f"{protocol}_source_port"]
    destination_port = values[f"{protocol}_destination_port"]
    if not source_ip or not destination_ip or not source_port or not destination_port:
        raise ValueError("Packet metadata lacks an approved transport tuple")
    ipaddress.ip_address(source_ip)
    ipaddress.ip_address(destination_ip)
    return PacketMetadata(
        frame_number=int(values["frame_number"]),
        timestamp=float(values["timestamp"]),
        original_length=int(values["original_length"]),
        captured_length=int(values["captured_length"]),
        source_ip=source_ip,
        destination_ip=destination_ip,
        source_port=int(source_port),
        destination_port=int(destination_port),
        transport=protocol,
        tcp_flags=values["tcp_flags"] or None,
    )


def sanitized_capture_environment(source: Mapping[str, str]) -> dict[str, str]:
    blocked = {
        "SSLKEYLOGFILE",
        "WIRESHARK_CONFIG_DIR",
        "WIRESHARK_APPDATA",
        "ERF_RECORDS_TO_CHECK",
    }
    return {key: value for key, value in source.items() if key.upper() not in blocked}
