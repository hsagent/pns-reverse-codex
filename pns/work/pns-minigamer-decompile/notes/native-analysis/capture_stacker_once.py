"""Case-local bounded exact-flow capture; retain only sanitized game DTOs."""
import argparse
import json
import os
from pathlib import Path
import queue
import re
import subprocess
import sys
import threading
import time

from pns_minigamer.core.block_stacker_capture import BlockStackerJsonAssembler
from pns_minigamer.core.tetromino_listener import find_game_connections, select_game_connection
from pns_minigamer.core.traffic_json import parse_tshark_payload_line


def interface_for_local_address(local_ip):
    """Resolve one existing IPv4 owner; never capture every interface."""
    import ipaddress
    address = str(ipaddress.IPv4Address(local_ip))
    command = (
        "Get-NetIPAddress -AddressFamily IPv4 -IPAddress '" + address + "' "
        "-ErrorAction Stop | ForEach-Object { "
        "Get-NetAdapter -IncludeHidden -InterfaceIndex $_.InterfaceIndex "
        "-ErrorAction Stop | Select-Object -ExpandProperty InterfaceGuid }"
    )
    output = subprocess.check_output(
        ['powershell.exe', '-NoProfile', '-Command', command],
        timeout=20, creationflags=subprocess.CREATE_NO_WINDOW,
    ).decode('ascii').strip().splitlines()
    if len(output) != 1 or not re.fullmatch(
        r'\{[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}\}', output[0]
    ):
        raise ValueError('Expected one adapter owning the selected game local address')
    return '\\Device\\NPF_' + output[0]


