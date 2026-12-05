# Verification receipts

The original released ZIPs and the independent receipt are the inputs to `python3 verify_archive.py`. That script also compares the extracted workbench with its original ZIP. Use `--strict` on a fresh extraction to check exact membership.

| Receipt | What was checked |
|---|---|
| `independent_receipt.json` | An independently written Python checker read both original releases. It counted all pairs, computed both spectra, checked the overlap, rechecked 580 distinct successful smaller-room exchanges, and audited recorded trial totals. |
| `archive_rebuild_receipt.json` | Raw Allen input, normalized words, translated 572-word core, alternate 640, shared 641 checkpoint, both 642 outputs, commands, version information and digests from the archival replay. |
| `lineage.log` | Historical fixture regenerated from the included December 3 archive, matched by byte comparison, and the resulting decision-rule parity check passed. |
| `original_experiments.log` | Both smaller studies and their independent checks reproduced from the archived workbench. |
| `fixed_routing.log` | The 144 real-target fixed-routing runs and their independent output checks reproduced. |
| `historical_chooser.log` | The 180 real-target chooser runs and post hoc combinations reproduced. |
| `alternate_holdout.log` | All 48 outcomes on the alternate 640 were reproduced. |
| `quick_verify.log` | The released workbench manifest, historical choices, small-room attempts and full-size constructions passed the workbench verifier. |

The original full-space scan and exchange replays are recorded in `../lab_records/raw/rusty_deep_fast.log` and `../lab_records/raw/rusty_landscape_check.log`. The time-limited multi-parent runs depend on host speed. Their completed outcomes and unresolved timeouts are preserved in the workbench.

To repeat the independent audit directly, run this from the archive root:

```sh
python3 tools/audit_originals.py original_releases/Codeword_Certificate_642.zip original_releases/Six_Member_Codeword_Workbench.zip
```
