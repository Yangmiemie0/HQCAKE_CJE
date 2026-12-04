# §6.4 Mutual Authentication and Key Confirmation（双向认证与密钥确认）

最终确认稿。英文正文见[正式 TeX 片段](../../output/tex/section64_auth_confirmed_20261203.tex)，下列中文与之对应。[旧段清理片段](../../output/tex/section64_legacy_bridge_20261203.tex)保留尚未改写的前向保密和量子证明实际使用的历史记号。

## 定理

设 \(\mathcal A\) 为经典 ROM 下定义 4 的认证实验中的 PPT 敌手。令 \(n=Q_A+Q_B\)，记 \(\ell_{\mathrm{tag}}\) 为确认标签的位长。在第 6.1 节的假设下，

\[
\Pr[\mathsf{BadAuth}]
\le B_{\mathrm{bad}}+\sum_{m\in\mathcal M}\Bigl(
D_m^{\mathrm{auth}}
+2n\,\operatorname{Adv}^{\mathrm{PRF}}_{\mathsf{MAC}}(\mathcal B_{\mathrm{MAC},m})
+n\,2^{-\ell_{\mathrm{tag}}}\Bigr).
\]

其中，\(B_{\mathrm{bad}}\) 沿用第 6.3 节的形式，签名归约在本节的认证实验中实例化。\(D_m^{\mathrm{auth}}\) 为对下文定义的认证失败指示量 \(E_m\) 应用引理 3 和引理 4 的合计损失。

## 证明

若 \(n=0\)，不存在接受事件，所述上界直接成立。以下设 \(n\ge 1\)。

**Game \(\mathcal G_0\)（游戏 \(\mathcal G_0\)）。** 运行定义 4 的实验。首次出现满足 \(\mathsf{AuthFresh}(\pi;H_t)\) 且违反定义 4 的本地接受时，立即停止，并将该时点记为 \(t_\star\)。若未出现此类接受，则运行至 \(\mathcal A\) 终止。这一停止规则保持 \(\Pr[\mathsf{BadAuth}]\) 不变。该规则可在概率多项式时间内执行，只使用引理 2–4 允许读取的查询历史、签发记录、本地事件及已派生的会话密钥。

**Game \(\mathcal G_1\)（游戏 \(\mathcal G_1\)）。** 仅当截至 \(t_\star\) 尚未发生 \(\mathsf{BadForge}\)、\(\mathsf{BadNonce}\) 或 \(\mathsf{BadTrColl}\) 时，才计入该次失败。被排除的失败执行的概率至多为 \(B_{\mathrm{bad}}\)。与第 6.3 节一致，\(\neg\mathsf{BadForge}\) 与新鲜性条件 5 保证接受会话使用诚实签发的身份封装公钥。在 \(\neg\mathsf{BadNonce}\) 下，跨角色随机数比较保证部分匹配的响应方使用发起方先前生成的临时公钥。将表 7 中的测试角色读作接受角色，并在 \(H_{t_\star}\) 中执行贡献选择。沿用第 6.3 节的 \(r/s\) 分支选择和目标元组，因此 \(|\mathcal M|\le 4N_{\mathrm{IE}}^2Q_{\mathrm{mix}}+Q_AQ_B\)。

每个游戏在各自的执行历史中应用停止规则。若首次违反定义 4 的新鲜接受发生在 \(t_\star\)，截至该时点三个坏事件均未发生，且选择规则在 \(H_{t_\star}\) 上选出 \(m\)，则该执行属于 \(C_m\)。\(E_m\) 当且仅当执行属于 \(C_m\) 时为 1。无此类接受或归约中止时输出 0。\(\mathsf{BadTrColl}\) 仅凭公开 \(H_{\mathrm{tr}}\) 查询记录和本地的 \((T_0,\mathsf{th})\) 记录判断，无需读取引理 4 的私有表。各类别构成 \(\mathcal G_1\) 所计入失败的一个划分，因此

\[
\Pr[\mathsf{BadAuth}]\le B_{\mathrm{bad}}+
\sum_{m\in\mathcal M}\Pr_{\mathcal G_1}[E_m=1].
\]

