# 第5.2节公式迁入算法：配套引用修改

此文件与 section52_layout_candidate_20261113.tex 配套，仅为待确认稿。
正式 sections/05_protocol.tex 和 sections/06_security_analysis.tex 均未替换。

采用5.2候选稿后，在 sections/06_security_analysis.tex 中执行一次查找替换，共2处：

原文：
~~~tex
Eq.~\eqref{eq:combiner}
~~~

替换为：
~~~tex
Algorithm~\ref{alg:derive-session-keys}, line~\ref{algline:combiner}
~~~

组合式现位于算法6第5行；行号采用自动引用，且设有该行的跳转锚点。
这两处只改变定位方式，不改证明命题、条件、推导或结论。
