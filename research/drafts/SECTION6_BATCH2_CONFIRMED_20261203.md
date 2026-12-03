## Lemma 1. Pseudorandom identity derivation（引理 1　伪随机身份派生）

Let \(\mathcal A\) be any PPT adversary interacting with the experiment of Section 4.2 in the classical ROM. Before the experiment begins, fix a nonempty target index set \(S\subseteq\{1,\ldots,N_{\mathrm{IE}}\}\). Registration indices are assigned in order of successful registration, and \(\mathcal A\) may choose identity strings adaptively.

（设 \(\mathcal A\) 为在经典 ROM 中与第 4.2 节实验交互的任意 PPT 敌手。实验开始前固定非空目标索引集合 \(S\subseteq\{1,\ldots,N_{\mathrm{IE}}\}\)。注册索引按成功注册的先后顺序分配，\(\mathcal A\) 可以自适应地选择身份字符串。）

In the real experiment \(\mathcal G_0\), identity derivation follows Algorithm 2. In the modified experiment \(\mathcal G_2\), each configuration registered at an index \(u\in S\) receives an independently sampled uniform pair. For each configuration registered at an index \(i\notin S\), its root secret is sampled independently and uniformly, and \(\mathsf F\) is evaluated under that root as in Algorithm 2. The samples in \(\mathcal G_2\) are
\[
\begin{aligned}
\bigl(\mathsf{seed}_u^{I,e_u},s_u^{\mathrm{mix},e_u}\bigr)
&\xleftarrow{\$}
\{0,1\}^{\ell_{\mathrm{seed}}}\times\{0,1\}^{\ell_s}
&& (u\in S),\\
\xi_i^{e_i}
&\xleftarrow{\$}\{0,1\}^{\ell_\xi}
&& (i\notin S).
\end{aligned}
\]
Identity key generation, identity public material issuance, and session execution use the resulting seed and mixing secret consistently for each configuration.

（在真实实验 \(\mathcal G_0\) 中，身份派生按算法 2 执行。在修改后的实验 \(\mathcal G_2\) 中，每个在索引 \(u\in S\) 处注册的配置均独立均匀采样种子与混合秘密对，如上式第一行所示。对于每个在索引 \(i\notin S\) 处注册的配置，按第二行独立均匀采样根秘密，再以该根秘密为密钥，按算法 2 计算 \(\mathsf F\)。对每个配置，身份密钥生成、身份公开材料签发及会话执行均一致使用所得的种子和混合秘密。）

Both experiments abort and output \(0\) before answering a query in any of the following cases:

1. \(\mathcal A\) issues \(\mathsf{MasterKeyReveal}\) or \(\mathsf{CorruptKGC}\).
2. An otherwise valid \(\mathsf{CreatePeer}\) query would register an identity at an index in \(S\).
3. An otherwise successful \(\mathsf{IdentityKeyReveal}\) query targets a configuration registered at an index in \(S\).

（在下列任一情形中，两个实验均在应答前中止并输出 \(0\)。）

1. （\(\mathcal A\) 发起 \(\mathsf{MasterKeyReveal}\) 或 \(\mathsf{CorruptKGC}\) 查询。）
2. （按第 4.2 节规则有效的 \(\mathsf{CreatePeer}\) 查询将使某个身份注册在 \(S\) 中的索引处。）
3. （按第 4.2 节规则本可成功的 \(\mathsf{IdentityKeyReveal}\) 查询针对在 \(S\) 中的索引处注册的配置。）

All other queries are handled as specified in Section 4.2. In particular, \(\mathsf{SigningKeyReveal}\) is allowed, as are registrations of adversary-controlled identities and long-term key reveals at indices outside \(S\). At normal termination, the experiment computes its output bit by applying the same fixed PPT procedure to \(\mathcal A\)’s output, the KGC issuance records, the local session states, and the query history.

（其余查询均按第 4.2 节处理。其中，允许发起 \(\mathsf{SigningKeyReveal}\)，也允许在 \(S\) 之外的索引处注册敌手控制的身份和揭示相应配置的长期秘密材料。正常终止时，两个实验采用同一个固定的 PPT 过程，根据 \(\mathcal A\) 的输出、KGC 签发记录、本地会话状态和查询历史计算输出比特。）

