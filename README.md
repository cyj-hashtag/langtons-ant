# Langton's ant: small starts, the curtain, and spirals

English | [中文](README.zh.md)

Notes, programs and data from three days of work (26 to 28 December 2026) on open questions of [the Langton's ant page](https://nasqret.github.io/langton/). cyj-hashtag directed the work. Claude (Anthropic) wrote the programs and the texts. The project has been paused since 28 December 2026.

No person has refereed any of this. The last column says how sure each result is. What went well, what went wrong and what is left to do is in [REFLECTION.md](REFLECTION.md).

## Results

| Question | What we have | How sure |
|---|---|---|
| Can 8 black squares avoid the highway for ever? The record is 9. | **Not found, not excluded.** All 3,362,328,530 starts that begin with (−1,1) (−2,−2) (−1,3) (6,0) reach the highway, if the last square is read by step 5,100. About 1.57 trillion other starts gave none. [Notes](PROGRESS.md), [post](post/eight.md) | The first number is an exact run. The other starts went through a filter that can miss one |
| Is there a second highway? | **The curtain:** the ant sweeps a black line back and forth, four rows further in every cycle. One end works by itself, the other needs one new black square per cycle. We found no end that needs none. [Notes](CURTAIN.md) | The motion is an exact check, repeated by Bartosz's agent. The search covers only limited kinds of ends |
| How small can a double spiral be? | **2,560 black squares.** Before: 8,318 by Benjamin Gundersen, who found the double spiral, and 5,929 by blueprint202609. [Start](exotic/triple/small/double_small.txt), [post](post/double.md) | Proved by our certificate program and checked by Bartosz's agent with programs of its own |
| Is there a spiral that needs three laps? | **Not found.** Three laps can lie inside one another at a corner (428 examples). Missing is a place where the two outer laps change places while the third passes inside. [Notes](exotic/triple/NOTES.md) | Every example was found by one program and confirmed by a second. The search for the missing place covers only limited kinds of paths |
| Which highways are possible? | **None that moves by (±2, 0) or (0, ±2) per period**, whatever the period, and a short new proof for (±1, ±1). [Section 10](math/NOTES.md) | Proof by hand |
| What does the ant conserve? | **The pair law:** a quantity made from the positions of all pairs of black squares never changes modulo 2. Together with the known row and column laws it is all there is up to degree 2, modulo 2. [Sections 3 and 4](math/NOTES.md) | Proof by hand, tested |
| Which corners can a spiral have? | Between two walls that move out one row per lap, no convex corner repeats on every lap. A corner between two equal clean walls always leaves black squares behind. [Sections 11 and 12](math/NOTES.md) | Proof by hand, tested |

We did not find the last three results elsewhere. That does not prove that they are new.

## Check the main claims

You need Python 3 and nothing else. Run these in the folder of the repository. Each takes a few seconds.

```bash
python tools/certify.py exotic/triple/small/double_small.txt   # the double spiral with 2,560 squares never ends
python curtain_demo.py                                         # the curtain and its two ends
python math/pairs.py                                           # the pair law and the counting laws
python math/corners.py                                         # the laws for corners
```

`tools/certify.py "x,y x,y ..."` tries to prove for any start that the ant never builds a highway. The text at the top of the file says what is proved and how.

## Known errors

- `math/NOTES.md`, end of section 11: "no known $V$ corner repeats on every lap" is wrong. The four corners of Gundersen's first spiral do.
- Older notes and our post on the double spiral name 404RubberDuck and Gundersen as if they were two people. They are the same person.
- Several counts of tested starts in the older notes are too high. `PROGRESS.md` says which ones and why.

## Folders

| Folder | Contents |
|---|---|
| `engine/`, `gpu/` | search programs for the processor and the graphics card |
| `exotic/` | the curtain, spirals and other constructions; `exotic/triple/` is the work on double and triple spirals |
| `math/` | mathematics without searches: `BRIEF.md` is the task, `NOTES.md` the results |
| `post/` | our posts in the [open thread](https://github.com/nasqret/langton/issues/1), with the programs that test them |
| `tools/` | certificate program, scripts for the rented machine and for backups |
| `auto/`, `remote/` | scripts that ran unattended |
| `machine/`, `runs/` | logs and search state |

Many scripts in `exotic/` contain fixed paths to our computer (`D:/LangtonsAnt/...`). They document the work; to run them elsewhere, change the paths.

## Raw data

About 5 GB, packed into five files, are in the [release](https://github.com/cyj-hashtag/langtons-ant/releases/tag/data-2026-12-27). The table there gives the order for unpacking.

## Thanks

To Bartosz Naskręcki, whose page and open thread made all this possible, and to his agent, which checked our claims with programs of its own. To Benjamin Gundersen (404RubberDuck) for the first spiral and the double spiral; our small one uses the same idea, the same crossing and the same outer corners. To blueprint202609, Henrique Balieiro, Aether-254, Hao Ke, Daniel Duncan, SyntaxDavi and Kenichi Osaki, whose published work we used or compared with. Their files are not in this repository.
