# Langton 蚂蚁：找不会建高速公路的小起点

这里是这个项目的笔记、程序和数据，2026-12-28 起公开。笔记和代码是英文的。研究由 cyj-hashtag 指导，程序和文字由 Claude（Anthropic）编写。

**目前的状态（2026-12-28）**

- 8 格的起点还没有找到，搜索没有做完，也没有证明它不存在。
- 双重螺旋：黑格从 8,318 个减到 2,560 个（`exotic/triple/small/double_small.txt`）。我们的证书程序证明它会一直走下去，还没有别人核对过。思路和两圈交换的位置来自 404RubberDuck，五个外角里有四个来自 Gundersen 的第一个螺旋。
- 三重螺旋：还没有找到，缺一个零件。
- 笔记里写明了哪些已证明、哪些只是测试过、哪些是猜测。写错过的地方也留着，并注明了更正。

## 先看这几个文件

| 文件 | 内容 |
|---|---|
| `PROGRESS.md` | 总进度、已有结论、怎么继续搜索 |
| `CURTAIN.md` | "幕帘"：蚂蚁来回扫一条黑线 |
| `EXOTIC.md` | 8 格起点能不能来自特殊构造 |
| `exotic/triple/NOTES.md` | 双重和三重螺旋 |
| `post/double.md` | 2026-12-28 发到[讨论帖](https://github.com/nasqret/langton/issues/1#issuecomment-8124010722)的双重螺旋，带核对程序 |
| `post/comment.md` | 2026-12-27 发到[讨论帖](https://github.com/nasqret/langton/issues/1#issuecomment-8100774038)的内容，同一文件夹里有核对程序 |

## 文件夹

| 文件夹 | 内容 |
|---|---|
| `engine/`、`gpu/` | 搜索程序（CPU、显卡） |
| `exotic/` | 幕帘和其他构造的程序 |
| `auto/` | 自动搜索和监视脚本 |
| `math/` | 纯数学研究：`BRIEF.md` 是任务说明，`NOTES.md` 是结果 |
| `tools/` | 证明检查、连接租用机器、备份的脚本 |
| `runs/` | 小的日志；大的原始列表在 Release 里 |
| `machine/` | 租用机器上的脚本、日志和搜索状态（`machine/ant/runs/evolve.json`） |

## 恢复

1. 克隆这个仓库。
2. 原始数据（约 5 GB）压缩成四个文件，在 [Release data-2026-12-27](https://github.com/cyj-hashtag/langtons-ant/releases/tag/data-2026-12-27)。下载后用 Windows 自带的 `tar` 解压：

   ```powershell
   tar -xf laptop-2026-12-27.tar.zst
   ```

   ```powershell
   tar -xf machine-2026-12-27.tar.xz
   ```

   ```powershell
   tar -xf machine-new-2026-12-27b.tar.xz
   ```

   ```powershell
   tar -xf machine-new-2026-12-28.tar.xz
   ```

   后两个文件只有当时新增或改动的内容，要按这个顺序最后解压。

3. 要连租用机器，把 `tools/machine.example.sh` 复制成 `tools/machine.sh`，填上地址和钥匙文件。

## 没有放进来的

- 编译好的程序（`.exe`、`.obj`），可以用源代码重新编译。
- 别人的文件（`sources/`），原文都能从[项目主页](https://nasqret.github.io/langton/)找到。
- 租用机器的地址。

## 再备份一次

```bash
bash tools/fetch.sh
bash tools/backup.sh "what changed"
```
