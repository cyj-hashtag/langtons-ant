# Langton's ant: search for an 8-square start without a highway
State of 26 December 2026, 21:30 (KST). Record: 9 squares (three known starts). **No 8-square start found yet.**

## Third session (rented RTX 5070, from 19:10 KST on 26 December)
**Machine**: `tools/r.sh "command"` runs a command there, `tools/up.sh dir files` copies files (key login, no password). Everything is in `/hy-tmp/ant` (lost when the rental ends; result lines are copied to `runs/remote_*`).
**Running now**: `evolve.py 10` (log `runs/evolve.log`, state `runs/evolve.json`; `touch evolve.stop` ends it after the current round; starting it again continues). It is the last line of a queue: `gqueue.sh` works through `queue.txt` (`runs/queue.log`, `runs/queue.pos`); `ins.txt` + `python3 ins.py` inserts lines, `q_new.txt` + `requeue.sh` replaces the waiting lines. Never put a script's own name in a `pkill -f` one-liner: it kills its own shell.
**Laptop**: `python auto/rwatch.py 16` fetches results, runs every candidate 200,000 steps, proves survivors (`auto/FOUND.txt`; only "8 squares PROVED" matters, the 9-square lines are control runs), status in `auto/RSTATUS.txt`, log `auto/rlog.txt`. It ends if a start is proved or the rented machine goes idle.

**Finished without an 8-square start**
- 6 squares met by step 1,000 (about 2.9e11 boards): all clean cores + 1-2 squares; the last square at 1,001-1,200: 40% done (`c7`), poor yield.
- 5 squares to step 1,500 (3e10): 1.18 million clean and 245 million loose cores scored, best 1,000 completed. 4 squares to 1,800-2,200: all clean cores scored with 3 squares, best completed.
- Every 8-square board that begins with (-2,1)(3,4)(4,4)(5,5) (start of all three 9s), squares met by step 4,000.
- Beginnings (first 5, 6, 7 squares) of all 95 known starts, completed to 8 squares within about 4,000 steps; the first 4 squares with gaps up to 700.
- 9-square completions of 241 super-cores: only the known 9a, no new 9.

**What was learned**
- The right score is the TIDY chain (field F): corners in a row that are a known word, or regular with a gap of at most 200. Real spirals have F >= 20, nothing lies between 13 and 20. Loose chains (field L) mostly cross the chaotic middle and never heal.
- Yield is concentrated: random cores give 4,000 times fewer long chains than the best ranked ones. Rank with 1-2 extra squares, complete only the best.
- Good boards share their first 3-4 squares. Searching everything behind good beginnings is the most productive method (`pf.sh`, `evolve.py`).
- One more repair square is worth a factor of about 50 per core, so 7-square cores + 1 from a blind scan are not worth it.
- Most spirals die at the 8th corner, when the second lap crosses an unusual corner of the first.
- Stop limits: first wall 500-1000 steps after the last square, 400-500 after an irregular corner, 1200 after a corner-like one.
- Controls (`tools/mkctl.py`, `tools/ctl2.sh`): from the first n-2 squares and without their own words, the closure recovers 3/3 nines, 19/19 tens, all of 11.11 and 11.13. In Git Bash set MSYS_NO_PATHCONV=1 before LIBF=/..., otherwise the library is empty.

**Survival table** (`python3 dist.py 10` on the machine; distinct 8-square spirals with at least n tidy corners), 21:30 KST: 6: 1021, 7: 135, 8: 27, 9: 4, 10: 2.

**Best near misses (all highways)**
- (-2,1)(3,4)(4,4)(5,5)(1,7)(0,9)(5,9)(2,11): 10 tidy corners, almost the word sequence of the proved start 9c.
- (1,-3)(-5,-4)(5,2)(6,1)(1,-6)(7,-2)(-5,-1)(-11,-8): 10 tidy corners.
- (-1,1)(5,-3)(3,5)(-5,-7)(9,-3)(-4,8)(-8,8)(11,-6): 9 tidy corners, starts at step 1,223 around a tiny blob.
- (-2,1)(3,4)(4,4)(5,5)(4,7)(5,9)(2,10)(11,15): 21 loose corners, highway from 19,915.
- 7 squares: (2,0)(-2,1)(2,-3)(3,5)(10,11)(4,-12)(13,3): highway only from 34,013.

