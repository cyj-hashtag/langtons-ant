# Towards a triple spiral (27 December 2026, from 17:20 KST)

Goal (user): after the double spiral of 404RubberDuck (two laps per 2 squares outwards, laps change places for ever), find a **triple** one: three laps per 2 squares, growth R/sqrt(t) -> 1/sqrt(48).

Labels: **proved** = certificate or exact check; **complete** = complete search inside the stated channel; **tested** = examples.

## The idea that made it work: laps read themselves

Upper right corner of a spiral, the ant comes north along the right wall and leaves west along the top wall. If everything repeats with a shift s = (2,2) per cycle, then at the first visit of a square u a lap reads

    M(u) + (all visits, by all laps of a cycle, to u+s, u+2s, ...) + (visits of earlier laps of the same cycle to u)   mod 2,

M = colour of ground nobody has visited (white, or the diagonal trail of an outer lap, which repeats with s). So a settled lap can be computed directly. A reading whose visits still lie in the future is a **loan** (open reading). Checked on all known parts: no wrong reading (`selfread.py`, `ojneeds.py`).

- A straight wall (V, 32 turns) going west needs no loans at all; going north half of its readings are loans, at most 7 open at a time.
- **Channel** (RD, OC): every open reading is closed before the path is RD diagonals (x-y) further, at most OC open at once. In narrow channels the search tree is finite and can be searched completely in seconds (`wave.cpp`, environment RD, DS, DA, KA, LV, MED, WANT).
- After the trail the lap needs some free loans (KA >= 6). With KA = 3 the crossing of the trails of c4 and O was missed at first.

## Results

1. **O alone repeats on every lap (proved), but this is not new in kind.** The outer corner of the double spiral (481 turns) is consistent without the inner lap. Its shorter relative **c4** (303 turns between whole copies of V) leaves 23 squares per lap instead of 39. With two movable wall defects there is a family of 266 corners (`fam.pkl`, `bfs.py`).
2. **CORRECTION (27 December, 20:40): no new spiral.** I had announced a "first spiral that repeats on every lap" (`ring1.py`, `ring1.pkl`: corners c4, c4, c4, c16; 661 black squares; certificate). It is Gundersen's very first spiral of December 2026 (741 squares, https://github.com/404RubberDuck/langton-ant ) with shorter walls: the same four corners, 303, 303, 363, 303 turns, each the same on every lap (`first741.py`). His README says so. Only the 466 corners that we had tested (95 small starts and 86 random ones) repeat every second lap. (Four equal corners cannot close: the shifts add up to 0, but 2 modulo 4 is needed.) Not posted.
3. **The double spiral's corner in my laboratory (tested):** O and J alternate, 48 good passes. J's slanted wall (98 turns, step (-9,1)) leaves striped ground (class x+9y mod 20 in {1,4,7,10,13,15,16,17}); in it the ant falls into a 12-step highway (RLRLRRRRLLLL, step (2,2)) in 99 % of all tries, so nothing can walk through it.
4. **New inner corners without stripes (exact):** leaving J's path after the trail of O gives straight walls at once: 11 different ones with up to 2 loans (`second.py`, `lap2.pkl`), hundreds in the channel (5,7).
5. **A straight wall crosses the trails of c4 and of O** in the narrowest channel (5,4), in 90 ways each (KA = 6). The wall climbs 11 to 31 rows while crossing.
6. **WRONG as first noted (found 27 December, 22:05):** "three laps inside one another, 362 combinations" (`lap3.py`, `three.pkl`). My function for what a lap leaves behind (`sols.trail`) forgot the squares of the old trail that the lap never touches, so the rests were 2 to 7 squares too small. All searches for third laps before 22:05 used wrong rests. Correct results: section "Night".
7. **Emitters (complete in channel (5,4)):** 448 defects of the top wall on white ground (`wdef.py`, `wd54.pkl`). Units: 98 turns, step (-9,1), 8 squares left; 30 turns, step (-1,5), 4 squares left: a **steep wall**, with which a lap can climb as high as it likes.
8. Nothing found, complete searches: corners on white ground in channels up to (8,9) and with up to 8 loans; the common corner's trail (width 10, repeats every second lap) by a wall going west with up to 4 loans; blind search on the card: 13 billion patches with two laps at one corner, 18 billion behind the trail of c4.

9. **Small double spirals (proved, folder `small/`):** 5,592, then 4,496, then 2,627 and with the best starting moment **2,560 black squares** (`double_small.txt`, box 134 x 146), instead of 8,318. Crossing as in 404RubberDuck's spiral (113 turns for the lap that goes inside, 227 for the other), but with ONE copy of the slanted wall before it instead of eleven; compact inner corners (`inner.py`, `heads23.py`: 243 turns behind c4, found with KA = 8); wall lengths from exact equations (`solve2.py`, 971 solutions). For short corners width + height is 3 modulo 4, for O and its relatives 1 modulo 4; a double spiral closes only with an odd number of long corners (all combinations of these parts tried). Draft of a post: `post/double.md`, made and tested by `post/make_double.py`.
10. **Swap by the steep wall:** complete searches without a find: steep wall against a wall going west in channels (4,6) to (8,9), two parallel walls in (5,6) to (7,8), leaving the known crossing with up to 4 loans. (`swap.py`, `swap2.py`, `xleave.py`, `queue1.sh`.)

## Night of 27 December: what holds and what is missing

