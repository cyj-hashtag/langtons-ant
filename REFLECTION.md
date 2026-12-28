# Looking back

28 December 2026. Written at the end of three days of work, before a longer break.

## What worked

- **Computing instead of waiting for luck.** Once a spiral is regular, every lap walks the same path, two squares further out. So the ant reads its own path, and corners and crossings can be computed exactly and searched completely within limits. This gave the double spiral with 2,560 squares on the same day on which the one with 8,318 was announced.
- **Two programs that share no code.** Everything that we report as found went through a second program, or through a certificate that starts from the literal black squares.
- **Hidden known answers.** Searches were tested on known starts first. That told us what a filter misses.
- **Mathematics beside the searches.** The rules for record events (`math/NOTES.md`, section 9) gave a better score for near misses than anything the searches had suggested.

## What did not work

- **More starts did not bring us closer to 8 squares.** By our score, the best near miss of the second batch had 10 good corners in a row, the best of the third batch only 9, with nearly twice as many starts. Going on in the same way is not promising.
- **The last search ended without an answer.** All 68 cases of the search for the missing part of a triple spiral ran into their time limits. It found nothing and it excludes nothing.
- **Hours in limits of the wrong shape.** We first allowed the lap to look far back but to leave few questions open. The other way round is what the ant needs. A look at known corners would have told us at once.

## Our mistakes

Each one was found by a check, but some of them late.

| Mistake | How it was found | What to do next time |
|---|---|---|
| The random numbers of five programs repeated the same batch for hours | we did not write it down | count different results, not trials; note how an error was found |
| Boards that wrap round at the edge were counted as valid starts | exact count by a second program | compare totals on a small case first |
| "First spiral that repeats on every lap" was Gundersen's very first spiral | comparison with the original repository, before posting | compare with known work before saying "first" |
| 362 "triple corners" were wrong: squares that a lap never touches had been forgotten | a counting law did not hold | look for a law that every result must obey |
| "The missing crossing is found" was wrong: the third lap entered the squares in a way the same ant cannot | the parts did not fit together | check the parity of all laps first |
| A silent limit cut a search short | a wider search got less far than a narrower one, which is impossible | report every cut |
| We posted the 2,560 squares without naming the 5,929 squares of blueprint202609, published hours earlier | the project page | read the repositories, not only the thread |

The pattern: the mistakes came when a result was welcome. The rule that helped most was to check everything together, by the plain rules of the ant, before calling it done.

## Open ends

The most promising first. Nobody here is working on them now.

1. **Fewer squares for a double spiral.** We never ran the start with 2,560 squares backwards or disturbed it at random. Others have made single spirals much smaller in such ways.
2. **A triple spiral.** Needed is one crossing of the two outer laps that a third lap can pass. The known crossing leaves a strip that no third lap crossed in our searches. `exotic/triple/two.cpp` searches for other crossings; it needs better pruning or much more time. The rest is ready: `exotic/triple/tri/build.py` joins all parts and closes the walls. blueprint202609 has attacked the same question [in another way](https://github.com/blueprint202609/langton-ant-19/tree/fb754ffba6253100d0a0ced1f1b32d97bf393c9d/multi-spirals/r3-joint).
3. **The curtain's free end.** Conjecture 20 in `math/NOTES.md` would show that there is none that repeats in every cycle. It asks why the ant must cross the rows near the top more and more often: at least 1, 2, 3, 6, 11 times.
4. **Eight squares.** This needs a new idea, not more starts. The record events are the best score we have.
5. **A second pair of eyes** on the proofs in `math/NOTES.md`.