class StructuralAssembler(BlockStackerJsonAssembler):
    """Retain counts/allowlisted field names, never unrelated envelope values."""
    def __init__(self):
        super().__init__()
        self.shapes = set()

    def framing_diagnostics(self):
        """Only byte classes and parser offsets; no strings or payload values."""
        results = []
        for flow in list(self._flows.values())[:2]:
            if not flow.segments:
                continue
            start = min(flow.segments)
            data = flow.segments[start]
            def category(byte):
                if byte in b'{}[]":,':
                    return chr(byte)
                if byte in b' \t\r\n':
                    return 'W'
                if byte < 32 or byte == 127:
                    return 'C'
                if byte >= 128:
                    return 'H'
                if 48 <= byte <= 57:
                    return 'D'
                return 'A'
            candidates = []
            for position in [i for i, b in enumerate(data[:512]) if b in b'{['][:16]:
                try:
                    value, end = json.JSONDecoder().raw_decode(bytes(data[position:]).decode('utf-8'))
                except (ValueError, UnicodeError, RecursionError):
                    continue
                candidates.append({'offset': position, 'end_chars': end,
                                   'game_shape': self._is_game_envelope(value)})
            results.append({'buffer_length': len(data), 'segments': len(flow.segments),
                            'scanner_start': flow.scanner.start, 'scanner_cursor': flow.scanner.cursor,
                            'prefix_classes': ''.join(map(category, data[:128])),
                            'complete_candidates': candidates})
        return results

    def _feed_envelopes(self, record):
        envelopes = super()._feed_envelopes(record)
        allowed = {'content', 'result', 'passDto', 'miniGameDto', 'cards',
                   'cells', 'score', 'waits', 'refreshs', 'lockScoreCells',
                   'lockScoreCards'}
        for envelope in envelopes:
            if len(self.shapes) >= 16:
                break
            shape = {'root': sorted(set(envelope) & allowed),
                     'root_field_count': len(envelope)}
            for key in ('content', 'result', 'passDto'):
                value = envelope.get(key)
                if isinstance(value, str) and len(value) <= 65536:
                    try:
                        value = json.loads(value)
                    except (ValueError, RecursionError):
                        value = None
                if isinstance(value, dict):
                    shape[key] = sorted(set(value) & allowed)
                    shape[key + '_field_count'] = len(value)
            self.shapes.add(json.dumps(shape, sort_keys=True))
        return envelopes


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--interface', help='Default: adapter owning the selected game local IPv4')
    parser.add_argument('--tshark', type=Path, required=True)
    parser.add_argument('--max-seconds', type=int, default=60, choices=range(10, 61))
    args = parser.parse_args()
    if args.output.exists():
        raise ValueError('Preserve existing evidence')
    connection = select_game_connection(find_game_connections(), 'ldplayer')
    interface = args.interface or interface_for_local_address(connection.local_ip)
    config = args.output.parent / 'capture-config'
    config.mkdir(exist_ok=True)
    env = os.environ.copy()
    for key in ('SSLKEYLOGFILE', 'WIRESHARK_APPDATA', 'PYTHONHOME'):
        env.pop(key, None)
    env['WIRESHARK_CONFIG_DIR'] = str(config.resolve())
    root = Path(__file__).resolve().parents[4] / 'reconstructed'
    env['PYTHONPATH'] = str(root)
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    child = subprocess.Popen([
        sys.executable, '-s', '-B', '-m', 'pns_minigamer.tetromino_capture_host',
        '--tshark', str(args.tshark), '--interface', interface,
        '--local-ip', connection.local_ip, '--local-port', str(connection.local_port),
        '--remote-ip', connection.remote_ip,
    ], cwd=root, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
       stderr=subprocess.PIPE, creationflags=subprocess.CREATE_NO_WINDOW)
    lines = queue.Queue(maxsize=16)

    def read_lines():
        try:
            while line := child.stdout.readline(150002):
                if len(line) > 150000:
                    lines.put(ValueError('Line limit'))
                    return
                lines.put(line)
        finally:
            lines.put(None)

    threading.Thread(target=read_lines, daemon=True).start()

    def read_status():
        # Do not retain stderr: only the known adapter-open marker is public.
        for line in iter(child.stderr.readline, b''):
            if b'Capturing on' in line:
                print('interface_open', flush=True)
    threading.Thread(target=read_status, daemon=True).start()
    assembler = StructuralAssembler()
    packets, found = 0, False
    print(f'Capture host started;exact LDPlayer flow only;{args.max_seconds}s maximum', flush=True)
    print(json.dumps({'status': 'selected_adapter', 'interface': interface,
                      'local_ip': connection.local_ip, 'local_port': connection.local_port,
                      'process_id': connection.process_id}), flush=True)
    deadline = time.monotonic() + args.max_seconds
    try:
        while time.monotonic() < deadline:
            try:
                line = lines.get(timeout=1)
            except queue.Empty:
                continue
            if line is None:
                break
            if isinstance(line, Exception):
                raise line
            # A pure ACK has an empty eighth (payload) TSV field. Keep its
            # trailing tab; strip only the line ending, as the GUI does.
            record = parse_tshark_payload_line(line.decode('ascii').rstrip('\r\n'))
            if (record.flow.source_ip, record.flow.source_port,
                record.flow.destination_ip, record.flow.destination_port) != (
                    connection.remote_ip, 8013, connection.local_ip, connection.local_port):
                raise ValueError('Unexpected flow')
            packets += 1
            for snapshot in assembler.feed_record(record):
                args.output.write_text(json.dumps(snapshot.to_dict(), ensure_ascii=False,
                                                  indent=2) + '\n', encoding='utf-8')
                found = True
                print(json.dumps({'status': 'snapshot_saved', 'score': snapshot.score,
                                  'cards': len(snapshot.cards), 'packets': packets,
                                  'future_groups': len(snapshot.refreshs)}), flush=True)
                break
            if found:
                break
    finally:
        if child.poll() is None:
            child.terminate()  # Owned host's Job closes its own TShark child.
        child.wait(timeout=10)
        print(json.dumps({'status': 'capture_stopped', 'found': found,
                          'packets': packets, 'statistics': assembler.statistics,
                          'framing_diagnostics': assembler.framing_diagnostics(),
                          'structural_shapes': [json.loads(s) for s in sorted(assembler.shapes)]}), flush=True)
    return 0 if found else 1


if __name__ == '__main__':
    raise SystemExit(main())
