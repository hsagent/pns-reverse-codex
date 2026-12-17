"""Copy installed APKs of the one explicitly authorized package for static inspection.

No application execution, installation, private/account-data reads, root,
network downloads or extraction of ZIP entries. Requires a new target grant
in the case scope before even resolving the ADB executable.
"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import zipfile

from case_machine import device_serial, tool_path

HERE=Path(__file__).resolve().parent
PACKAGE='com.global.ztmslg.huawei'
MAX_TOTAL=2*1024**3


def require_scope(path):
    text=path.read_text(encoding='utf-8')
    marker='## android_static_authorization_20261126\n'
    if marker not in text:
        raise ValueError('Installed APK reading has no separate target authorization in scope.md')
    section=text.split(marker,1)[1].split('\n## ',1)[0]
    lines=set(section.splitlines())
    if '- status: granted' not in lines or '- target_package: '+PACKAGE not in lines:
        raise ValueError('Installed APK target authorization is not granted for this package')


def installed_paths(output):
    lines=output.strip().splitlines()
    if not 1<=len(lines)<=32:
        raise ValueError('Expected one bounded installed-package APK list')
    paths=[]
    for line in lines:
        if not re.fullmatch(r'package:/data/app/[A-Za-z0-9_./=+~\-]+\.apk',line):
            raise ValueError('Package manager returned an unexpected APK path')
        remote=line[len('package:'):]
        if '..' in PurePosixPath(remote).parts or remote in paths:
            raise ValueError('Unsafe or repeated installed APK path')
        if not any(part==PACKAGE or part.startswith(PACKAGE+'-') for part in PurePosixPath(remote).parts):
            raise ValueError('Installed APK path does not name the authorized package')
        paths.append(remote)
    return paths


def zip_inventory(path):
    with zipfile.ZipFile(path) as archive:
        infos=archive.infolist()
        if len(infos)>50000:
            raise ValueError('APK ZIP inventory exceeds the static-analysis bound')
        names=[item.filename for item in infos]
        if any(len(name)>512 for name in names):
            raise ValueError('APK entry name exceeds the inventory bound')
        return {'entry_count':len(names),
            'native_libraries':[name for name in names if name.startswith('lib/') and name.endswith('.so')],
            'asset_names':[name for name in names if name.startswith(('assets/','res/raw/'))],
            'rule_candidates':[name for name in names if any(key in name.lower()
                for key in ('cardmaster','card_master','hexa','combo','dispel'))]}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    require_scope(HERE.parents[1]/'scope.md')
    serial=device_serial()
    if serial!='emulator-5556':
        raise ValueError('The approved installed-package read is restricted to instance1/emulator-5556')
    destination=args.output.resolve()
    case_artifacts=(HERE.parents[1]/'artifacts').resolve()
    if not destination.is_relative_to(case_artifacts) or destination.exists():
        raise ValueError('Use a new directory inside this case artifacts folder')
    adb=tool_path('adb')
    def read(*arguments):
        return subprocess.check_output([adb,'-s',serial,*arguments],timeout=30).decode('utf-8').strip()
    paths=installed_paths(read('shell','pm','path',PACKAGE))
    sizes=[int(read('shell','stat','-c','%s',remote)) for remote in paths]
    total=sum(sizes)
    if any(size<=0 for size in sizes) or total>MAX_TOTAL:
        raise ValueError('Installed APKs exceed the approved2GiB copy limit')
    if shutil.disk_usage(case_artifacts).free<total+256*1024**2:
        raise ValueError('Insufficient free space for the bounded local copy')
    destination.mkdir()
    manifest={'package':PACKAGE,'serial':serial,'static_only':True,
              'private_account_data_read':False,'total_bytes':total,'apks':[]}
    for index,(remote,size) in enumerate(zip(paths,sizes)):
        target=destination/f'{index:02d}-{PurePosixPath(remote).name}'
        partial=target.with_suffix('.apk.partial')
        subprocess.run([adb,'-s',serial,'pull',remote,str(partial)],check=True,timeout=600)
        if partial.stat().st_size!=size:
            raise ValueError('Local APK size differs from installed source; preserve the partial copy')
        partial.replace(target)
        with target.open('rb') as stream:
            digest=hashlib.file_digest(stream,'sha256').hexdigest()
        manifest['apks'].append({'file':target.name,'size':size,'sha256':digest,
                                 'inventory':zip_inventory(target)})
        (destination/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
        print(json.dumps({'copied':target.name,'bytes':size,'sha256':digest}),flush=True)
    print(json.dumps({'status':'installed_apks_staged_for_static_analysis','files':len(paths),'bytes':total}))


if __name__=='__main__':
    main()
