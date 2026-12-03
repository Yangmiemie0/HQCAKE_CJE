## Lemma 2. Mixed-Encapsulation Message Indistinguishability（引理 2　混合封装内部消息的不可区分性）

### Statement（引理陈述）

Consider a PPT adversary \(\mathcal A\) in the classical ROM of Section 4.2. Before the experiment, fix a registration index \(1\le u^\star\le N_{\mathrm{IE}}\) and an index \(1\le j^\star\le Q_{\mathrm{mix}}\) among honest \(\mathsf{MixEncaps}\) invocations. The target input is \(X^\star=\operatorname{Encode}(d^\star,s^\star,r^\star,\mathsf{ctx}^\star)\), where \(s^\star\) is the sender’s long-term mixing secret and \(r^\star\) is the invocation’s mixing randomness.

（考虑第 4.2 节经典 ROM 中的 PPT 敌手 \(\mathcal A\)。实验开始前，固定注册索引 \(1\le u^\star\le N_{\mathrm{IE}}\) 和目标调用在诚实 \(\mathsf{MixEncaps}\) 调用中的序号 \(1\le j^\star\le Q_{\mathrm{mix}}\)。目标输入为 \(X^\star=\operatorname{Encode}(d^\star,s^\star,r^\star,\mathsf{ctx}^\star)\)，其中 \(s^\star\) 是发送方的长期混合秘密，\(r^\star\) 是该次调用的混合随机量。）

All games share a fixed PPT stopping rule and output procedure that may read the adversary’s view, KGC issuance records, external query history, the Test challenge bit if sampled, and local session transcripts, events, and derived session keys, without reading the protected secret itself or private oracle bookkeeping. The output is \(0\) on abort, if \(u^\star\) was not registered through \(\mathsf{CreateUser}\), or if invocation \(j^\star\) has not occurred under that configuration by the stopping point.

（各游戏采用相同的固定 PPT 停止规则和输出过程。两者可读取敌手视图、KGC 签发记录、外部查询历史、已采样的 Test 挑战比特，以及本地会话的转录、事件与派生会话密钥，但不读取受保护秘密本身或预言机模拟的内部记录。若实验中止、索引 \(u^\star\) 处未通过 \(\mathsf{CreateUser}\) 注册，或到达停止时点时第 \(j^\star\) 次调用尚未在该配置下发生，则输出 \(0\)。）

**Protected Mixing Randomness (branch \(r\))（保护混合随机量，\(r\) 分支）.** Abort before answering \(\mathsf{EphemeralKeyReveal}\) for the target session. This branch permits \(\mathsf{MasterKeyReveal}\), \(\mathsf{CorruptKGC}\), \(\mathsf{SigningKeyReveal}\), and \(\mathsf{IdentityKeyReveal}\) for the target sender.

（在应答针对目标会话的 \(\mathsf{EphemeralKeyReveal}\) 查询前中止。此分支允许 \(\mathsf{MasterKeyReveal}\)、\(\mathsf{CorruptKGC}\)、\(\mathsf{SigningKeyReveal}\)，以及针对目标发送方的 \(\mathsf{IdentityKeyReveal}\)。）

**Protected Long-Term Mixing Secret (branch \(s\))（保护长期混合秘密，\(s\) 分支）.** Apply Lemma 1’s query restrictions with \(S=\{u^\star\}\) and permit disclosure of \(r^\star\).

（取 \(S=\{u^\star\}\)，采用引理 1 的查询限制，并允许揭示 \(r^\star\)。）

Let \(\mathcal G_0\) be the real game. In \(\mathcal G_2\), the target invocation independently samples a uniform HQC internal message without accessing \(H_{\mathrm{mix}}(X^\star)\). In branch \(s\), \(\mathcal G_2\) also uses the modified identity-derivation experiment of Lemma 1 with \(S=\{u^\star\}\). In both branches, \(q_{\mathrm{mix}}\) also counts \(H_{\mathrm{mix}}\) evaluations triggered by \(\mathsf{Send}\) in adversary-controlled sessions. Let \(p_i^{(r)}\) and \(p_i^{(s)}\) be the probabilities that \(\mathcal G_i\) outputs \(1\) in the respective branches, and let \(\epsilon_{\mathrm{ID}}\) be the loss from this application of Lemma 1. Then
\[
\begin{aligned}
\bigl|p_0^{(r)}-p_2^{(r)}\bigr|
&\le (q_{\mathrm{mix}}+Q_{\mathrm{mix}}-1)2^{-\ell_r},\\
\bigl|p_0^{(s)}-p_2^{(s)}\bigr|
&\le \epsilon_{\mathrm{ID}}
 +(q_{\mathrm{mix}}+Q_{\mathrm{mix}}-1)2^{-\ell_s}
 +(Q_{\mathrm{mix}}-1)2^{-\ell_r}.
\end{aligned}
\]