**Programs**: `gpu/ant6.cl` + `gant6.h` (32-row boards, tall ones with 64 rows; exact against older versions, `cmp6`, `cmp7`), `gfull6.cpp` (enumeration; env NOGROW, LOOSE, REG, KEEP, MC0, GF0; optional prefix file), `gclose6.cpp` (closure and scores; env GF GA GR GTE HMAX SFAST SL SCORE CHUNK). The kernel file and the programs must be built together (HOSTABI check).

### Exotic constructions (night of 26 to 27 December) - full notes in EXOTIC.md
- Proved: row and column law (S_y mod 4 changes by 2 exactly when the ant crosses the row). Already known: Daniel Duncan, Nov 2026 (see EXOTIC.md section 1). Earlier work close to the curtain: CURTAIN.md section 8. Gives lower bounds per walk and rules out the octagon spiral of the common 20-step wall.
- Single-corner scan (repaired: gpu/cornergpu3.cpp): only the known 32-step wall has corners that work for ever (33 in 1.2e9); 35 other pairs of left walls and 9 pairs of right walls: none.
- General detector (kernel leafu, remote/uscan.sh, ustep.sh): all boards with 4 / 5 / 6 squares met by step 2,200 / 1,500 / 1,000 and 1.8e10 boards with 8 squares grown from the best of them: every one ends in a highway.
- New non-spiral structure "curtain": one end perfect, the other end not found.
- The elevator idea fails, see CURTAIN.md (the first reason given here was wrong).
- Machine: queue runs chainB.sh (last general extension, w58), then evolve.py again; stopat.sh stops it at 06:00 machine time = 07:00 KST.
- How others found the 9s (read 27 December): the first by Naskrecki, "a computer search run with Claude Code", method not published; the other two by Balieiro, who kept its first five squares and tried all 3.0e9 ways to add four. His 6e9 nine-square boards of the day before missed it because it begins differently. He also tried 65.7e9 eight-square boards behind 13 known sets of first four squares: none (github.com/henriquebalieiro/langton-ant-10-squares, README and searches/).
- Estimate for 8 squares: 7,746 near misses with 9 squares gave 1 real spiral; 3,013 near misses with 8 gave none. Guess that an 8-square start exists: about 1 in 4.

### Curtain research (27 December, from 01:20 KST) - full notes in CURTAIN.md
- The user asked to pause the 8-square search and use the card for the curtain. `evolve.py` is stopped, its state is kept (`runs/evolve.json`); resume with `rm -f evolve.stop; python3 evolve.py HOURS >> runs/evolve.log 2>&1` through queue.txt.
- FAULT found: cornergpu, curtgpu, stripgpu, strip2gpu, liftgpu stepped the seed by 0x61C88647 = -0x9E3779B9, which cancels the id step, so every batch repeated the previous one. All counts from these programs before 02:00 KST are far too high. Repaired versions: cornergpu3, curtgpu3/4, strip3gpu, liftgpu3, cornerfree3-5 (seed and seed2 random per batch). Enumerations (gfull, gclose, uscan, evolve) and ringgpu are not affected.
- Exact: the plain tip is a perfect end; the end "##.#" with one black square per 4 rows is a perfect second end (curtain_demo.py).
- Not found: a second end that needs nothing.
- Running on the machine: night.sh (random curtains, mark-making corners; logs runs/n3), then night2.sh (deep systematic search, runs/n3/deep.log, hits in runs/maker_hits.txt). Watcher on the laptop: `python auto/cwatch.py 12`, state in auto/CSTATUS.txt.

## First and second session: continue / check (older programs)
- `auto/STATUS.txt` current state, `auto/log.txt` history, `auto/FOUND.txt` exists only if a start has been *proved*.
- Running now: the complete 6-square scan, `python auto\scan6.py 12` (state in `auto/state6.json`). Its GPU half is `gpu\gnuc.exe` (output `runs/gn6.out`); if the computer restarts, the GPU half must be started again by hand.
- `auto\search.py` was the earlier, prefix-guided search (stopped after 1.9 h, nothing found).
- Prove any start: `python tools\certify.py "x,y x,y ..."` (ant at (0,0) facing north).

## What is established (by my programs, not refereed)
- All 1.26e10 boards with 5 squares met by step 1200 were enumerated. With the dictionary of known corners, only ONE 5-square nucleus closes a lap within 8 squares:
  (-2,1)(3,4)(4,4)(5,5)(4,7), the one behind all three 9s. All ways to add 3 squares within 2,500 steps (41.5 million): no spiral.