归约在执行前固定 \(m\)，在停止时计算 \(E_m\)。考虑未施加引理 3 的中止限制时，\(\mathcal G_1\) 中任一满足 \(E_m=1\) 的执行。若在 \(t_\star\) 前发生被禁止的成功揭示，或指定索引通过 \(\mathsf{CreatePeer}\) 注册，该事件必已记录在 \(H_{t_\star}\) 中，并排除 \(m\)，与 \(E_m=1\) 矛盾。对不存在的会话，查询仍按第 4.2 节返回 \(\bot\)。因此，中止限制不会截断任何本可输出 \(1\) 的执行，\(\Pr[E_m=1]\) 保持不变。

**Game \(\mathcal G_{2,m}\)（游戏 \(\mathcal G_{2,m}\)）。** 对 \(E_m\) 应用引理 3。指定封装和指定私钥对挑战密文的每次解封装，均使用同一个独立均匀的 \(K^\star\)。

**Game \(\mathcal G_{3,m}\)（游戏 \(\mathcal G_{3,m}\)）。** 对含有被追踪贡献的密钥派生调用应用引理 4。在 \(C_m\) 中，接受会话或者以 \(K^\star\) 为指定封装的输出，或者从指定私钥对同一密文的解封装取得 \(K^\star\)，因此其确认密钥来自理想扩展条目。由此得到

\[
\bigl|\Pr_{\mathcal G_1}[E_m=1]-\Pr_{\mathcal G_{3,m}}[E_m=1]\bigr|
\le D_m^{\mathrm{auth}}.
\]

**Game \(\mathcal G_{4,m}\)（游戏 \(\mathcal G_{4,m}\)）。** 对至多 \(2n\) 个不同的理想确认密钥条目 \((t,\mathsf{info}_{\mathrm{cfm},d})\)，其中 \(d\in\{A,B\}\)，按首次创建顺序编号。将条目 \(u\) 下的 MAC 替换为独立随机函数 \(F_u\)。区分器 \(\mathcal B_{\mathrm{MAC},m}\) 从 \(\{1,\ldots,2n\}\) 均匀选取 \(u\)。较早条目使用理想函数，较晚条目用本地均匀采样的密钥执行真实 MAC。

单密钥 MAC PRF 挑战者的均匀密钥隐式提供条目 \(u\) 的确认密钥。第 4.2 节的揭示接口均不直接返回该密钥，因此 \(\mathcal B_{\mathrm{MAC},m}\) 通过挑战预言机完成条目 \(u\) 的所有生成和验证。若条目 \(u\) 始终未创建，区分器不向挑战预言机查询。每个本地会话在该方向至多执行一次 MAC 计算，因此挑战查询数至多为 \(n\)。按条目索引路由，无需检测密钥碰撞。望远镜求和得到该步损失至多为 \(2n\operatorname{Adv}^{\mathrm{PRF}}_{\mathsf{MAC}}(\mathcal B_{\mathrm{MAC},m})\)。

考虑 \(C_m\) 中一次执行所对应的验证，设理想 MAC 条目及输入为 \(u^\star\) 和 \(X^\star\)。若该二元组有在先生成记录，由算法 8–9 的角色分工与方向标签可定位互补角色的来源事件。在先生成与本次验证均求值 \(F_{u^\star}(X^\star)\)，因此通过验证的标签等于该来源事件记录的标签。由编码单射性及 \(\neg\mathsf{BadTrColl}\) 可得相同的 \(T_0\) 和 \(\mathcal P\)，且双方均为诚实身份、互为预期对端。对响应方接受，\(X^\star\) 同时绑定 \(\tau_B\)。两会话共享 \(t^\star\) 和 \(\mathsf{th}\)，故由 \(R_{t^\star}(\mathsf{info}_{\mathsf{SK}}^\star)\) 派生相同的会话密钥。在 \(\neg\mathsf{BadNonce}\) 下，同角色的两个来源不能共享同一 \(T_0\)。两个不同的同方向接受也不能共享同一个来源，否则它们会共享 \(T_0\) 并重复接受方角色的会话随机数。故该接受满足定义 4。