（记 \(\mathcal G_0\) 为真实游戏。在 \(\mathcal G_2\) 中，目标调用独立均匀采样 HQC 内部消息，不访问 \(H_{\mathrm{mix}}(X^\star)\)。在 \(s\) 分支中，\(\mathcal G_2\) 还采用引理 1 在 \(S=\{u^\star\}\) 时的修改后身份派生实验。在两个分支中，\(q_{\mathrm{mix}}\) 均计入 \(\mathsf{Send}\) 在敌手控制的会话中触发的 \(H_{\mathrm{mix}}\) 计算。以 \(p_i^{(r)}\) 和 \(p_i^{(s)}\) 分别表示 \(\mathcal G_i\) 在两个分支中输出 \(1\) 的概率，以 \(\epsilon_{\mathrm{ID}}\) 表示此次调用引理 1 所产生的损失，则有上述两项上界。）

### Proof（证明）

**From \(\mathcal G_0\) to \(\mathcal G_1\) (Uniform Protected Component)（从 \(\mathcal G_0\) 到 \(\mathcal G_1\)：均匀采样受保护分量）.** In branch \(r\), the protocol already samples \(r^\star\) independently and uniformly, so \(p_0^{(r)}=p_1^{(r)}\). In branch \(s\), \(\mathcal G_1\) adopts the final game of Lemma 1. The target configuration receives independently sampled uniform values for its identity seed and mixing secret. Other configurations evaluate \(\mathsf F\) under independently sampled uniform roots. Hence \(\lvert p_0^{(s)}-p_1^{(s)}\rvert\le\epsilon_{\mathrm{ID}}\). Both branches still use \(H_{\mathrm{mix}}(X^\star)\) for the target message.

（在 \(r\) 分支中，协议已独立均匀采样 \(r^\star\)，因此 \(p_0^{(r)}=p_1^{(r)}\)。在 \(s\) 分支中，\(\mathcal G_1\) 采用引理 1 的最终游戏。目标配置的身份种子和混合秘密分别独立均匀采样。其余配置以各自独立均匀采样的根秘密为密钥计算 \(\mathsf F\)。因此，\(\lvert p_0^{(s)}-p_1^{(s)}\rvert\le\epsilon_{\mathrm{ID}}\)。两个分支均仍使用 \(H_{\mathrm{mix}}(X^\star)\) 作为目标消息。）

**Auxiliary Experiments（辅助实验）.** Both experiments independently sample a uniform target message from the HQC message space and follow the branch’s stopping and disclosure rules. Recording the events defined below leaves the responses and the stopping rule unchanged.

（两个辅助实验均从 HQC 消息空间独立均匀采样目标消息，并遵循相应分支的停止和泄露规则。记录下述事件时，实验的应答和停止规则保持原样。）

In \(\mathcal H^{(r)}\), the target message and other responses can be generated without reading \(r^\star\), whose disclosure is blocked. Algorithms 7 and 8 generate \(r^\star\) within the local phase containing the target invocation. Let \(B_r\) occur if a candidate from an adversarial access or another honest invocation equals \(r^\star\). Each such access supplies at most one candidate, and the candidate list is independent of \(r^\star\). Excluding \(j^\star\) leaves at most \(Q_{\mathrm{mix}}-1\) honest candidates. Thus \(\Pr_{\mathcal H^{(r)}}[B_r]\le(q_{\mathrm{mix}}+Q_{\mathrm{mix}}-1)2^{-\ell_r}\).

（在 \(\mathcal H^{(r)}\) 中，实验无须读取 \(r^\star\) 即可生成目标消息和其他应答，且泄露规则阻止该值被揭示。算法 7 和算法 8 均在执行目标调用的本地阶段内生成 \(r^\star\)。记 \(B_r\) 为计入 \(q_{\mathrm{mix}}\) 的访问或其他诚实调用所提供的候选值中，至少有一个等于 \(r^\star\) 的事件。每次此类访问至多提供一个候选值，且候选列表独立于 \(r^\star\)。排除 \(j^\star\) 后，诚实调用提供的候选值至多有 \(Q_{\mathrm{mix}}-1\) 个。因此，\(\Pr_{\mathcal H^{(r)}}[B_r]\le(q_{\mathrm{mix}}+Q_{\mathrm{mix}}-1)2^{-\ell_r}\)。）

In \(\mathcal H^{(s)}\), other honest invocations under the target configuration use separate oracle records indexed by \((d,r,\mathsf{ctx})\). With fixed \(s^\star\) and injective encoding, two such invocations have equal full inputs exactly when their tuples agree. The target uses its separately sampled message. Adversarial accesses and honest invocations under other configurations use the shared oracle records. Let \(B_s\) occur if any such input contains \(s^\star\) in its mixing-secret field. Key generation and issuance use an identity seed sampled independently of \(s^\star\), and responses from the separate records require no access to \(s^\star\). The candidates are therefore independent of \(s^\star\), giving \(\Pr_{\mathcal H^{(s)}}[B_s]\le(q_{\mathrm{mix}}+Q_{\mathrm{mix}}-1)2^{-\ell_s}\).