- Late nuclei are useless: quality peaks for nuclei formed at steps 1050-1500 and falls 10-20 fold after 1650.
- Quality is inherited from the first 3-4 squares: 247 triples out of millions hold all good nuclei of the first scan.
- Best 8-square near misses (all end on the highway), each a different family:
  (-2,1)(3,4)(4,4)(5,5)(4,7)(5,9)(2,10)(5,17)  highway from 18,228, 12 consecutive corners
  (2,1)(-2,1)(3,6)(8,2)(10,-1)(2,10)(13,3)(14,12)  from 12,166, 11 corners, new family
  (-1,1)(-3,2)(-7,-5)(5,0)(-6,7)(0,-9)(-9,11)(10,-10)  11 corners, new family
  (1,-2)(2,0)(3,3)(0,4)(1,5)(4,9)(9,9)(5,11)  11 corners, new family
  (1,1)(3,-1)(-5,-3)(3,4)(10,7)+3  hundreds with 9 corners; blob has a notch in the west side, probably hopeless

## Method
- Walls are runs of the 32-turn word V. A corner is "spiral-like" if the wall is left at phase 5,6,15 (or 22->29) and entered at 2,8,17,18,24,27,29; chaotic corners enter at 19.
- nucleus = board whose walk makes one spiral-like corner. Growth: each extra square must bring at least one more consecutive corner.
- engine/hunt11.cpp (CPU: enumeration, blind clusters of 1-2 squares, templates for 2-4 squares in one corner), gpu/gdp2.cpp + gpu/ant.cl (OpenCL, same rules).
- runs/templates_big.txt: 12,965 corner words, most of them harvested from near misses. All programs refind the known 9s in about a second.
- A strict chain (known corner words only) of 5 or more was always a true spiral in the control family.

## Ideas not done
- Rent a GPU: gpu/gdp2.cpp needs only OpenCL; clmin.h already has a Linux branch, but it has never been built or run there.
- Re-harvest corner words from new near misses (engine/harvest.cpp) and rerun all nuclei with TSKIP=1.
- Rank families by how rectangular the blob is when the first lap closes.

## Second session (from 18:44)
- The prefix-guided search (1,107 triples, 965 quads, all 5-square boards up to step 1,500) found 65 families with >= 8 corners at 8 squares, 13 with >= 10, none locks in.
- Full-life search: all 76,817 elite 7-square boards, every possible 8th square up to step 60,000 (25 million boards): none.
- No filter, clean 5-square nuclei (195,339) + every group of 3 squares within 120 steps: none.
- Forcing proper corners at the failing spot of 38,230 near misses: none can be completed with up to 4 more squares, except the known 9s' family. A defect in a finished wall costs 3-4 squares, so lock-in must come for free when the lap closes.
- "Clean" = corner word known from a proved spiral. Only two super-nuclei are known (the 9s' with 5 squares, the 10s' with 6-7). Prefix-guided search skips rare good prefixes, hence the complete scan: all boards with 6 squares met by step 1,000 (about 1.6e11), clean nuclei only (about 5 million expected), each with every single square and every pair within 250 steps.
- runs/templates_huge.txt: 47,589 corner words (natural ones included), not yet used on all 5-square nuclei.
- Next if the scan finds nothing: 6 squares up to step 1,200 (4.4e11 boards), then 7 squares up to step 1,000 (5e12). These need a rented GPU.

## Post in the open thread (27 December)

- Posted 26 December 2026, 18:56 UTC, from cyj-hashtag, after the user's yes: https://github.com/nasqret/langton/issues/1#issuecomment-8100774038 . It asks whether anybody knows the curtain and whether an end without extra squares exists.
- Text: `post/comment.md`. Tests: `post/test_post.py` (runs the code block exactly as posted, with controls), `post/verify.cpp` and `post/finite.cpp` (second program: L = 5..101; 909 finite starts), `post/more.sh` (search depths 3, 4, 9, 10).
- Any reply in the thread needs a new yes from the user.

## Backup (27 December)

