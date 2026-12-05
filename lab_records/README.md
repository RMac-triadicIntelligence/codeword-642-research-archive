# Working records

`RAW_PATHS.txt` lists 989 retained files from the original December 5 run. The raw paths preserve the filenames used by the experiment. The final runnable sources live in `../workbench/`. Some earlier scripts and shell transcripts in `raw/` use temporary paths from the original machine. They preserve how an exploration was run. The workbench replay instructions use the packaged files.

| Working material | Where to find it under `raw/` |
|---|---|
| All 527 alternate core files evaluated for the distinguished coordinate | `cwc_all_cores/` |
| Core screens, five representatives and structural runs | `cwc_core_screen/`, `cwc_orbit_search/`, `cwc_xtr/`, `cwc_641_*.log`, `cwc_641_*.hex` |
| Parent codebooks and hybrid snapshots | `cwc_hybrids/` |
| Near misses from the public seeds and alternate constructions | `near*.csv`, `near*.tsv`, `near*k5.hex`, `alternate_near640.tsv`, `rusty_near641.tsv` |
| Independent enumeration through nine blockers | `independent_9.tsv`, `independent_scan9.log`, `independent_trades9.log` |
| Frozen primary and calibration replay output | `adam_*_stdout`, `rusty_bundle_*.log` |
| Original independent replay from Allen through the first 642 | `cw_root_chain/log`, `cw_root_chain/replay.sh` |
| Probe scripts, bounded searches and candidate snapshots | `frontier*`, `tabu*`, `warm*`, `full_dual.cpp`, `cwc_trace*.cpp`, `core*.hex` |

Some raw hex files contain candidate pools. Only the files labeled as certified constructions passed the full-codebook checks. Some outputs repeat the same bytes in different runs; their filenames preserve the run association. The raw nine-blocker catalog records which additions were individually blocked. The eight-removal decision completed; the nine-removal decision remained open.

The archive retains research source, results, relevant historical inputs, working records, and the two original releases. Build executables, caches, duplicate extraction directories, and empty process logs were omitted. All size and hash figures are recorded in the root inventory.