辅助实验 \(\mathcal H_{4,m}\) 直接拒绝在理想化二元组 \((u,X)\) 上没有在先生成记录的验证，只记录提交的标签。该二元组首次用于生成之前，实验既不采样也不泄露 \(F_u(X)\)，命中由分析单独判定。对每次记录的比较，给定当时的历史，理想标签独立于所提交的猜测且均匀分布，即使该二元组之后才用于生成。按照算法 9–10，此类比较至多发生 \(n\) 次。将 \(\mathcal G_{4,m}\) 和 \(\mathcal H_{4,m}\) 耦合到同一组理想标签，两实验在首次记录的猜测命中相应理想标签之前保持一致。

若 \(\mathcal H_{4,m}\) 中 \(E_m=1\)，则指定验证必然通过，因此必有在先生成记录，并由上述推导满足定义 4。这与 \(E_m=1\) 矛盾，故 \(\Pr_{\mathcal H_{4,m}}[E_m=1]=0\)。应用并合界可得

\[
\Pr_{\mathcal G_{4,m}}[E_m=1]\le n\,2^{-\ell_{\mathrm{tag}}}.
\]

对各目标类别的上界求和，并加上 \(B_{\mathrm{bad}}\)，即得定理。在第 6.1 节的假设（包括 MAC 的 PRF 安全性）成立、实验规模为多项式、\(\delta_{\mathrm{HQC}}\) 可忽略，且 \(\ell_r,\ell_s,\ell_N,\ell_{\mathrm{tr}},\kappa,\ell_{\mathrm{tag}}\) 随 \(\lambda\) 超对数增长时，右端可忽略。因此，协议在经典 ROM 中满足定义 4。 \(\square\)

**Directional KCI（方向性密钥泄露冒充抵抗）。** 当接受方的长期材料已暴露、预期对端的长期材料仍未暴露，并且接受会话的临时输入未被揭示时，在 \(\mathsf{AuthFresh}\) 下，证明对发起方接受采用 \(K_1\) 的 \(r\) 分支，对响应方接受采用 \(K_2\) 的 \(r\) 分支。接受对应在先的标签生成事件，因此发起方接受时，响应方仍可能在等待 \(M_3\)。

## 替换与核验

- 从活动第 6 节源码中的旧桥起始注释开始，替换至 §6.5 的小节标题之前。按顺序粘贴新版 §6.4 正文和历史记号桥，保留 §6.5 标题及其后正文。
- 在旧量子段保留 \citep{PanWagnerZeng2023}，将其后从 “Partnership, exposure, freshness…” 到 “…remain as in the ROM argument.” 的旧句替换为下行。

~~~tex
Partnership, exposure, and freshness follow the ROM model. The bounds below use the historical selectors in Eq.~\eqref{eq:rom-selectors} and the historical same-role nonce collision event.
~~~
- 独立预览和原稿基线均按正式流程完成三轮 XeLaTeX 和一轮 BibTeX，退出码为 0。预览共 27 页。已逐页渲染检查第 19–21 页，新增双栏公式无越界，式（13）的编号与公式同行，§6.4 证明末尾仅有一个证毕符号。
- 新 §6.4 主界为式（13）。量子附录使用的旧身份派生界与旧复用界分别为式（14）和（15），后续量子段使用的历史选择因子为式（16）。§6.5 标题和标签可解析。
- 无新增未定义引用、引文或重复标签。旧引理 5 删除后，§6.3 后方对旧贡献覆盖式的不解析引用随之移除。预览中仍有三个原有缺失目标：eq:exp-k1、eq:exp-k2、tab:exposure-matrix。
- [预览 PDF](../../tmp/section64-preview-final-20261203/build/main.pdf) 的 SHA-256 为 BE2341760B7154EFCD92DAC4E9F332F94800EE3498C2382164F76897C9CD9AAD。活动源码与独立基线逐字节一致。
