# The 642-word codeword archive

**Rusty Williams McMurray · December 5, 2026**  
Research direction and original Memory to Contemplation work by Rusty Williams McMurray. Computational construction and verification by ChatGPT under his direction.

Two explicit constructions prove that A(32,12,15) ≥ 642. Each contains 642 distinct 32-bit words, each with fifteen ones, and every pair differs in at least twelve positions. The two books share 639 words. Their distance distributions differ, which proves that they are inequivalent. Both word lists and the offline verifier are in this archive.

The larger construction came from a structural search. An independently measured six-member experiment answered a different question: one member retained a failed candidate, another found a second candidate blocked by the same word, and the two observations together yielded a valid improvement. The simpler pooled reader succeeded more often in that comparison. The work supports the value of shared observations. A specific advantage from learned contemplation remains open.

## Open first

| To see or do this | Open or run from this folder |
|---|---|
| Follow the investigation in order | [Study record](study_notes/STUDY_RECORD.md) |
| Find the evidence behind each claim, including negative results | [Evidence map](study_notes/EVIDENCE_MAP.md) |
| Read the full original findings, controls and limitations | [Original workbench report](workbench/README.md) |
| See the two answers themselves | [First word list](workbench/certificate/codewords.hex) and [second word list](workbench/certificate/second_codewords.hex) |
| Check every pair in both lists | `python3 workbench/certificate/verify.py` |
| Check the archive and rerun the independent audit | `python3 verify_archive.py` |
| Regenerate both final lists from the original downloaded Allen file | `python3 tools/rebuild_both.py` |
| Locate a source, trial, candidate catalog, or output by filename | [File inventory](INVENTORY.csv) |

The certificate and archive checks require Python 3.10 or newer and use its standard library. Regenerating the structural search also needs NumPy and a C++17 compiler. The full workbench documents its additional requirements by experiment. All replay inputs are included.

## What the folders contain

| Folder | Contents |
|---|---|
| `inputs/` | The motivating screenshot and the exact December 3 research archive used to rebuild the six-member learner fixture. |
| `original_releases/` | Both previously delivered ZIPs, preserved byte for byte. |
| `workbench/` | The browsable contents of the original workbench release. Includes search source, frozen protocols, trial rows, controls, raw attempts, seed codebooks and final certificates. |
| `lab_records/` | Additional working records from the investigation, including candidate catalogs, core families, alternative runs, intermediate programs, search budgets, outputs and replay logs. See its [reader’s guide](lab_records/README.md). |
| `verification/` | Receipts from archive preparation, including a complete two-branch rebuild from the original public input and repeated checks of the six-member experiments. |
| `tools/` | Standalone scripts for the independent audit and the two-branch rebuild. |
| `study_notes/` | Chronological record and claim-to-evidence map. |

`SHA256SUMS` covers each other archive file, including the inventory. Preserve the ZIP’s external SHA-256 from the delivery message separately if you need to establish identity against this exact release.

## License

Business Source License 1.1. The Licensor, Licensed Work, Additional Use Grant (None), Change Date (2030-12-05) and Change License (Apache License, Version 2.0) are stated in [LICENSE](LICENSE). Under that license you may copy, modify, create derivative works, redistribute and make non-production use of the Licensed Work; production use requires a commercial license from the Licensor. On the Change Date the work converts to the Change License.

The archive's own checksum files (`SHA256SUMS`, `INVENTORY.csv`, `workbench/SHA256SUMS`) are kept exactly as delivered. `MANIFEST.sha256` at the top level lists every other file in this repository.

What's not included: `inputs/McMurray_Memory_to_Contemplation_Research_Archive_2026-12-03_v1.zip` (sha256 2dfc3f467312841c9ef9f883660c4766d53d1a9627ec0d4e3cb67603598aa855) is listed in the archive's SHA256SUMS and INVENTORY but is not included in this repository.
