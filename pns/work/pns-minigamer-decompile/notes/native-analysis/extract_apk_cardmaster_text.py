"""Decode selected TextAsset bytes from the authorized local APK, as data only.

No Lua interpreter, target code execution, device access, downloads or uploads.
Source text stays under ignored artifacts. Asset names never become paths.
"""
import hashlib
import json
from pathlib import Path
import re
import struct

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1] / 'artifacts/android-static-20261126'
INPUTS = {
    'rule-config-candidate.cab': 'de895f8a551a6e8e1aec1b876ced8c24e77f5a45c766a088d7d4a9d4b0ad388b',
    'skipped-large-serialized.cab': 'f16a5ff5f8ec16a2c9b43e969c14308bdeeef32ad59c4f0530150708daf7cc82',
}
NAMES = {
    'rule-config-candidate.cab': (
        'CardMasterSeriesDispel', 'CardMasterGame', 'CardMasterCell',
        'CardMasterColor', 'CardMasterPass', 'CardMasterPassRound',
    ),
    'skipped-large-serialized.cab': (
        'MiniCardMasterActData', 'MiniCardMasterActMainWin',
        'MiniCardMasterActMainWin_u', 'CardmodelItem', 'CardModelItem',
        'CardbaseItem', 'CardBaseItem', 'CardmasterCommand',
        'CardMasterFlyScoreView',
    ),
}


def decode_named_textasset(data, name):
    """Require a unique length-prefixed name and bounded, UTF-8 text payload."""
    if not re.fullmatch(r'[A-Za-z][A-Za-z0-9_]{0,127}', name):
        raise ValueError('Unsafe selected asset name')
    key = name.encode('ascii')
    matches = []
    for match in re.finditer(re.escape(key), data):
        pos = match.start()
        if pos < 4 or struct.unpack_from('<I', data, pos - 4)[0] != len(key):
            continue
        length_at = (pos + len(key) + 3) & ~3
        if length_at + 4 > len(data):
            raise ValueError('Truncated TextAsset length')
        size = struct.unpack_from('<I', data, length_at)[0]
        start = length_at + 4
        if not 1 <= size <= 2 * 1024**2 or start + size > len(data):
            raise ValueError('TextAsset script outside bounded input')
        encoded = data[start:start + size]
        decoded = bytes(value ^ 0x5d for value in encoded)
        text = decoded.decode('utf-8')
        head = text.lstrip()
        if (not head.startswith(('local ', '--', 'module(', 'require(', name + ' ='))
                or '\0' in text):
            raise ValueError('Selected asset is not expected XOR-5d Lua text')
        matches.append((text, {'name_offset': pos, 'script_offset': start,
                              'script_size': size, 'xor_byte': 0x5d,
                              'encoded_sha256': hashlib.sha256(encoded).hexdigest(),
                              'decoded_sha256': hashlib.sha256(decoded).hexdigest()}))
    if len(matches) > 1:
        raise ValueError('Ambiguous TextAsset name')
    return matches[0] if matches else None


def main():
    output = ROOT / 'cardmaster-text'
    if output.exists():
        raise ValueError('Preserve the previous decoded evidence')
    decoded = []
    for filename, expected in INPUTS.items():
        data = (ROOT / filename).read_bytes()
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError('Static input SHA mismatch')
        for name in NAMES[filename]:
            result = decode_named_textasset(data, name)
            if result is not None:
                text, record = result
                decoded.append((text, dict(record, source=filename,
                                           source_sha256=expected, name=name)))
    output.mkdir()
    for index, (text, record) in enumerate(decoded):
        filename = f'asset-{index:02d}.lua.txt'
        (output / filename).write_bytes(text.encode('utf-8'))
        record['file'] = filename
    (output / 'manifest.json').write_text(json.dumps({
        'static_only': True, 'target_code_executed': False,
        'assets': [record for _, record in decoded],
    }, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'assets': [{'name': row['name'], 'file': row['file'],
                                 'bytes': row['script_size']} for _, row in decoded]}))


if __name__ == '__main__':
    main()
