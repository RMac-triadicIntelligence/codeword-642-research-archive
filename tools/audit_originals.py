"""Independent audit. Usage: python3 audit_originals.py CERTIFICATE.zip [WORKBENCH.zip]

Print a deterministic JSON receipt. Python 3.10+, standard library only. Read
the original ZIP members directly and use no code from either archive.
"""
import argparse
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
from io import StringIO
from itertools import combinations
import json
from math import comb
from pathlib import Path
import re
from zipfile import ZipFile


def require(test, reason):
    if not test:
        raise ValueError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(z, root, name):
    return z.read(root + '/' + name)


def parse_words(data):
    lines = data.decode('ascii').splitlines()
    require(all(re.fullmatch('[0-9A-Fa-f]{8}', w) for w in lines), 'invalid eight-hex-digit word')
    words = [int(w, 16) for w in lines]
    require(len(set(words)) == len(words), 'duplicate word')
    require(all(x.bit_count() == 15 for x in words), 'weight differs from 15')
    return words


def certificate(z):
    root = 'Codeword_Certificate_642'
    books, records = [], []
    for name, claim in [('codewords.hex','certificate.json'),('second_codewords.hex','second_certificate.json')]:
        raw = read(z, root, name)
        words = parse_words(raw)
        require(len(words) == 642, 'expected 642 words')
        # Binary words represented independently as sets of occupied positions.
        # Two weight-15 words have distance 30 minus twice their overlap.
        positions = [set(i for i in range(32) if w & (1<<i)) for w in words]
        hist = Counter(30 - 2 * len(a & b) for a,b in combinations(positions,2))
        require(min(hist)==12 and sum(hist.values())==comb(642,2), 'invalid construction')
        canonical = sha(''.join(f'{w:08X}\n' for w in sorted(words)).encode('ascii'))
        rec = dict(length=32, weight=15, required_distance=12, size=len(words),
                   checked_pairs=sum(hist.values()), minimum_distance=min(hist),
                   distance_histogram={str(k):v for k,v in sorted(hist.items())},
                   canonical_sorted_hex_sha256=canonical)
        require(rec == json.loads(read(z,root,claim)), 'certificate mismatch')
        records.append(dict(file=name, raw_file_sha256=sha(raw), **rec))
        books.append(set(words))
    require(records[0]['distance_histogram'] != records[1]['distance_histogram'], 'histograms did not distinguish codes')
    return dict(witnesses=records, words_in_common=len(books[0]&books[1]),
                hamming_isometry_ruled_out_by_different_pair_histograms=True,
                proven_lower_bound=642)


def groups(rows, arm_key, trial_key, pred):
    report = {}
    for name in sorted({r[arm_key] for r in rows}):
        group = [r for r in rows if r[arm_key]==name]
        require(len({r[trial_key] for r in group})==len(group), 'duplicate trial ID')
        report[name] = dict(trials=len(group), improved=sum(bool(pred(r)) for r in group))
    return report


def protocol_audit(z):
    root = 'Six_Member_Codeword_Workbench'
    member = lambda name: read(z,root,name)
    load = lambda name: json.loads(member(name))
    small = {}
    for label, loc in [('open','experiment/results'),('calibration','experiment/calibration/results')]:
        rooms = {r['seed']:r for r in load(loc+'/rooms.json')}
        hits = Counter()
        attempts = Counter()
        valid_patches=set()
        raw_rows = csv.DictReader(StringIO(gzip.decompress(member(loc+'/attempts.csv.gz')).decode('ascii')))
        for row in raw_rows:
            seed = int(row['seed'])
            room = rooms[seed]
            arm = row['arm']
            key = arm,seed
            attempts[key] += 1
            a,b,remove = map(int,(row['lead'],row['companion'],row['anchor']))
            if int(row['valid']):
                require(remove in room['words'], 'removal outside seed')
                patch = (seed,remove,min(a,b),max(a,b))
                if patch not in valid_patches:
                    final = set(room['words'])-{remove}|{a,b}
                    require(len(final)==len(room['words'])+1,'incorrect gain')
                    require(all(0<=w<1<<room['n'] and w.bit_count()==room['w'] for w in final),'bad weight')
                    require(all((x^y).bit_count()>=room['d'] for x,y in combinations(final,2)),'bad pair')
                    valid_patches.add(patch)
                hits[key] += 1
        metrics=list(csv.DictReader(StringIO(member(loc+'/metrics.csv').decode('ascii'))))
        for row in metrics:
            key=row['arm'],int(row['seed'])
            require(hits[key]==int(row['successful_slots']) and attempts[key]==int(row['proposal_slots']), 'attempt-count mismatch')
        small[label]=dict(arms=groups(metrics,'arm','seed',lambda r:int(r['successful_slots'])>0),
                          raw_attempts_counted=sum(attempts.values()), distinct_successful_room_patches_reverified=len(valid_patches))
    fixed, adapt = {}, {}
    for n in (630,633,640):
        rows=[json.loads(line) for line in member(f'target/results/trials{n}.jsonl').splitlines()]
        fixed[n]=groups(rows,'arm','trial',lambda r:r['gain']>0)
        rows=load(f'transfer/results/transfer{n}.json')['trials']
        adapt[n]=groups(rows,'arm','run',lambda r:r['best']>n)
    base=set(parse_words(member('data/seed640.hex')))
    cover=Counter()
    for line in gzip.decompress(member('exhaustive/near640.tsv.gz')).decode('ascii').splitlines()[1:]:
        word, *blocked=line.split()
        if int(word,16) not in base:
            cover[len(blocked)] += 1
    expected=load('audit/trades.json')['counts_by_blocker_number']
    require({int(k):v for k,v in expected.items()}==dict(cover),'blocker counts disagree')
    return dict(smaller_room_trials=small,fixed_routing=fixed,historical_chooser=adapt,
                possible_weight15_words=comb(32,15),external_candidates_with_up_to_seven_blockers=sum(cover.values()),
                counts_by_blocker_count=dict(sorted(cover.items())),
                interpretation=[
                    'The 642-word books came from a separate structural search.',
                    'The six-member comparison measures sharing under the stated protocols. All five arms tied on the primary smaller-room endpoint.',
                    'The candidate catalog count is cross-checked against the archived list. This audit does not regenerate the full-space search.',
                    'The certificate proves a lower bound. Optimality, priority, and the screenshot codebook were not established.'])


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('certificate_zip',type=Path)
    ap.add_argument('workbench_zip',type=Path,nargs='?')
    args=ap.parse_args()
    with ZipFile(args.certificate_zip) as z:
        receipt={'certificate_zip_sha256':sha(args.certificate_zip.read_bytes()),'certificate':certificate(z)}
    if args.workbench_zip:
        with ZipFile(args.workbench_zip) as z:
            receipt['workbench_zip_sha256']=sha(args.workbench_zip.read_bytes())
            receipt['experiment_check']=protocol_audit(z)
    print(json.dumps(receipt,indent=2))

if __name__=='__main__':
    main()
