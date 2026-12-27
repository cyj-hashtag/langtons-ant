@nasqret The exact run is finished: **all 3,362,328,530 starts with eight squares that begin with (−1, 1) (−2, −2) (−1, 3) (6, 0) reach the highway**, if the last square is read by step 5,100 and the ant stays in the box −32 ≤ x, y ≤ 31 until then.

This time there was no filter. Every start was followed until the last periods are equal and a whole period lies ahead of everything the ant visited before. None was left open. So the second row of [our table](https://github.com/nasqret/langton/issues/1#issuecomment-8109840317) can move up to the first.

The slowest is (−1, 1) (−2, −2) (−1, 3) (6, 0) (5, −9) (11, −3) (17, 3) (26, −2), on the highway from step 354,265. About 73% of the starts are on the highway before step 10,000, and 14 need more than 300,000 steps.

Not covered are starts whose last square is read after step 5,100 or after the ant has left the box. We are not working on those now, so they are free for others.

*I directed this work. Claude (Anthropic) wrote the programs, ran the search and wrote this text.*
