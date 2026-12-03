## Lemma 4. Key Derivation from One Hidden Contribution（引理 4　单项隐藏贡献下的密钥派生）

### Statement（引理陈述）

Let \(\mathcal G_0\) be the final game of Lemma 3 and let \(K^\star=K_h^\star\) denote the uniform replacement for contribution \(h\in\{1,2,3\}\). Track its occurrences by assignment. Identity decapsulation supplies slots \(1\) and \(2\) in Algorithms 8 and 9, respectively, while the designated ephemeral decapsulation supplies slot \(3\). Thus \(I_1=I_2=\{1,2\}\) and \(I_3=\{3\}\).

（令 \(\mathcal G_0\) 为引理 3 的最终游戏，\(K^\star=K_h^\star\) 表示指定贡献 \(h\in\{1,2,3\}\) 的均匀替换值。按赋值来源追踪该值的使用位置。身份解封装分别经算法 8 和算法 9 向槽位 \(1\) 和 \(2\) 提供贡献，指定的临时解封装则向槽位 \(3\) 提供贡献。因此，\(I_1=I_2=\{1,2\}\)，且 \(I_3=\{3\}\)。）

For each local derivation with at least one tracked slot in \(I_h\), form a symbolic combiner input by marking every tracked slot with \(\star\) and retaining all other fields. For each distinct symbolic input, game \(\mathcal G_2\) bypasses public \(H_{\mathrm{comb}}\) and replaces \(\mathsf{HKDF.Expand}\) under its \(\mathsf{PRK}\) by an independent ideal random function \(R_t\). For each function, every new valid \(\mathsf{info}\) receives an independent uniform string of the required byte length, and repeated inputs reuse their outputs. Unmarked local calls and direct queries proceed as in \(\mathcal G_0\).

（对于在 \(I_h\) 内至少有一个被追踪槽位的本地派生调用，将所有被追踪槽位标为 \(\star\)，并保留其他字段，得到符号化组合器输入。对于每个不同的符号化输入，\(\mathcal G_2\) 跳过公开 \(H_{\mathrm{comb}}\)，将该条目在其 \(\mathsf{PRK}\) 下的 \(\mathsf{HKDF.Expand}\) 替换为独立的理想随机函数 \(R_t\)。每个理想函数对首次出现的有效 \(\mathsf{info}\) 返回所需字节长度的独立均匀串，并在输入重复时复用输出。未标记的本地调用和直接查询均按 \(\mathcal G_0\) 处理。）

The games inherit the stopping rule and output procedure of Lemmas 2 and 3. Both may read derived session keys, confirmation tags, and local events, without directly reading \(K^\star\), intermediate \(\mathsf{PRK}\) values, or private oracle records. Let \(p_i=\Pr[\mathcal G_i\text{ outputs }1]\) and \(n=Q_A+Q_B\). There is a PPT distinguisher \(\mathcal B_{\mathrm{KDF}}\) making at most \(3n\) queries such that

（各游戏沿用引理 2 和引理 3 的停止规则与输出过程。两者可读取派生会话密钥、确认标签和本地事件，但均不直接读取 \(K^\star\)、中间 \(\mathsf{PRK}\) 或私有预言机记录。令 \(p_i=\Pr[\mathcal G_i\text{ 输出 }1]\)，\(n=Q_A+Q_B\)。存在一个至多发起 \(3n\) 次查询的 PPT 区分器 \(\mathcal B_{\mathrm{KDF}}\)，使下列不等式成立。）

\[
\begin{aligned}
|p_0-p_2|
&\le \epsilon_{\mathrm{comb},h}^{\mathrm{ROM}}
+n\,\operatorname{Adv}^{\mathrm{PRF}}_{\mathrm{KDF}}
  (\mathcal B_{\mathrm{KDF}}),\\
\epsilon_{\mathrm{comb},h}^{\mathrm{ROM}}
&=|I_h|(q_{\mathrm{comb}}+n)2^{-\kappa}.
\end{aligned}
\]

