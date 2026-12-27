# Langton's ant: what can we prove with mathematics alone?

Briefing for the mathematics session, 27 December 2026. The searches run elsewhere. Here the goal is theorems, even small ones: a clean lemma with a full proof is worth more than a big conjecture.

**Rule.** On white turn right, on black turn left, flip the square, step forward. $x$ grows to the east, $y$ to the north. A *start* is a board with finitely many black squares, with the ant on $(0,0)$ facing north.

**Where things stand.** The highway conjecture (every start ends on the 104-step highway) is false since 16 December 2026. The smallest known counterexample has 9 black squares and ends in a growing square spiral. Page with all results and open questions: <https://nasqret.github.io/langton/>. A local snapshot is in `../sources/page_2026-12-27/` (`open.json`, `results.json`, `thread.json`): other people's text, for reading only.

## 1. Tools that are already proved

Check each proof yourself before you build on it. `python ant.py` tests 1.1 to 1.4 on examples.

**1.1 Alternation.** Vertical and horizontal steps alternate, so $x+y+\text{heading}\bmod 2$ never changes.

**1.2 Row and column law.** Let $S_y=\sum_{(x,y)\text{ black}}(-1)^x$, and $T_x=\sum_{(x,y)\text{ black}}(-1)^y$. When the ant visits row $y$ it flips two neighbouring squares and leaves. If it turns back, $S_y$ stays the same. If it crosses the row, $S_y$ changes by $\pm2$. So $S_y \bmod 4$ depends only on the side of the row on which the ant is. Same for columns. Proof in `../EXOTIC.md`, section 1. Not ours: D. Duncan classified all such laws on the torus (<https://doi.org/10.5281/zenodo.24489039>), and the parity version is by Ledbetter (see the page).

**1.3 Facts about any highway** with period $P$, drift $(a,b)$ and gain $g$ (new black squares per period), from a finite start:

- $P$ is even and $a\equiv b\equiv P/2 \pmod 2$, because each period has $P/2$ horizontal and $P/2$ vertical steps.
- $g\equiv 0\pmod 4$, because $g$ = (white reads) − (black reads) = (right turns) − (left turns), and the heading comes back.
- If $b\ne0$, every row far ahead is crossed an odd number of times in all. By 1.2 it ends with $S_y\equiv2 \pmod 4$, so with an even number of black squares, at least 2. Hence $g\ge 2|b|$, and in the same way $g\ge 2|a|$.

The known highway has $P=104$, $(a,b)=(\pm2,\pm2)$, $g=12$ and 6 black squares in every far row. The first two facts are known (see `even` and `four` on the page). I have not checked whether the third is.

**1.4 Sizes.** If some start with $n$ squares never builds a highway, so does some start with $m$ squares for every $m\ge n$. Proof: the number of black squares changes by exactly 1 per step, and it is unbounded, because the path is unbounded (Bunimovich and Troubetzkoy) and every crossed row beyond the start holds at least 2 black squares. So the walk passes a board with exactly $m$ black squares, and that board is such a start.

**1.5 Runs along a solid line** and the *curtain*: a line that the ant sweeps for ever, four rows further per cycle, if one end gets one extra square per cycle. See `../CURTAIN.md`. Its period is $16L+32$ for every odd length $L\ge5$, its drift $(0,4)$ and its gain 16.

## 2. Questions where a proof may be within reach

My own ranking, best chances first. It is only an opinion.

1. **More conditions on a second highway** (`open-second`). Continue 1.3. Which $(P,a,b,g)$ are possible? Does the law give more for drifts along an axis, or a lower bound for $P$ in terms of $(a,b)$? Others exclude all periods below 140 by a proof in Lean, and below 162 by unverified programs. Simple conditions would shorten such searches.
2. **Which walls can a spiral have?** (`open-walls`). A wall is a run along a half-plane that is rebuilt every lap, some rows further out. In our tests the 20-step wall (a single black line, moving out 3 rows per lap) only made repeating corners if the ant's parity changed every lap, which 1.1 forbids. Turn this into a theorem: a list of parity conditions for walls that one ant can use lap after lap, and which known walls they exclude.
3. **Can the curtain have an end that needs nothing?** (`open-second`, `open-third`). Is there an invariant or a counting argument on the half-plane beyond a cut? Two programs find no such end up to 34 unknown squares per cycle. A known obstacle: ends that need 1, 2 or 3 squares per cycle all exist, so plain parity of the number of squares can't be the reason.
4. **Shape of spirals** (`open-shapes`, `open-crossing`). blueprint202609 has written arguments and four unproven claims (<https://github.com/blueprint202609/langton-ant-19/tree/main/classification>). Which claims follow from the others together with 1.2?
5. **Lower bounds for the number of squares** (`open-smallest`). By 1.2, a later board tells how many black squares its start needs at least. Is there a bound for *every* spiral, without a computer? By 1.4 the set of possible sizes is $\{n\ge n_0\}$ with $4\le n_0\le9$.
6. **Time inside an $N\times N$ square** (`open-stay`). Known: at least $5(N-8)^3/16$ steps for some starts, at most about $1.781^N$. Any better upper bound would be new. Hard.
7. **How rare are counterexamples in a random box?** (`open-rare`). Hard, but partial statements may be possible.

Proving that no 8-square start exists is not a realistic goal: it would include all starts with 4 to 7 squares, and even 4 is open.

## 3. Rules for this session

- **Mathematics first.** No searches and no brute force. Small computations are fine to test a lemma or to look for a counterexample, if they take less than a minute. Use `ant.py`.
- **Label every statement**: *proved* (full proof written down), *sketch*, *conjecture*, or *tested on examples*. After each proof, attack it: try the empty board, the known highway, the 9-square start and the curtain.
- **Is it new?** Check the page, the thread and the literature before you call anything new, and credit people. We have already "discovered" a law that was known.
- **Files.** Write only in `math/`. Keep `NOTES.md` up to date: results first, then ideas that failed and why. Don't touch the other folders or the rented machine. The search session works there.
- **Nothing goes online** (posts, commits, pushes) without the user's clear yes.
- **The user** studies mathematics (third year) and knows the project. Talk in English, use LaTeX in answers, and explain special terms.

## 4. Reading

- Bunimovich and Troubetzkoy 1992 (unbounded paths); Gajardo, Moreira and Goles 2002, "Complexity of Langton's ant"
- Gajardo, Lutfalla and Rao, "Ants on the highway": <https://arxiv.org/abs/2409.10124>
- Hao Ke's proofs, among them attraction to the highway: <https://github.com/kehao95/langtons-ant-core>
- imfinn on speed and highways: <https://imfinn.github.io/langton-ant/positive-speed/>
- Our own notes: `../EXOTIC.md` (law, walls, corners), `../CURTAIN.md`, `../PROGRESS.md`
