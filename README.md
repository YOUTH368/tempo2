# tempo2

Junyan Huang · Wenzhou University · 数学论文与 Lean 证明归档 · 2026-12-19

[下载完整数学资料包](Huang-mathematics.zip) · [15 个来源与固定提交](SOURCES.md) · [全部问题目录](results/PROBLEM-INDEX.md) · [文件校验表](SHA256SUMS)

## 三篇论文

论文 | 预印本与源码 | SIAM 排版稿与历史快照
--- | --- | ---
Steinerberger §28 欧氏距离方差 | [PDF](results/manuscripts/variance/preprint.pdf) · [LaTeX](results/manuscripts/variance/) | [审稿版](editions/variance/Review.pdf) · [源文件](editions/variance/)
REGS 超图换边 | [PDF](results/manuscripts/hyper/preprint.pdf) · [LaTeX](results/manuscripts/hyper/) | [审稿版](editions/hyper/Review.pdf) · [源文件](editions/hyper/)
REGS 毛毛虫树 | [最新版 PDF](https://github.com/YOUTH368/regs-caterpillar-twins/blob/main/caterpillar-twins.pdf) | [Lean 快照](editions/trees/Lean-snapshot.zip)

距离方差与超图换边两篇预印本保留 2026-12-18 的版本。审稿版指期刊格式的稿件，未据此声明已投稿或通过同行评审。各项目的作者、许可、原始问题、已知结论和未解决部分以对应文件为准。

## 形式化证明与后续进展

- [三稿 Lean 补充工程](results/manuscripts/audit/) · [证明对照表](results/manuscripts/Proof-map.md) · [复核报告](results/manuscripts/Lean-review.md) · [可下载的 Lean 复核包](results/manuscripts/Lean-review.zip)
- [距离方差全维结果](results/STEINERBERGER-28.md) 包含超出预印本范围的唯一性证明。另见[球壳几何](results/steinerberger-28-shell-geometry/)和[独立仓库快照](snapshots/steinerberger-28-distance-variance.zip)。
- [超图换边](results/regs-hypergraph-switches/)和[毛毛虫树](results/regs-caterpillar-twins/)各保留原项目、独立仓库快照及论文扩展。
- [汇总仓库快照](results/)含 WOWII、REGS、Steinerberger 系列及阶段性证明。部分项目记录已知结论的复核或局部进展。三稿复核记录的覆盖范围不自动延伸至其他项目。
- [原始声明对照](editions/theorems.md) · [早期提交索引](editions/commit-index.md) · [原文件散列](editions/proof-files.csv)。附带的 prepare_pnt.py 是历史准备脚本，使用原始开发目录结构。已生成的 PNT 模块及许可在补充工程内。

## 验证

完整包内含本页、来源索引、本仓库研究文件及 SHA256SUMS，外部另附压缩包散列。用 Python 3.10 或以上版本运行 python results/manuscripts/verify_snapshot.py 检查三稿归档。完整重编方法见[复现说明](results/manuscripts/README.md)。本次归档核对文件及既有日志，未重新编译全部项目。保留源文件及现有许可，未打包 Git 历史、工具链缓存和私人通信。