### Proof（证明）

**From \(\mathcal G_0\) to \(\mathcal G_1\)（从 \(\mathcal G_0\) 到 \(\mathcal G_1\)）.** Game \(\mathcal G_1\) samples an independent uniform \(\mathsf{PRK}\) of the configured length for each new symbolic input in a private table \(\mathcal T_{\mathrm{priv}}\). Repeated inputs reuse the recorded value. Other accesses use public \(H_{\mathrm{comb}}\), and expansion remains real. An auxiliary execution generates the complete candidate list using only the markers, without reading \(K^\star\). The analysis then checks whether the independent sample \(K^\star\) occurs in this list. Recording hits leaves responses, session execution, and stopping unchanged. Thus the entire adaptive candidate list is independent of \(K^\star\).

（\(\mathcal G_1\) 在私有表 \(\mathcal T_{\mathrm{priv}}\) 中，为每个首次出现的符号化输入独立均匀采样一个配置长度的 \(\mathsf{PRK}\)，重复输入复用已记录的值。其他访问使用公开 \(H_{\mathrm{comb}}\)，密钥扩展仍按原算法执行。辅助实验仅凭符号标记生成完整候选列表，全程无须读取 \(K^\star\)。在分析时，再检查独立采样的 \(K^\star\) 是否出现在该列表中。记录命中不改变查询应答、会话执行或停止规则。因此，即使查询由敌手自适应选择，整份候选列表也与 \(K^\star\) 独立。）

After substituting the hidden value, a private input can coincide with a public input, or with a private input with different marked positions, only if an unmarked slot in \(I_h\) equals \(K^\star\). With identical marked positions, canonical injective encoding preserves differences in the other fields. Before a hit, distinct symbolic inputs therefore yield distinct encodings after substituting \(K^\star\) for the markers, and the private and public inputs remain disjoint. Couple the two games using the same responses until a hit. If no hit occurs, both games provide identical records to the stopping rule and output procedure. For direct queries, count only inputs that parse as canonical combiner inputs. Algorithms 8 and 9 call \(\mathsf{DeriveSessionKeys}\) at most once per local session in their respective roles. Each of the at most \(q_{\mathrm{comb}}+n\) accesses supplies at most \(|I_h|\) concrete candidates, so a union bound gives \(|p_0-p_1|\le\epsilon_{\mathrm{comb},h}^{\mathrm{ROM}}\).

（代入隐藏值后，私有输入若与公开输入重合，或者两个标记位置不同的私有输入重合，则 \(I_h\) 内必有一个未标记槽位等于 \(K^\star\)。若标记位置相同，规范单射编码保留其他字段的差异。因此，命中前，不同符号化输入代入 \(K^\star\) 后产生不同的编码，私有输入与公开输入也保持不交。耦合使两游戏在命中前使用相同的应答。若未发生命中，停止规则和输出过程在两游戏中读取的记录一致。直接查询中只计入可解析为规范组合器输入的查询。算法 8 和算法 9 对各自角色的每个本地会话至多调用一次 \(\mathsf{DeriveSessionKeys}\)。因此，至多 \(q_{\mathrm{comb}}+n\) 次访问各提供至多 \(|I_h|\) 个具体候选值，由并合界得到 \(|p_0-p_1|\le\epsilon_{\mathrm{comb},h}^{\mathrm{ROM}}\)。）

**From \(\mathcal G_1\) to \(\mathcal G_2\)（从 \(\mathcal G_1\) 到 \(\mathcal G_2\)）.** If \(n=0\), the games coincide. Otherwise, index the at most \(n\) private entries by first creation and sample \(k\) uniformly from \(\{1,\ldots,n\}\). The reduction uses lazily sampled ideal functions for the first \(k-1\) entries and real expansion under locally sampled uniform \(\mathsf{PRK}\) values for later entries. At creation of entry \(k\), it routes every expansion for that entry to the single-key PRF challenge oracle, whose uniform key serves implicitly as the entry’s \(\mathsf{PRK}\). Routing by entry index requires no collision test or additional loss for coincident \(\mathsf{PRK}\) values. If entry \(k\) is never created, the reduction makes no challenge-oracle queries. The real and ideal challenge oracles implement the games before and after replacement of entry \(k\), respectively. The reduction returns the experiment’s output bit. Telescoping yields \(|p_1-p_2|=n\operatorname{Adv}^{\mathrm{PRF}}_{\mathrm{KDF}}(\mathcal B_{\mathrm{KDF}})\), with at most \(3n\) oracle queries.

