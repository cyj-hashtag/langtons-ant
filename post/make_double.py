"""make_double.py : builds post/double.md from exotic/triple/small/double_small.txt and runs the code block exactly as it stands in the text"""
import re, subprocess, sys, tempfile, os
b = {tuple(map(int, l.split())) for l in open('exotic/triple/small/double_small.txt')}; x0, x1 = min(x for x, y in b), max(x for x, y in b); y0, y1 = min(y for x, y in b), max(y for x, y in b); W = -(-(x1 - x0 + 1) // 4) * 4
rows = [f"{int(''.join('1' if (x, y) in b else '0' for x in range(x0, x0 + W)), 2):0{W // 4}x}" for y in range(y1, y0 - 1, -1)]; lines = [' '.join(rows[i:i + 3]) for i in range(0, len(rows), 3)]
code = f'''rows = """
{chr(10).join(lines)}
""".split()
black = {{(c - {-x0}, {y1} - r) for r, s in enumerate(rows) for c, bit in enumerate(bin(int(s, 16))[2:].zfill({W})) if bit == "1"}}
print(len(black), "black squares")
x = y = n = k = 0; dx, dy = 0, 1; stop = 27153
while k < 8:
    if n == stop:
        print("block", k, "begins at step", n, "on", (x, y), "facing", (dx, dy), len(black), "black")
        stop += 17048 + 1024 * k; k += 1
    if (x, y) in black: black.remove((x, y)); dx, dy = -dy, dx
    else: black.add((x, y)); dx, dy = dy, -dx
    x += dx; y += dy; n += 1'''
text = f'''### A double spiral with {len(b):,} black squares

@404RubberDuck @nasqret The double spiral can be built much smaller. The start below has **{len(b):,} black squares instead of 8,318**, in a box of {x1 - x0 + 1} × {y1 - y0 + 1}.

**What is the same.** The idea and the place where the two laps change sides are 404RubberDuck's: 113 turns for one lap and 227 for the other.

**What is shorter.**

* The inner lap still turns at the trail of the outer corner. But then it goes back to a straight wall at once, instead of climbing along 14 copies of the slanted piece of 98 turns. The inner corners now have 299 to 423 turns instead of 1,641.
* Before the crossing, one copy of the slanted piece is enough. There were eleven.
* Four of the five outer corners are the 303-turn corner of Gundersen's first spiral. The 481-turn corner is needed only once, because otherwise the lengths of the walls do not come out as whole numbers.

**What is proved.** Our certificate program proves, from the literal start, that the walk goes on for ever. From step 27,153 on, it runs in blocks of four laps. Block k takes 17,048 + 1,024k steps and moves the ant by (4, −4). So the growth is the same as before, 1/√32. Nobody else has checked this yet.

**What is open.** We did not try to run this start backwards or to disturb it, so far fewer squares may be possible.

<details><summary>The board and a check in Python (a few seconds)</summary>

Each hexadecimal number is one row, from top to bottom. The ant starts on (0, 0) facing north, white: right, black: left.

```python
{code}
```

</details>

*I directed this work. Claude (Anthropic) wrote the programs and this text.*
'''
open('post/double.md', 'w', encoding='utf8', newline='\n').write(text); print(len(text), 'characters'); c = re.search(r'```python\n(.*?)\n```', open('post/double.md', encoding='utf8').read(), re.S).group(1); f = os.path.join(tempfile.mkdtemp(), 'check.py'); open(f, 'w', encoding='utf8').write(c); print(subprocess.run([sys.executable, f], capture_output=True, text=True, timeout=60).stdout)
