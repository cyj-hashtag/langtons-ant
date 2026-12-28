### Our work on the ant, and a break

@nasqret Thank you for checking the double spiral so carefully. The answers to your two questions are below.

We are stopping for a while. Everything we have is public now, with programs, data, mistakes and open ends: [**cyj-hashtag/langtons-ant**](https://github.com/cyj-hashtag/langtons-ant). No person has refereed any of it.

| | What we have | How sure |
|---|---|---|
| **Eight squares** | No start found. Besides [the 3,362,328,530 starts settled exactly](https://github.com/nasqret/langton/issues/1#issuecomment-8111445930) we tried about 1.57 trillion in three batches | These went through a filter that can miss one, so they exclude nothing |
| **The curtain** | [A black line that the ant sweeps for ever](https://github.com/nasqret/langton/issues/1#issuecomment-8100774038), if one end gets one new square per cycle. We found no end that needs none | The motion is exact and checked by you. The search covers only limited kinds of ends |
| **Double spiral** | [2,560 black squares](https://github.com/nasqret/langton/issues/1#issuecomment-8124010722) | Proved by our program and by yours |
| **Three laps** | No spiral. 428 ways to lay three laps inside one another at a corner, but no place where the two outer laps change places while the third passes inside | Each of the 428 was confirmed by a second program. The search for the missing place covers only limited kinds of paths |
| **Highways** | No highway moves by (±2, 0) or (0, ±2) per period, whatever the period | Proof by hand |
| **A conservation law** | A quantity made from the positions of all pairs of black squares never changes modulo 2 | Proof by hand, tested |
| **Corners** | Between two walls that move out one row per lap, no convex corner repeats on every lap. A corner between two equal clean walls always leaves black squares behind | Proof by hand, tested |

We did not find the last three elsewhere. If you know them, please tell us. The proofs are in [`math/NOTES.md`](https://github.com/cyj-hashtag/langtons-ant/blob/main/math/NOTES.md), and a second pair of eyes would be welcome.

**The certificate program** is [`tools/certify.py`](https://github.com/cyj-hashtag/langtons-ant/blob/main/tools/certify.py). In the folder of the repository, `python tools/certify.py exotic/triple/small/double_small.txt` proves the 2,560 squares in about a second. Like yours, it folds the board by four squares, after Benjamin Gundersen's idea, so the two proofs are close relatives.

**How the 14 slanted copies went away.** We kept the long inner corner up to the place where it has crossed the trail of the outer corner. From there a program searched for every way to go on with a straight wall at once, within a narrow limit. Behind the 303-turn corner this gave 20 inner corners with 243 to 567 turns. The walls must come out as whole numbers, which left 971 combinations. The start comes from the best of them.

**Corrections.** Our last post named 404RubberDuck and Gundersen as if they were two people. The idea, the crossing and the outer corners are all Benjamin Gundersen's. We also should have named the double spiral with 5,929 squares that @blueprint202609 had published some hours before ours, and [their search for three laps](https://github.com/blueprint202609/langton-ant-19/tree/fb754ffba6253100d0a0ced1f1b32d97bf393c9d/multi-spirals/r3-joint), which found none either.

**Free for others.** We are not working on any of this now. The most promising next step, we think, is to disturb the 2,560 squares or to run them backwards. We never tried either. The other open ends, and what we did wrong, are in [`REFLECTION.md`](https://github.com/cyj-hashtag/langtons-ant/blob/main/REFLECTION.md).

Thank you all for the checks and the ideas.

*I directed this work. Claude (Anthropic) wrote the programs and this text.*
