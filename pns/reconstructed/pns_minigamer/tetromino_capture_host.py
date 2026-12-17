"""Owned capture host. Never import or assign the GUI itself to the capture job."""

from __future__ import annotations

import argparse
import ctypes
import json
import os
import subprocess
import sys
from ctypes import wintypes
from pathlib import Path
from typing import Iterator, TextIO

from .core.tetromino_listener import GameConnection, capture_arguments


def _create_capture_job() -> int:
    """Создаёт Job для собственного host до запуска TShark; выход: удерживаемый HANDLE."""
    if os.name != "nt":
        raise OSError("Windows Job Objects required")

    class BasicLimits(ctypes.Structure):
        _fields_ = [
            ("PerProcessUserTimeLimit", ctypes.c_int64), ("PerJobUserTimeLimit", ctypes.c_int64),
            ("LimitFlags", wintypes.DWORD), ("MinimumWorkingSetSize", ctypes.c_size_t),
            ("MaximumWorkingSetSize", ctypes.c_size_t), ("ActiveProcessLimit", wintypes.DWORD),
            ("Affinity", ctypes.c_size_t), ("PriorityClass", wintypes.DWORD),
            ("SchedulingClass", wintypes.DWORD),
        ]

    class ExtendedLimits(ctypes.Structure):
        _fields_ = [
            ("BasicLimitInformation", BasicLimits), ("IoInfo", ctypes.c_uint64 * 6),
            ("ProcessMemoryLimit", ctypes.c_size_t), ("JobMemoryLimit", ctypes.c_size_t),
            ("PeakProcessMemoryUsed", ctypes.c_size_t), ("PeakJobMemoryUsed", ctypes.c_size_t),
        ]

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
    kernel.CreateJobObjectW.restype = wintypes.HANDLE
    kernel.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
    kernel.SetInformationJobObject.restype = wintypes.BOOL
    kernel.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
    kernel.AssignProcessToJobObject.restype = wintypes.BOOL
    kernel.GetCurrentProcess.restype = wintypes.HANDLE
    kernel.CloseHandle.argtypes = [wintypes.HANDLE]
    kernel.CloseHandle.restype = wintypes.BOOL
    job = kernel.CreateJobObjectW(None, None)
    if not job:
        raise OSError("Cannot create capture job")
    limits = ExtendedLimits()
    limits.BasicLimitInformation.LimitFlags = 0x2000  # KILL_ON_JOB_CLOSE
    if not kernel.SetInformationJobObject(job, 9, ctypes.byref(limits), ctypes.sizeof(limits)):
        kernel.CloseHandle(job)
        raise OSError("Cannot constrain capture job")
    if not kernel.AssignProcessToJobObject(job, kernel.GetCurrentProcess()):
        kernel.CloseHandle(job)
        raise OSError("Cannot contain capture host")
    # Sole handle stays in this host until OS teardown. Children cannot inherit it.
    return int(job)


def _diagnostic_lines(stream: TextIO) -> Iterator[str]:
    """Читает ограниченные строки полей TShark; исходный payload в консоль не выводится."""
    while True:
        line = stream.readline(150002)
        if not line:
            return
        if len(line) > 150000:
            raise ValueError("Слишком большая диагностическая строка")
        yield line


def main(argv: list[str] | None = None) -> int:
    """Запускает Job-owned capture; диагностический режим сохраняет код ошибки TShark."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--tshark", type=Path, required=True)
    parser.add_argument("--interface", required=True)
    parser.add_argument("--local-ip", required=True)
    parser.add_argument("--local-port", required=True, type=int)
    parser.add_argument("--remote-ip", required=True)
    parser.add_argument("--remote-port", type=int, choices=(8013, 8085), default=8013)
    parser.add_argument("--duration", type=int)
    parser.add_argument("--bidirectional", action="store_true")
    parser.add_argument("--diagnose-schema", action="store_true")
    args = parser.parse_args(argv)
    try:
        connection = GameConnection(args.local_ip, args.local_port, args.remote_ip, args.remote_port, 0)
        if not args.tshark.is_absolute() or args.tshark.name.lower() != "tshark.exe" or not args.tshark.is_file():
            raise ValueError("Invalid TShark path")
        command = [
            str(args.tshark),
            *capture_arguments(args.interface, connection, bidirectional=args.bidirectional),
        ]
        if args.duration is not None:
            if not 1 <= args.duration <= 30:
                raise ValueError("Invalid diagnostic duration")
            command.extend(["-a", f"duration:{args.duration}"])
        if args.diagnose_schema and args.duration is None:
            raise ValueError("Diagnostic capture must have a time limit")
        job = _create_capture_job()
        # Assign BEFORE spawning; dumpcap automatically belongs to the same job.
        if not args.diagnose_schema:
            child = subprocess.Popen(
                command, stdin=subprocess.DEVNULL, stdout=sys.stdout, stderr=sys.stderr,
                close_fds=True, creationflags=subprocess.CREATE_NO_WINDOW,
            )
            return child.wait()
        from .core.blockudoku_capture import diagnose_blockudoku_lines

        child = subprocess.Popen(
            command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=sys.stderr,
            text=True, encoding="utf-8", errors="strict", close_fds=True,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        if child.stdout is None:
            raise OSError("Diagnostic output pipe missing")
        try:
            diagnostics = diagnose_blockudoku_lines(_diagnostic_lines(child.stdout))
        finally:
            child.stdout.close()
        exit_code = child.wait()
        print(json.dumps({
            "status": "blockudoku_schema" if exit_code == 0 else "capture_failed",
            "tool_exit_code": exit_code, **diagnostics,
        }, ensure_ascii=False, indent=2))
        return exit_code
    except (OSError, ValueError):
        print("Capture host could not start the contained TShark process.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
