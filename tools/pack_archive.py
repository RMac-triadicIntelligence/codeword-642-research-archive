#!/usr/bin/env python3
"""Repack an unmodified research archive with its original internal member order and metadata."""
import argparse
import hashlib
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE_TOP = "Codeword_642_Research_Archive_2026-12-05"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="write a new ZIP outside the extracted archive")
    output = parser.parse_args().output.resolve()
    if output.is_relative_to(ROOT) or output.exists():
        parser.error("choose a new file outside the archive")
    manifest = ROOT / "SHA256SUMS"
    hashes = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        if not (ROOT / name).resolve().is_relative_to(ROOT) or name in hashes:
            raise ValueError(f"invalid manifest path {name}")
        hashes[name] = digest
    with ZipFile(output, "x", compression=ZIP_DEFLATED, compresslevel=6) as dest:
        for name in sorted([*hashes, "SHA256SUMS"]):
            payload = (ROOT / name).read_bytes()
            if name in hashes and hashlib.sha256(payload).hexdigest() != hashes[name]:
                raise ValueError(f"payload changed at {name}")
            info = ZipInfo(f"{ARCHIVE_TOP}/{name}", (2026, 12, 5, 12, 0, 0))
            info.create_system = 3
            mode = 0o100755 if name.endswith(".sh") else 0o100644
            info.external_attr = mode << 16
            dest.writestr(info, payload, compress_type=ZIP_DEFLATED, compresslevel=6)
    with ZipFile(output) as dest:
        bad = dest.testzip()
        if bad is not None:
            raise ValueError(f"ZIP CRC failure at {bad}")
    print(output.name,output.stat().st_size,hashlib.sha256(output.read_bytes()).hexdigest())

if __name__ == "__main__":
    main()
