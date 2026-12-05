# Claim-to-evidence map

Paths below are relative to the archive root. Each row gives a way to inspect or reproduce the stated result.

| Finding | Evidence | How to check |
|---|---|---|
| Two 642-word codes pass every distance and weight requirement | `workbench/certificate/`, `verification/independent_receipt.json` | Run `python3 workbench/certificate/verify.py`. The XOR and intersection calculations must agree on all 205,761 pairs for each list. |
| The two codes have different geometry | `workbench/structure/wide_642_verification.json`, both certificate histograms | Count pairs at distance 12. Totals must be 57,424 and 57,330. The lists share exactly 639 words. |
| Both constructions can be rebuilt from Allen’s file | `workbench/data/a32.12.15.640H`, `tools/rebuild_both.py`, `verification/archive_rebuild_receipt.json` | Recompute the core spectrum and check every intermediate and final file against its archived digest. |
| The earlier decision rule was carried over | `inputs/McMurray_Memory_to_Contemplation_Research_Archive_2026-12-03_v1.zip`, `workbench/lineage/`, `verification/lineage.log` | Regenerate the historical fixture and compare 4,608 training and 5,184 held-out choices. See the lineage README. |
| The open small-room comparison tied | `workbench/experiment/PROTOCOL.md`, `workbench/experiment/results/` | All five methods improved the same five of 48 and tied on the first-gain round. |
| Distributed clues can change search performance | `workbench/experiment/calibration/`, `workbench/experiment/README.md` | Rebuild from fresh calibration seeds. Interpret this as a designed opportunity test. |
| A peer supplied a previously failed candidate on the real problem | `workbench/target/results/peer_trace630.json`, `workbench/target/results/trials630.jsonl` | Check trial 4, observations 620 and 927. Remove C98F1CB0 and verify both additions. |
| Historical-chooser and fixed-routing runs answer distinct questions | `workbench/transfer/PROTOCOL.md`, `workbench/target/PROTOCOL.md`, each results folder | Compare best-of-six, pooled, shuffled and fixed controls within their own protocols. |
| An alternate 640 gave 48 fixed-routing null results | `workbench/target/alternate/` | Original search code and budget, new incumbent. Replay with that folder’s shell script. |
| Direct growth near Allen’s 640 is sharply constrained | `workbench/exhaustive/`, `workbench/audit/`, `lab_records/raw/independent_9.tsv` | Two methods cover trades up to seven removals. The completed eight-removal decision is in `audit/extended_trades.log`. The nine-blocker inventory is complete, while the nine-removal decision is open. |
| Other search strategies and failed follow-ups were retained | `workbench/frontier/`, `workbench/structure/followups.json`, `workbench/crossover/`, `workbench/multiparent/`, `lab_records/raw/` | Inspect budgets, search caps, parent snapshots, and which runs completed. |
| The original releases and historical inputs have retained their identity | `original_releases/`, `inputs/`, `verification/independent_receipt.json`, `SHA256SUMS` | Run `python3 verify_archive.py`. The original release hashes can also be checked separately. |
