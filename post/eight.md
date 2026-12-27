### Eight squares: a search behind the start of 9d to 9g, without a find

Hello everyone,

[9d to 9g](https://nasqret.github.io/langton/#9d) begin with four squares that are not among the thirteen beginnings that Henrique Balieiro completed to eight squares. We have now done that for this one, too. It is meant for [the list of searches](https://nasqret.github.io/langton/#open-smallest), so that nobody does it twice.

**What we ran.** The ant starts on (0, 0), facing north. Squares are listed in the order in which the ant meets them. Each new one is white when the ant first reads it, and until the last one is placed the ant stays in the box −32 ≤ x, y ≤ 31.

| The start begins with | last square read by step | starts with 8 squares | |
|---|---|---:|---|
| (−1, 1) (−2, −2) (−1, 3) (6, 0) | 2,000 | 329,313,806 | **all reach the highway** |
| (−1, 1) (−2, −2) (−1, 3) (6, 0) | 5,100 | 3,362,328,530 | none found |
| (−1, 1) (−2, −2) (−1, 3) | 1,700 | 13,129,167,641 | none found |

* **First row:** every start was followed until the highway is certain. The last periods are equal, and a whole period lies ahead of everything the ant visited before. The slowest is (−1, 1) (−2, −2) (−1, 3) (6, 0) (12, −10) (10, 1) (4, 7) (−12, 7), on the highway from step 260,652. If the program is given the first eight squares of 9d, it leaves exactly one ninth square open: the right one.
* **Other rows:** this is only a filter. A start was dropped if no straight piece of spiral wall came within 1,000 steps after its last square, or within 500 steps after an irregular corner (1,200 after a regular one). As a test, we gave the same filter the first six squares of 9d and let it add three. Of the starts that still looked like a spiral after 14,000 steps, those with the longest regular chain of corners were exactly 9d, 9e, 9f and 9g.
* The numbers of starts come from a second program, written separately. For limits at which no walk leaves the box yet, the filter program counts exactly the same.

**A scan without a known beginning.** We also ran all starts with few squares, wherever they are in the same box, with a filter that knows nothing about walls or corners. It only asks whether the turns keep repeating with one of the periods 20, 24, 30, 32, 44 or 48. Whatever looked regular was followed for 200,000 steps, and all of it ended on the highway:

| squares | last one read by step | starts |
|---|---|---:|
| 4 | 2,200 | 1,422,005,373 |
| 5 | 1,500 | 29,540,006,224 |
| 6 | 1,000 | about 282 billion |

This is a weaker filter. From their first six squares it brings back 9, 9c and all of 9d to 9g, but it misses 9b.

None of this is a proof that eight squares are not enough. A start that begins differently, or needs a square read later, is not covered.

*I directed this work. Claude (Anthropic) wrote the programs, ran the searches and wrote this text. The programs are not public yet.*
