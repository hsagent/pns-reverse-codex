"""Bounded exact-flow metadata only; never retain packet bytes or raw JSON."""
from __future__ import annotations

import ctypes
from ctypes import wintypes
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from pns_minigamer.core.match3_capture import summarize_match3_json_shape
from pns_minigamer.core.tetromino_listener import find_game_connection
from pns_minigamer.core.traffic_json import TcpJsonAssembler, parse_tshark_payload_line


def own_capture_arguments():
    query = r"""[Console]::OutputEncoding=[System.Text.UTF8Encoding]::new($false);
    $all=Get-CimInstance Win32_Process;
    $parents=@($all | Where-Object { $_.Name -eq 'tshark.exe' } | ForEach-Object { $_.ParentProcessId });
    @($all | Where-Object { $_.ProcessId -in $parents -and $_.CommandLine -match '\s-m\s+pns_minigamer\.tetromino_capture_host\b' } | Select-Object CommandLine) | ConvertTo-Json -Compress"""
    rows = json.loads(subprocess.run(
        ['powershell', '-NoProfile', '-Command', query], capture_output=True,
        encoding='utf-8', check=True).stdout)
    rows = [rows] if isinstance(rows, dict) else rows
    if not rows or len(rows) != 1:
        raise ValueError('Expected one active own capture host')
    api = ctypes.WinDLL('shell32', use_last_error=True)
    api.CommandLineToArgvW.argtypes = [wintypes.LPCWSTR, ctypes.POINTER(ctypes.c_int)]
    api.CommandLineToArgvW.restype = ctypes.POINTER(wintypes.LPWSTR)
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    kernel.LocalFree.argtypes = [ctypes.c_void_p]
    count = ctypes.c_int()
    pointer = api.CommandLineToArgvW(rows[0]['CommandLine'], ctypes.byref(count))
    if not pointer:
        raise ValueError('Cannot parse own capture command')
    try:
        arguments = [pointer[i] for i in range(count.value)]
    finally:
        kernel.LocalFree(ctypes.cast(pointer, ctypes.c_void_p))
    return {key: arguments[arguments.index('--' + key) + 1] for key in (
        'tshark', 'interface', 'local-ip', 'local-port', 'remote-ip', 'remote-port')}


def main():
    config = own_capture_arguments()
    connection = find_game_connection('ldplayer', int(config['remote-port']))
    client = (connection.local_ip, connection.local_port, connection.remote_ip, connection.remote_port)
    server = (connection.remote_ip, connection.remote_port, connection.local_ip, connection.local_port)
    if tuple(map(str, client)) != tuple(config[k] for k in ('local-ip', 'local-port', 'remote-ip', 'remote-port')):
        raise ValueError('Selected live connection changed')
    command = [sys.executable, '-s', '-B', '-m', 'pns_minigamer.tetromino_capture_host']
    for key, value in config.items():
        command.extend(['--' + key, value])
    command.extend(['--bidirectional', '--duration', '30'])
    environment = os.environ.copy()
    for key in ('SSLKEYLOGFILE', 'WIRESHARK_APPDATA', 'WIRESHARK_CONFIG_DIR', 'PYTHONHOME', 'PYTHONPATH'):
        environment.pop(key, None)
    environment['PYTHONDONTWRITEBYTECODE'] = '1'
    parts = {'client': {}, 'server': {}}
    counts = {'client': 0, 'server': 0}
    with tempfile.TemporaryDirectory(prefix='collector-header-', dir=Path(sys.argv[1]).parent) as directory:
        environment['WIRESHARK_CONFIG_DIR'] = directory
        child = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE, env=environment, creationflags=subprocess.CREATE_NO_WINDOW)
        try:
            for raw in child.stdout:
                record = parse_tshark_payload_line(raw.decode('utf-8').rstrip('\r\n'))
                if not record.payload:
                    continue
                flow = record.flow
                observed = (flow.source_ip, flow.source_port, flow.destination_ip, flow.destination_port)
                direction = 'client' if observed == client else 'server' if observed == server else None
                if direction is None:
                    raise ValueError('Unexpected flow')
                counts[direction] += 1
                parts[direction][record.sequence] = record.payload
                if sum(map(len, parts[direction].values())) > 1024 * 1024:
                    raise ValueError('Diagnostic memory bound exceeded')
            code = child.wait(timeout=5)
            if code:
                raise ValueError('Bounded capture host failed; no report accepted')
        finally:
            if child.poll() is None:
                child.kill()
                child.wait(timeout=5)
            child.stdout.close()
            child.stderr.close()
    signatures = []
    client_structure = []
    for direction, segments in parts.items():
        for _, chunk in TcpJsonAssembler._assemble_chunks_with_offsets(segments):
            if direction == 'client':
                def category(byte):
                    if byte in b'{}[]":,':
                        return chr(byte)
                    if byte in b' \t\r\n':
                        return 'W'
                    if byte < 32 or byte == 127:
                        return 'C'
                    if byte >= 128:
                        return 'H'
                    return 'D' if 48 <= byte <= 57 else 'A'
                row = {'prefix_classes': ''.join(map(category, chunk[:64])),
                       'chunk_size': len(chunk), 'known_header_fields': []}
                for offset in range(min(16, len(chunk))):
                    for width in (1, 2, 4):
                        if offset + width <= len(chunk):
                            for endian in ('big', 'little'):
                                value = int.from_bytes(chunk[offset:offset + width], endian)
                                if value == 1253 or value in range(201, 214):
                                    row['known_header_fields'].append({
                                        'offset': offset, 'width': width,
                                        'endian': endian, 'known_value': value})
                client_structure.append(row)
            cursor = 0
            while cursor < len(chunk):
                start = chunk.find(b'{', cursor)
                if start < 0:
                    break
                try:
                    # Only an already bounded in-memory object is decoded.
                    root, consumed = json.JSONDecoder().raw_decode(chunk[start:].decode('utf-8', errors='replace'))
                except ValueError:
                    cursor = start + 1
                    continue
                cursor = start + len(chunk[start:].decode('utf-8', errors='replace')[:consumed].encode('utf-8'))
                preceding = chunk[max(0, start - 64):start]
                recognized = []
                for distance in range(1, len(preceding) + 1):
                    for width in (1, 2, 4):
                        if distance < width:
                            continue
                        part = preceding[len(preceding) - distance:len(preceding) - distance + width]
                        for endian in ('big', 'little'):
                            value = int.from_bytes(part, endian)
                            if value == 1253 or value in range(201, 214):
                                recognized.append({'before_json': distance, 'width': width, 'endian': endian, 'known_value': value})
                            for cmd in (1, 2, 201, 202, 203, 204):
                                if value in ((1253 << 16) | cmd, (cmd << 16) | 1253, 1253 * 1000 + cmd, 1253 * 10000 + cmd):
                                    recognized.append({'before_json': distance, 'width': width, 'endian': endian, 'collector_command': cmd})
                markers = [distance for distance in range(2, len(preceding) + 1)
                           if preceding[-distance] >= 128 and preceding[-distance + 1] in b' \t\r\n']
                signature = {'direction': direction, 'marker_before_json': markers,
                             'known_header_fields': recognized, 'json_shape': summarize_match3_json_shape(root)}
                if signature not in signatures and len(signatures) < 40:
                    signatures.append(signature)
    report = {'source': 'bounded passive metadata only', 'duration_seconds': 30,
              'payload_records': counts, 'signatures': signatures,
              'client_structure': client_structure}
    destination = Path(sys.argv[1])
    with destination.open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(report, ensure_ascii=False))


if __name__ == '__main__':
    main()
