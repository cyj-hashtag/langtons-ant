# Langton 蚂蚁：找不会建高速公路的小起点

这是 `D:\LangtonsAnt` 和租用机器的私有备份，第一次备份于 2026-12-27。笔记和代码是英文的。

## 先看这几个文件

| 文件 | 内容 |
|---|---|
| `PROGRESS.md` | 总进度、已有结论、怎么继续搜索 |
| `CURTAIN.md` | "幕帘"：蚂蚁来回扫一条黑线 |
| `EXOTIC.md` | 8 格起点能不能来自特殊构造 |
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
2. 原始数据（约 5 GB）压缩成三个文件，在 [Release data-2026-12-27](https://github.com/cyj-hashtag/langtons-ant/releases/tag/data-2026-12-27)。下载后用 Windows 自带的 `tar` 解压：

   ```powershell
   tar -xf laptop-2026-12-27.tar.zst
   ```

   ```powershell
   tar -xf machine-2026-12-27.tar.xz
   ```

   ```powershell
   tar -xf machine-new-2026-12-27b.tar.xz
   ```

   第三个文件只有 12 月 27 日下午之前新增的内容，要最后解压。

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
