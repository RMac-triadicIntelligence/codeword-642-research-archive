# Study record

## The question

Rusty provided a screenshot of a post about a Dot reporting 641 codewords. He asked, “Could any of our work succeed here?” After the comparison with his six-organism experiments he directed, “Build it.  Do your best.” The screenshot itself is preserved in [inputs](../inputs/prompt_screenshot.jpeg). It supplies a comparison size. The 641-word list pictured in it was unavailable for direct checking.

## Establishing the starting line

Drake Stapleton’s 630-word file reproduced. William Echols’s published patch removed six of those words and added nine. Rebuilding it gave 633, weight 15 throughout, and minimum distance 12 across 200,028 pairs. During the build we obtained Aleksander Allen’s original 640-word file and checked all 204,480 pairs. The archived public directory receipt lists 640 as its largest entry for these exact parameters at the recorded retrieval time. It is a dated observation. Historical priority and the maximum achievable size are open. [Source record](../workbench/data/SOURCES.md) · [Directory receipt](../workbench/data/public_index_check.json)

## The community experiment

The December 3 learner uses nearest past observations to choose between two actions. For the coding task we supplied legal search moves, distance checks, and communication routes. The port reproduced 4,608 training choices and 5,184 held-out choices from the earlier receipts. The December 3 source archive and frozen protocols allow a reviewer to inspect exactly what transferred.

The first small-problem experiment tested 48 fresh, greedy-maximal codebooks. All five arms improved the same five books on the same rounds. The follow-up deliberately distributed more complementary clues across members. Sharing improved 48 of 48, six private searchers improved 44, and the pooled reader improved 48. The shuffled-context and fixed-sharing controls gave similar search speeds to the community. This makes shared access to useful clues a sufficient explanation of the observed benefit.

On the 630-word public seed in the fixed-routing test, member 2 encountered EA8F1198 at step 620. Member 3 encountered CB86A4B4 at step 927. Both conflicted with C98F1CB0 and fit every other word. They were exactly twelve positions apart. The community removed one and inserted two. It rediscovered this published exchange in 3/16 trials. Private search did so in 0/16, and pooled search in 6/16. The separate full-size historical-chooser test found a gain from 630 in all arms on all twelve trials. Its communicating and scrambled-context arms had identical first-gain timing. [Peer trace](../workbench/target/results/peer_trace630.json) · [Direct transfer](../workbench/transfer/README.md)

## The route to 642

A full scan of all 565,722,720 possible weight-15 words found zero direct additions to Allen’s 640. Two implementations ruled out every improving exchange that removes at most seven of his words. A further single-implementation computation ruled out eight. Whether nine removals suffice remained undecided.

The successful search started from another arrangement of Allen’s underlying structure. The program found 572 words in a shifted core, selected core 102 for the successful route, rebuilt to an alternate 640, and reached a 641-word checkpoint. Two continuations of that same checkpoint produced the final 642-word lists. One used guided search with seed 9003 and the other used a wider search with seed 9004. The primary replay from the selected core took 118,200 local refinement rounds. The total experimental structural-search budget was 1,313,310 rounds. [Search method and exact commands](../workbench/structure/README.md) · [Search budget](../workbench/structure/search_budget.json)

The resulting books have 57,424 and 57,330 pairs at distance 12. Any relabeling that preserves distances must preserve those counts, so the books are genuinely different. The number of pairs to check within each is 642 × 641 ÷ 2 = 205,761. Every pair passed. The archive adds a fresh replay from the raw Allen file through both endpoints and the hashes of the intermediate stages. [Two-branch rebuild receipt](../verification/archive_rebuild_receipt.json)

## Where the searches stopped

Two bounded structural continuations from 642 ended at 642. A crossover search tested 11,026 two-parent unions. Its best result also remained 642, though two 638-word parents produced a 639-word child. The larger multi-parent study had nine infeasible restricted unions and eight timeouts. A timeout leaves a union undecided. The codebooks establish the lower bound 642. These experiments establish neither optimality nor priority. [Structural follow-ups](../workbench/structure/followups.json) · [Crossover](../workbench/crossover/README.md) · [Multi-parent results](../workbench/multiparent/results/results.json)