- Private repository https://github.com/cyj-hashtag/langtons-ant , made at the user's request. Raw lists: two archives in the release `data-2026-12-27`, with copies in `backup/`.
- Later backups: `bash tools/fetch.sh` (small files of the rented machine to `machine/`), then `bash tools/backup.sh "message"` (checks for private details, commits, pushes). Making it public needs a yes from the user.
- Address and key path of the rented machine are only in `tools/machine.sh`, which is not in the repository.

## State on 27 December, 11:00 KST

- Bartosz's agent confirmed the curtain with programs of its own (L = 5..101, 72 finite starts); it is on the page as #proved-line. A separate program of theirs also finds no end without extra squares (34 squares, 29 columns, 10 rows). They asked where we cut the line: answer `post/reply1.md`, posted after the user's yes: https://github.com/nasqret/langton/issues/1#issuecomment-8109217338 . We asked back whether their four visits are two cycles.
- Deep search so far: none in place with 37+14 unknown squares (reach 5-8) or 34+14 (reach 5-10), none moving outwards 2 or 4 columns with 34+14 (reach 5-8). Unknown part 17 columns wide. Expected finds rise only by about 0.004 from 34 to 37 squares, so going deeper is nearly exhausted.
- Running: night2.sh (37+14, reach 9 and 10), then `remote/night3.sh` (outward steps 6-14, log runs/n3/deep3.log); on the CPU `remote/words2.sh` (all outward steps, two- and three-cycle ends, /hy-tmp/ant2/words2.txt). Watcher: `python auto/cwatch.py 14`.

## Eight squares behind the start of 9d-9g (27 December)

- New nines 9d-9g (Naskrecki, 26 December 20:40 UTC) begin with (-1,1)(-2,-2)(-1,3)(6,0). Our closure finds all four from their first six squares.
- 8 squares behind those four: all 329,313,806 starts by step 2,000 reach the highway for certain (`post/all8.cpp`); filter only: 3,362,328,530 by step 5,100, and 13,129,167,641 behind the first three squares by step 1,700, none.
- FAULT in counts: the card programs use a 64x64 board that wraps round, so their totals for late squares include walks that left the box (1.41e10 instead of 3.36e9 at step 5,100). Starts inside the box are all covered: counts equal to the second program up to step 1,500. Older totals for late squares (w46-w68, evolve, pf) are therefore too high.
- Posted, as the user allowed for 8-square work that helps: https://github.com/nasqret/langton/issues/1#issuecomment-8109840317 . Numbers: `post/eight_*.txt`, text built by `post/make8.py`.
- Running on the CPU after words2.sh: `remote/countu.sh` settles all 3.36e9 starts by step 5,100 (`/hy-tmp/ant2/postcheck/settle5100.txt`, about an hour).
- Bartosz's agent (27 December, 02:07 UTC): their search covers one cycle, same limits as ours, no end either; suggests ends that repeat after two cycles. Our words2.sh does that: none with up to 35 squares, reach 9, 10, 12. Not answered yet, needs the user's yes.

## New 8-square hunt (27 December, from 12:30 KST; the user chose 8 squares over the curtain)

