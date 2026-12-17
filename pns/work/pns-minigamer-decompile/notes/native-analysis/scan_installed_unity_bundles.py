"""Static index and targeted rule-name scan of the already authorized APK copy.

Read UnityFS metadata and serialized-file nodes, skipping texture/audio resS
payloads. Only matching CAB data is retained, under the gitignored APK folder.
No Lua/native/managed target code is executed and no network is accessed.
"""
import hashlib
import argparse
import json
from pathlib import Path
import re
import struct
import zipfile

from unityfs_static_reader import read_bundle

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]/'artifacts/android-static-20261126'
STRONG=(b'cardmaster',b'card_master',b'hexasort',b'hexa_sort',b'startcombo',b'dispelscore')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--resume',action='store_true')
    args=parser.parse_args()
    output=ROOT/'unity-rule-scan'
    if output.exists() and not args.resume:
        raise ValueError('Preserve the previous static scan')
    output.mkdir(exist_ok=args.resume)
    records=json.loads((output/'index.json').read_text()) if args.resume else []
    if args.resume:
        previous=(output/'index.json').read_bytes()
        backup=output/'index-before-resume.json'
        if backup.exists():
            raise ValueError('Inspect the previous resume before trying another scan')
        backup.write_bytes(previous)
    saved=sum(path.stat().st_size for path in output.glob('*.cab'))
    with zipfile.ZipFile(ROOT/'00-base.apk') as apk:
        packs=sorted((item for item in apk.infolist() if re.fullmatch(r'assets/ABAsset\.pkglzma_\d+',item.filename)),
                     key=lambda item:int(item.filename.rsplit('_',1)[1]))
        for pack in packs:
            previous_rows=[row for row in records if row['pack']==pack.filename]
            if previous_rows:
                if previous_rows[0]['offset']!=4 or previous_rows[-1]['offset']+previous_rows[-1]['size']!=pack.file_size:
                    raise ValueError('Resume index does not cover a complete prior pack')
                continue
            if pack.file_size>64*1024**2:
                raise ValueError('Pack input exceeds static scan bound')
            data=apk.read(pack)
            if len(data)<4 or struct.unpack_from('<I',data)[0]!=len(data)-4:
                raise ValueError('Pack length prefix mismatch')
            position=4
            bundle_index=0
            while position<len(data):
                header,nodes,_=read_bundle(memoryview(data)[position:],payload=False)
                row={'pack':pack.filename,'bundle_index':bundle_index,'offset':position,
                     'size':header['size'],'nodes':nodes}
                serial=[node for node in nodes if node['flags']&4]
                end=max((node['offset']+node['size'] for node in serial),default=0)
                if end>64*1024**2:
                    row['status']='serialized_node_exceeds_scan_bound'
                else:
                    _,_,prefix=read_bundle(memoryview(data)[position:],prefix_bytes=end)
                    raw=b''.join(prefix[node['offset']:node['offset']+node['size']] for node in serial)
                    tokens=re.findall(rb'[A-Za-z0-9_./\-]{6,}',raw)
                    hits=sorted(set(token.decode('ascii') for token in tokens
                                    if any(key in token.lower() for key in STRONG)))
                    labels=sorted(set(token.decode('ascii') for token in tokens
                        if token.lower().startswith(b'assets/') or token.lower().endswith((b'.lua',b'.lua.bytes'))))
                    lua_count=len(re.findall(rb'\x1bLua[\x51-\x54]|\x1bLJ[\x01\x02]',raw)) if b'TextAsset' in raw else 0
                    row.update(status='scanned',serialized_bytes=len(raw),labels=labels[:50],
                               strong_hits=hits[:100],lua_magic=lua_count)
                    localized=any('/basedb_f/' in label.lower()
                                  and '/basedata_jit/' not in label.lower() for label in labels)
                    if (hits and not localized) or row['lua_magic']:
                        saved+=len(raw)
                        if saved>256*1024**2:
                            raise ValueError('Targeted CAB retention exceeds approved static scan bound')
                        name=f'pack{int(pack.filename.rsplit("_",1)[1]):02d}-bundle{bundle_index:04d}.cab'
                        (output/name).write_bytes(raw)
                        row.update(candidate_file=name,sha256=hashlib.sha256(raw).hexdigest())
                        print(json.dumps({'candidate':name,'hits':hits[:12],'lua_magic':row['lua_magic']}),flush=True)
                records.append(row)
                position+=header['size'];bundle_index+=1
                if len(records)>20000:
                    raise ValueError('Bundle count exceeds static scan bound')
            if position!=len(data):
                raise ValueError('Pack bundle sizes do not cover the complete input')
            (output/'index.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
            print(json.dumps({'pack_complete':pack.filename,'bundles':bundle_index,'total_bundles':len(records)}),flush=True)
    print(json.dumps({'status':'static_rule_scan_complete','bundles':len(records),
                      'candidates':sum('candidate_file' in row for row in records),'retained_bytes':saved}))


if __name__=='__main__':
    main()
