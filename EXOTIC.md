# Could an 8-square start come from an exotic construction?

Working notes, 26 December 2026. Everything marked "tested" is a computer experiment, not a proof. Part 1 is proved.

## 1. A conservation law (proved)

Rule: on white turn right, on black turn left, flip the square, step. For a row $y$ let

$$S_y=\sum_{(x,y)\ \text{black}}(-1)^x .$$

**Law.** Each time the ant visits row $y$ it flips exactly two neighbouring squares of that row and leaves. If it leaves on the side it came from, $S_y$ does not change. If it crosses the row, $S_y$ changes by $\pm2$.

*Proof.* The ant alternates vertical and horizontal steps. Say it enters going north at $(a,y)$.

| first square | second square | leaves | change of $S_y$ |
|---|---|---|---|
| white, so it goes to $a+1$ | white | south (turns back) | $(-1)^a+(-1)^{a+1}=0$ |
| white, so it goes to $a+1$ | black | north (crosses) | $(-1)^a-(-1)^{a+1}=2(-1)^a$ |
| black, so it goes to $a-1$ | white | north (crosses) | $-(-1)^a+(-1)^{a-1}=-2(-1)^a$ |
| black, so it goes to $a-1$ | black | south (turns back) | $-(-1)^a-(-1)^{a-1}=0$ |

Entering from the north is the same picture turned by 180 degrees. $\square$

So $S_y \bmod 4$ depends only on which side of the row the ant is on. The same holds for columns with $(-1)^y$. Also $x+y+\text{heading} \bmod 2$ never changes. Checked on 400,000 row visits: no exception.

**Not new.** I found this law on my own, but it was already known: Daniel Duncan classified all laws of this kind in November 2026 ([Affine invariants and exact recurrence scales for Langton's ant on a torus](https://doi.org/10.5281/zenodo.24489039)).

## 2. What the law gives

- **A lower bound for any walk.** The parity of the number of black squares in every row and column is fixed for ever, so any later picture of a walk tells how many squares its start needs at least. For the three known 9-square starts the bound is 5, 7 and 7. For two of the 10-square starts it is 10, and for twenty of the 12-square starts it is 12: no board with fewer squares lies on those walks.
- **A 7-square start would contain an 8-square start.** Every step changes the number of black squares by exactly one. The ant's path is unbounded (Bunimovich and Troubetzkoy), so at some moment it is more than 4 rows or columns beyond all starting squares. Each of those rows then has $S_y\equiv2 \pmod 4$, so at least 2 black squares. So the walk passes 8 black squares, and that board is an 8-square start. The same argument works for any number of squares.
- **Which walls one ant can use again.** The parity of the ant relative to the wall must come out right every lap.
- **The most tempting exotic spiral fails.** The commonest wall in chaos has period 20 (a plain black line that moves out 3 rows per lap) and is about 1,000 times more common than the 32-step wall of all known spirals. It can turn a corner again and again, with a cut-off corner that grows by the same amount each lap. In all tests that worked only when the ant's parity flips every lap, and by the law it never does.

## 3. Aiming backwards at one designed spiral cannot work

The ant is reversible, so one could design a spiral and run it back to a small board. In the three known spirals I measured, at least 115 binary facts about the past must be right at every moment. Eight squares met within 1,000 steps carry about 47 bits. So a start with 8 squares can only be a lucky hit among very many different spirals, and has to be searched forwards.

## 4. Can another wall make a spiral? (tested)

A spiral needs corners that work for ever. The test: one corner between two ideal walls, random content near the corner, and the ant is sent round again and again with its parity kept. "Endless" means 40 laps, repeated on a large grid.

| walls | random corners | most laps | endless |
|---|---|---|---|
| **32-step to 32-step (all known spirals)** | $1.2\cdot10^9$ | endless | **33** |
| 24 to 24 | $0.5\cdot10^9$ | 12 | 0 |
| 20 (one line) to itself | $0.9\cdot10^9$ | 6 | 0 |
| 20 (three lines) to itself | $1.8\cdot10^9$ | 7 | 0 |
| 16 to 16 | $1.6\cdot10^9$ | 10 | 0 |
| 48 (8 squares) to itself | $1.3\cdot10^9$ | 11 | 0 |
| the 30 mixed pairs of these six | 0.7 to $1.3\cdot10^9$ each | 7 to 12 | 0 |
| clockwise spirals: walls on the ant's right with 4, 44 and 48 steps, 9 pairs | 0.9 to $2.7\cdot10^9$ each | 5 to 9 | 0 |

These are the numbers of 27 December, 02:00 KST. The first version of this table was wrong: a fault in the random numbers made every scan repeat nearly the same inputs, so far fewer different corners had been tested than stated. The conclusion is the same.

Not tested: the three known walls that need 12 to 14 patterned rows behind them, and corners whose shape grows with time.

## 5. A search that does not know what it is looking for

New detector: cut the walk into blocks of 32 steps and count the blocks that repeat the turns 20, 24, 30, 32, 44 or 48 steps earlier. The score is the best count in 48 blocks in a row. It knows nothing about walls, corners or shapes.

Note (27 December): totals below for 4 squares and for 8 squares include walks that wrapped round the 64x64 board; inside the box there are 1,422,005,373 starts with 4 squares and 29,540,006,224 with 5.

Control: given only the first 6 squares of the known 9-square starts, it brings back two of the three as numbers 1 and 2 of 74 million boards (22 and 23 blocks, the next best 15). It misses the third, whose first walls are short.

| boards | boards tested | still regular enough to check | no highway after 200,000 steps |
|---|---|---|---|
| all with 4 squares met by step 2,200 | $1.46\cdot10^9$ | 4,771 | 0 |
| all with 5 squares met by step 1,500 | $2.95\cdot10^{10}$ | 116,538 | 0 |
| all with 6 squares met by step 1,000 | $2.82\cdot10^{11}$ | 306,618 | 0 |
| 8 squares, grown from the best 4-square boards | $4.9\cdot10^9$ | 606,419 | 1, which reaches the highway at step 210,575 |
| 8 squares, grown from the best 5-square boards (via 7) | $5.4\cdot10^7$ | 3,329 | 0 |
| 8 squares, grown from the best 6-square boards | $1.35\cdot10^{10}$ | 10,738 | 0 |
| 8 squares, grown directly from the 3,000 best 5-square boards | $1.35\cdot10^{11}$ | 1,549,681 | 0 |

## 6. A construction that is not a spiral: the curtain

See [CURTAIN.md](CURTAIN.md). (The first version of this section contained wrong numbers from the same fault, and a wrong reason why the "elevator" fails.)

## 7. Programs

`exotic/law.py`, `law2.py` (law), `fp.py` (lower bounds), `bottle.py` (bits), `reuse.py` (parity of walls), `corner5.cpp` and `gpu/corner.cl`, `gpu/cornergpu.cpp` (corners), `remote/uscan.sh`, `remote/ustep.sh`, `remote/uctl.py` (general search and its control), `exotic/tower.py`, `line.py`, `ends.cpp`, `curtain.cpp`, `maker2.cpp`, `maker3.cpp`, `gpu/curtain.cl`, `gpu/curtgpu.cpp` (curtain).
