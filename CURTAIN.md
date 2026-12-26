# The curtain: a line that Langton's ant sweeps back and forth

Working notes, 27 December 2026. They aim at two open questions of <https://nasqret.github.io/langton/#open>: "Is there a second highway?" and "Highway, growing spiral, or something else?". Parts marked *exact* are finite checks that prove the statement. Everything else is a computer search: it can find things, but not rule them out.

Rule: on white turn right, on black turn left, flip, step. $x$ grows to the east, $y$ to the north.

## 1. The structure

![a curtain in a real walk from 8 squares](curtain.png)

The ant can run along a solid black line in four ways (*exact*):

| run | steps for 2 squares | the line moves |
|---|---|---|
| A: east, below the line | 20 | 3 rows down |
| a: west, below the line | 4 | 1 row down |
| B: east, above the line | 4 | 1 row up |
| b: west, above the line | 20 | 3 rows up |

A **curtain** repeats A, a, B, a. The line sinks 4 rows per cycle and leaves white ground behind. If both ends worked for ever at constant width, this would be a second highway. If the line grew longer each cycle, it would be neither a highway nor a spiral.

## 2. One end is perfect (*exact*)

The plain tip of a line on blank ground is such an end. It turns the ant round correctly in every cycle, whatever the length of the line, and leaves a zigzag chain of 4 black squares per cycle. Check: `python curtain_demo.py`.

## 3. The other end needs only one black square per cycle (*exact*)

![the fed curtain](curtain_fed.png)

Let the line end in `##.#` and put one black square below the gap in every fourth row (orange). Then the whole curtain is periodic. With the left tip at $x=x_0$, the gap at $x=-4$ and $x_0\le-9$ odd, one cycle takes $16|x_0|-32$ steps: 112, 144, 176, 208, ... (checked exactly for all odd $x_0$ from $-9$ to $-61$, and by a second program, `post/verify.cpp`, from $-9$ to $-105$).

So on ground with an endless column of single squares there are infinitely many other "highways". From a finite start the curtain stops when the squares run out, and the highway follows: with $n$ squares it makes exactly $n$ cycles (all 909 starts with $n=0$ to 100 and $x_0=-9$ to $-25$, `post/finite.cpp`).

## 4. The search for an end that needs nothing

- **Systematic** (every end that shows at most $n$ squares of unknown colour per cycle): none for cycle AaBa with $n\le34$, lowest row 3 to 10 below the line, window 29 columns wide. None for the other ways of handing the ant over with $n\le31$, and none that moves sideways with $n\le25$. A deeper run (first visit up to 37 unknown squares) is in progress.
- **Random**, about 213 billion trials with the repaired random numbers (48 billion dense patterns, 165 billion with a few scattered squares, some of them drawn more than once): none. The longest lasted 18 cycles.
- **How close is it?** Ends that work for ever if black squares are supplied, by squares needed per cycle (first visit up to 30 squares, end not moving sideways):

| squares needed per cycle | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| ends found | 1 | 11 | 56 | 152 | 346 | 760 |

- **Less food with longer loops:** 1 square per 2 cycles, 3 per 7, 4 per 10. None with 0.
- A rough model (every cycle succeeds with probability about 0.2, end states behave like random numbers) gives a chance of only 15 to 20% that an end needing nothing exists for this cycle at all.

## 5. The solid line is almost the only strip that can be swept

All horizontal strips with period 4 and up to 6 rows, period 2 up to 9 rows, period 6 up to 4 rows, period 8 up to 3 rows, periods 10 and 12 up to 2 rows, and slanted strips with 20 different repeat steps: about 25 million strips. I looked for a pair of runs, there and back, that returns the same strip some rows further, and that one ant can repeat (its $x+y+$heading never changes parity). Found:

- the solid line,
- a solid bar above a wall that moves out one row per lap (the 24-step or the 16-step wall, any gap): the ant circles round the bar,
- nothing for slanted strips.

The staggered strip `..##/##..` has runs of 8, 40 and 72 steps both ways, but parity forbids one ant to combine them. No end that lasts was found for the bar systems, nor in 27 billion random runs over the whole list.

## 6. Two relatives that fail

- **Elevator.** The line rides down, turns round and rides up again. About one ride in ten does turn round. But whenever the ant eats a chain it has laid itself, 8 black squares per 4 rows stay behind, exactly where the chain stood. So the shaft gets narrower with every ride.
- **Thick spiral.** A line that sweeps round a ring, eating the chain of the previous lap. It gets round a corner about once in 10,000 to 50,000 tries.

## 7. Corners of the known spiral wall: no corner that keeps making marks

A third ending could also come from a spiral whose corner leaves a new mark in the wall for ever. In 0.6 billion random corners, 312 lasted. They are of 57 kinds. All repeat every 2 or 4 laps, with at most 3 marks, and in none does the number of marks grow. A longer run is in progress. This supports the claim that every spiral becomes regular.

## 8. What was known before (checked 27 December 2026)

- **The runs along a solid line are known.** Hao Ke uses one of them (4 steps for 2 squares; [defect resource spectrum, section 7](https://github.com/kehao95/langtons-ant-core/blob/HEAD/defect_synthesis/verification/defect_resource_spectrum/PROOF.md)). Joshua Kersh describes how the ant crawls along a solid line, turns at the end and comes back along its own trail, and proves that every solid line, and every solid bar up to 4 squares thick, leads to the highway if the ant starts on it ([paper](https://github.com/joshkersh2000-wq/Solid-bars-langtons-ant/blob/main/PAPER.md)). Kenichi Osaki proves the same for vertical lines when the ant starts off the line, if the upper end lies one row above the ant ([preprint](https://doi.org/10.5281/zenodo.25234110)).
- **Endless sweeping is known for another ant.** T. S. McNamara showed that the ant RLRLLL sweeps columns that get longer for ever from a suitable finite start ([repository](https://github.com/timClicks/turmite-autoresearch)).
- **Repeating motions on ground with infinitely many black squares are nothing new in kind.** An endless black line already gives one: run a or B for ever.
- **Not found anywhere:** the cycle A a B a, which rebuilds its own line 4 rows lower; the plain tip as an end that always works; the end that needs one square per cycle; a search for an end that needs nothing. In 32 starts on solid lines of 300 to 303 squares the ant makes all four runs, but never a full cycle A a B a.

This was a web search plus a reading of the pages above, the project page and its open discussion. The two largest repositories (Ke, Aether-254) were only searched by file name and in part, and Osaki's paper only by keyword. So "not found" does not prove that it is new.

## 9. Files

`curtain_demo.py` (exact checks, no libraries), `exotic/line.py`, `exotic/maker*.cpp`, `gpu/maker2.cl`, `gpu/makergpu2.cpp` (systematic), `gpu/curtain3.cl`, `gpu/curtain4.cl` (random), `exotic/feed.cpp`, `exotic/graze.cpp` (food), `exotic/zoo3.cpp`, `exotic/slant.cpp`, `gpu/strip3.cl` (strips), `exotic/trail.py`, `exotic/uturn.cpp`, `exotic/turn2.cpp` (relatives), `gpu/cornerfree5.cpp` (marks).
