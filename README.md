# 《Computer Architecture: A Quantitative Approach》第 7 版中文翻译工程

个人学习用的忠实中文翻译工程。第 1–7 章及附录 A 已完成；附录 B–M 尚未开始，当前进度见 `PROGRESS.md`。第 1 章 1.1、1.2 的首次试译已通过人工验收。原书为 John L. Hennessy、David A. Patterson、Christos Kozyrakis 所著，Morgan Kaufmann / Elsevier，ISBN 978-0-443-15406-5。本地 PDF 为 1563 个物理页。

第 1–7 章完整译文分别位于 `translation/chapter-1.md` 至 `translation/chapter-7.md`，附录 A 完整译文位于 `translation/appendix-A.md`；当前状态见 [PROGRESS.md](PROGRESS.md)。源文与分节译文位于 `source/units/`、`translation/units/`；附录 A 完成记录见 [附录报告](reports/appendix-A-completion.md)。

## 从这里恢复工作

1. 读 [AGENTS.md](AGENTS.md)、[翻译规范](TRANSLATION_STANDARD.md)、[进度](PROGRESS.md)、[术语表](glossary.yaml)和 [PDF 调研](metadata/pdf-findings.md)。
2. 根据 [全书结构](metadata/structure.md)和 [逐页映射](metadata/page-map.csv)确认下一单元、物理页和印刷页。`metadata/structure.json` 供程序使用。
3. 按 `PROGRESS.md` 选择单元，运行 `python3 tools/book.py extract <单元>` 提取原文工作稿；章题及章内目录用 `1.open`。`--layout` 可保留版面空格。已存在文件不会被覆盖。
4. 按 PDF 校正工作稿，加入稳定 `src` 标记；逐句写入 `translation/units/<单元>.md`，保留相同页码与 `src` 标记。
5. 运行 `python3 tools/book.py audit <单元>`，再做逐句语义复核，并更新 `PROGRESS.md`、`ISSUES.md` 和必要的章报告。

## 目录

| 路径 | 内容 |
|---|---|
| `metadata/` | 书签、小节、印刷页与 PDF 物理页、解析调研及库存数据 |
| `source/units/` | 从 PDF 提取并人工校正的英文原文单元（本地） |
| `translation/units/` | 中文翻译单元（本地） |
| `assets/extracted/` | 原图或按需截取的图表资源（本地） |
| `assets/pages/` | 审校时按需渲染的原页图（本地） |
| `tools/book.py` | 结构库存、按单元提取和结构审计 |
| `reports/` | 审计记录和初始化报告 |

目录、页码和提取工具只帮助定位。公式、跨栏表格、代码、脚注、索引和图中文字必须对照原 PDF。完整性脚本只能检查结构，不能替代技术与语义审校。

本仓库的 `.gitignore` 排除了版权 PDF、原文工作稿、译文单元和提取资源，防止误传公开仓库。项目无外部 API、模型服务或多 Agent 框架依赖；需要系统安装的 `pdfinfo`、`pdftotext`、`pdftoppm`、`pdfimages` 和 `mutool`。