Let \(p_j=\Pr[\mathcal G_j\text{ outputs }1]\) for \(j\in\{0,2\}\). Then there are PPT distinguishers \(\mathcal B_{\mathrm{root}}\) and \(\mathcal B_{F,u}\) for \(u\in S\) such that
\[
|p_0-p_2|
\le
\operatorname{Adv}^{\mathrm{PRF}}_{\mathrm{root}}
  (\mathcal B_{\mathrm{root}})
+
\sum_{u\in S}
\operatorname{Adv}^{\mathrm{PRF}}_{\mathsf F}
  (\mathcal B_{F,u}).
\]
The distinguisher \(\mathcal B_{\mathrm{root}}\) makes at most \(N_{\mathrm{IE}}\) queries to its challenge oracle, and each \(\mathcal B_{F,u}\) makes exactly two.

（对 \(j\in\{0,2\}\)，令 \(p_j=\Pr[\mathcal G_j\text{ 输出 }1]\)。则存在 PPT 区分器 \(\mathcal B_{\mathrm{root}}\) 和 \(\mathcal B_{F,u}\)（\(u\in S\)），使得上述不等式成立。其中，\(\mathcal B_{\mathrm{root}}\) 至多查询其挑战预言机 \(N_{\mathrm{IE}}\) 次，每个 \(\mathcal B_{F,u}\) 恰好查询其挑战预言机两次。上式沿用 TeX 标签 `\label{eq:rom-id-loss}`。）

### Proof（证明）

Each reduction below simulates the experiment for \(\mathcal A\). For each successful registration, the reduction samples the public value \(\eta_i^{e_i}\) as in Algorithm 2 and obtains the configuration’s seed and mixing secret as described below. It uses the seed to generate the identity key pair as in the remaining steps of Algorithm 2 and issues identity public material using Algorithm 3. It uses the resulting key material consistently in local sessions and returns the complete \(L_i^{e_i}\) whenever a query calls for its disclosure. Since Algorithm 1 generates the KGC signing key pair independently of \(\mathsf{msk}\), the reduction generates the pair locally and can answer \(\mathsf{SigningKeyReveal}\). Queries to any modeled public random oracles are handled as described above. Each reduction applies the stated abort rules and returns the experiment’s output bit.

（下文每个归约算法均为 \(\mathcal A\) 模拟实验。每次成功注册时，归约算法按算法 2 采样公开随机量 \(\eta_i^{e_i}\)，并按下文所述方式获得该配置的种子和混合秘密。随后，归约算法按算法 2 的后续步骤从种子生成身份密钥对，并按算法 3 签发身份公开材料。它在本地会话中一致使用所得密钥材料，并在查询需要披露 \(L_i^{e_i}\) 时返回其完整取值。由于算法 1 生成的 KGC 签名密钥对独立于 \(\mathsf{msk}\)，归约算法可在本地生成该密钥对并应答 \(\mathsf{SigningKeyReveal}\)。对任何建模为公开随机预言机的函数，其查询均按前文所述方式处理。每个归约算法都执行上述中止规则，并返回实验的输出比特。）

**From \(\mathcal G_0\) to \(\mathcal G_1\)（从 \(\mathcal G_0\) 到 \(\mathcal G_1\)）.** Game \(\mathcal G_1\) replaces \(\mathsf{PRF}_{\mathsf{msk}}\) in Algorithm 2 with its ideal random function. The registration rules of Section 4.1 give distinct identity strings to distinct successful registrations. Because the encoding in Section 3.3 is injective and the derivation input \(x_i^{e_i}\) includes the identity string, the root derivation inputs are distinct even when \(\mathcal A\) chooses identities adaptively. Each registration therefore receives a fresh independent uniform root secret in \(\mathcal G_1\).

（游戏 \(\mathcal G_1\) 将算法 2 中的 \(\mathsf{PRF}_{\mathsf{msk}}\) 替换为对应的理想随机函数。按第 4.1 节的注册规则，不同的成功注册对应不同的身份字符串。第 3.3 节的编码是单射，且派生输入 \(x_i^{e_i}\) 包含身份字符串，因此即使 \(\mathcal A\) 自适应地选择身份，根秘密的派生输入也各不相同。由此，在 \(\mathcal G_1\) 中，每次成功注册均获得新生成的独立均匀根秘密。）

The distinguisher \(\mathcal B_{\mathrm{root}}\) obtains each root secret by submitting \(x_i^{e_i}\) to its challenge oracle. A real keyed oracle yields \(\mathcal G_0\), and an ideal random function yields \(\mathcal G_1\). With \(p_1=\Pr[\mathcal G_1\text{ outputs }1]\), this gives
\[
|p_0-p_1|
\le
\operatorname{Adv}^{\mathrm{PRF}}_{\mathrm{root}}
  (\mathcal B_{\mathrm{root}}).
\]

