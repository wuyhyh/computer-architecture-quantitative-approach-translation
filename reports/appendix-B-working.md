# 附录 B 翻译工作记录

- 原始 PDF 完整物理页范围：723–792。末页 792 仅有 “This page intentionally left blank”；译文仍需注明。
- B.open：723–724 页目视核对目录九项、标题页引文。源文与译文 12 个稳定标记同序，`python3 tools/book.py audit B.open` PASS；术语按第 2 章现有译法。
- 后续单元：B.1 起连续处理；B.7/B.8 共用物理页 783，按页内标题裁分。
- B.1：实际延至物理页 738，B.1/B.2 共享该页。源译共 124 个稳定标记同序，`python3 tools/book.py audit B.1` PASS。图 B.1–B.6 均从原页裁取；图 B.1、B.4、B.6 另按原页逐格重建中文表。复核了内存停顿公式、两道例题、四个缓存组织问题、写入策略、Opteron 地址字段和跨页段落。原印疑点见 APPB-01–03。
- B.2：实际延至物理页 745，B.2/B.3 共享该页。`python3 tools/book.py audit B.2` PASS。三道例题的参数、计算步骤和原印结果逐页核对；图 B.7 及图内 12 条公式完整转写。原印数值和结论冲突见 APPB-04–06。
- B.3：物理页 745–764，B.3/B.4 共享 764 页。`python3 tools/book.py audit B.3` PASS。六项基本高速缓存优化、公式、图 B.8–B.18 均与原 PDF 核对；图 B.8、B.11–B.13、B.18 的数据表逐格核对。原书疑点另记 `ISSUES.md`。
- B.4：物理页 764–773，B.4/B.5 共享 773 页。`python3 tools/book.py audit B.4` PASS。图 B.19–B.25 对照 PDF 裁取并提供图中文字译注；图 B.20、B.22 的表格逐格转写；地址转换公式和跨页段落核对。
- B.5：物理页 773–781，B.5/B.6 共享 781 页。`python3 tools/book.py audit B.5` PASS。IA-32 保护环、调用门、Opteron 多级页表及图 B.26–B.28 对照 PDF；图 B.28 的参数表逐格核对。
- B.6：物理页 781–783，B.6/B.7/B.8 共享 783 页。`python3 tools/book.py audit B.6` PASS。三项陷阱、图 B.29 的九列数据表和完整资料出处对照 PDF。
- B.7：物理页 783。`python3 tools/book.py audit B.7` PASS。结束语两段已按原页核对；继续 B.8 及全部习题。
- B.8：物理页 783–792。`python3 tools/book.py audit B.8` PASS。历史说明、补充参考文献、习题 B.1–B.15、图 B.30–B.35 的表格及第 792 页有意留白说明均对照原 PDF；原书分值和图注冲突记 APPB-09。
