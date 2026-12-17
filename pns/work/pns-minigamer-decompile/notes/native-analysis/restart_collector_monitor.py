"""Restart only our checked helper; add bounded metadata to its diagnostic file."""
import ctypes
from ctypes import wintypes
import json
import os
from pathlib import Path
import queue
import runpy
import subprocess
import sys
import threading
import time


OBSERVER = r'''
from pns_minigamer.core.traffic_json import TcpJsonAssembler
from pns_minigamer.core.match3_capture import summarize_match3_json_shape
import re
_client_parts={}
_client_consumed=None
_feed_client=window.capture_controller._client_assembler.feed_record
def _diagnostic_client(record):
    global _client_consumed
    start=record.sequence;data=record.payload
    if _client_consumed is not None:
        if start+len(data)<=_client_consumed:return _feed_client(record)
        if start<_client_consumed:data=data[_client_consumed-start:];start=_client_consumed
    _client_parts[start]=data
    if sum(map(len,_client_parts.values()))>1024*1024:
        _client_parts.clear();_client_consumed=None
    chunks=TcpJsonAssembler._assemble_chunks_with_offsets(_client_parts)
    if chunks:
        offset,chunk=chunks[0];cursor=0
        if _client_consumed is None or offset==_client_consumed:
            while cursor<len(chunk):
                marker=re.search(rb'[\x80-\xff][ \t\r\n]',chunk[cursor:])
                if marker is None:break
                start=cursor+marker.start();tail=chunk[start:]
                if len(tail)<8:break
                total=int.from_bytes(tail[4:8],'big')+8
                if not 8<=total<=65583:cursor=start+2;continue
                if len(tail)<total:break
                frame=tail[:total];cursor=start+total
                size29=int.from_bytes(frame[25:29],'big') if len(frame)>=29 else None
                sample={'frame_size':total,'header29_length_valid':size29 is not None and size29+29==total,
                        'known_header_fields':[]}
                for at in range(min(47,len(frame))):
                    for width in (2,4):
                        if at+width>min(47,len(frame)):continue
                        value=int.from_bytes(frame[at:at+width],'big')
                        if value==1253 or value in (201,202,203,204,205,206,207,208,209,210,211,212,213):
                            sample['known_header_fields'].append({'offset':at,'width':width,'known_value':value})
                sample['json_start']=29 if sample['header29_length_valid'] and frame[29:].lstrip().startswith(b'{') else -1
                if sample['json_start']>=0:
                    try:
                        value=json.loads(frame[sample['json_start']:].decode('utf-8'))
                        sample['json_shape']=list(summarize_match3_json_shape(value))
                    except (ValueError,UnicodeError):sample['json_shape']=['not_a_complete_root']
                signatures=status.setdefault('client_transport_metadata',[])
                if sample not in signatures and len(signatures)<24:signatures.append(sample)
                status['client_transport_frames']=status.get('client_transport_frames',0)+1
            if cursor:
                _client_consumed=offset+cursor
                retained={}
                for seq,part in _client_parts.items():
                    if seq+len(part)>_client_consumed:
                        trim=max(0,_client_consumed-seq);retained[seq+trim]=part[trim:]
                _client_parts.clear();_client_parts.update(retained)
    return _feed_client(record)
window.capture_controller._client_assembler.feed_record=_diagnostic_client
'''


