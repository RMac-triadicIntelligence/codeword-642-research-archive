import argparse
import hashlib
import json
import os
import shutil
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
root=Path.cwd()
sys.path.insert(0, str(root/'verify'))
from codebook import check, read_words
ap=argparse.ArgumentParser()
ap.add_argument('best',type=Path)
ap.add_argument('stage',type=Path)
a=ap.parse_args()
best=a.best
doc=check(read_words(best,32),32,12,15)
size=doc['size']
stage=a.stage
stage.mkdir(exist_ok=True, parents=True)
kit=stage/'Six_Member_Codeword_Workbench'
cert=stage/f'Codeword_Certificate_{size}'
for d in [kit,cert]:
    if d.exists():shutil.rmtree(d)
    d.mkdir(parents=True)
blacklist={'__pycache__','.DS_Store'}
def ignore(src,names):
    return [x for x in names if x in blacklist or x.endswith('.pyc')]
for dirname in ['data','experiment','target','lineage','verify','transfer','exhaustive','audit','frontier','structure','crossover','multiparent']:
    if (root/dirname).is_dir():shutil.copytree(root/dirname,kit/dirname,ignore=ignore)
for filename in ['workbench.py','README.md']:
    shutil.copyfile(root/filename,kit/filename)
words=read_words(best,32)
second=read_words(root/'structure/wide_642.hex',32)
second_report=check(second,32,12,15,size)
(cert/'second_codewords.hex').write_text(''.join(f'{w:08X}\n' for w in sorted(second)))
(cert/'second_certificate.json').write_text(json.dumps(second_report,indent=2)+'\n')
(cert/'codewords.hex').write_text(''.join(f'{w:08X}\n' for w in sorted(words)))
(cert/'verify.py').write_text(Path('/tmp/verify_cert_template.py').read_text().replace('REPLACE_SIZE',str(size)).replace('REPLACE_SHA',doc['canonical_sorted_hex_sha256']).replace('REPLACE_ALT',second_report['canonical_sorted_hex_sha256']))
(cert/'certificate.json').write_text(json.dumps(doc,indent=2)+'\n')
(cert/'README.md').write_text(f'''# A(32,12,15) is at least {size}

This explicit construction contains {size} distinct binary strings, each 32 bits long with exactly 15 ones. No two strings differ in fewer than 12 positions. Two explicitly different constructions are included. Their different distance histograms prove that no Hamming isometry can turn one into the other. Each list is written as eight hexadecimal digits per line, padded on the left with zeroes when necessary. Sorting and reformatting the same words does not change the code.

From inside this folder, run `python3 verify.py` with Python 3.10 or newer. The standalone checker reads both full lists, checks all {doc["checked_pairs"]:,} pairs per list by two methods, and verifies the fingerprints of both released constructions. Only the Python standard library is required. The JSON file contains the full pair-distance histogram.

Canonical SHA-256: `{doc["canonical_sorted_hex_sha256"]}`

Research direction: Rusty Williams McMurray. Constructed in the December 5, 2026 six-member codeword workbench using a separate structure-guided search derived from Aleksander Allen’s published 640-word code. The full workbench contains the construction procedure, search controls, and offline replay. This certificate establishes a lower bound on the maximum. Priority and the exact maximum remain open.

[Andries E. Brouwer’s bounds table](https://aeb.win.tue.nl/codes/Andw.html#d12) · [Aleksander Allen’s 640-word starting construction](https://aeb.win.tue.nl/codes/cwc/d12/a32.12.15.640H)
''')
shutil.copytree(cert,kit/'certificate')
reports=[]
# Record all full-size target witnesses and starting books; filter optional ancillary candidate pools.
for file in sorted(kit.rglob('*.hex')):
    if 'candidate' in file.name or file.name.startswith('core572_candidates') or file.name.startswith('core555_candidates'):
        continue
    seq=read_words(file,32)
    if len(seq)<630:
        continue
    result=check(seq,32,12,15)
    reports.append(dict(path=file.relative_to(kit).as_posix(),size=result['size'],minimum_distance=result['minimum_distance'],canonical_sorted_hex_sha256=result['canonical_sorted_hex_sha256']))
(kit/'verify/constructions.json').write_text(json.dumps(reports,indent=2)+'\n')
for folder in [cert,kit]:
    files=[f for f in sorted(folder.rglob('*')) if f.is_file()]
    (folder/'SHA256SUMS').write_text(''.join(f'{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(folder).as_posix()}\n' for f in files))
    target=Path('/mnt/data')/(folder.name+'.zip')
    with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for f in sorted(folder.rglob('*')):
            if f.is_file():
                info=zipfile.ZipInfo(str(f.relative_to(stage)),date_time=(2026,12,5,12,0,0))
                info.external_attr=((0o100755 if f.suffix=='.sh' else 0o100644) <<16)
                z.writestr(info,f.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    print(target,target.stat().st_size,hashlib.sha256(target.read_bytes()).hexdigest())