（在 \(\mathcal H^{(s)}\) 中，目标配置下的其他诚实调用使用以 \((d,r,\mathsf{ctx})\) 为索引的单独预言机记录。由于 \(s^\star\) 固定且编码为单射，两次此类调用的完整输入相同，当且仅当它们的元组相同。目标调用使用单独采样的消息。敌手侧的访问和其他配置下的诚实调用使用共享预言机记录。记 \(B_s\) 为其中任一输入的长期混合秘密字段等于 \(s^\star\) 的事件。密钥生成和公开材料签发使用独立于 \(s^\star\) 采样的身份种子。单独预言机记录也无须读取 \(s^\star\) 即可给出应答。因此，候选值独立于 \(s^\star\)，从而有 \(\Pr_{\mathcal H^{(s)}}[B_s]\le(q_{\mathrm{mix}}+Q_{\mathrm{mix}}-1)2^{-\ell_s}\)。）

Let \(B_{\mathrm{reuse}}\) occur if another honest invocation under the target configuration uses the target tuple. This requires equal mixing randomness. Presampling independent randomness for each honest invocation index gives \(\Pr_{\mathcal H^{(s)}}[B_{\mathrm{reuse}}]\le(Q_{\mathrm{mix}}-1)2^{-\ell_r}\) by a union bound.

（记 \(B_{\mathrm{reuse}}\) 为目标配置下另一次诚实调用使用与目标调用相同元组的事件。这要求两次调用的混合随机量相等。按诚实调用序号预先独立采样随机量，再应用并合界，得到 \(\Pr_{\mathcal H^{(s)}}[B_{\mathrm{reuse}}]\le(Q_{\mathrm{mix}}-1)2^{-\ell_r}\)。）

**Game \(\mathcal G_2\) (Independent Target Message)（游戏 \(\mathcal G_2\)：独立采样目标消息）.** The target uses an independent uniform message without accessing the oracle record at \(X^\star\). Couple \(\mathcal G_1\) and \(\mathcal G_2\) with one execution of the corresponding auxiliary experiment, sharing random samples, common oracle responses, and stopping and output randomness. At a fresh \(X^\star\), use the same uniform sample as the oracle response in \(\mathcal G_1\) and as the target message in \(\mathcal G_2\). With the same salt and remaining inputs, both games produce the same target ciphertext. If \(X^\star\) was previously accessed, \(\mathcal G_1\) reuses the recorded response while \(\mathcal G_2\) still samples independently. Prior and subsequent accesses to the target input are covered by \(B_r\) in branch \(r\) and \(B_s\cup B_{\mathrm{reuse}}\) in branch \(s\). In branch \(s\), the inputs to the shared and separate oracle records remain disjoint until \(B_s\) occurs.

（目标调用使用独立均匀采样的消息，不访问 \(X^\star\) 对应的预言机记录。将 \(\mathcal G_1\) 和 \(\mathcal G_2\) 与相应辅助实验的同一次执行共同耦合，共用随机样本、一致的预言机响应，以及停止规则和输出过程的随机性。若 \(X^\star\) 此前未被访问，则用同一个均匀样本作为 \(\mathcal G_1\) 的预言机响应和 \(\mathcal G_2\) 的目标消息。盐值及其余输入相同时，两游戏生成相同的目标密文。若 \(X^\star\) 已被访问，则 \(\mathcal G_1\) 复用已记录的响应，\(\mathcal G_2\) 仍独立采样。对目标输入的先前和后续访问在 \(r\) 分支中由 \(B_r\) 覆盖，在 \(s\) 分支中由 \(B_s\cup B_{\mathrm{reuse}}\) 覆盖。在 \(s\) 分支中，直至 \(B_s\) 发生，共享与单独预言机记录对应的输入集合互不相交。）

Until the corresponding event, the three executions agree on the interaction and the records available to the stopping and output procedures. After the event, each game follows its own rules to preserve its distribution. Without the event, the coupled outputs agree. Hence \(\lvert p_1^{(r)}-p_2^{(r)}\rvert\le\Pr_{\mathcal H^{(r)}}[B_r]\) and \(\lvert p_1^{(s)}-p_2^{(s)}\rvert\le\Pr_{\mathcal H^{(s)}}[B_s\cup B_{\mathrm{reuse}}]\). The triangle inequality gives the stated bounds. \(\square\)

（在相应事件发生之前，三方执行的交互以及停止规则和输出过程可读取的记录均一致。事件发生后，各游戏按自身规则继续，以保持各自的分布。若该事件未发生，耦合后的两个游戏输出相同比特。因此，\(\lvert p_1^{(r)}-p_2^{(r)}\rvert\le\Pr_{\mathcal H^{(r)}}[B_r]\)，且 \(\lvert p_1^{(s)}-p_2^{(s)}\rvert\le\Pr_{\mathcal H^{(s)}}[B_s\cup B_{\mathrm{reuse}}]\)。再应用三角不等式，即得引理陈述中的两个界。）

---

后续 TeX 交付保留主上界公式的 `\label{eq:rom-mix-loss}`，按实际渲染核对证毕符号只出现一次。
