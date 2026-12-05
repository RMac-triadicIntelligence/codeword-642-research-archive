#!/usr/bin/env python3
"""Check every archived payload, release identity, and the independent research receipt."""
import argparse
import csv
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent

def hash_file(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1048576), b""):
            h.update(block)
    return h.hexdigest()

def verify_manifest(strict):
    listed = {}
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        path = PurePosixPath(name)
        if path.is_absolute() or ".." in path.parts or name in listed or not (ROOT / name).resolve().is_relative_to(ROOT):
            raise ValueError(f"invalid manifest path {name}")
        if len(digest) != 64 or hash_file(ROOT / name) != digest:
            raise ValueError(f"checksum failed for {name}")
        listed[name] = digest
    with (ROOT / "INVENTORY.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if {row["path"] for row in rows} != set(listed) - {"INVENTORY.csv"} or len(rows) != len(listed) - 1:
        raise ValueError("inventory membership mismatch")
    for row in rows:
        name = row["path"]
        if listed[name] != row["sha256"] or (ROOT / name).stat().st_size != int(row["bytes"]):
            raise ValueError(f"inventory size or hash mismatch for {name}")
    if strict:
        actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()}
        if actual != set(listed) | {"SHA256SUMS"}:
            raise ValueError("extracted tree contains missing or additional files")
    print(f"PASS: {len(listed):,} SHA-256 checks; inventory sizes and hashes match.", flush=True)

def verify_original_workbench(release):
    with ZipFile(release) as z:
        if z.testzip() is not None:
            raise ValueError("original workbench ZIP CRC failure")
        entries = [i for i in z.infolist() if not i.is_dir()]
        if len(entries) != len({i.filename for i in entries}):
            raise ValueError("duplicate member in original release")
        for member in entries:
            parts = PurePosixPath(member.filename).parts
            if len(parts) < 2 or parts[0] != "Six_Member_Codeword_Workbench" or ".." in parts:
                raise ValueError("unexpected path in original release")
            if z.read(member) != (ROOT / "workbench").joinpath(*parts[1:]).read_bytes():
                raise ValueError(f"unpacked release differs at {member.filename}")
    print(f"PASS: {len(entries)} browsable workbench files match the original ZIP byte for byte.", flush=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--strict", action="store_true", help="also reject extra files in a freshly extracted archive")
    a=p.parse_args()
    verify_manifest(a.strict)
    release=ROOT / "original_releases" / "Six_Member_Codeword_Workbench.zip"
    cert=ROOT / "original_releases" / "Codeword_Certificate_642.zip"
    verify_original_workbench(release)
    proc=subprocess.run([sys.executable,"-I","-B",str(ROOT/"tools"/"audit_originals.py"),str(cert),str(release)],
                        check=True,capture_output=True)
    actual=json.loads(proc.stdout)
    expected=json.loads((ROOT/"verification"/"independent_receipt.json").read_bytes())
    if actual != expected:
        raise ValueError("fresh independent audit differs from recorded research receipt")
    print("PASS: independent certificate and trial audit reproduced. Both 642-word lists pass all 205,761 pair checks.")

if __name__ == "__main__":
    main()
