# §6.5 Erasure-Based Forward Secrecy（擦除条件下的前向保密）

最终确认稿。英文正文见[正式 TeX 片段](../../output/tex/section65_fs_confirmed_20261203.tex)，下列中文与之对应。[QROM 历史记号桥](../../output/tex/section65_legacy_qrom_bridge_20261203.tex)仅保留现有量子段及附录仍使用的历史界和标签。

定义 3 仅对第 6.3 节新鲜执行的一个子集按敌手猜测计分。限制计分范围可能消除猜对与猜错概率之间原有的抵消，因此 AKE 优势界不能直接作为前向保密优势界。利用完整匹配及双方临时输入均未被揭示的条件，可以得到仅基于 \(K_3\) 的上界。

## 定理

假设第 6.1 节中 HQC-KEM 的 IND-CCA2 安全性及 \(\mathsf{HKDF.Expand}\) 的 PRF 安全性成立。令 \(H_{\mathrm{comb}}\) 和 \(H_{\mathrm{tr}}\) 为彼此独立且独立于 HQC 随机预言机的随机预言机。对经典 ROM 中的任意 PPT 敌手 \(\mathcal A\)，

\[
\operatorname{Adv}^{\mathrm{FS}}_{\Pi,\mathcal A}(\lambda)
\le B_{\mathrm{FS,bad}}+2\sum_{m\in\mathcal M_{\mathrm{FS}}}D_m^{\mathrm{FS}}.
\]