def main():
    old_path = Path(sys.argv[1])
    old = json.loads(old_path.read_text(encoding='utf-8'))
    query = "[Console]::OutputEncoding=[System.Text.UTF8Encoding]::new($false);Get-CimInstance Win32_Process -Filter 'ProcessId = " + str(int(old['process_id'])) + "' | Select-Object ExecutablePath,CommandLine | ConvertTo-Json -Compress"
    owner = json.loads(subprocess.run(['powershell', '-NoProfile', '-Command', query],
                                     capture_output=True, encoding='utf-8', check=True).stdout)
    if not owner or Path(owner['ExecutablePath']).name.lower() != 'python.exe':
        raise ValueError('Own helper process not found')
    shell = ctypes.WinDLL('shell32', use_last_error=True)
    shell.CommandLineToArgvW.argtypes = [wintypes.LPCWSTR, ctypes.POINTER(ctypes.c_int)]
    shell.CommandLineToArgvW.restype = ctypes.POINTER(wintypes.LPWSTR)
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    kernel.LocalFree.argtypes = [ctypes.c_void_p]
    count = ctypes.c_int()
    pointer = shell.CommandLineToArgvW(owner['CommandLine'], ctypes.byref(count))
    if not pointer:
        raise ValueError('Cannot parse own helper command')
    try:
        arguments = [pointer[i] for i in range(count.value)]
    finally:
        kernel.LocalFree(ctypes.cast(pointer, ctypes.c_void_p))
    bootstrap = arguments[arguments.index('-c') + 1]
    if bootstrap.count('reported=False\n') != 1:
        raise ValueError('Unexpected own helper bootstrap')
    if '_client_parts={}' not in bootstrap:
        bootstrap = bootstrap.replace('reported=False\n', OBSERVER + '\nreported=False\n', 1)
    marker = "status['client_header29_supported']=hasattr(window.capture_controller._client_assembler,'_client_frame')\n"
    if marker not in bootstrap:
        bootstrap = bootstrap.replace('reported=False\n', marker + 'reported=False\n', 1)
    traffic_line = "status['counters']={key:value[key] for key in ('server_records','client_records','full_snapshots','move_confirmations')}"
    if "status['stream_issue']" not in bootstrap:
        bootstrap = bootstrap.replace(traffic_line, traffic_line + "\n    status['stream_issue']=value.get('stream_issue','')\n    status['client_shape']=list(value.get('client_shape',()))\n    status['server_shape']=list(value.get('server_shape',()))", 1)
    helper = runpy.run_path(str(Path(__file__).with_name('diagnose_collector_headers.py')))
    config = helper['own_capture_arguments']()
    user = ctypes.WinDLL('user32', use_last_error=True)
    user.GetWindowTextLengthW.argtypes = [wintypes.HWND]
    user.GetWindowTextLengthW.restype = ctypes.c_int
    user.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
    user.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
    callback_type = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    handles = []

    def collect(handle, _):
        pid = wintypes.DWORD()
        user.GetWindowThreadProcessId(handle, ctypes.byref(pid))
        text = ctypes.create_unicode_buffer(user.GetWindowTextLengthW(handle) + 1)
        user.GetWindowTextW(handle, text, len(text))
        if pid.value == old['process_id'] and text.value == 'Главный Коллекционер — помощник':
            handles.append(int(handle))
        return True

    callback = callback_type(collect)
    user.EnumWindows(callback, 0)
    if len(handles) != 1:
        raise ValueError('Expected one own helper window')
    destination = old_path.parent / ('collector-monitor-header-' + time.strftime('%Y%m%d-%H%M%S') + '.json')
    config.update(old_hwnd=handles[0], old_pid=old['process_id'], status_path=str(destination))
    environment = os.environ.copy()
    environment.pop('QT_QPA_PLATFORM', None)
    environment['PYTHONDONTWRITEBYTECODE'] = '1'
    child = subprocess.Popen([sys.executable, '-B', '-X', 'utf8', '-c', bootstrap],
                             cwd=Path.cwd(), env=environment, stdin=subprocess.PIPE,
                             stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True,
                             encoding='utf-8', creationflags=subprocess.CREATE_NO_WINDOW)
    child.stdin.write(json.dumps(config) + '\n')
    child.stdin.flush()
    child.stdin.close()
    messages = queue.Queue()
    threading.Thread(target=lambda: messages.put(child.stdout.readline()), daemon=True).start()
    try:
        ready = messages.get(timeout=18)
    except queue.Empty:
        raise RuntimeError('Startup unconfirmed; inspect the diagnostic before retrying') from None
    if not ready:
        raise RuntimeError('Helper startup failed')
    print(ready.strip())


if __name__ == '__main__':
    main()
