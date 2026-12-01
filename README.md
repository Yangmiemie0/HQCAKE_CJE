# HQCAKE_CJE

这是CJE模板论文的独立修改工程，原工程保留为历史来源。后续论文和三个工作文档统一在本目录维护。

## 打开与编译

用新的VS Code窗口打开本文件夹，或打开`HQCAKE_CJE.code-workspace`，然后编辑`main.tex`及`sections/`。
使用已配置的CJE编译方案；也可在本目录终端运行：

```powershell
pwsh -NoProfile -File .\build.ps1
```

输出为`build/main.pdf`。摘要编辑`sections/00_abstract.tex`，参考文献编辑`references.bib`；首页命令和兼容参考文献视图由脚本生成。

## 三个同步文档

- `HQC_PAPER_WORKING_STATE.md`：当前状态和唯一下一步。
- `HQC_PAPER_AUDIT_MATRIX.md`：审计、代码交付、用户应用和复核阶段。
- `HQC_PAPER_AUDIT_ARCHIVE.md`：只追加的历史记录。

官方`cjeart.cls`和`cjereport.bst`保持原样。仅复制主文件实际载入的章节及所需资源，不携入章节目录中的旧稿、嵌套工程或旧构建缓存。
研究决定和修改守则位于`project/`；旧控制记录置于`project/history/`，不能作为当前状态。编译与迁移核验记录位于`project/workspace/`。

本次只建立独立工作区并验证编译，不改变协议、安全模型、证明或实验。§3.1精简已检测到用户应用，§3.2仍待讨论确认。
