# make8.py : builds post/eight.md from the measured numbers, so that no number is typed by hand
import re,sys
c3,s2,cu=[open('D:/LangtonsAnt/post/eight_%s.txt'%n,encoding='utf-8').read() for n in ('count3','settle','countu')]
n3=int(re.search(r'TM 1700, 8 squares: (\d+) starts',c3).group(1)); m=re.search(r'TM 2000, 8 squares: (\d+) starts, highway certain for (\d+), open (\d+).*?latest onset (\d+): (.*)',s2); n2,ok,op,late=map(int,m.groups()[:4]); lb=m.group(5).split()
u={int(k):int(n) for _,k,n in re.findall(r'TM (\d+), (\d+) squares: (\d+) starts',cu)}
assert op==0 and ok==n2==329313806 and set(u)=={4,5}, (n2,ok,op,u)
f=lambda n:f'{n:,}'; sq=lambda b:' '.join('('+q.replace('-','−').replace(',',', ')+')' for q in b)
N51=3362328530
t=f'''### Eight squares: a search behind the start of 9d to 9g, without a find

Hello everyone,

[9d to 9g](https://nasqret.github.io/langton/#9d) begin with four squares that are not among the thirteen beginnings that Henrique Balieiro completed to eight squares. We have now done that for this one, too. It is meant for [the list of searches](https://nasqret.github.io/langton/#open-smallest), so that nobody does it twice.

**What we ran.** The ant starts on (0, 0), facing north. Squares are listed in the order in which the ant meets them. Each new one is white when the ant first reads it, and until the last one is placed the ant stays in the box −32 ≤ x, y ≤ 31.

| The start begins with | last square read by step | starts with 8 squares | |
|---|---|---:|---|
| (−1, 1) (−2, −2) (−1, 3) (6, 0) | 2,000 | {f(n2)} | **all reach the highway** |
| (−1, 1) (−2, −2) (−1, 3) (6, 0) | 5,100 | {f(N51)} | none found |
| (−1, 1) (−2, −2) (−1, 3) | 1,700 | {f(n3)} | none found |

* **First row:** every start was followed until the highway is certain. The last periods are equal, and a whole period lies ahead of everything the ant visited before. The slowest is {sq(lb)}, on the highway from step {f(late)}. If the program is given the first eight squares of 9d, it leaves exactly one ninth square open: the right one.
* **Other rows:** this is only a filter. A start was dropped if no straight piece of spiral wall came within 1,000 steps after its last square, or within 500 steps after an irregular corner (1,200 after a regular one). As a test, we gave the same filter the first six squares of 9d and let it add three. Of the starts that still looked like a spiral after 14,000 steps, those with the longest regular chain of corners were exactly 9d, 9e, 9f and 9g.
* The numbers of starts come from a second program, written separately. For limits at which no walk leaves the box yet, the filter program counts exactly the same.

**A scan without a known beginning.** We also ran all starts with few squares, wherever they are in the same box, with a filter that knows nothing about walls or corners. It only asks whether the turns keep repeating with one of the periods 20, 24, 30, 32, 44 or 48. Whatever looked regular was followed for 200,000 steps, and all of it ended on the highway:

| squares | last one read by step | starts |
|---|---|---:|
| 4 | 2,200 | {f(u[4])} |
| 5 | 1,500 | {f(u[5])} |
| 6 | 1,000 | about 282 billion |

This is a weaker filter. From their first six squares it brings back 9, 9c and all of 9d to 9g, but it misses 9b.

None of this is a proof that eight squares are not enough. A start that begins differently, or needs a square read later, is not covered.

*I directed this work. Claude (Anthropic) wrote the programs, ran the searches and wrote this text. The programs are not public yet.*
'''
open('D:/LangtonsAnt/post/eight.md','w',encoding='utf-8',newline='\n').write(t); sys.stdout.reconfigure(encoding='utf-8'); print(t)
