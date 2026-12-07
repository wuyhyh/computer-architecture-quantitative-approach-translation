# Codex 翻译协作规则

1. 每次会话先读 `README.md`、`TRANSLATION_STANDARD.md`、`PROGRESS.md`、`glossary.yaml`、`metadata/pdf-findings.md` 和待处理部分的 `metadata/structure.md`；按 `PROGRESS.md` 的当前状态继续。第 1 章 1.1、1.2 已通过人工验收并正式采用。内部翻译单元完成后应立即继续下一个单元；任务完成边界以用户当前指定的章节或附录范围为准。本次完成整个附录 B 后停止，不开始附录 C。
2. PDF 是唯一原文依据。`source/units/` 是可编辑的提取工作稿；先对照原页校正阅读顺序、公式、表格、图中文字及脚注，再翻译。任何自动提取都不能当作准确原文。
3. 由当前 Codex 直接逐句翻译。只用确定性程序处理解析、资源、格式和结构审计；不调用外部翻译模型，不搭建多 Agent 或调度系统。
4. 工作单元原则上按 `metadata/structure.md` 的 `.open` 与小节划分。太长时再以连续物理页段分割，并在 `PROGRESS.md` 记清边界。章内目录、案例、习题、附录、参考文献与索引均在覆盖范围内。附录 L 只有原 PDF 所给的在线地址，不补造正文。
5. 源文与译文均使用 `<!-- page: 19 -->` 物理页标记；整理后每个自然段、标题、列表项、图注、公式或代码块使用稳定 `<!-- src: P0019-01 -->` 标记。为保持 Markdown 表格可渲染，复杂表格可以整表为一个单元，但须逐格核对。跨页段落以起始页编号并在审计记录中注明；同一物理页可以属于相邻两个小节，不为了标记数强行拆断句子或公式。
6. 译文放 `translation/units/`；源文放 `source/units/`；资源放 `assets/extracted/`。翻译正式文本不得混入 Codex 解释。图中文字可保留原图并在相邻译文提供忠实译注，须逐项审查。
7. 单元完成后运行 `python3 tools/book.py audit <单元>`，再直接对照 PDF 做语义复核；把结果和未决事项写入 `reports/`、`PROGRESS.md`。章完成后核对章目录、案例、习题、图表、公式、脚注及页段，更新章状态。
8. 原著疑似笔误、目录冲突和难判术语记录到 `ISSUES.md`，保留原文含义，不擅自修正。术语新增或改变先核对上下文，再更新 `glossary.yaml`。
9. 原 PDF 不修改。旧工程 `/home/wuyuhang/linux-memory-manager-translation` 只读。PDF、原文全文、完整译文和提取资源已被 `.gitignore` 排除，勿上传公开仓库。工程文件可单独版本管理；私人译稿请自行保存在私有存储。

