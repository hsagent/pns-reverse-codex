"""Case-local paths and device identity; no installation or global changes."""
import json
import os
from pathlib import Path
import shutil

HERE = Path(__file__).resolve().parent


def load_settings():
    path = Path(os.environ.get('PNS_CASE_CONFIG', str(HERE / 'machine.local.json')))
    if not path.exists():
        return {}
    if path.stat().st_size > 16384:
        raise ValueError('Machine config is too large')
    value = json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(value, dict) or set(value) - {'adb_path', 'adb_serial', 'tshark_path'}:
        raise ValueError('Unexpected machine config fields')
    if any(not isinstance(item, str) or not item.strip() for item in value.values()):
        raise ValueError('Machine settings must be nonempty strings')
    return value


def tool_path(name):
    if name not in {'adb', 'tshark'}:
        raise ValueError('Unsupported case tool')
    configured = os.environ.get('PNS_' + name.upper()) or load_settings().get(name + '_path')
    if configured:
        path = Path(configured)
        if not path.is_absolute() or not path.is_file():
            raise ValueError('Configured ' + name + ' path must be an existing absolute executable')
        return str(path)
    detected = shutil.which(name)
    if detected:
        return detected
    if name == 'adb':
        local = Path(os.environ.get('LOCALAPPDATA', '')) / 'Programs/PNS v2/platform-tools/adb.exe'
        if local.is_absolute() and local.is_file():
            return str(local)
    raise ValueError('Configure PNS_' + name.upper() + ' or machine.local.json for this computer')


def device_serial():
    serial = os.environ.get('PNS_ADB_SERIAL') or load_settings().get('adb_serial', 'emulator-5556')
    if not serial or len(serial) > 128 or any(char.isspace() for char in serial):
        raise ValueError('Invalid ADB device serial')
    return serial
