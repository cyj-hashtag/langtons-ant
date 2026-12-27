# Mathematics notes

27 December 2026. Sections 1 to 8: conservation laws. Sections 9 to 12: records, walls and corners. Sections 13 and 14: the free end of the curtain. Then what failed, what is new, and what could come next.

Labels: **proved** = full proof below; **tested** = examples only; **known** = published by others. "Not found" means that I searched (section 16) and did not find it. That is no proof that it is new. Tests: `python pairs.py` (4 seconds), `python compare_ke.py` (section 5.2), `java TorusLaws.java 4 4 2` (section 4) `python corners.py` (3 seconds, sections 9 to 12), `python curtain_end.py` (10 seconds, sections 13 and 14.1) and `java CurtainRows.java 6 10` (section 14).

Notation as in `BRIEF.md`: white, turn right; black, turn left; flip; step. $\chi(x,y)=(-1)^{x+y}$. A highway has period $P$, drift $v=(a,b)$ and gain $g$. Its **trail** $O$ has one square from every class (modulo translation by $v$) of squares that stay black, so $|O|=g$.

## Results at a glance

| | statement | label | new? |
|---|---|---|---|
| 3 | **Pair law**: a conservation law of second order, for every finite board | proved, tested | not found |
| 4 | It is the only new law of degree at most 2 modulo 2 | proved | not found |
| 5.1 | The trail of a highway has $a \bmod 2$ crosswise pairs per period | proved, tested | Ke has the same condition in another form (5.2); this form and proof not found |
| 5.3 | Counting laws; for axis drift with $\lvert b\rvert\le6$: $P\equiv g+2b \pmod 8$ | proved, tested | not found, but close to Ke's clock |
| 5.4 | Axis drift has no clock | proved | extends a result of Aether-254 |
| 5.5 | Numbers of visits modulo 8 | proved, tested | not found |
| 6 | Curtain: what a free second end must leave. No law found here forbids it | proved, tested | not found |
| 7 | How a wall can shift from lap to lap | proved, holds for all 12 walls in Aether-254's table | not found (only their notes on walls checked) |
| 8 | Row and column law as a rule for winding numbers | proved, tested | law known, picture not found |
| 9 | Rules for the record events of $x+y$ on white ground | proved, tested | the beginning is known (Aether-254), the rest not found |
| 10 | **No highway has drift $(\pm2,0)$ or $(0,\pm2)$**; short new proof for $(\pm1,\pm1)$ | proved | not found, only conditions were known |
| 10 | A second end of the curtain that needs nothing makes exactly two record events per cycle, in one of four patterns | proved | not found |
| 11 | **Between two walls that move out one row per lap, no convex corner repeats on every lap** | proved | not found |
| 12 | What a corner leaves in every row and column, modulo 2 | proved, tested | the total modulo 4 is known (Aether-254), this not found |
| 12 | **Two equal clean walls never have a clean corner**, convex or concave | proved, tested | not found |
| 13 | **A row is a line of particles**: each visit moves one particle by one step, or makes or destroys a neighbouring pair | proved, tested | not found |
| 13 | Moment law for walks above a row line | proved, tested | not found, but hardly searched |
| 14.1 | A free end: record events start at least three rows below the top row | proved, last step by a small computation | not found |
| 14.2 | **No free end and no highway with drift $(4,0)$ with few crossings per row line, whatever its height** | exhaustive computation, tested | not found; related work in section 16 |
| 14.2 | The $k$-th line from the top needs at least 1, 2, 3, 6, 11, … crossings. If this never falls back to 4, there is no free end | conjecture | |

## 1. The brief, checked

All proofs in section 1 of the brief are right. Three additions.

- **1.2 needs an ant term.** The start faces north, so the ant stands in the middle of a visit to column 0, and its first step changes $T_0$ by 1. Full statement: put the ant on the middle of the edge it has just crossed. Then $S_y-r_y$ and $T_x-t_x$ never change modulo 4, where $r_y=0$ if the ant is below row $y$, $2$ if above, $(-1)^i$ if it stands in the row between columns $i$ and $i+1$; and $t_x=0$ if it is left of column $x$, $2$ if right, $-(-1)^j$ if it stands in the column between rows $j$ and $j+1$. The bounds 5, 7, 7 in `../EXOTIC.md` stay (recomputed with the ant term: 9a 7, 9b 5, 9c 7).
- **1.3, why the heading comes back.** If the turns repeat but the heading does not, one repetition moves the ant by a rotation, and four repetitions bring it back. The path would be bounded.
- **1.3, third fact: known.** $g\ge2\max(|a|,|b|)$ is Corollary 7.3 of Jillhewar (August 2026). Much more is known, see section 2.

## 2. What was already known about question 1

| condition on a highway from a finite start | who | how checked |
|---|---|---|
| $g>0$, $4\mid g$; signed residues modulo 4; $g\ge2\max(\lvert a\rvert,\lvert b\rvert)$ | Jillhewar | paper |
| $g\ge8$ | Ke, Theorem A (after Jillhewar) | paper; Lean by Aether-254 |
| drift $(\pm1,\pm1)$ impossible | Ke | paper; Lean by Aether-254 |
| drift $(0,\pm2)$, $(\pm2,0)$: $P\equiv4$, $g\equiv0\pmod8$ | Ke, Theorem B | paper; Lean by Aether-254 |
| $P\ge42\max(\lvert a\rvert,\lvert b\rvert)$ | Aether-254 | Lean |
| axis drift: $P\ge168$, and $P\ge172$ for two squares | Aether-254 | Lean |
| a coordinate $\pm3$: $P\ge150$ | Aether-254 | Lean |
| one more parity condition on the trail, for axis drift and for all others | Ke | paper |
| drift not along an axis: the trail bounds the period | Ke | paper |
| time modulo 16 can be read off the board ("clock") | Ke | paper |
| no other highway below 140 / below 162 | Aether-254 | Lean / programs |
| **drift $(0,\pm2)$, $(\pm2,0)$ impossible** | here, Theorem 10 | proof below |

**What is left for the next periods**, if all of this holds:

- $P=162,166$: only $(\pm3,\pm1)$, $(\pm1,\pm3)$, $(\pm3,\pm3)$.
- $P=164$: only $(\pm2,\pm2)$.
- $P=168$: $(\pm2,\pm2)$, and drifts with largest coordinate 4, among them the first possible axis drift.

By Theorem 10 two squares along an axis are now out for every period.

## 3. The pair law (proved)

Put the ant on the middle of the edge it has just crossed. If that edge is vertical, read the board column by column, otherwise row by row (left to right, bottom to top). Let

- $N$ = number of pairs of black squares of which one lies strictly to the upper left of the other,
- $A$ = number of black squares that come after the ant in this reading,
- $x_0$ = $x$-coordinate of the ant on its edge, rounded down.

> **Theorem 1.** For every finite board, $N+A+x_0 \bmod 2$ never changes.

$N$ has a second meaning. List the black squares row by row, and list them column by column. Two squares are in different order in the two lists exactly when one is strictly to the upper left of the other. So $(-1)^N$ is the sign of the permutation between the two lists.

**Proof.** For a square $p$ let $r$ and $k$ be the numbers of black squares other than $p$ that come after $p$, row by row and column by column. By the remark above, flipping $p$ changes $N$ by $r+k$ modulo 2.

