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