（区分器 \(\mathcal B_{\mathrm{root}}\) 向挑战预言机提交 \(x_i^{e_i}\)，以获得相应的根秘密。真实带密钥预言机产生 \(\mathcal G_0\) 的分布，理想随机函数产生 \(\mathcal G_1\) 的分布。令 \(p_1=\Pr[\mathcal G_1\text{ 输出 }1]\)，即得上述不等式。）

**From \(\mathcal G_1\) to \(\mathcal G_2\)（从 \(\mathcal G_1\) 到 \(\mathcal G_2\)）.** Write \(S=\{u_1<\cdots<u_m\}\). For \(0\le k\le m\), game \(\mathcal G_{1,k}\) samples independent uniform pairs for configurations registered at indices \(u_1,\ldots,u_k\). For every other registered configuration, it samples an independent uniform root and evaluates \(\mathsf F\) under that root. Thus \(\mathcal G_{1,0}=\mathcal G_1\) and \(\mathcal G_{1,m}=\mathcal G_2\).

（将目标集合写为 \(S=\{u_1<\cdots<u_m\}\)。对 \(0\le k\le m\)，游戏 \(\mathcal G_{1,k}\) 为在索引 \(u_1,\ldots,u_k\) 处注册的配置独立均匀采样种子与混合秘密对。对于其余已注册配置，游戏独立均匀采样根秘密，再以该根秘密为密钥计算 \(\mathsf F\)。因此，\(\mathcal G_{1,0}=\mathcal G_1\)，且 \(\mathcal G_{1,m}=\mathcal G_2\)。）

For \(1\le k\le m\), the distinguisher \(\mathcal B_{F,u_k}\) queries its challenge oracle once on each of \(\mathsf{DST}_{\mathrm{HQC}}\) and \(\mathsf{DST}_{\mathrm{mix\text{-}key}}\) before running \(\mathcal A\). If registration reaches \(u_k\), \(\mathcal B_{F,u_k}\) uses the two responses as that configuration’s identity seed and mixing secret. It samples independent uniform pairs for registrations at \(u_1,\ldots,u_{k-1}\). At all other indices except \(u_k\), it samples independent uniform roots and evaluates \(\mathsf F\) locally.

（对 \(1\le k\le m\)，区分器 \(\mathcal B_{F,u_k}\) 在运行 \(\mathcal A\) 前，分别以 \(\mathsf{DST}_{\mathrm{HQC}}\) 和 \(\mathsf{DST}_{\mathrm{mix\text{-}key}}\) 查询挑战预言机一次。若注册到达索引 \(u_k\)，\(\mathcal B_{F,u_k}\) 将两个响应分别用作该配置的身份种子和混合秘密。它为索引 \(u_1,\ldots,u_{k-1}\) 处的注册独立均匀采样相应的数值对。对于除 \(u_k\) 外的其余索引，它独立均匀采样根秘密，并在本地计算 \(\mathsf F\)。）

With a real keyed oracle, the uniform challenge key and the locally sampled roots can be viewed as independent samples assigned in advance to their respective registration indices. Each sample is used only if registration reaches its index. If a locally sampled root coincides with the challenge key, the real oracle and the local evaluation agree on both tags. The simulation therefore has the distribution of \(\mathcal G_{1,k-1}\). With an ideal random function, the responses at the two distinct tags form an independent uniform pair, giving the distribution of \(\mathcal G_{1,k}\). Writing \(p_{1,k}=\Pr[\mathcal G_{1,k}\text{ outputs }1]\), it follows that
\[
|p_{1,k-1}-p_{1,k}|
\le
\operatorname{Adv}^{\mathrm{PRF}}_{\mathsf F}
  (\mathcal B_{F,u_k}).
\]

（当挑战预言机为真实带密钥函数时，可将均匀挑战密钥与本地采样的根秘密视为事先按各自的注册索引独立分配的样本。每个样本仅在注册到达相应索引时使用。若某个本地根秘密恰好与挑战密钥重合，真实预言机与本地计算在两个标签上的输出均一致。因此，模拟与 \(\mathcal G_{1,k-1}\) 同分布。当挑战预言机为理想随机函数时，两个不同标签处的响应构成独立均匀对，所得分布与 \(\mathcal G_{1,k}\) 相同。令 \(p_{1,k}=\Pr[\mathcal G_{1,k}\text{ 输出 }1]\)，即得上述不等式。）

The claimed bound follows by applying the triangle inequality along \(\mathcal G_0,\mathcal G_{1,0},\ldots,\mathcal G_{1,m}\).

（沿 \(\mathcal G_0,\mathcal G_{1,0},\ldots,\mathcal G_{1,m}\) 应用三角不等式，即得引理所述上界。）\(\square\)