One step: the ant comes over the edge $e$, reads $p$ with colour $c$ ($1$ = black), flips it and leaves over $e'$. Exactly one of $e,e'$ is vertical. Put $\delta=1$ if $e$ touches $p$ from the left or from below, else $\delta=0$; and $\delta'$ in the same way for $e'$. So $p$ comes after the edge exactly if this number is 1. For a horizontal edge at $p$ we have $x_0=x(p)-\delta$, for a vertical one $x_0=x(p)$.

*$e$ vertical.* Before the step $A=k+\delta c$, after it $A=r+\delta'(1-c)$. The total change is
$$(r+k)+(r+\delta'(1-c))-(k+\delta c)-\delta'\equiv c\,(\delta+\delta') \pmod 2.$$
For white this is 0. For black the ant turns left: from below it leaves to the left ($\delta=\delta'=1$), from above to the right ($\delta=\delta'=0$). So it is 0 again.

*$e$ horizontal.* In the same way the change is $(1-c)(\delta+\delta')$. For black it is 0. For white the ant turns right: from the left it leaves downwards ($\delta=\delta'=1$), from the right upwards ($\delta=\delta'=0$). $\square$

**Attacks (tested).** Every step on 300 random boards with all headings; the walk from the empty board into the highway; the nine-square spiral for 50,000 steps; the fed curtain for $L=5,9$: no exception.

**Two remarks.**

- The proof uses only half of the rule: black means left on squares entered vertically, white means right on squares entered horizontally. The other turns may be chosen freely, even at random (tested). So the law alone cannot separate the ant from such walkers.
- It is independent of the older laws. The boards $\{(2,2),(4,4)\}$ and $\{(2,4),(4,2)\}$, ant on $(0,0)$ facing north, have the same row and column sums and the same clock. The pair law gives 0 and 1, so no walk contains both.

## 4. There is no other new law of second order (proved)

> **Theorem 2.** Let $J$ be a conserved quantity with values 0, 1 on all finite boards (one parity class of 1.1). Suppose that for every fixed place of the ant it is a polynomial of degree at most 2 in the colours. Then $J$ is a combination of: 1, the parities of rows and columns, products of two of them, the second binary digits of the laws modulo 4, and the pair law.

**Proof.** Write $c_q$ for the colour of $q$ and $J_e=\varphi_e+\sum_q L_e(q)c_q+\sum_{\{q,q'\}}A_e(q,q')c_qc_{q'}$ if the ant stands on the edge $e$. All calculations are modulo 2. At a square $p$ there are two incoming edges $i$ and two outgoing edges $o$, and each pair $(i,o)$ belongs to one colour. Conservation says: $J_i(c_p=0)=J_o(c_p=1)$ for white pairs, $J_i(c_p=1)=J_o(c_p=0)$ for black pairs.

1. *$A_e$ does not depend on $e$.* For $p\ne q,q'$ the coefficient of $c_qc_{q'}$ gives $A_i=A_o$. The lattice without $q,q'$ is connected, so $A_e(q,q')=A(q,q')$, except perhaps on the edge $qq'$ if these are neighbours. Say it is $A+\varepsilon$ there. The four equations for $c_{q'}$ at $p=q$ are $L_i=L_o+A_o$ (white, twice) and $L_i+A_i=L_o$ (black, twice). Their sum is $\varepsilon=0$.
2. *Lines.* So for $p\ne q'$: $L_o(q')=L_i(q')+A(p,q')$ for all four pairs. Both vertical edges at $p$ have the same value, and both horizontal ones. Hence $L_e(q')$ is constant along every line until the line meets $q'$, and
$$A(p,q')=(\text{value on the vertical edges at }p)+(\text{value on the horizontal edges at }p).\qquad(*)$$
3. *Jumps.* At $p$ itself the constant terms give $\varphi_i=\varphi_o+L_o(p)$ (white) and $\varphi_i+L_i(p)=\varphi_o$ (black). Adding all four: the values of $L_e(p)$ on the four edges at $p$ have sum 0. So $L_e(p)$ jumps by the same number $\lambda(p)$ in the column of $p$ and in the row of $p$.
4. *$\lambda$ is constant.* For a rectangle $R$ and a square $q'$ that is no corner of $R$, $(*)$ gives $\sum_{p \text{ corner of }R}A(p,q')=\lambda(q')$ if $q'$ lies inside a side of $R$, and 0 otherwise. Take $R$ with corners $(0,0),(2,0),(0,2),(2,2)$ and $R'$ with corners $(1,0),(3,0),(1,1),(3,1)$, and add $A$ over all pairs of corners. Seen from $R$ the sum is $\lambda(1,0)$, seen from $R'$ it is $\lambda(2,0)$. So neighbours have equal $\lambda$ (translate and rotate).
5. *Subtract.* The pair law has $\lambda=1$: a square comes after the edges below it in its column, and not after those above. So we may assume $\lambda=0$. Then $L_e(q')$ is constant on whole lines, $\alpha(x;q')$ on column $x$ and $\beta(y;q')$ on row $y$. Normalise $\beta(0;q')=0$. By $(*)$ and the symmetry of $A$, the sum of $A(p,\cdot)$ over the corners of any rectangle without the corner $p$ is 0. Hence $\alpha(x;\cdot)$ and $\beta(y;\cdot)$ also have rectangle sums 0 (choose the free coordinate of $p$ away from the corners). A function with this property is a function of $x'$ plus a function of $y'$. So $A(q,q')=a(x,x')+b(y,y')+d(x,y')+d(x',y)+u(x',y)$. Symmetry for $x=x'$ shows that $u(x,y)+u(x,y')$ does not depend on $x$, so $u(x,y)=f(x)+h(y)$. Put $f$ into $a$ and $h$ into $b$; then $a$ and $b$ are symmetric and $u$ is gone.
6. *Read off.* With $\kappa_i$, $\rho_j$ the numbers of black squares in columns and rows, the quadratic part of $J$ is, up to linear terms, $\sum_{i<i'}a(i,i')\kappa_i\kappa_{i'}+\sum_i a(i,i)\binom{\kappa_i}2$, the same for rows, and $\sum d(i,j)\kappa_i\rho_j$. These are the quadratic parts of products of parities and of the second digits of $T_i,S_j$: the second digit of $T$ is $\binom T2$ modulo 2, and $T_i=\kappa_i-2\,(\text{black squares in odd rows})$. (Choose the ant terms 0 for lines that do not separate the ant from the origin; then only finitely many terms are not 0 for a given board.) Subtract them. Now $A=0$, so $L_e(q)=w(q)$ for all $e$ and $\varphi_o=\varphi_i+w(p)$. So $\varphi$ is constant on lines, $w(x,y)=f(x)+h(y)$, and what is left is a sum of parities of columns and rows. $\square$

On a torus every column is a closed circle, so the jump $\lambda$ has to be 0 and **the pair law does not exist there**. Tested by exact linear algebra: on the tori $2\times4$, $2\times6$, $4\times4$, $4\times6$ all laws of degree at most 2 have dimension 19, 34, 34, 53, exactly what the known laws give. On $4\times4$ the same holds for degree 3 (dimension 104).

## 5. Highways

### 5.1 Crosswise pairs (proved)

For a trail $O$ and drift $v$ let $\operatorname{pairs}(O,v)$ be the number modulo 2 of pairs in the endless trail $\bigcup_k(O+kv)$ with one square strictly to the upper left of the other, counted up to translation by $v$:
$$\operatorname{pairs}(O,v)=N(O)+\sum_{m\ge1}J_m,\qquad J_m=\text{number of such pairs between }O\text{ and }O+mv .$$

> **Theorem 3.** For every highway from a finite start almost all $J_m$ are even, and $\operatorname{pairs}(O,v)\equiv a \pmod 2$.

If $a$ and $b$ have the same sign, these are finitely many pairs, and they lie *across* the direction of the highway. If the signs differ, turn the picture by $90^\circ$ first.

**Proof.** One period flips the translates of a fixed finite set, so after $n$ periods the board is $D\cup\bigcup_{0\le k<n}(O+kv)\cup(F+nv)$ with fixed finite sets $D$ (leftovers), $O$ and $F$ (front), for all large $n$. Compare $n$ and $n+1$ in Theorem 1.

*Far apart sets give even numbers.* If $a,b\ne0$, all pairs between $O$ and a far set $X$ are crosswise or none is, that is $|X|g$ or $0$, and $4\mid g$. If $a=0$, the sets are far apart vertically, and for one square of $X$ the crosswise partners fill whole columns of $O$. Every column of $O$ has an even number of squares (column law, the ant crosses it equally often both ways). The case $b=0$ is the same with rows.

The pairs between $D$ and $F+nv$ do not change any more. So $N$ changes by $N(O)+\sum_mJ_m$, up to even numbers. $A$ changes by an even number: far parts of the trail contribute $0$, $g$ or whole columns or rows as above, everything near the ant is only translated. $x_0$ changes by $a$. $\square$

**Attacks (tested).** Known highway: $\operatorname{pairs}=0$, $a=-2$. Its trail is the only one at hand from white ground, so I also compared with Ke, next.

### 5.2 Relation to Ke's theorems

- Axis drift $(a,0)$: Theorem 3 is exactly Ke's "axis-wake" theorem (the inversions among representatives with $0\le x<a$ are even in number).
- Other drifts: Ke has two conditions, a linear one ($\Omega=1$) and a quadratic one ($q=1+a$) with a long recipe. In 2,800 trails that satisfy the residue laws, for 9 drifts, I found $\operatorname{pairs}=q+\Omega$ without exception (tested). So the condition seems to be Ke's. What I did not find elsewhere is the short recipe, the short proof, and that it comes from a law that holds at every step of every walk.
- Example: drift $(0,\pm2)$ in four lines. Every column of the trail has equally many black squares in both classes of rows, so the trail consists of $m=g/2$ full vertical lines. By the row law $m$ is even. $\operatorname{pairs}=\binom m2+4\binom m2+\dots\equiv\binom m2$ has to be even, so $4\mid m$ and $8\mid g$. By 5.3 then $P\equiv4\pmod8$. This is Ke's Theorem B. (By Theorem 10 there is no such highway at all.)

### 5.3 Counting laws (proved)

Let $g_H,g_V$ be the gains per period on squares that the ant enters horizontally and vertically, and for even $b$ let $g_0,g_1$ be the gains in even and odd rows.

> **Proposition 4.** On any ground, $g_H\equiv P/2+a+b$ and $g_V\equiv-(P/2+a+b)\pmod4$. If $b$ is even, $g_0\equiv g_1\equiv P/2+b\pmod4$.

**Proof.** Number the horizontal steps $u_j=\pm1$ and the vertical steps $w_j=\pm1$ so that $w_{j-1},u_j,w_j$ follow each other. A square entered vertically is white exactly if $w_{j-1}u_j=1$, a square entered horizontally is white exactly if $u_jw_j=-1$. So $g_V=\sum w_{j-1}u_j$, $g_H=-\sum u_jw_j$. Now $\sum(1+u_j)(1+w_{j-1})$ and $\sum(1+u_j)(1+w_j)$ are divisible by 4 and equal $P/2+a+b+g_V$ and $P/2+a+b-g_H$.

For rows: visits to even and odd rows alternate, so there are $P/4$ visits to even rows. A visit that turns back changes the number of black squares by $\pm2$, a visit that crosses by 0. The crossings of even rows have the parity of $b/2$. So $g_0\equiv2(P/4-b/2)\equiv P/2+b\pmod4$, and the same for odd rows. $\square$

Tested on the known highway, the fed curtain ($L=5,7,9,11$) and all 10,922 turn words of length at most 14 that restore the heading. Ke's clock contains these laws in another form.

*Use:* for $v=(\pm2,\pm2)$ both $g_H$ and $g_V$ are $2\pmod4$ if $P=164$, and divisible by 4 (and positive, by Ke's Theorem C) if $P=168$.

### 5.4 What is special about drift along an axis, $v=(0,b)$

- $b$ is even, $4\mid P$, and every column of the trail has signed sum $0\pmod4$ (Jillhewar). At most $|b|/2$ squares of a column lie in even rows and at most $|b|/2$ in odd rows. So **for $|b|\le6$ every column has exactly as many black squares in even rows as in odd rows.**
- **Proved:** hence $g=2g_0$ for $|b|\le6$, and 5.3 gives $\boxed{P\equiv g+2b\pmod8}$: $P\equiv g$ for $|b|=4$, and $P\equiv g+4$ for $|b|=6$ (and for $|b|=2$, which Theorem 10 excludes).
- $\operatorname{pairs}(O,v)$ is even (Theorem 3; Ke).
- The trail does not bound the period by any known argument. For other drifts Ke gets a bound from a *clock*: weights $w(q)$ and an ant term $F(e)$ such that $\Theta=\sum_{q\text{ black}}w(q)+F(e)$ grows at every step. This cannot work here:

> **Proposition 5.** If $\Theta$ is real, never decreases, and $w,F$ are unchanged by translation by $(0,b)$, then $\Theta$ is constant.

**Proof.** Four right turns lead around a corner point, for one half of the corner points; four left turns for the other half. Going once around, $F$ returns, so the four increments add up to $\pm\sum w$ over the four squares at this point, with $+$ for right and $-$ for left. With $\Phi=\chi w$ both sums are the mixed difference $\Delta_x\Delta_y\Phi$, up to one common sign, and all have to be $\ge0$. Over the $b$ corner points above each other in one period they add up to 0, because $\Phi$ has period $b$ in $y$. So all are 0, and then every single increment is 0, because every turn belongs to such a round trip. So $\Theta$ is conserved and additive with real values. Such quantities are constant: comparing the four turns at one square gives $4w=0$ (Jillhewar, Ke). $\square$

Aether-254 has this for period 2 (`AxisClockObstruction.lean`). The fed curtain shows what is behind it: its middle part leaves no trace, so on fed ground the period $16L+32$ is unbounded while each end leaves the same squares.

### 5.5 Numbers of visits (proved)

> **Proposition 6.** For a highway from a finite start let $n_q$ be the total number of visits to a square $q$ far out. Among the squares of one period, the number with $n_q\equiv3,4,5,6\pmod8$ has the parity of $g/4$, and the number with $n_q\equiv2\pmod4$ is even.

**Proof.** On the cylinder $\mathbb Z^2/\langle v\rangle$ one period is a closed curve that goes around once. Its total turning is $-g\cdot90^\circ$, so its rotation number is $-g/4$. For such a curve with simple crossings only, the number of self-crossings has the parity of the rotation number (Whitney: deformations change the crossings by 0 or $\pm2$, a small extra loop changes both numbers by 1, and a straight curve has 0 and 0). Push the passages over the same edge apart, later ones more to the left. Checking the cases at one square: two visits cross exactly if the earlier one turns left and the later one right. The visits turn right, left, right, …, so with $r=\lceil n_q/2\rceil$ right turns there are $\binom r2$ crossings, an odd number exactly for $n_q\equiv3,4,5,6\pmod8$. If later passages are pushed to the right instead, there are $\binom{l+1}2$ crossings with $l=\lfloor n_q/2\rfloor$. The two counts differ by $rl$ modulo 2, which is odd exactly for $n_q\equiv2\pmod4$. $\square$

Known highway: 4, 0, 4, 2, 2, 5, 2, 2, 0, 1 squares with 1, 2, …, 10 visits. $4+2+2+5=13$ is odd, as $g/4=3$; $5+1=6$ is even.

## 6. The curtain: what a free second end must leave (proved)

Take the cycle A a B a, drift $(0,4)$ after turning the picture, with the clean tip at one end. Rows modulo 4. The tip leaves $(1,0),(0,1),(0,2),(1,3)$, one square per row, with row sums $(-1,1,1,-1)$. Suppose the other end needs no squares and repeats every cycle at constant length. Then we have a highway with axis drift, and:

- the other end leaves row sums $(-1,1,1,-1)\pmod4$, so at least one square in every row; every column is balanced (the two ends use different columns); their number is a multiple of 4;
- with exactly 4 squares the pattern is $(u,0),(w,1),(w,2),(u,3)$ with $u$ odd and $w$ even, for example the chain of the tip once more, an even number of columns away;
- $P\equiv g\pmod8$, and $P$ is $16L$ plus the time spent at the ends;
- the pair law excludes 273 of 349 patterns with 8 squares in 7 columns, but none with 4.

**So the conservation laws do not forbid such an end.** Even the smallest pattern obeys all of them, and by Theorem 2 there are no others of degree at most 2. Question 3 of the brief needs another idea than an invariant of this kind (see section 14). As a control, the end that eats one square per cycle leaves 13 squares, and its row sums minus the food are $(-1,1,1,-1)$.

The list can serve as a check for search programs: every end they accept has to obey these laws, food counted with a minus sign.

## 7. Walls: a first lemma (proved)

A wall runs along the $y$-axis. Its pattern has period $q$ along the wall. The ant passes once per lap and leaves the same pattern, moved $d$ columns outwards and $s$ rows along.

> **Lemma 7.** $q/\gcd(q,s)$ is even, unless $d$ is odd and every row of the wall has an odd number of black squares.

**Proof.** Let $\sigma(y)$ be the signed sum of the wall squares in row $y$. The run crosses the row an odd number of times, so the row law gives $(-1)^d\sigma(y-s)\equiv\sigma(y)+2\pmod4$, that is $\sigma(y-s)\equiv(-1)^d\sigma(y)+2$. For even $\sigma(y)$, and for odd $\sigma(y)$ with $d$ even, each shift by $s$ changes $\sigma$ by 2. After $q/\gcd(q,s)$ shifts we are back in the same row, so this number is even. $\square$

In words: such a wall never comes back straight outwards. Together with 1.1 ($d+s$ even) this explains the column "along" in Aether-254's table: walls with period 4 that move out by 2 or 4 rows are shifted by 2, never by 0. All twelve walls there agree, and so does the west wall of the nine-square spiral (moves by $(-2,2)$, row sums $1,3,3,1\to3,1,1,3$).

## 8. The picture behind the row and column law (proved)

By 1.1 every edge is used in one direction only. Give every corner point $F$ (where four squares meet) the winding number $W(F)$ of the path. For a highway $W=0$ to its right and $1$ to its left, and crossing the path from its right to its left adds 1.

> **Proposition 8.** The four winding numbers around a square $q$ add up to $4m-(\text{right turns}-\text{left turns at }q)$ for some integer $m$. For ground that was white, the sum is minus the final colour of $q$, modulo 4.

**Proof.** Left turns at $q$ go around two of its corners $A_1,A_2$, say $\lambda_1,\lambda_2$ times, right turns around the other two $C_1,C_2$, say $\rho_1,\rho_2$ times. The edge of $q$ between $A_i$ and $C_j$ is used $\lambda_i+\rho_j$ times and has $A_i$ on its left. So $W(A_i)-W(C_j)=\lambda_i+\rho_j$, and $m=W(A_i)-\lambda_i=W(C_j)+\rho_j$ is the same for all $i,j$. Add up. $\square$

Alternating sums along a row or a column give the row and column law. Alternating sums over a quadrant give one more form: for a highway to the upper right and a corner point $(i+\frac12,j+\frac12)$,
$$\sum_{q\in\text{trail},\ x_q>i,\ y_q\le j}\chi(q)\equiv(-1)^{i+j}\,W\pmod4,$$
so the sum is $\pm1$ for all points on the left of the strip. For drifts not along an axis, the trail therefore fixes $W$ modulo 4, the number of visits to every square modulo 4, and $P$ modulo 16 (tested on the known highway and its repetitions; Ke has this for drift $(2,-2)$).

## 9. Records of $x+y$ (proved)

Call $x+y$ the **level** of a square. Suppose that all squares above some level are white and were never visited. This is so ahead of a highway and outside a convex corner of a spiral. A **record event** is an excursion of the ant above the highest level visited so far.

By 1.1 the levels are entered horizontally and vertically in turn. Names for the squares around $p=(x,y)$; the level grows to the upper right:

```
y+2     c    r'
y+1     p'   u    r
y       z    p    w
       x-1   x   x+1
```

> **Theorem 9.** After the first record event:
> 1. The highest visited level is entered horizontally. Each of its squares was visited at most once, coming from the left and leaving downwards.
> 2. The next record event starts when the ant comes back to a visited square $p$ of this level. It walks $p,u,r,w,p,u,p'$, and then
>    - straight to $z$ if $p'$ was visited before. The turns are $A=\texttt{LRRRRLL}$.
>    - over $c,r',u,p'$ to $z$ if not. The turns are $B=\texttt{LRRRRLRRRRL}$.
>
>    So the record rises by exactly 2, and the ant leaves over the square $z$ from which it came.
> 3. The ant had come to $z$ from below ($A_\uparrow$, $B_\uparrow$) or from above, that is from $p'$ ($A_\downarrow$). There is no $B_\downarrow$. Directly after $A_\uparrow$ comes $B_\uparrow$, starting at $r$.
> 4. Let $j$ be the change of $y$ from the start of one event to the start of the next. If both events have the same kind ($A_\uparrow$, $A_\downarrow$ or $B_\uparrow$), then $j\ne0$ and $j\ne1$. If the second event is $A_\downarrow$, then $j\neq0$ and $j\ne1$ in any case.

**Proof.**

*1.* A new square is white. If the ant enters it upwards, it turns right and goes on to the right, one level higher. If it enters it from the left, it turns right and goes down. So the highest level is always one that is entered horizontally, and only from the left. A first visit sends the ant down. A second visit finds black and sends it up, and this is the next record event.

*2.* Follow the ant. The squares $u,r,w,c,r'$ lie above the level of $p$, so they are white at first. $p$ is read black, then white; $u$ is read white, then black. The ant comes to $p'$ from $u$, heading left. If $p'$ is black, it turns down to $z$. If $p'$ is white, it turns up: $c$ and $r'$ are white, $u$ is white again (third visit), $p'$ is now black, and the ant goes down to $z$.

*3.* From above means from $p'$. Then $p'$ was visited, and the turns are $A$. If the ant came to $z$ from below and went on to the right, $z$ was white and is black now. After the event the ant comes down to $z$, turns left and is in $p$ again. After $A$ the square $p$ is black (three visits) and $u$ is white (two visits). So the ant goes up to $u$ and right to $r$, which was visited once. The next event starts there. The square to the upper left of $r$ is $r'$, not visited, so its turns are $B$.

*4.* Let the first event start at $p=(x,y)$. The second one starts at $q=(x+2-j,\,y+j)$. Let $q'$ be the square to the upper left of $q$. For $j=0$ we have $q'=r$. For $j=1$ we have $q=r$ and $q'=r'$.

- Two $A_\uparrow$ do not follow each other, by part 3.
- Two $B_\uparrow$: the first one has visited $r$ and $r'$, but the second one needs $q'$ not visited.
- Second event $A_\downarrow$: the ant comes down from $q'$. By part 1 this is the first visit to $q'$, and it happens after the first event. But $r$ was visited in the first event, and after $B$ also $r'$. What remains is $j=1$ after $A$: the ant comes from $r'$ down to $u$ and has to find it black, to go right to $q=r$. After $A$ the square $u$ is white. Whoever visits it next comes from below, and then goes right to $r$, which is a record event from below; or comes from $r'$, finds white and goes left, and by part 1 this descent happens only once. $\square$

**Attacks (tested).** An adversary puts the ant again and again anywhere behind the front, with any colours there: all cases up to 9 entries, 4 million excursions, no exception. Chaotic walks: about a million record events, no exception; most other changes $j$ do occur there. Real objects:

| | kinds and changes $j$ per period |
|---|---|
| known highway | $A_\uparrow$ (1) $B_\uparrow$ (1) |
| clean tip of the curtain | $A_\downarrow$ (1) $B_\uparrow$ (3) |
| all 380 corners of the 95 known spirals, per lap | $A_\uparrow$ (1) $B_\uparrow$ (1) |

**What was known.** Aether-254 has part 1 and the first six turns with the rise by 2 in Lean (`RecordSupport.lean`, `RecordPair.lean`). A note of 22 November (`dual-front-results`) also has the counting in section 10, with the "slip" $1-j$ in place of $j$. That note says that the turn at $p'$ is not determined by the front, and that a restriction on the slips is the missing step. I did not find the complete turns $A$, $B$, the kinds, or part 4.

## 10. Highways with the smallest drifts (proved)

> **Theorem 10.** No highway from a finite start has drift $(\pm2,0)$, $(0,\pm2)$ or $(\pm1,\pm1)$, whatever its period.

**Proof.** Quarter turns respect the rule, so it is enough to look at $(2,0)$ and $(1,1)$. Far ahead in the direction of $x+y$ everything is white and was never visited. In one period $x+y$ grows by 2, and each record event raises the record by 2. So there is exactly one record event per period, and each is the translate of the one before. They have the same kind, and $j$ is the $y$-part of the drift, 0 or 1. This contradicts Theorem 9, part 4. $\square$

For $(\pm1,\pm1)$ this is Ke's theorem with a shorter proof. For two squares along an axis only conditions were known: $P\equiv4$, $g\equiv0\pmod8$ (Ke), and $P\ge172$ (Aether-254).

**All other drifts.** A highway with drift $(a,b)$, $a+b>0$, makes $(a+b)/2$ record events per period, and their changes $j$ add up to $b$ (Aether-254).

**The curtain.** The smallest axis drift that is still possible is four squares, and this is the drift of the curtain. A second end that needs nothing would run on white ground. After a quarter turn its drift is $(4,0)$. So it makes **exactly two record events per cycle, with changes $j$ and $-j$**, and Theorem 9 leaves four patterns:

- $A_\uparrow$ with $j=1$, then $B_\uparrow$ with $j=-1$;
- $B_\uparrow,B_\uparrow$ or $A_\downarrow,A_\downarrow$ with $|j|\ge2$;
- $A_\downarrow$ with any $j\ne0,-1$, then $B_\uparrow$ with $-j$.

If the end repeats only after $m$ cycles, there are $2m$ events, and their changes add up to 0. Programs that look for such an end can use this as a filter. More about such an end is in section 14.

## 11. Convex corners: how often can they repeat?

Take the upper right corner of a growing spiral, with any walls, the ant running either way round. Suppose the corner looks the same after some laps, and in this time the right wall has moved out by $D_r\ge1$ columns and the top wall by $D_t\ge1$ rows. Outside everything is white, so Theorem 9 applies. (Its proof only looks at squares next to the tip, so it holds for each convex corner of a spiral with more corners, too.)

> **Corollary 11 (proved).** In this time the corner makes $(D_r+D_t)/2$ record events, and their changes $j$ add up to $D_t$. The case $D_r=D_t=1$ is impossible. So **between two walls that move out one row per lap, no convex corner repeats on every lap.**

**Proof.** The first sentence is Theorem 9, part 2. For $D_r=D_t=1$ there is one event per period, always of the same kind, with $j=1$. This contradicts part 4. $\square$

Aether-254 has a table of the smallest number of laps that the phases and the parity 1.1 allow. Three entries for such walls are 1: the 4-step wall with itself, the 20-step wall of rise 1 with itself, and the 24-step wall followed by this 20-step wall. All three become 2. The searches there for corners that repeat on every lap found none in these cases. Now we know why.

> **Proposition 12 (proved).** Suppose the tip never steps back, that is, all $j\ge1$. Then $D_t\ge D_r$. If $D_t=D_r$, the turns alternate $A,B,A,B,\dots$, and $D_r$ is even.

**Proof.** $D_t=\sum j\ge(D_r+D_t)/2$ gives $D_t\ge D_r$. If they are equal, all $j=1$. Then there is no $A_\downarrow$, two $B_\uparrow$ do not follow each other, and $B_\uparrow$ follows $A_\uparrow$. So the kinds alternate, and the number of events, $D_r$, is even. $\square$

Turn the picture: the same holds at each convex corner for a wall and the next one counterclockwise. So in a spiral with four convex corners whose tips never step back, all four walls move out equally fast. If they move out by an odd number of rows per lap, every corner needs an even number of laps.

**Tested.** 380 corners of the known spirals and 86 random $V$ corners found by the search session: one $A_\uparrow$ and one $B_\uparrow$ per lap, always $j=1$, and all repeat after exactly 2 laps.

**Open.** Can the tip of a repeating corner step back? In chaos about 2 % of the changes are $j\le0$. And why does no known $V$ corner repeat on every lap? Nothing here forbids it.

## 12. What a corner leaves behind

Here a wall is **clean** if the ground outside is white and the ant leaves only white behind the wall. A corner is clean if it leaves nothing black behind. Eight of the twelve one-lap walls in Aether-254's first table are clean, among them $V$. For a clean wall that runs along the rows let

- $e(y)$ = parity of the number of passages through an edge between two neighbours of row $y$, all laps together (it is the same for all edges of the row, because the ground behind the wall is white),
- $n$ = parity of the number of black squares of the wall in one column. I only look at walls where this is the same for all columns. All known clean walls are like that.

For a wall along the columns, exchange rows and columns.

> **Proposition 13 (proved).** Let a clean wall $T$ along the rows and a clean wall $R$ along the columns meet in a corner, convex or concave. The corner need not repeat; it is enough that both walls run undisturbed away from it. The number of black squares that the corner leaves in row $y$ has the parity of $e_T(y)+n_R$. In column $x$ it has the parity of $e_R(x)+n_T$.

**Proof.** Cut the plane between two columns where only $T$ passes. A visit to row $y$ flips two neighbours of this row. So the parity of the number of black squares on the corner's side of the cut changes exactly when the ant passes the cut in this row. At a convex corner the row is empty at first, and at the end it holds the squares left behind and those of $R$. At a concave corner it holds those of $R$ at first, and at the end only the squares left behind. For columns exchange the roles. $\square$

> **Lemma 14 (proved).** Let a clean wall repeat after $m$ laps, moved out by $D$ rows and along by $S$ columns. Then the sum of $n$ over $S$ successive columns plus the sum of $e$ over $D$ successive rows is $\equiv m\pmod2$.

**Proof.** Each lap is an endless curve. Its winding number is 0 around a corner point far outside and 1 (or $-1$) around one behind it. Let $M(F)$ be the sum of the winding numbers of all laps around the corner point $F$, for $F$ behind the wall. Going across an edge changes $M$ by the number of passages through this edge, up to sign. So from one row to the next, $M$ changes by $e(y)$ modulo 2, and from one column to the next by the parity $f(x)$ of the passages through an edge between two neighbours of column $x$.

$f(x)=n(x)$: every visit to a square uses exactly one of its two edges in the column. Add up the visits to all squares of column $x$ from some depth behind the wall to the outside. Every edge counts twice except the innermost one. And a square is black if the number of its visits is odd.

Now move $F$ by $(S,D)$. The picture repeats, but $m$ laps fewer have passed. So $M$ changes by $m$, up to sign. $\square$

> **Theorem 15 (proved).** Let two equal clean walls that repeat on every lap, with rise $D$, meet in a corner, convex or concave. Then in every $D$ successive rows the corner leaves an odd number of black squares behind. So it leaves **at least one black square per lap for ever, no matter after how many laps the corner repeats, or whether it repeats at all.**

**Proof.** By Proposition 13 the number has the parity of $\sum_{D\text{ rows}}e+Dn$. By 1.1, $S+D$ is even, so this is $\sum e+Sn\equiv1$ by Lemma 14. $\square$

The values, computed from the turn words alone (the program finds the shifts $S$ by itself, and Lemma 14 holds in all cases):

| clean wall | $D$ | $S$ | $e$ by rows | $n$ |
|---|---|---|---|---|
| $V$ (32 steps) | 2 | 2 | 1, 0 | 1 |
| 20 steps, rise 3 | 3 | 1 | 1, 0, 1 | 1 |
| 20 steps, rise 1 | 1 | 1 | 0 | 1 |
| 24 steps; 48 steps with 8 squares | 1 | 3; 5 | 0 | 1 |
| 16 steps | 1 | 3 | 1 | 0 |
| 4 steps; 48 steps (wall on the right) | 1 | 1; 3 | 0; 1 | 1; 0 |
| 32/32 steps ($m=2$) | 1 | 3 | 0 | 0 |
| 28/44 and 32/64 steps ($m=2$) | 2 | 2 | 0, 0 | 1 |
| 36/36/56 steps ($m=3$, wall on the right) | 1 | 1 | 1 | 0 |

**Which corners can be clean?** It needs $e_T(y)=n_R$ in all rows and $e_R(x)=n_T$ in all columns. Among these walls that leaves only

- the 16-step wall with the 20-step wall of rise 1, the 24-step wall, the 48-step wall with 8 squares, 28/44 or 32/64;
- the 32/32 wall with itself;
- the 4-step wall with the 48-step wall on the right or with 36/36/56.

A $V$ wall never has a clean corner. Its corners leave an odd number of squares in every second row and in every second column, so **the inside of a growing $V$ spiral is never clean**.

**Relation to Aether-254.** They count the squares left behind modulo 4 (`corners/README.md`, `reverse/PROOF.md`, 27 December). If a corner between two equal walls repeats on every lap, this already gives an odd number. After more laps their count allows clean corners, for the 4-step wall with itself after 4, 8, … laps. They searched for clean *concave* corners, because run backwards these would be convex corners on white ground: 58 million random runs on 28 pairs of walls, and all short turn words in some cases, among them this pair. Theorem 15 shows that for equal walls there is nothing to find, and the list above says which pairs are left.

**Attacks (tested).** 380 + 86 convex $V$ corners: no exception. Five concave corners rebuilt from the turn words in their list, for example

| concave corner | squares left per lap, by rows | by columns |
|---|---|---|
| 4 steps to 4 steps | 1 | 1 |
| 20 steps (rise 1) to itself | 3 | 3 |
| 20 steps (rise 3) to 20 steps (rise 1) | 4, 3, 4 | 11 |
| $V$ to $V$, 27 turns | 4, 5 | 5, 4 |

The convex $V$ corners leave 14, 38, 46, 54 or 62 squares per two laps. All these numbers are $\equiv6\pmod8$. The count modulo 4 explains only $\equiv2\pmod4$. Perhaps all known corners are relatives.

**What this says about question 2 of the brief.** No condition here excludes a wall completely, also not the 20-step wall: what the laws miss can be made up by squares left behind. If other walls have no convex corners, the reason is in the motion at the tip. Theorem 9 is a first piece of it.

## 13. Rows as lines of particles (proved)

By 1.1 the ant enters a row always vertically, makes one step inside the row and leaves it vertically. So the squares of a row are of two kinds in turn: $V$ (entered vertically) and $H$ (entered horizontally). Put a **particle** on a $V$ square if it is black, and on an $H$ square if it is white. On white ground every second square holds a particle.

> **Proposition 16.** Every visit of a row changes two neighbouring squares:
>
> | the ant comes from | and leaves to | particles |
> |---|---|---|
> | below | below | one particle hops one step to the **left** |
> | above | above | one particle hops one step to the **right** |
> | one side | the other side | two neighbours appear on two empty squares, or two neighbours vanish |

**Proof.** Let the ant come from below to the $V$ square $x$. If $x$ is white (empty), it turns right to the $H$ square $x+1$, coming from the left. If that is white (particle), it turns down: now $x$ holds a particle and $x+1$ is empty. If it is black (empty), it turns up, and both hold a particle. If $x$ is black (particle), the ant turns left to $x-1$, coming from the right. If that is black (empty), it turns down, and the particle has hopped to $x-1$. If it is white (particle), it turns up, and both are empty. From above: turn the picture by $180^\circ$. $\square$

So a row is what probability theory calls an exclusion process: particles on a line that cannot share a square or pass each other. The same holds for columns, with $V$ and $H$ exchanged. Tested on 360,000 visits.

**Profile.** Draw a line that goes up by 1 at every particle and down by 1 at every empty square. A visit from below that turns back raises this line at one place by 2, a visit from above that turns back lowers it. So everything that happens below a row can only *raise* its profile, until the ant passes through. This gives an exact criterion in section 14.

> **Proposition 17 (moment law, proved).** Let the ant go up through a row line in column $a$ and later come back down in column $b$. For every turn-back in between let $w$ be the sum of the two columns of its horizontal step, counted $+$ if the ant came from below and $-$ if it came from above. In all rows above the line together, the number of particles changes by $2\left(\sum\pm w-a-b\right)$, and the sum of their columns changes by $\tfrac12\left(\sum\pm w^2-1\right)-a^2-b^2$.

**Proof.** Let $Q$ be the number and $P$ the sum of the columns, and let the ant be in column $x$ between two rows. By Proposition 16, $Q-2x$ and $P-x^2$ do not change while it runs upwards, and $Q+2x$ and $P+x^2$ do not change while it runs downwards. At a turn-back from below, from column $c$ to column $d$, $c+d=w$: $Q$ stays, $P$ falls by 1, and $c^2+d^2-1=\frac12(w^2-1)$. So the conserved numbers jump by $2w$ and $\frac12(w^2-1)$, and by the same with a minus sign at a turn-back from above. Add up; there is one more turn-back from below than from above. $\square$

## 14. The free end, row by row

Stand the curtain upright, so that it moves by $(4,0)$ per cycle and the end in question is on top.

**Lists.** Cut the plane along a line between two rows. In every cycle the ant crosses it upwards in some column, comes back down, goes up again, and so on. Example: `u0 d1 u0 d-1` means up in column 0, down in 1, up in 0, down in $-1$, and the next cycle does the same 4 columns further. The number of upward crossings per cycle is $n$. The steps per cycle are 4 times the sum of all $n$, over all lines between rows.

**One row is a small machine.** The visits that a square gets in later cycles are the visits that the square 4, 8, … columns further left gets now. So the colour at each visit follows by counting: the earlier visits are those in the same class modulo 4 with a larger column, or in the same column and earlier in the cycle. If the list above a row is given, all possible lists below it can be found: one has to choose how the ant passes the row, and then insert visits from below that turn back, until in every class the colours alternate, starting with white.

- A **free end** is a chain of lists from "nothing" (above the top row) down to the running line. There the two lists `u1 d2 u1 d0 u1 d2 u3 d2` and `u0 d1 u0 d-1 u0 d3 u2 d3` take turns, both with $n=4$.
- A **highway with drift** $(4,0)$ is a chain from "nothing" to "nothing".

**Exact criterion for the next row (proved).** Is there any row at all below a given list? There are finitely many ways to pass the row (for every crossing: do two particles appear or vanish, or does the ant turn back at once?). For each of them Proposition 16 turns the question into inequalities between heights of the profile. Where two particles appear, the profile has to fall two steps in a row before the crossing; where two vanish, it has to rise two steps; while the ant is below, it can only grow; and after one cycle it is the same profile, 4 columns further. Such a system has a solution exactly if its graph has no cycle of positive weight. This needs no limit on $n$ or on the width.

### 14.1 Near the top (proved, with a small computation)

For a row $y$ let $T_y$ be the highest level $x+y'$ visited in the rows $y'\ge y$. A step upwards from a square of row $y$ with level $T_y$ is a **local record event** in row $y$. The record events of section 10 are local record events of their rows.

> **Theorem 18.** Let a highway have drift $(4,0)$, or let a curtain have a free end that repeats every cycle, and let $M$ be the top row. No local record event starts in the rows $M$, $M-1$, $M-2$. In particular both record events per cycle start at least three rows below the top.

**Proof.** $T_y$ rises by 4 per cycle. As in Theorem 9, it can rise in two ways only: by 2 in a local record event, or because the ant steps from row $y-1$ into a new square of row $y$; then it goes one step to the right and down again, and $T_y$ rises by an even number. Let $y_1$ be the highest row with local record events. Two of them per cycle would follow each other directly with $j=0$, and Theorem 9 forbids this (its proof works for the rows $\ge y_1$ alone; $A_\uparrow$ cannot occur at all, because $B_\uparrow$ would follow in row $y_1+1$). So event and growth step by 2 alternate, one of each per cycle. For $y_1=M$ a step up is impossible. For $y_1=M-1$ and $M-2$ I let a program run through all possible pictures of the last 6 levels in the rows $y_1$ to $M$, whatever the ant does below and further left. The program starts with an event. After growth step, event and growth step there are 4, 16 and 0 possible pictures for $M-1$, and 20, 172 and 0 for $M-2$. So the ant cannot go on. $\square$

Two independent programs give the same numbers. For the fourth row the same program finds that events are possible, and they do occur.

### 14.2 The complete search

All chains from "nothing" downwards on white ground, **with any number of rows**:

| upward crossings per line, at most | window | lists found | row lines reached | running line | closed highway |
|---|---|---|---|---|---|
| 4 | 22 | 1,088 | 3 | no | no |
| 5 | 14 | 1,441 | 3 | no | no |
| 6 | 18 | 26,847 | 4 | no | no |
| 7 | 14 | 35,674 | 4 | no | no |
| 8 | 10 | 9,463 | 4 | no | no |

Every search ends by itself: no list in the last line can be continued. The window is measured from a fixed point of the cycle, so lists whose columns differ by at most (window $-\,4$) are certainly covered.

**Control.** If one row may have one black square per cycle, the same program finds the fed end of `../CURTAIN.md` by itself in 4 seconds, square for square, and also the *complete* curtain with its clean tip:

| line | list | $n$ |
|---|---|---|
| above the top row | nothing | 0 |
| 1 | `u0 d1` | 1 |
| 2 | `u0 d1 u0 d-1` | 2 |
| 3 | `u0 d1 u0 d-1 u0 d-3 u-4 d-3 u-2 d-3` | 5 |
| 4, below the row with the supplied square | `u0 d1 u0 d-1 u0 d-1 u-2 d-1 u0 d1 u2 d1` | 6 |
| 5 | `u0 d1 u0 d-1 u0 d1 u0 d3 u2 d3` | 5 |
| from 6 on | the running line | 4 |

So:

> **Result 19 (exhaustive computation).** There is no free end, and no highway with drift $(4,0)$, in which every row line is crossed upwards
> - at most 6 times per cycle, in lists at most 14 columns wide, or
> - at most 7 times, in lists at most 10 columns wide, or
> - at most 8 times, in lists at most 6 columns wide.
>
> For comparison: the fed end has at most 6 crossings, and its lists are 5 columns wide.

This limit is of another kind than "at most 34 unknown squares" in `../CURTAIN.md`: it does not care about the height of the end.

**What stands in the way.** In all searches the first four lines need at least 1, 2, 3 and 6 crossings. For the fifth line I used the exact criterion on all fourth lines found with (6 crossings, window 18) and (7, window 10), together about 570. For about 180 of them no row at all can stand below. All others need **at least 11** crossings in the next line. The fed end gets past this point because its supplied square lies in the fourth row.

> **Conjecture 20.** The smallest possible number of crossings of the $k$-th line from the top grows without bound. (Found so far: 1, 2, 3, 6, 11.)

This would settle question 3 of the brief: the running line has only 4 crossings, so there would be no free end at all. It would even be enough that the number never falls back to 4 after the fourth line. For a highway with drift $(4,0)$, which has only finitely many rows, the conjecture would not give a contradiction, but a lower bound for the period: 4 times the sum of these numbers.

**Programs.** `python curtain_end.py` (section 13 and Theorem 18), `java CurtainRows.java 6 10` (search), `java CurtainRows.java 6 10 1` (control), `java CurtainRows.java next "u0 d1"` (exact criterion), `java CurtainRows.java test` (about 4,000 random rows made directly from the rule, none missed).

## 15. Ideas that failed

- **More conditions on $(P,a,b,g)$ from the row and column law.** Almost everything I derived was already published (section 2): $8\mid g$ and $P\equiv4\pmod8$ for two squares along an axis, the clock modulo 16, the parity of trails.
- **An invariant that forbids the free end of the curtain.** Impossible with laws of degree at most 2 (section 6). My first calculation took the wrong end of `curtain(L)` for the clean tip and gave a false bound. The food is on the left, the clean tip on the right.
- **Better lower bounds for the number of squares from the pair law.** No gain for the three nine-square starts: for each of them there are smallest boards (7, 5, 7 squares) with the right row and column sums and with *both* values of the pair law. Example for 9b, ant on $(0,0)$ facing north: $\{(-2,7),(2,7),(6,1),(7,5),(3,8)\}$ and $\{(-2,7),(6,7),(2,1),(7,5),(3,8)\}$. The reason in general: if $x_1\equiv x_2$ and $y_1\equiv y_2\pmod2$, replacing $(x_1,y_1),(x_2,y_2)$ by $(x_1,y_2),(x_2,y_1)$ changes no sum, and it flips the pair law if the sides of the rectangle hold an even number of other black squares. Boards with five or more squares usually allow such an exchange.
- **A clock for axis drift.** Impossible, 5.4.
- **Uniqueness by computer in a box.** The border of the box creates many false laws. Tori have no border, but no pair law either.
- **A law that forbids corners for all walls except $V$.** Not with the laws known here: they only say what a corner leaves behind (section 12).
- **"The tip of a corner never steps back."** That would make all walls of a spiral with four corners equally fast (Proposition 12). It holds at all known corners, but I have no proof, and in chaos about 2 % of the changes are backwards.
- **Excluding drift $(4,0)$ by the same argument as $(2,0)$.** With two record events per period, four patterns survive (section 10). A small program that builds such a front step by step always got stuck early, but its limits (at most 4 crossings per lap and level) were too small to mean anything.
- **"Below the fourth row there is never another row."** True for every list in windows up to 8 columns, and false: wider fourth lines can be continued.
- **"Below a row with a local record event there is no other row."** It would exclude every free end at once. It holds for all but one of the 65 or so fourth lines of this kind that I tried. The exception: `u0 d-1 u0 d-1 u0 d1 u2 d1 u2 d3 u-4 d1 u4 d5`.
- **"Leaving out a simple turn-back keeps a list alive."** This would leave only finitely many cases to check. False in about 1 % of random lists.
- **Two false proofs by computer.** Two of my programs for the fifth row said "impossible" because of mistakes (a wrong shortcut, and two pictures taken at different moments). I found both by comparing with real walks and by rereading the program. The results in section 14 come from other programs.

## 16. Is it new? What I looked at

For the pair law I read or searched: Duncan (affine laws on the torus; abstract, and the text by keyword); Ke, "Maximal separated phase clocks" (classifies all laws whose ant term does not look at colours, and says that others are outside its scope); Ke's notes on trails, clocks and growth; McNamara, "Invariant mining, stage 2" (lists pair potentials as "not tested here (open)"); Miller, "ant-conservation-laws" (additive laws only); Jillhewar; Aether-254's notes on drift and walls (part of a very large repository); the project thread up to 27 December, 05:05 UTC, by keyword; a web search. I did not find it. The authors to ask are Ke, Duncan, McNamara and Miller.

For sections 9 to 12 I read, in Aether-254's repository (commits up to 27 December, 06:29 UTC): `RecordPair.lean`, `RecordSupport.lean`, `TwoCellAxial.lean`, the summaries of all packets on axis drift and on fronts, the notes `dual-front-results` and `brainstorm2-T1-source-link` of 22 November, the proof status (by keyword), and the folders `spiral-walls/forward`, `corners`, `convex`, `reverse` and `more-walls`. Also the newest commits of Ke, Jillhewar, To-marigi and McNamara, the thread up to 06:37 UTC, and a web search. Closest are the November notes: they have the framework of section 10 and say openly that the restriction on the "slips" is missing. The author to ask is Aether-254.

For sections 13 and 14: two web searches, a search for the words in the downloaded papers and in the thread, and the summaries of Aether-254's packets on "rails" and cuts. I found no particle picture. Going row by row is known in part: Aether-254's "timed rails" run through the first four to six row lines, for drifts by two squares, to get lower bounds for the period (`axial-two`, `axial-top-twenty-six`; their `rail-width` also says that crossings 1, 2 are followed by at least 3). Jillhewar uses crossing sequences to exclude narrow diagonal highways. I did not find a search that goes on to any height, or one for the ends of a curtain.

## 17. Next: proposals

1. **Conjecture 20 (my recommendation).** Try to prove that the crossings must grow from line to line near the top. The particle picture is made for this: near the top every line asks the row below for more and more particles at the front, and there are only half as many as squares. A proof would close question 3 of the brief: no curtain that lives for ever from a finite start, at least none whose end repeats every cycle. First step: a faster version of the exact criterion, to get the sixth number.
2. **The row search on the big machine.** On the laptop 8 crossings take one minute, and each further crossing costs about ten times more. The first chains with a fifth line need 11. With a version in C++ this looks possible on the rented machine. It would either find a free end, and so a second highway, or make Conjecture 20 much stronger. This is for the search session, and only if the user wants it.
3. **Write-up.** Pair law, Theorem 10 (no drift by two squares along an axis), the two theorems on corners, and the particle picture. Needs the user's yes.
4. **More on corners.** Can the tip of a repeating corner step back? If not, all walls of a spiral with four convex corners are equally fast.
5. **Laws of higher order.** Degree 3 gives nothing new on the $4\times4$ torus. The next candidate is degree 4, a "second digit" of the pair law.

## 18. Sources

- A. Jillhewar, *Finite-support periodic highways of Langton's ant*: <https://atharva12456.github.io/langtons-ant-highway/paper.pdf>
- H. Ke, `langtons-ant-core`: [growth](https://github.com/kehao95/langtons-ant-core/blob/HEAD/wake_synthesis/proof/periodic-growth-closure.md), [trails, general](https://github.com/kehao95/langtons-ant-core/blob/HEAD/wake_synthesis/verification/general_wake_parity/PROOF.md), [trails, axis](https://github.com/kehao95/langtons-ant-core/blob/HEAD/wake_synthesis/paper/axis-wake.tex), [clock modulo 16](https://github.com/kehao95/langtons-ant-core/blob/HEAD/phase_cocycle/paper/main.tex)
- Aether-254, `langtonsant`: [periods and conditions](https://github.com/Aether-254/langtonsant/blob/main/research/period-138/README.md), [$P\ge42\max$](https://github.com/Aether-254/langtonsant/blob/main/artifact/dot-2026-12-12-axis-forty-two/README.md), [axis drift](https://github.com/Aether-254/langtonsant/blob/main/artifact/dot-2026-12-12-axial-period-168/README.md), [walls](https://github.com/Aether-254/langtonsant/blob/main/research/spiral-walls/forward/README.md), [corners](https://github.com/Aether-254/langtonsant/blob/main/research/spiral-walls/corners/README.md), [corners run backwards](https://github.com/Aether-254/langtonsant/blob/main/research/spiral-walls/reverse/PROOF.md), [record pairs](https://github.com/Aether-254/langtonsant/blob/main/RecordPair.lean), [second visits](https://github.com/Aether-254/langtonsant/blob/main/RecordSupport.lean), [slips along a front](https://github.com/Aether-254/langtonsant/blob/main/research/dual-front-results-2026-11-22.md) (in Chinese)
- D. Duncan, *Affine invariants and exact recurrence scales for Langton's ant on a torus*: <https://doi.org/10.5281/zenodo.24489039>
- T. S. McNamara, *Invariant mining, stage 2*: <https://github.com/timClicks/turmite-autoresearch/blob/HEAD/experiments/archive/2026-10-invariant-mining-snf/README.md>
- J. Miller, *ant-conservation-laws*: <https://github.com/josh150/ant-conservation-laws>
