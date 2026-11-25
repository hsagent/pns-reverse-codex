"""Prepare Windows BCC bytes for static IDA analysis; NEVER load as executable.

The extractor's ELF has no null section and an invalid shstrndx. Wrapping
the unchanged payload in PE also selects the actual Windows x64 ABI.
Run using pns/.venv/Scripts/python.exe -B; set IDADIR to the installed IDA.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import struct
import re
import sys
import argparse


def wrap_static(payload: bytes) -> bytes:
    if payload[:6] != b"\x7fELF\x02\x01":
        raise ValueError("Expected extracted ELF64 little-endian BCC")
    header = struct.unpack_from("<16sHHIQQQIHHHHHH", payload)
    if header[2] != 62:
        raise ValueError("Expected x86-64")
    entry = struct.unpack_from("<IIQQQQIIQQ", payload, header[6])[3]
    pe = bytearray(512)
    pe[:2] = b"MZ"
    struct.pack_into("<I", pe, 60, 128)
    pe[128:132] = b"PE\0\0"
    struct.pack_into("<HHIIIHH", pe, 132, 0x8664, 1, 0, 0, 0, 240, 0x22)
    offset = 152
    struct.pack_into("<H", pe, offset, 0x20B)
    struct.pack_into("<I", pe, offset + 16, 0x1000 + entry)
    struct.pack_into("<I", pe, offset + 20, 0x1000)
    struct.pack_into("<Q", pe, offset + 24, 0x180000000)
    struct.pack_into("<II", pe, offset + 32, 0x1000, 512)
    struct.pack_into("<HH", pe, offset + 40, 6, 0)
    struct.pack_into("<HH", pe, offset + 48, 6, 0)
    struct.pack_into("<II", pe, offset + 56,
                     ((0x1000 + len(payload) + 4095) // 4096) * 4096, 512)
    struct.pack_into("<H", pe, offset + 68, 3)
    struct.pack_into("<QQQQ", pe, offset + 72,
                     0x100000, 0x1000, 0x100000, 0x1000)
    struct.pack_into("<I", pe, offset + 108, 16)
    raw_size = ((len(payload) + 511) // 512) * 512
    struct.pack_into("<8sIIIIIIHHI", pe, 392, b".bcc\0\0\0\0",
                     len(payload), 0x1000, raw_size, 512, 0, 0, 0, 0, 0xE0000020)
    pe.extend(payload)
    pe.extend(bytes(raw_size - len(payload)))
    return bytes(pe)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--module', action='append')
    parser.add_argument('--method-contains', action='append', default=[])
    parser.add_argument('--reuse', action='store_true')
    parser.add_argument('--output-tag', default='')
    options = parser.parse_args()
    modules = options.module or ['card_master_score', 'card_master_merge_logic']
    if any(not re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*', name) for name in modules):
        parser.error('Invalid module name')
    if options.output_tag and not re.fullmatch(r'[A-Za-z0-9_-]+', options.output_tag):
        parser.error('Invalid output tag')
    out = Path(__file__).resolve().parent
    source = out.parents[1] / "artifacts/pyarmor-unpacked/PYZ.pyz_extracted/modules/hexa_sort"
    import idapro
    import ida_funcs
    import ida_hexrays
    import idautils
    import idc

    manifest = []
    for name in modules:
        original = source / f"{name}.pyc.1shot.bcc.win-x64.elf"
        payload = original.read_bytes()
        wrapped = wrap_static(payload)
        if wrapped[512:512 + len(payload)] != payload:
            raise AssertionError("Payload changed")
        target = out / f"{name}-static-only.dll"
        if target.exists() and not options.reuse:
            raise FileExistsError(f"Refuse to overwrite prior analysis: {target}")
        if target.exists():
            if target.read_bytes() != wrapped:
                raise ValueError("Existing wrapper differs from source")
        else:
            target.write_bytes(wrapped)
        rc = idapro.open_database(str(target), True)
        if rc:
            raise RuntimeError(f"IDA open failed: {rc}")
        try:
            if not ida_hexrays.init_hexrays_plugin():
                raise RuntimeError("Hex-Rays unavailable")
            header = struct.unpack_from("<16sHHIQQQIHHHHHH", payload)
            section = struct.unpack_from("<IIQQQQIIQQ", payload,
                                         header[6] + (header[12] - 1) * 64)
            registrations = []
            for pos in range(section[4], section[4] + section[5], 32):
                label, function_offset, _, _ = struct.unpack_from("<QQQQ", payload, pos)
                if not label and not function_offset:
                    break
                end = payload.index(b"\0", label)
                text_label = payload[label:end].decode("ascii")
                if not re.fullmatch(r"bcc_\d+", text_label):
                    raise ValueError("Unrecognized native registration")
                registrations.append((text_label, function_offset))
            methods = []
            qualified = ""
            for line in original.with_name(f"{name}.pyc.1shot.das").read_text(encoding="utf-8").splitlines():
                if "Qualified Name:" in line:
                    qualified = line.split("Qualified Name:", 1)[1].strip()
                match = re.search(r"'(__pyarmor_bcc_\d+__)'", line)
                if match and "LOAD_CONST" not in line:
                    methods.append((qualified, match.group(1)))
            if len(methods) != len(registrations):
                raise ValueError("Native/Python method counts disagree")
            symbols = []
            for (label, function_offset), (method, bcc_id) in zip(registrations, methods):
                address = 0x180001000 + function_offset
                if ida_funcs.get_func(address) is None:
                    raise ValueError(f"Missing registered function {method}")
                idc.set_name(address, method.replace(".", "_"))
                idc.SetType(address, "void * __fastcall bcc(void *frame, void *args);")
                symbols.append({"method": method, "bcc_id": bcc_id,
                                "native_label": label, "address": hex(address),
                                "source_file_offset": function_offset})
            functions, text = [], []
            for ea in idautils.Functions():
                if options.method_contains and not any(part in idc.get_func_name(ea) for part in options.method_contains):
                    continue
                functions.append({"address": hex(ea), "name": idc.get_func_name(ea),
                                  "source_file_offset": ea - 0x180001000})
                text.append(f"// {hex(ea)} {idc.get_func_name(ea)}")
                try:
                    text.append(str(ida_hexrays.decompile(ea)))
                except Exception as error:
                    text.append(f"// DECOMPILATION FAILED: {error}")
            suffix = ('-' + options.output_tag) if options.output_tag else ('-selected' if options.method_contains else '')
            (out / f"{name}{suffix}-win64.c").write_text("\n\n".join(text), encoding="utf-8")
            manifest.append({"module": name, "sha256": hashlib.sha256(payload).hexdigest(),
                             "payload_unchanged": True, "static_only": True,
                             "address_to_source_offset": "address - 0x180001000",
                             "registered_methods": symbols,
                             "method_filter": options.method_contains,
                             "functions": functions})
        finally:
            idapro.close_database()
    manifest_name = '-'.join(modules) + '-manifest.json' if options.module else 'manifest.json'
    if options.output_tag:
        manifest_name = '-'.join(modules) + '-' + options.output_tag + '-manifest.json'
    (out / manifest_name).write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(json.dumps({row["module"]: len(row["functions"]) for row in manifest}))


if __name__ == "__main__":
    main()
