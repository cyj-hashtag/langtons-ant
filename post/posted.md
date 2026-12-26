### A black line that the ant sweeps for ever, if one end gets one extra square per cycle

Hello everyone,

This is about [a second highway](https://nasqret.github.io/langton/#open-second) and [something else](https://nasqret.github.io/langton/#open-third). It settles neither question, but it comes close to a second highway in a way I haven't seen described. Has anybody met it before?

**The motion.** The ant runs along a solid black line and back, twice per cycle. After these four runs the line is whole again, four rows further on. Only its two ends leave a trail.

* **One end needs nothing.** The plain tip of the line, on white ground, turns the ant round correctly in every cycle.
* **The other end needs one black square per cycle.** Put the ant on (0, 0), facing north. For an odd L ≥ 5, make these squares black: (2−L, −1) to (1, −1), (−L, −1), (0, 0), (1, 0), and the endless column (1−L, 4k) for k = 0, 1, 2, …

The ant then repeats a cycle of 16L + 32 steps for ever and moves four rows north each time. Here is L = 5, which is eight squares and the column (`o`), at steps 0, 112 and 224. `A` is the ant:

```
..o.......   ..o.......   ..o.......
..........   ..........   ..........
..........   ..........   ..........
..........   ..........   ..........
..o.......   ..o.......   ..o...A#..
..........   ..........   .#.#####..
..........   ..........   #.....#...
..........   ..........   ###.#.#...
..o.......   ..o...A#..   ..###..#..
..........   .#.#####..   ...#...#..
..........   #.....#...   ###...#...
..........   ###.#.#...   ###.#.#...
..o...A#..   ..###..#..   ..###..#..
.#.#####..   ...#...#..   ...#...#..
..........   .##.......   .##.......
```

I checked every odd L from 5 to 101 exactly, with two separate programs. With only n squares in the column, the ant makes exactly n cycles and then builds the usual highway (all n from 0 to 100, for L = 5 to 21).

**The question.** Is there an end that needs no extra squares? With a line of constant length, that would be a second highway. With a line that gets longer every cycle, it would be neither a highway nor a spiral.

I have looked for one and found none:

* **Systematic:** every end that stays in place, repeats after one cycle and shows the ant at most 34 squares of unknown colour per cycle, in a window 29 columns wide and up to 10 rows ahead of the line.
* **Random:** more than 200 billion trials. The longest lasted 18 cycles.

Nobody else has checked these searches, and they don't prove that no such end exists.

**Earlier work I know of.** [Hao Ke](https://github.com/kehao95/langtons-ant-core) and [Joshua Kersh](https://github.com/joshkersh2000-wq/Solid-bars-langtons-ant) describe runs along a solid line, and Kersh proved that every solid line leads to the highway if the ant starts on it. Tim McNamara's [RLRLLL ant](https://nasqret.github.io/langton/#proved-sweeper) sweeps columns for ever from a finite start. Other references are very welcome.

<details><summary>Check it yourself (Python, no libraries)</summary>

```python
# white: turn right, black: turn left, flip, step
def check(L, cycles=8, column=40):
    black = {(x, -1) for x in range(2 - L, 2)} | {(-L, -1), (0, 0), (1, 0)} | {(1 - L, 4 * k) for k in range(column)}
    x = y = h = lowest = 0
    pictures = []
    for c in range(cycles):
        assert (x, y, h) == (0, 4 * c, 0)              # same place and heading, 4 rows further north per cycle
        pictures.append({(a, b - 4 * c) for a, b in black})
        for _ in range(16 * L + 32):
            lowest = min(lowest, y - 4 * c)            # lowest row that any cycle reads
            if (x, y) in black: black.remove((x, y)); h = (h - 1) % 4
            else: black.add((x, y)); h = (h + 1) % 4
            x += (0, 1, 0, -1)[h]; y += (1, 0, -1, 0)[h]
    # from the second cycle on, all rows that are ever read again show the same picture, so the cycle repeats for ever
    seen = [{q for q in p if lowest <= q[1] < 4 * (column - cycles)} for p in pictures]
    assert all(p == seen[1] for p in seen[2:])

for L in range(5, 102, 2): check(L)
print("ok")
```

</details>

*I directed this work. Claude (Anthropic) ran the searches, wrote the programs and wrote this text.*