其中 \(B_{\mathrm{FS,bad}}\) 上界 \(\Pr[\mathsf{BadNonce}\cup\mathsf{BadTrColl}]\)，且 \(|\mathcal M_{\mathrm{FS}}|\le Q_AQ_B\)。分别对 \(W_m\) 和 \(W'_m\) 应用引理 3 的 \(K_3\) 分支和引理 4，取两项合计损失上界中的较大值作为 \(D_m^{\mathrm{FS}}\)。

## 证明

**Game \(\mathcal G_0\)（游戏 \(\mathcal G_0\)）。** 运行定义 3 的前向保密实验。令 \(\mathsf{ValidFS}\) 为以下事件：存在有效的 \(\mathsf{Test}\) 查询，且测试会话在 \(H_{\mathrm{end}}\) 中仍新鲜并存在完整匹配的对端会话。该事件还要求双方在终局前完成第 5 节规定的擦除。任一方长期材料若暴露，其首次暴露须晚于双方完成擦除。该事件进一步要求，在整个实验中对任一会话的 \(\mathsf{EphemeralKeyReveal}\) 均未成功，且没有查询揭示 KGC 主秘密或签名私钥。响应方可以在发送 \(M_2\) 后被测试，随后与对端完整匹配并完成擦除，再发生双方长期材料暴露。

**Game \(\mathcal G_1\)（游戏 \(\mathcal G_1\)）。** 保持原有交互。若发生 \(\mathsf{Bad}_{\mathrm{FS}}=\mathsf{BadNonce}\cup\mathsf{BadTrColl}\)，则在终局输出独立的公平比特。两个事件沿用第 6.3 节的定义。在未发生 \(\mathsf{BadNonce}\) 时，匹配的响应方执行封装前，发起方已生成其临时封装公钥。挑战嵌入依据诚实会话的本地密钥生成记录，因此无需签名归约。记 \(p_i=\Pr[\mathcal G_i\text{ 输出 }1]\)，其中 \(i=0,1\)。由坏事件上的计分变化可得 \(2|p_0-p_1|\le B_{\mathrm{FS,bad}}\)，其中

\[
\begin{aligned}
B_{\mathrm{FS,bad}}
&=\left[\binom{Q_A}{2}+\binom{Q_B}{2}+Q_AQ_B\right]2^{-\ell_N}\\
&\quad+\binom{q_{\mathrm{tr}}+Q_A+Q_B}{2}2^{-\ell_{\mathrm{tr}}}.
\end{aligned}
\]

在未发生 \(\mathsf{BadNonce}\) 时，完整匹配的会话对唯一。完整匹配还保证这两个会话的所有者均为诚实注册。无论测试哪个角色，均用 \(m=(3,i_A^\star,i_B^\star)\) 标识该会话对。这些元组将 \(\mathsf{ValidFS}\land\neg\mathsf{Bad}_{\mathrm{FS}}\) 划分为目标类别 \(C_m\)。记 \(W_m=\mathbf 1[C_m\land b'=b]\) 和 \(W'_m=\mathbf 1[C_m\land b'\ne b]\)，则

\[
2p_1-1=\sum_{m\in\mathcal M_{\mathrm{FS}}}
\bigl(\Pr_{\mathcal G_1}[W_m=1]-\Pr_{\mathcal G_1}[W'_m=1]\bigr).
\]

在执行前固定 \(m\)。在未施加中止限制的 \(\mathcal G_1\) 中，若任一指示量为 \(1\)，则对两个指定会话中的任一个，临时输入揭示均未成功。对不存在的会话，查询仍返回 \(\bot\)。因此，施加引理 3 的中止规则保持两个概率不变。

**Game \(\mathcal G_{2,m}\)（游戏 \(\mathcal G_{2,m}\)）。** 分别对两个指示量应用引理 3 的 \(K_3\) 分支。归约允许双方的长期材料在擦除后暴露。完整匹配确定临时封装公钥与挑战密文 \(\mathsf{ct}^\star\)。若测试响应方，它使用指定封装返回的 \(K^\star\)。引理 3 预采样 \(\mathsf{ct}^\star\)，指定临时私钥解封装该密文时即返回 \(K^\star\)。因此，若测试发起方，即使完整匹配发生在 \(\mathsf{Test}\) 之后，该会话也已在派生密钥时使用 \(K^\star\)。解封装失配由引理 3 中的 \(\delta_{\mathrm{HQC}}\) 计入。

**Game \(\mathcal G_{3,m}\)（游戏 \(\mathcal G_{3,m}\)）。** 对含有被追踪贡献的派生应用引理 4。两次替换给出

\[
\bigl|\Pr_{\mathcal G_1}[W_m=1]-\Pr_{\mathcal G_{3,m}}[W_m=1]\bigr|
\le D_m^{\mathrm{FS}},
\]

且 \(W'_m\) 满足同一上界。由第 6.3 节，对测试会话或从同一理想函数条目派生密钥的另一会话成功执行 \(\mathsf{SessionKeyReveal}\)，会违反新鲜性条件 2。第 4.1 节保留已经建立的匹配记录，所以即使揭示早于 \(\mathsf{Test}\) 或完整匹配，终局也会排除 \(C_m\)。

将两条分支耦合到 \(\mathsf{Test}\) 时点。若测试密钥并非由目标理想条目派生，或该条目先前已经被揭示，则两次执行均不能进入 \(C_m\)。否则，该条目此前未被任何成功的 \(\mathsf{SessionKeyReveal}\) 暴露，且确认标签使用单独的确认密钥条目，因此目标条目的取值可延迟至 \(\mathsf{Test}\) 时采样。两条分支均返回同一个均匀串 \(Z\)。真实分支将条目值设为 \(Z\)，随机分支将条目值设为独立均匀值。直到该条目首次被成功揭示，两条分支的敌手视图一致；若发生该揭示，两次执行均被排除。若未发生此类揭示，两条分支的敌手视图、所属类别及猜测一致。因此，

\[
\Pr_{\mathcal G_{3,m}}[W_m=1]=\Pr_{\mathcal G_{3,m}}[W'_m=1].
\]

对各项损失求和即得所述上界。在 HQC-KEM 的 IND-CCA2 安全性和 \(\mathsf{HKDF.Expand}\) 的 PRF 假设成立、\(H_{\mathrm{comb}}\) 与 \(H_{\mathrm{tr}}\) 彼此独立且独立于 HQC 随机预言机、\(\delta_{\mathrm{HQC}}\) 可忽略、会话数与查询数为多项式，且 \(\ell_N,\ell_{\mathrm{tr}},\kappa\) 随 \(\lambda\) 超对数增长时，该上界可忽略。因此，协议在经典 ROM 中满足定义 3。 \(\square\)

## 替换范围

在活动第 6 节中，从旧 PFS/QROM 桥的起始注释开始，替换至 *Contribution Dependence and Exposure Coverage* 小节标题之前。按顺序粘贴新版 §6.5 正文和 QROM 历史记号桥。此操作一并清理旧 *Secure-Erasure Forward Secrecy* 小节及仅供其使用的三个旧损失式。

历史记号桥保留 \(\Lambda_{\mathrm{PFS},3}\le Q_AQ_B\)，供旧 QROM 前向保密界引用。

## 独立编译复核

- 独立基线与候选均按项目构建流程完成三轮 XeLaTeX 和一轮 BibTeX，退出码为 0。预览共 28 页，已渲染检查第 20–22 页。§6.5 主界为式（14），公式均在双栏内，证明末尾有一个证毕符号。
- 新 §6.5 标签和主界标签各有一个。量子分析继续使用的旧身份派生界、混合输入复用界和历史选择因子分别解析为式（15）、（16）和（17）。无重复标签或新增未定义引用、引文。预览仍有三个原有缺失目标：eq:exp-k1、eq:exp-k2、tab:exposure-matrix。
- [独立预览 PDF](../../tmp/section65-preview-final-20261203/build/main.pdf) 的 SHA-256 为 AD35D8EA39BBFCA444A9A774B8370B074171EA8D613AE8C6A45C8E1BAF2F96F0。活动 TeX 与独立基线逐字节一致。
