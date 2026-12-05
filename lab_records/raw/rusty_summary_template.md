# Six-member codeword workbench

**Research direction and original Memory to Contemplation work: Rusty Williams McMurray.**  
Built and run December 5, 2026. An offline research workbench for the binary constant-weight code problem A(32,12,15).

## What happened

Six searchers successfully combined two individually failed candidates to improve a real codebook. All six independent searchers missed that improvement in the fixed-routing run. When every retained clue was visible to one pooled reader, the reader found the same improvement more often. The historical learner also produced verifiable improvements on the real 630-word starting code. The controls show how much of the result can be explained by access to other members’ observations.

In one trial, member 2 saw EA8F1198 at observation 620. At observation 927, member 3 saw CB86A4B4. Each was eight positions away from C98F1CB0, four positions too close; each fit every other word. The two new words were exactly twelve positions apart. Drop their common blocker and both fit. No other member had previously seen the earlier clue when the exchange occurred. The resulting book has 631 words. The known public 633 patch contains both additions; its contents were excluded from the 630 search inputs. This is a reproducible rediscovery.

## What was learned and what was supplied

The six members run Rusty’s December 3 two-action decision rule in the direct transfer and smaller-room experiments. Each action retrieves five nearby past observations and uses their success record. The original implementation and receipts were used to validate this port on 4,608 historical training choices and 5,184 held-out choices. This port supplies experience-based decisions. We supplied the mathematical moves, Hamming checker, possible communication paths, state features, and access to a candidate generator. On the full target the generator precomputes promising failed candidates from the starting construction’s affine span. Its work is reported separately. Six processes need no language model, network, or API key to reproduce these results; the programs simulate their decisions offline.

The fixed-routing experiment tests the information mechanism independently of the learner. Its rule retrieves records by the word that blocked a candidate, and keeps the seed fixed across each trial. In the direct transfer the historical chooser decides between a local trial and consulting the offered notebook, with publication/contemplation behavior specified in transfer/PROTOCOL.md. Search attempts and distance-check budgets match within each comparison. Clue access, indexing, controller cost and elapsed CPU time can differ. Trials reuse three public constructions on one problem; the 633 starting book is itself a patch of 630. Counts of successful runs are descriptive.

## Results on the public 32-bit problem

The number in each cell is runs finding a valid gain. A run compares the best result from all six members with the best from the corresponding control. An improved book earns its score after an independent all-pairs check. Results in different rows use different frozen protocols and different observation streams.

| Starting book and protocol | Six private | Six communicating | Pooled reader |
|---|---:|---:|---:|
| 630, fixed routing and uniform draws from indexed near misses | 0/16 | 3/16 | 6/16 |
| 633, same protocol | 0/16 | 0/16 | 0/16 |
| 640, same protocol | 0/16 | 0/16 | 0/16 |
| 630, historical chooser, sampling each blocker count equally | 12/12 | 12/12 | 12/12 |
| 633, same historical chooser protocol | 0/12 | 0/12 | 0/12 |
| 640, same historical chooser protocol | 0/12 | 0/12 | 0/12 |

On 630, all five direct-transfer arms topped out at 631. The intact community reached its first gain after a mean 392.83 proposals, compared with 456.58 for six private learners, 302.58 for the pooled reader, 392.83 for scrambled peer context, and 407.67 for fixed alternation. The primary outcome, best verified size, tied across all twelve runs. The setup deliberately samples sparse blocker classes more frequently than their natural occurrence. The different success counts between the two full-target protocols cannot be attributed to adding the historical chooser alone.

## Two tests on fresh smaller problems

On 48 random greedy-maximal codebooks, all five arms improved the same 5/48, at precisely the same first-success rounds. In a separate exploratory test, we split genuine singly blocked candidates across the members and had members consider a common blocker. Candidates were selected without consulting whether they fit each other. On 48 fresh rooms the sharing arm improved 48, private learners 44, and the pooled reader 48. Mean proposal slots to first gain were 35.125, 72.25 and 29.25 respectively; fixed sharing used 34.625 and shuffled-context sharing 35.125. The conditions were designed to make useful clues available to different members. The original open search and this deliberate opportunity test answer different questions.

Both small experiments used the same search budgets across conditions; the complete raw dataset contains 138,240 proposed exchanges. The separate verifier rechecked every one, plus the final books and dated peer receipts. The most direct support is for retaining complementary evidence about the same blockage. A distinctive speed advantage from contextual contemplation remains unestablished.