**Tools (all compared with independent programs)**
- `lap.cpp`: one lap through a strip; bit masks, equal situations merged, many threads.  Same answers as the old program on 1,358 random strips (5,432 alignments) and 448 defects.
- `joint.cpp`: lap 2 together with the set of ALL third laps alive behind it (situations numbered, sets numbered).  Every pair found was confirmed by the plain rule and by `lap`.
- `two.cpp`: two free laps of one cycle.  Finds lap A's way through the known crossing by itself (0 wrong readings of 1,619).
- `lapf.cpp` / `near3.py`: a lap close behind two fixed laps.  `collide.cpp` / `mutate.py`: the real ant on the crossing with random disturbances (4.9 million trials: 860,000 fall back into the known motion, no new one).
- Channel shape: SHORT memory and MANY open readings, (5,7), is the right one; long memory with few open readings, used before, finds nothing.

**Laws**
- Counting law (one line proof): the visits to a class of squares alternate R, L, R, ..., so along a lap R - L = (squares left) - (squares before); between two equal places of a wall this is 0 modulo 4.  Checked on 724 crossings.
- Type law (observed in all catalogues, not proved): (column + row) modulo 4 at the beginning of a copy of V does not change along walls, slanted and steep pieces; after crossing a strip it depends only on the strip, not on how the lap arrived; a lap inside another one always differs from it by 2.  This explains why a double spiral needs an odd number of long corners.

**Results**
- Three laps at an ordinary corner: **exact**, parity checked.  Behind c4 and behind O: compact second lap from the north wall (shortest 165 turns) with a third lap going west behind it (108 pairs, `tri/C2.pkl`); two laps going west one after the other (320 pairs, `tri/jr_cmp_0_west57_54.pkl.xz`).  With both laps in (5,4): none for all 266 corners, complete.
- Assembly program `tri/build.py`: places all parts exactly and closes the walls.  With a place where laps 1 and 2 change with lap 3 inside it would need: long corner at the upper right, long corner between the two crossings, 1 or 3 slanted pieces of lap C, lap 3 free to choose c4 or O.
- **NOT solved: laps 1 and 2 change places with lap 3 inside.**  At 22:50 I had noted this as solved (`jx_30_303_*.pkl`).  That was a PARITY ERROR: in the files of the crossing the squares with odd column + row are entered vertically, my third laps used the even ones.  One ant cannot do both.  All statements about lap 3 at the crossing before 23:40 (finds and failures) are void.
- Right parity (crossing moved down by one row, `SH = 111` in `cross_a.py`): the strip of the crossing cannot be crossed in (5,4), (6,5), (5,7), (7,7), (6,7), (5,9) even if lap A varies its path in (5,7) (complete, except 88 and 54 situations cut short in the last two); lap 3 dies on the squares left by lap B's knot (diagonals 5 to 20), which lap A cannot change.  All 58 climbs: none.
- Straight through an undisturbed corner c4 or O: none in (5,6), complete (584 cases).
- Two straight walls at a right angle, both free, (4, 5+7): 5 of 8 cases complete, none.

- `queue16.sh` (every kind of approach, steep, slanted, straight, for a swap; memory 4, and 5 for the slanted wall; 5+7 open readings): 68 cases, no find, but EVERY case ran into its time limit of 5 or 10 minutes.  Nothing is excluded.

**Credits.** 404RubberDuck is Benjamin Gundersen; these notes sometimes write as if they were two people.  blueprint202609 published six more double spirals, one with 5,929 squares, and a joint search for three laps that found none (27 December, 11:01 UTC, `multi-spirals/` in `langton-ant-19`), before our 2,560 squares.

## Older plan (before the night)

Order of the laps (1,2,3). Swap laps 1 and 2 on one side (known crossing, lap 3 inside), swap laps 2 and 3 on another side (known crossing, lap 1 passes outside on a straight wall, far enough away). Together this is a 3-cycle. Needed: (a) a third lap behind the compact second laps at the ordinary corners (`small/t2list.py`, `queue2.sh` running), (b) a wall going west that crosses everything the swap of laps 1 and 2 leaves behind (now narrow, because only one copy of the slanted wall is left), (c) wall lengths and closing modulo 4 as in `small/solve2.py`.

## Bookkeeping of distances

Corner number z of lap k lies on the diagonal d = (column of its right wall) - (row of its top wall). Going west across the trail of an outer lap needs a larger d than the outer corner. Over the four corners of a closed lap the d add up to about 0, so parallel laps cannot do this at every corner; a **swap** has to give the distance back.

## What is missing for the triple spiral

A **swap**: one lap has to climb through the walls of the others. Plan: lap 3 uses the steep wall (30 turns, step (-1,5)) to climb through the west walls of laps 2 and 1 and becomes the outermost lap. This is a 3-cycle (1,2,3) -> (3,1,2), so a single closed path with three rounds. Needed:
- X: steep wall crosses a wall going west (two laps solved together, n = 2, all relative positions);
- the walls of laps 1 and 2 must cross the trails that the climbing lap leaves above them (width about 6 diagonals per unit of the steep wall);
- then the assembly: wall lengths modulo 4, board from the path (as in `ring1.py`), real ant, certificate (blocks of 6 laps).

## Tools

`lab.py` walls and phases; `patch.py`, `patch.cl`, `patchgpu.cpp`, `prob.py`, `hits.py` random patches on the card (control: ordinary corners, 1 in 5e7); `wave.cpp` settled motion with loans; `sols.py` independent check of every solution; `channel.py`, `laps.py`, `west.py`, `dwest.py`, `multi.py` (many trails that differ only on the left), `level2.py`, `quick.py` (yes/no), `endings.py`, `lap3.py`. On the rented machine in `/hy-tmp/ant2/triple`; `stopmine.sh` stops only these programs.
