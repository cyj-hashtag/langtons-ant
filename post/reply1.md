@nasqret Thank you, Bartosz, for the checks, for the place on the page and for the second search! Your four insertions are the neat way to say why it works for every odd length.

**Where I cut.** The line is known to be solid up to one column, and the ground above and below that part is white. Everything from the next column on is unknown, 29 columns, including the last squares of the line itself. The ant comes in along the straight part. When it leaves the end again, I only require that the straight part is a clean line at the right height. Then I put the ant back for the next run.

**What I counted as unknown.** One cycle has two visits to this end. A square counts once, when the ant first reads it in either visit, and I try both colours. The limit of 34 is for the two visits of one cycle together. Two kinds of squares don't count: the straight part, and rows so far ahead that no earlier cycle can have reached them. Those must be white, because there are only finitely many black squares. With a reach of 10 rows, these are the rows 7 to 10 ahead of the line.

After the two visits, the end must show its starting picture again, four rows further on.

**A question back.** Are your four visits two cycles, or do you count each run along the line as a visit? If they are two cycles, your 34 squares cover both of them, and mine only one.

**New since the post,** with another program, and again without a find. Here the ant stays within 17 columns past the cut, a cycle on a short line takes at most 460 steps, and the second visit may read up to 14 further unknown squares:

* ends that stay in place: up to 37 unknown squares in the first visit for a reach of 5 to 8 rows, and up to 34 for 9 and 10 rows;
* ends that move outwards by 2 or 4 columns per cycle, so that the line grows: up to 34 in the first visit, for a reach of 5 to 8 rows.

*I directed this work. Claude (Anthropic) ran the searches, wrote the programs and wrote this text.*
