# CJE 模板迁移交付与核验记录

日期：2026-11-03。

## 交付对象

- 编辑工程：`C:\Users\24127\Desktop\CSLatex - v2\cje_migrated`。
- 入口：`main.tex`。完整编译：`pwsh -NoProfile -File .\build.ps1`。
- 已保存预览：`C:\Users\24127\Desktop\CSLatex - v2\output\releases\HQC_AKE_CJE_layout_20261103.pdf`，19 页。
- SHA-256：`83EB8FEF36051C359C18B2D2A99087BCE6DB388C8E71BD3FF52BC7771B86CEE8`。

## 已核验

- 官方 `cjeart.cls` 和 `cjereport.bst` 与下载原件逐字节相同，校验值见 JSON 核验记录。
- 完整编译退出码为 0；33 条参考文献正常生成；无未定义引文、作者引用警告、重复标签、字体替换和正文公式/表格水平越界警告。
- 45 个独立公式环境忽略换行、对齐和字号指令后，数学内容与迁移前快照一致；全部原有标签保留。
- 已检查全文页面缩略图及首页、预备知识表、查询表、协议图、安全公式、验证表、性能图表和参考文献的整页渲染。
- 根目录原论文主文件、活动章节及原参考文献未被覆盖。本轮未改变协议、模型、假设、定理、创新性或实验数字，未更新底层 HQC 版本。

## 具体实施

- `main.tex`：接入官方类、T1 字体编码、CJE 摘要命令和官方编号制参考文献；修复字符字体回退。
- `sections/02_related_work.tex`、`03_preliminaries.tex`、`04_system_model.tex`、`07_symbolic_verification.tex`：宽表使用模板支持的通栏环境；符号表只调整长符号组的断行。
- `sections/04_system_model.tex`、`05_protocol.tex`、`06_security_analysis.tex`：长公式断行和对齐；协议图改用通栏环境。
- `references_cje.bib`：由原始数据库生成兼容视图，8 个报告条目通过 misc 和 howpublished 输出，原机构、报告号等元数据保留；官方参考文献样式未修改。
- `prepare_cje_sources.py`、`build.ps1` 和 `.vscode/settings.json`：为当前工程建立可重复编译入口。

## 保留的缺口

1. 源稿既存四个引用目标缺失，共六处：`tab:exposure-matrix`、`eq:hidden-source-coverage`、`eq:exp-k1`、`eq:exp-k2`。该内容留待安全审计决定；没有补造定义或删除引用。
2. 官方模板默认卷期、年份、DOI、收稿日期分隔符原样保留，当前不是已经匿名处理的正式投稿文件。
3. 日志仍有输出例程的轻微盒宽警告；无正文水平越界警告。官方类最小示例也复现同类输出警告；不通过改类文件消除。
4. A1–A8 的技术内容修改、新版实现和实验重测状态不因模板迁移而改变。

## 下一步

在此版式下继续第三节的内容修订，沿用逐节确认和实施流程；原活动审计基线不自动切换到排版预览。
