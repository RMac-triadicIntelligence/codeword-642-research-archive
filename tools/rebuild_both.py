#!/usr/bin/env python3
"""Rebuild both 642-word witnesses from Allen's public seed stored in the workbench.

Requires Python 3.10+, NumPy and a C++17 compiler. No downloads. All intermediate
files go in a temporary directory. --receipt saves the final JSON when requested.
"""
import argparse
import hashlib
import itertools
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile
from collections import Counter


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_match(produced, reference):
    if produced.read_bytes() != reference.read_bytes():
        raise ValueError(f"replay differs from {reference.name}")
    return digest(produced)


def verify_codebook(path):
    tokens = path.read_text(encoding="ascii").splitlines()
    if not all(re.fullmatch(r"[0-9A-F]{8}", token) for token in tokens):
        raise ValueError("expected eight hexadecimal digits per word")
    words = [int(token, 16) for token in tokens]
    if len(set(words)) != 642 or len(words) != 642 or any(w.bit_count() != 15 for w in words):
        raise ValueError("size, uniqueness or weight mismatch")
    histogram = Counter((x ^ y).bit_count() for x, y in itertools.combinations(words, 2))
    if min(histogram) < 12 or sum(histogram.values()) != 205761:
        raise ValueError("pair check failed")
    return set(words), dict(sorted(histogram.items()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbench", type=Path, default=Path(__file__).resolve().parents[1] / "workbench")
    parser.add_argument("--receipt", type=Path, help="also save JSON here")
    parser.add_argument("--compiler", default=os.environ.get("CXX", "c++"))
    args = parser.parse_args()
    workbench = args.workbench.resolve()
    compiler = args.compiler
    structure = workbench / "structure"
    public = workbench / "data"
    published = public / "a32.12.15.640H"
    frozen = json.loads((public / "seed640_provenance.json").read_text())
    if digest(published) != frozen["original_sha256"]:
        raise ValueError("source digest mismatch")
    lines = published.read_text(encoding="ascii").splitlines()
    if lines[0] != "$BASE=16" or not all(re.fullmatch(r"[0-9A-Fa-f]{1,8}", s.strip()) for s in lines[1:] if s.strip()):
        raise ValueError("invalid public source encoding")
    evidence = {"source": published.name, "source_sha256": digest(published), "stages": []}
    with tempfile.TemporaryDirectory(prefix="codeword_rebuild_") as directory:
        tmp = Path(directory)
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", XDG_CACHE_HOME=str(tmp/"cache"))
        def call(cmd):
            return subprocess.run(list(map(str, cmd)), cwd=tmp, env=env, check=True, capture_output=True).stdout
        import numpy
        evidence["software"] = dict(python=platform.python_version(), numpy=numpy.__version__,
            compiler=call([compiler,"--version"]).decode().splitlines()[0], machine=platform.machine())
        seed = tmp / "seed640.hex"
        seed.write_bytes("".join(f"{int(s,16):08X}\n" for s in lines[1:] if s.strip()).encode("ascii"))
        evidence["normalized_source_sha256"] = verify_match(seed, public / "seed640.hex")
        cores = tmp / "cores"
        output = call([sys.executable,structure/"core_cosets.py",seed,cores,"--sample",527,"--seed",87])
        spectrum = tmp / "spectrum.json"
        spectrum.write_bytes(output)
        core = cores / "core_102.hex"
        evidence["core_screen"] = dict(sample_count=len(list(cores.glob("core_*.hex"))),random_seed=87,
            spectrum_sha256=verify_match(spectrum,structure/"core_cosets.json"),selected="core_102.hex",
            selected_core_sha256=verify_match(core,structure/"alternate_572.hex"))
        if evidence["core_screen"]["sample_count"] != 527: raise ValueError("core inventory mismatch")
        executable = tmp / "search"
        call([compiler,"-std=c++17","-O3",structure/"dual_search.cpp","-o",executable])
        evidence["solver_source_sha256"] = digest(structure/"dual_search.cpp")
        stages = [
            (core, "alternate_640.hex", 36, 700, 7702, ""),
            (tmp/"alternate_640.hex", "alternate_641.hex", 86, 650, 9001, "guided"),
            (tmp/"alternate_641.hex", "alternate_642.hex", 53, 700, 9003, "guided"),
            (tmp/"alternate_641.hex", "wide_642.hex", 95, 550, 9004, "wide"),
        ]
        for source, name, epochs, rounds, seed_number, mode in stages:
            out = tmp/name
            arguments = [executable,source,out,epochs,rounds,seed_number]
            if mode: arguments.append(mode)
            stdout = call(arguments).decode().splitlines()
            evidence["stages"].append(dict(source=source.name,input_sha256=digest(source),
                output=name,output_sha256=verify_match(out,structure/name),epochs=epochs,rounds_per_epoch=rounds,
                seed=seed_number,mode=mode or "standard",solver_stdout=stdout))
        a,ha = verify_codebook(tmp/"alternate_642.hex")
        b,hb = verify_codebook(tmp/"wide_642.hex")
        if ha == hb: raise ValueError("distance histograms unexpectedly identical")
        evidence["all_pairs"] = dict(pairs_per_book=205761,minima=[min(ha),min(hb)],shared_words=len(a & b),
                                     guided_distance_histogram=ha,wide_distance_histogram=hb)
    evidence["status"]="PASS"
    text = json.dumps(evidence, indent=2) + "\n"
    if args.receipt:
        args.receipt.write_text(text,encoding="utf-8")
    print(text,end="")

if __name__ == "__main__":
    main()
