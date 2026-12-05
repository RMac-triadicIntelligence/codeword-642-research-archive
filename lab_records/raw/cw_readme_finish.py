import sys,json
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'verify'))
from codebook import read_words,check
best=Path(sys.argv[1])
r=check(read_words(best,32),32,12,15); n=r['size']; h=r['canonical_sorted_hex_sha256']
text=Path('/tmp/rusty_summary_template.md').read_text().replace('All six independent searchers missed that improvement in the fixed-routing run.', 'The fixed-routing community rediscovered that exchange in three of sixteen trials; the six independent searchers missed it in all sixteen.')
where=text.index('## What happened')
text=text[:where]+f'''## The mathematical result

**The strongest construction contains {n} codewords.** The complete list, two-method Python verifier, pair-distance histogram and digest are in `certificate/`. All {r["checked_pairs"]:,} pairs pass the minimum distance requirement of 12. Each distinct 32-bit word has exactly fifteen ones. This proves **A(32,12,15) ≥ {n}**. The construction exceeds the screenshot’s 641 and the 640 listed in Brouwer’s table at retrieval. Priority and optimality remain open.

The successful search used the structure in Aleksander Allen’s starting book. It extracted a family of compatible words, shifted that family to a different position, then selectively removed words that blocked promising additions. One shift supplied a 572-word starting core. The structural solver built it into an alternate 640, then reached 641 and 642. Two independent search branches produced inequivalent 642-word books. They share 639 words. One has 57,424 pairs at distance 12 and the other has 57,330, which proves no distance-preserving transformation can turn one into the other. Three of five follow-up searches from the archived 641 reached 642. The exact replay of the first witness took 118,200 local refinement rounds after identifying the alternate core. The wider structural exploration used 1,313,310 refinement rounds. The two 641-word witnesses also have different distance histograms. `structure/README.md` gives the winning parameters and complete reconstruction steps. The six-member trials below measure how much information-sharing helped on their own terms. The strongest construction came from this separate search.

Fingerprint of the released {n}: `{h}`.

'''+text[where:]
text+='''## Recombining whole codebooks

An exploratory exact crossover took two valid parent books at a time and solved for the largest valid subset of their union. Across 11,026 pairings of inputs and descendants, two 638-word parents yielded a certified 639-word child. The highest size remained 642, already present in the initial parent pool. A further centralized integer optimization on 17 unions, including one with 117 parents, also ended at 642. Eight bounded optimization runs timed out and carry no infeasibility verdict. Code, populations, assumptions, and results are in crossover/ and multiparent/.

## Why directly adding a word to Allen’s book failed

Two independent programs examined all 565,722,720 possible weight-15 words and agreed on the identities of all 78,405 external candidates with at most seven blockers. A word is blocked when it comes within 11 positions of one of the originals (in this constant-weight problem distances are even). None of the 565 million could simply be appended. Two different exchange algorithms ruled out every positive trade that removes up to seven of Allen’s words. A further complete single-solver check ruled out eight. Therefore every larger codebook must omit at least nine of the words in Allen’s particular list. Whether nine removals suffice is open in this package. These counts apply to the fixed Allen seed in its given coordinates.

This is an exact result about one neighborhood. A search can still move sideways or temporarily lose words, or it can change the starting structure entirely. The separate structural solver took the latter route.

## Start here

Unzip the archive and run these commands from its root. The certificate and quick check use Python 3.10+ and its standard library. The run was tested with Linux, Python 3.12.16 and GCC 14.2. Replaying the structural core spectrum uses NumPy. C++ replays require a compiler, and shell replays use Bash. The archived data and verification run offline.

| Goal | Command or location |
|---|---|
| Certify the strongest construction independently | `python3 certificate/verify.py` |
| Check the archive, historical choices, smaller-room traces and full constructions | `python3 workbench.py verify` |
| Rebuild the small primary and separate calibration runs | `python3 workbench.py small` |
| Rebuild the 144 fixed-routing real-code trials | `python3 workbench.py target` |
| Rerun the 180 historical-chooser trials on the real problem | `bash transfer/replay.sh` |
| Replay the held-out alternate 640 in the fixed-routing study | `bash target/alternate/replay.sh` |
| Regenerate both full-space inventories and the seven-removal decision | `python3 workbench.py landscape --workers 3` (OpenMP), or omit the option for a single worker |
| Independently reproduce the eight-removal result | `audit/README.md`, extended check |
| Regenerate the structural search and the largest construction | `structure/README.md` |
| Inspect the two-candidate peer handoff | `target/results/peer_trace630.json`, trial 4 |
| Try an independently discovered local-search path from the public 630 seed to 634 | `frontier/README.md` |
| Read the post hoc check joining compatible gains from a single historical-chooser trial | `transfer/README.md` |

The affine-span and structural searches are more narrowly scoped than the complete 565-million-word scan. The full scan evaluated individual conflicts against a fixed book and the bounded exchanges specified in the proofs. It did not enumerate every possible codebook. SHA256SUMS records the complete release. The frozen local protocols are included for inspection; their checksums have no external timestamp authority.

## Sources and credits

Research program and direction: Rusty Williams McMurray. Computational workbench and construction search built with ChatGPT. Public seeds are credited to Drake Stapleton, William Echols and his Dot, and Aleksander Allen. The 641 in the screenshot is a reported size; its underlying list was unavailable to us. The archive contains no assertion of equivalence to that code or first-in-the-world priority. [Brouwer’s public table](https://aeb.win.tue.nl/codes/Andw.html#d12) · [Echols’s account and patch](https://echo.ls/dots-cwc/) · [December 3 research archive](https://chatgpt.com/library?file_id=libfile_fde3_f-67f92f97730c8191ae6b159bdc83917c_ed3bfbf840cc8191949962c41ea8a863&account_id=personal)
'''
Path('README.md').write_text(text)
