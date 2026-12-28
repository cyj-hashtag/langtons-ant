# Langton 蚂蚁：小起点、幕帘和螺旋

[English](README.md) | 中文

这里是三天研究（2026 年 12 月 26 日至 28 日）的笔记、程序和数据，题目来自 [Langton 蚂蚁项目主页](https://nasqret.github.io/langton/)上的未解问题。研究由 cyj-hashtag 指导，程序和文字由 Claude（Anthropic）编写。2026 年 12 月 28 日起暂停。

这些结果都没有经过人工审稿，每一条的可靠程度写在表格最后一列。做得好的、做错的和还没做的，见 [REFLECTION.md](REFLECTION.md)（英文）。笔记和代码都是英文的。

## 结果

| 问题 | 我们得到的 | 可靠程度 |
|---|---|---|
| 8 个黑格能不能让蚂蚁永远不建高速公路？（纪录是 9 个） | **没有找到，也没有排除。** 以 (−1,1) (−2,−2) (−1,3) (6,0) 开头、最后一格在第 5,100 步之前读到的 3,362,328,530 个起点，全部走上高速公路。另外试了约 1.57 万亿个起点，也没有找到。[笔记](PROGRESS.md)、[帖子](post/eight.md) | 前一个数字是精确计算；后一批用了筛选，可能漏掉 |
| 有没有第二种高速公路？ | **幕帘：** 蚂蚁来回扫一条黑线，每个周期往前推四行。一端不需要帮助，另一端每个周期需要一个新的黑格。没有找到两端都不需要黑格的办法。[笔记](CURTAIN.md) | 运动本身是精确验证的，Bartosz 的智能体也验证过；搜索只覆盖有限的几类 |
| 双重螺旋最少要多少黑格？ | **2,560 个。** 之前是 8,318 个（Benjamin Gundersen，双重螺旋的发现者）和 5,929 个（blueprint202609）。[起点](exotic/triple/small/double_small.txt)、[帖子](post/double.md) | 我们的证书程序给出证明，Bartosz 的智能体用自己的程序核对过 |
| 有没有三圈一组的螺旋？ | **没有找到。** 三圈可以在拐角处一层套一层（428 个例子）。还缺一个地方：外面两圈交换位置时，第三圈能从里面通过。[笔记](exotic/triple/NOTES.md) | 每个例子由一个程序找到、另一个程序确认；对缺少部分的搜索只覆盖有限的几类路径 |
| 哪些高速公路可能存在？ | **每个周期移动 (±2, 0) 或 (0, ±2) 的都不存在**，不论周期多长；对 (±1, ±1) 有一个新的短证明。[第 10 节](math/NOTES.md) | 手写证明 |
| 蚂蚁有哪些守恒量？ | **成对律：** 由黑格两两之间的位置关系算出的一个量，模 2 守恒。加上已知的行列守恒律，模 2、二次以内就没有别的了。[第 3、4 节](math/NOTES.md) | 手写证明，做过测试 |
| 螺旋可以有什么样的拐角？ | 两面墙每圈都外移一行时，凸拐角不可能每圈重复一次。两面相同的干净墙之间，拐角总会留下黑格。[第 11、12 节](math/NOTES.md) | 手写证明，做过测试 |

最后三项我们没有在别处见到，但这不能证明它们是新的。

## 自己验证

只需要 Python 3。在仓库文件夹里运行，每条几秒钟：

```bash
python tools/certify.py exotic/triple/small/double_small.txt   # 2,560 格的双重螺旋永远不会停
python curtain_demo.py                                         # 幕帘和它的两端
python math/pairs.py                                           # 成对律和计数规律
python math/corners.py                                         # 拐角的规律
```

`tools/certify.py "x,y x,y ..."` 可以对任何起点尝试证明蚂蚁永远不建高速公路。证明了什么、怎么证明，写在文件开头。

## 已知的错误

- `math/NOTES.md` 第 11 节末尾说"已知的 $V$ 拐角没有每圈重复一次的"，这是错的：Gundersen 第一个螺旋的四个拐角就是。
- 旧笔记和我们关于双重螺旋的帖子把 404RubberDuck 和 Gundersen 写成了两个人，其实是同一个人。
- 旧笔记里有几个"测试过的起点数"偏大，`PROGRESS.md` 写明了是哪些、为什么。

## 文件夹

| 文件夹 | 内容 |
|---|---|
| `engine/`、`gpu/` | 搜索程序（CPU、显卡） |
| `exotic/` | 幕帘、螺旋和其他构造；`exotic/triple/` 是双重和三重螺旋 |
| `math/` | 不靠搜索的数学研究：`BRIEF.md` 是任务说明，`NOTES.md` 是结果 |
| `post/` | 我们在[讨论帖](https://github.com/nasqret/langton/issues/1)里发的内容和核对程序 |
| `tools/` | 证书程序、连接租用机器和备份的脚本 |
| `auto/`、`remote/` | 无人值守时运行的脚本 |
| `machine/`、`runs/` | 日志和搜索状态 |

`exotic/` 里很多脚本写死了我们电脑上的路径（`D:/LangtonsAnt/...`），换一台电脑运行要先改路径。

## 原始数据

约 5 GB，压缩成五个文件，在 [Release](https://github.com/cyj-hashtag/langtons-ant/releases/tag/data-2026-12-27) 里，解压顺序见那里的表格。

## 致谢

感谢 Bartosz Naskręcki 的主页和讨论帖，也感谢他的智能体用自己的程序核对我们的结果。感谢 Benjamin Gundersen（404RubberDuck）发现第一个螺旋和双重螺旋，我们的小螺旋用的是同样的思路、同样的交换方法和同样的外角。也感谢 blueprint202609、Henrique Balieiro、Aether-254、Hao Ke、Daniel Duncan、SyntaxDavi 和 Kenichi Osaki，我们用到或对照过他们公开的工作。他们的文件不在这个仓库里。