- Curtain run on the card is paused (makergpu2 and night2.sh/night3.sh are stopped with SIGSTOP or waiting; `pkill -CONT -x makergpu2` continues). words2.sh finished: no end that repeats after two or three cycles with up to 35 squares.
- All 100 known starts with up to 14 squares belong to six families (first three squares). Improvement is not steady: 9b and 9e show nothing until the last square.
- What predicts a good beginning: number of random completions with CLEAN corners (leaving and entering phases). With 5 squares, 6 of 8 known beginnings are in the top 0.7% of random ones (9d is not). Loose chains mislead: the best beginnings by that score gave no near miss. The dictionary score (tidy) is circular, it knows the corners of the known spirals.
- `hunt8.py` on the machine: stage1 (CLEAN=1) -> grow -> gclose6 -> first five squares of everything with 5 tidy corners. Starts that cannot get a second clean corner gave nothing in 3e9 completions, so they are dropped. Log `runs/hunt8.log`, state `runs/hunt8_800.json`, finds `runs/hunt8_found.txt`, near misses `runs/hunt8_near.txt`; stop with `touch hunt8.stop`. Pool 1: fifth square by step 800 (400 parts, about 2.5 h); pool 2: 800 to 1100.
- Watcher on the laptop: `python auto/hwatch.py 14`, state `auto/HSTATUS.txt`. It also reports the exact run behind 9d (settle5100). When that ends, post the result as announced in the thread (https://github.com/nasqret/langton/issues/1#issuecomment-8110496067).
- DONE 27 December, 13:00 KST: exact run behind 9d, all 3,362,328,530 starts by step 5,100 reach the highway (5,150 s, slowest 354,265). Posted: https://github.com/nasqret/langton/issues/1#issuecomment-8111445930

## Mathematics session (27 December)

- The user wants results by mathematics, without searches, from a separate session. Its folder is `math/` (`BRIEF.md`, `NOTES.md`, `ant.py`); this session does not edit there. Project rules for all sessions: `CLAUDE.md`.
- Backup of 27 December, 13:30 KST: repository plus a third archive `machine-new-2026-12-27b.tar.xz` in the release.

## Evening of 27 December

- **Hunt.** Pool 1 finished at 14:34 KST: 400 parts, 2.49e11 starts, no find, at most 7 tidy corners. Pool 2 finished at 19:34 KST: 1,200 parts, 4.84e11 starts, no find, best 10 tidy corners. Pool 3 has started by itself (`remote/hunt_next2.sh`: fifth square read between step 1,100 and 1,400, 2,600 parts, about 10 hours; 2 of the 10 known beginnings lie there, 5 in pool 1, 3 in pool 2).
- **Better score for near misses**, from `math/NOTES.md`, section 9: at a real spiral every corner makes one A and one B record event per lap, each one square further. `exotic/records/rchain.py` counts regular corners in a row. Known starts (15 tried, 9 to 13 squares): unbroken from about step 1,600 to 3,500 on. Of 15,785 near misses 233 have at least 8 in a row; the best has 16 (four laps), from step 2,255 to 6,546: (2,0)(3,3)(-2,1)(5,-3)(2,7)(10,5)(9,1)(11,4), highway from step 11,710. It breaks at a notch in one corner that never becomes periodic (`exotic/records/nearpic.py`). Deleting the black squares outside does not help (4 tried).
- `remote/follow.py`: every completion of a given beginning. Six beginnings with long regular chains that the tidy score had passed over: 3.0e8 starts, none. Deeper pass over all 126 beginnings with at least 5 regular corners (squares up to 5,000 steps apart, by step 11,000): 3.64e10 starts, none (log `runs/deep.log`).
- **Double spiral of 404RubberDuck** (27 December, 07:13 UTC, https://github.com/nasqret/langton/issues/1#issuecomment-8114601453 , 8,318 squares, walls move out 2 squares per TWO laps, the laps change places at every corner). Checked in `exotic/double/`: own simulation gives their numbers; `prove.py` (tools/certify.py on blocks of four laps) proves it independently of their Lean files: from step 156,720 on, blocks of 54,960 steps that grow by 1,024 and move out by 4, so R/sqrt(t) -> 1/sqrt(32). It refutes conjectures A and B of blueprint202609. At each corner exactly one A and one B event per pair of laps: the least that Corollary 11 of the mathematics session allows. No use for 8 squares (corner words of 1,600 letters).
- **Mathematics session, second report** (sections 9 to 12). I read the proofs of Theorems 9, 10, 15 and Corollary 11 and found no gap. Own test, written from the statement: `exotic/records/test_theorem9.py` and a larger run, 164,065 record events, no exception. New: no highway drifts by (2,0). Not posted.
- Posted, after the user's yes: https://github.com/nasqret/langton/issues/1#issuecomment-8115690528 (confirmation of the double spiral, text `post/reply3.md`).

## Triple spiral (27 December, from 17:20 KST; the user asked for it) - full notes in `exotic/triple/NOTES.md`

- New method: a settled lap reads its own path, shifted by (2,2). So corners and crossings can be computed and searched completely in narrow channels instead of waiting for luck (`exotic/triple/wave.cpp`).
- **CORRECTION:** the "first spiral that repeats on every lap" (661 squares, `ring1.py`) is not new. It is Gundersen's first spiral (741 squares) with shorter walls, with the same four corners (`exotic/triple/first741.py`). The claim was not posted. The mathematics session still believes that no known V corner repeats on every lap (`math/NOTES.md`, section 11): tell it.
- **CORRECTED (22:05 KST):** the 362 combinations of three nested laps in `lap3.py` were wrong (rests of the second lap were missing squares). Correct ones exist: 108 with a compact second lap, 320 with two laps going west, parity checked (`exotic/triple/tri/`).
- **Small double spiral (proved): 2,560 black squares instead of 8,318** (`exotic/triple/small/double_small.txt`, 27 December, 21:10 KST). Posted on 28 December, 00:38 KST, after the user's yes: https://github.com/nasqret/langton/issues/1#issuecomment-8124010722 (`post/double.md`).
- **Triple, state of 28 December, 00:00 KST:** everything exists except ONE part: a place where laps 1 and 2 change with lap 3 inside. The crossing of 404RubberDuck does not allow a third lap (complete searches in several channels). For half an hour I thought it did; that was a parity error (details in `exotic/triple/NOTES.md`). The assembly program `tri/build.py` is ready. Running over night: `queue16.sh` on the machine (other kinds of crossings, `swaps.py`, `two.cpp`), log `queue16.log`, watcher `exotic/triple/watchq3.sh`.
- In the thread (27 December): Bartosz's agent confirmed the double spiral and asks (08:25 UTC) whether there is a spiral with r = 3, that is our triple spiral, and how few squares a double spiral needs (8,318 to beat). At 11:28 UTC it announced a computer proof that every start with at most four squares reaches the highway.
- 14:51 UTC, To-marigi: every start with at most 6 black squares that fits, ant included, in a 13 x 13 square reaches the highway (965,044,147,810 starts). So a small start with 5 or 6 squares would have to be spread out more widely.

## Pause (28 December, 00:50 KST; the user is short of tokens)

- Everything up to 00:42 KST is in this repository (public since today) and in the release archive `machine-new-2026-12-28.tar.xz`. No program on the laptop waits for results any more.
- Still running on the rented machine, without anybody watching: the 8-square hunt, pool 3 (part 1,192 of 2,600 at 00:38 KST; a find is written to `/hy-tmp/ant/runs/hunt8_found.txt`), and the search for other crossings (`/hy-tmp/ant2/triple/queue16.log`, until about 07:00 KST; a find is a line with a number of solutions above 0 and a file `swaps_*.pkl`). Paused there: `makergpu2`, night2.sh, night3.sh (curtain).
- To resume: read those two places first, then `tools/fetch.sh`. If the rental has ended, only results after 00:42 KST are lost.
- Next for the triple spiral: a swap of laps 1 and 2 that a third lap can pass (parity class of every lap must be the same!), then `exotic/triple/tri/build.py`.
- The mathematics session waits for the user's choice of its next topic.

## 28 December, 14:20 KST

- **Hunt, pool 3 finished** at 06:56 KST: 2,600 parts, 8.42e11 starts, no find, best 9 tidy corners. All three pools together: 1.57e12 starts, no find.
- **Search for other crossings finished** (`queue16.log`): 68 cases, no find, but EVERY case ended at its time limit (5 or 10 minutes), so nothing is excluded.
- The rented machine has been idle since about 07:00 KST. Its last results are on the laptop: `backup/machine-new-2026-12-28b.tar.xz` (checksum compared) and `machine/`. Now also in the release.
- **The double spiral with 2,560 squares is confirmed** by Bartosz's agent with programs of its own (https://github.com/nasqret/langton/issues/1#issuecomment-8124845257 ); not reviewed by a person. Its two questions are answered in the final report.
- `tools/certify.py` proves the posted start from the public files alone (blocks from step 23,972, 16,856 + 1,024k steps, 0.6 s).
- To-marigi published a complete list of slanted walls up to 64 steps per period (30, 48, 56, 62); our steep wall is the one with 30, known as wall Q of SyntaxDavi. Our slanted piece with 98 turns is outside that list.

## The project is paused (28 December 2026)

- The user has ended the rental and the research for now. Nothing is running anywhere, no watcher is active.
- Overview of all results: `README.md` (English) and `README.zh.md` (Chinese). What went well and wrong, and the open ends in order of promise: `REFLECTION.md`. Final report, posted on 28 December at the user's request: https://github.com/nasqret/langton/issues/1#issuecomment-8140531170 (`post/final.md`).
- To go on: read `REFLECTION.md` first. For the searches a machine with a graphics card has to be rented again: fill in `tools/machine.sh` (see `tools/machine.example.sh`), copy the folders `machine/ant` and `machine/ant2` to `/hy-tmp`, and unpack the archives of the release for the large files. Programs have to be compiled again.
- The mathematics session ended with three proposals (`math/NOTES.md`, section 17). None has been started.