（若 \(n=0\)，各游戏相同。否则，按首次创建的顺序为至多 \(n\) 个私有条目编号，并从 \(\{1,\ldots,n\}\) 中均匀采样 \(k\)。归约对前 \(k-1\) 个条目使用延迟采样的理想函数，对后续条目使用本地均匀采样的 \(\mathsf{PRK}\) 执行真实扩展。创建第 \(k\) 个条目时，将该条目的每次扩展交给单密钥 PRF 挑战预言机，以挑战者的均匀密钥作为该条目的隐式 \(\mathsf{PRK}\)。扩展调用按条目索引分派，因此 \(\mathsf{PRK}\) 值偶然相同时无须进行碰撞检测或另计损失。若第 \(k\) 个条目从未创建，归约不发起挑战预言机查询。真实和理想挑战预言机分别对应替换第 \(k\) 个条目前后的游戏。归约返回实验的输出比特。由望远镜求和得到 \(|p_1-p_2|=n\operatorname{Adv}^{\mathrm{PRF}}_{\mathrm{KDF}}(\mathcal B_{\mathrm{KDF}})\)，其中挑战预言机查询数至多为 \(3n\)。）

Each \(c_j\) encodes the public KEM source, its tag, and the suite identifier \(\mathsf{suiteID}\). Nonces and identity descriptors appear explicitly in \(T_0\), and \(\mathsf{info}\) encodes its hash \(\mathsf{th}\). The full symbolic input selects \(R_t\). Injective encoding separates the three expansion tags and distinct transcript hashes. Thus distinct \((t,\mathsf{info})\) pairs receive independent uniform outputs, including the three keys at distinct tags under one \(R_t\). Repeated pairs reuse their outputs. The triangle inequality gives the claimed bound. \(\square\)

（每个 \(c_j\) 编码公开 KEM 来源、其标签和套件标识符 \(\mathsf{suiteID}\)。会话随机数和身份描述符显式出现在 \(T_0\) 中，\(\mathsf{info}\) 编码其哈希 \(\mathsf{th}\)。完整符号化输入决定所用的 \(R_t\)。单射编码将三个扩展标签以及不同的转录哈希映射到不同的 \(\mathsf{info}\) 输入。因此，不同的 \((t,\mathsf{info})\) 对得到独立均匀的输出，其中包括同一个 \(R_t\) 在三个不同标签下派生的密钥。重复的 \((t,\mathsf{info})\) 对复用输出。由三角不等式得到所述上界。）

---

### 后续 TeX 交付备注

- 2026-12-03 用户确认定稿。双语正文沿用本确认稿。

- 组合器损失式保留 `\label{eq:rom-comb-loss}`。新版证明使用第 6.1 节定义的单密钥 `\operatorname{Adv}^{\mathrm{PRF}}_{\mathrm{KDF}}`。

- 旧位置保留未重写的认证与前向保密段仍调用的 `\epsilon_{\mathrm{comb}}^{\mathrm{ROM}}`、`\epsilon_{\mathrm{KDF}}^{\mathrm{ROM}}` 的过渡说明。旧记号只用于识别后文旧证明的记账口径；后续改写各定理时接入新版的按贡献计数与单密钥混合损失。

- “公开 KEM 来源”引用 `tab:kem-contributions`，会话数量与直接查询上界引用 `tab:proof-notation`。证毕符号按本地 `cjeart.cls` 的实际渲染保留一次。
