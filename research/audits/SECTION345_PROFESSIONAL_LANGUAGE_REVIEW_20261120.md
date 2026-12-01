# 第 3、4、5 节专业性与英文逐句审阅

审阅版本为 2026-11-20 的正式源码和 PDF。第 4 节已应用响应方身份输入、正确性实验前提和 $M_1$ 匹配规则的改动，定义 4 后的 KCI 例子已删除。本次以独立审阅记录交付。

## 优先事项

1. **【技术条件】修正 3.2 的 PKE 解密与 KEM 拒绝表述。** HQC v5.1 的 Reed–Solomon 解码器输出尽力解码结果。PKE 解密返回该消息。KEM 解封装再按规范检查解密输出和重加密结果，必要时返回拒绝密钥。这是接口事实。 [HQC v5.1 §3.5.2、§3.6、§3.7](https://pqc-hqc.org/doc/hqc_specifications_v5.1.pdf)
2. **【技术条件】明确 4.2 的封装盐何时可见。** 盐参与独立抽样，也随密文发出。按当前接口，实验可以照常记录和揭示盐。论文应同时写明盐在密文公开后已可读。混合封装的派生输入清单可以补全方向标签。
3. **【技术条件】补全第 4、5 节的接口对应。** 认证记录应明确如何查到接受会话的 \(T_0\)、对应标签及已导出的密钥。算法 8 可直接标明 \(M_1\) 声称的身份和时期怎样进入验证。启用撤销检查时，可明确实验所用验证时间和认证撤销信息的来源。若这些信息已由实验固定，写清一次即可。
4. **标准正确性界的后续证明依赖。** 第 3 节已经限定 \(\delta_{\mathrm{HQC}}\) 来自标准抽样，第 5 节的身份种子和混合消息由派生得到。第 6 节目前给出 \(3\delta_{\mathrm{HQC}}\)，需核对每项的失败界是否适用于实际分布。HQC v5.1 §6.1.5 的平局分析使用均匀消息，因此应写清分布对应或可直接适用的上界。 [HQC v5.1 §6.1.5](https://pqc-hqc.org/doc/hqc_specifications_v5.1.pdf)
5. **三节的现有分工可保留。** 第 3 节给原语和接口，第 4 节给实验判定，第 5 节给协议执行。英文主要可优化第 3 节连续的 “It then”、第 4 节签名泄露条件重复交代比较对象、第 5 节多次说明接受时点。

以下按源码顺序列原句。数学采用可渲染的公式记号，交叉引用号码取自本次基线的辅助文件。依赖行间公式的引句与相关公式一并核对。

## 3.1 记号与密钥材料

**[第 6 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:6>)**

> This section introduces the notation, HQC-KEM, and auxiliary cryptographic primitives used in this paper.

中文理解。本节介绍记号、HQC-KEM 和辅助密码原语。**可保留。** 一句话交代三小节内容。

**[第 12 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:12>)**

> Table 2 summarizes the core notation.

中文理解。表 2 汇总核心记号。**可保留。** 直接将读者引到表格。

**[第 13 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:13>)**

> The table groups key material at the system, identity, and session levels, and separately lists public objects, transcripts, and key-confirmation data.

中文理解。表格按系统、身份和会话列密钥材料，并另列公开对象、转录及确认数据。**【可删候选】风格选择。** 分类名已印在表中。引导句和表格本身足以传达相关信息。

**[第 99 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:99>)**

> The superscripts $I$ and $E$ identify identity-level and session-ephemeral material, respectively.

中文理解。上标区分身份级和会话临时材料。**可保留。** 表 2 给个别记号，这里给通用读法。

**[第 101 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:101>)**

> The subscript $i$ identifies the user, and $e$ denotes the corresponding identity epoch.

中文理解。下标标识用户，时期和身份配置关联。**可保留。** 可用于随后第 4、5 节的带时期记号。

**[第 103 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:103>)**

> Direction labels $AB$ and $BA$ denote communication from $A$ to $B$ and from $B$ to $A$, respectively.

中文理解。AB、BA 表示两个相反的通信方向。**可保留。** 第 5 节密文下标直接使用此规则。

**[第 106 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:106>)**

> The symbol $\|$ denotes byte-string concatenation, and $\xleftarrow{\$}$ denotes uniform random sampling from the specified set.

中文理解。连接符表示字节串拼接，带随机标记的箭头表示均匀抽样。**可保留。** 分别用于 HQC 输入和采样。

**[第 109 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:109>)**

> In the protocol algorithms, $\bot$ denotes failure, including unsuccessful parsing, validation, key confirmation, or local transmission.

中文理解。底部符号代表协议层解析、验证、确认或本地发送失败。**可保留。** “In the protocol algorithms”限定了协议层语义。标准 HQC-KEM 的隐式拒绝另有专门输出。

## 3.2 HQC-KEM

**[第 115 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:115>)**

> HQC-KEM is a code-based key encapsulation mechanism obtained from HQC-PKE through a Fujisaki–Okamoto transformation with implicit rejection.

中文理解。HQC-KEM 由 HQC-PKE 经采用隐式拒绝的 Fujisaki–Okamoto 变换构成。**可保留。** 分类和构造关系与所引规范一致。

**[第 118 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:118>)**

> The algorithms and functions below follow Sections 3.1, 3.6, and 3.7 of the HQC specification [26].

中文理解。后面的介绍依照 HQC 规范第 3.1、3.6、3.7 节。**可保留。** 可选写明 v5.1，引用键已对应版本。

**[第 123 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:123>)**

> The algorithm $\mathsf{HQC\text{-}PKE.Keygen}$ takes a seed and generates an encryption key and a decryption key:

中文理解。PKE 密钥生成由种子产生加、解密密钥。**可保留。** 公式能区分这里的 PKE 种子和 KEM 初始种子。

**[第 130 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:130>)**

> The algorithm $\mathsf{HQC\text{-}PKE.Encrypt}$ takes an encryption key, a message, and encryption randomness, and returns a PKE ciphertext.

中文理解。PKE 加密用公钥、消息和加密随机性生成密文。**【可压缩或合并】风格选择。** 同一主语的两个并列谓语之间可去掉逗号，输入和返回值均保留。

**[第 132 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:132>)**

> The algorithm $\mathsf{HQC\text{-}PKE.Decrypt}$ takes a decryption key and a PKE ciphertext, and returns the recovered message or $\bot$ if decoding fails.

中文理解。原句声称 PKE 解密在解码失败时返回底部符号。**【技术条件】必须改。** HQC v5.1 的 Reed–Solomon 解码器返回尽力解码的消息，PKE 解密算法直接返回该消息。KEM 解封装另有底部符号或重加密不一致的拒绝判断。两层接口分别写明。[HQC v5.1 §3.5.2、§3.6、§3.7](https://pqc-hqc.org/doc/hqc_specifications_v5.1.pdf)

英文建议

> $\mathsf{HQC\text{-}PKE.Decrypt}$ takes a decryption key and a PKE ciphertext and returns the decoded message.

**[第 135 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:135>)**

> The HQC specification defines three operations for the extendable-output function: initialization, input absorption, and output extraction.

中文理解。可扩展输出函数接口包括初始化、吸收、提取。**可保留。** 可在首次出现处补上缩写 XOF，以便识别下方函数名，属风格选择。

**[第 150 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:150>)**

> Here $\mathsf{ctx}_{\mathrm{XOF}}$ is the internal state, $\mathsf{str}$ is the input byte string, and $\mathsf{out}$ is the output buffer.

中文理解。三个符号依次是状态、输入字节串和输出缓冲区。**可保留。** 缓冲区、输出长度和 XOF 内部状态须区分。

**[第 153 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:153>)**

> The lengths $L_{\mathrm{in}}$ and $L_{\mathrm{out}}$ are measured in bytes.

中文理解。输入和输出长度均按字节计数。**【技术条件】保留。** 第 5 节种子转换直接用到这些单位。

**[第 156 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:156>)**

> In HQC-KEM, $H$ hashes the encapsulation key, $G$ produces a shared secret key and encryption randomness, and $J$ computes the rejection key used for implicit rejection.

中文理解。H 哈希封装公钥，G 导出共享密钥及加密随机性，J 生成隐式拒绝密钥。**可保留。** 三者首次职能说明清楚。当前 shared secret key 与规范用法相容。

**[第 162 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:162>)**

> $(\mathsf{ek},\mathsf{dk})\gets\mathsf{HQC\text{-}KEM.Keygen}()$.

中文理解。给出标准密钥生成接口。**可保留。** 调用无种子输入，区别于身份密钥派生。

**[第 163 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:163>)**

> The algorithm uniformly samples an initial seed, derives the PKE seed through the specified absorption and extraction steps, and invokes the PKE key-generation algorithm.

中文理解。标准密钥生成采样初始种子、导出 PKE 种子并调用 PKE 密钥生成。**可保留。** 两个 XOF 动作与第 5 节种子转换对应。

**[第 166 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:166>)**

> The encapsulation key $\mathsf{ek}$ is the resulting PKE encryption key, and the decapsulation key $\mathsf{dk}$ is represented by the initial seed.

中文理解。PKE 公钥是封装公钥，原始种子是解封装密钥的表示。**【技术条件】保留。** 已核对与 v5.1 §3.7 一致。PKE 解密私钥有另一种表示。

**[第 172 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:172>)**

> $(K,\mathsf{ct})\gets\mathsf{HQC\text{-}KEM.Encaps}(\mathsf{ek})$.

中文理解。标准封装以公钥为输入，输出共享秘密和密文。**可保留。**

**[第 173 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:173>)**

> The algorithm independently and uniformly samples an internal message $m$ and a salt $\mathsf{salt}$ of the specified lengths, and computes

中文理解。标准封装独立均匀采样内部消息和盐，然后执行显示的计算。**【技术条件】保留。** 消息采样是正确性分布的基准。并列谓语之间的逗号可简化。

**[第 186 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:186>)**

> Here $K$ is the shared secret key, and $\theta$ is the randomness used by the underlying encryption algorithm.

中文理解。K 是共享秘密，θ 是底层加密随机性。**可保留。** 公式之后解释这两个输出的角色。

**[第 191 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:191>)**

> $K'\gets\mathsf{HQC\text{-}KEM.Decaps}(\mathsf{dk},\mathsf{ct})$.

中文理解。解封装返回一个密钥。**【技术条件】保留。** 协议层中止有另一套返回语义。

**[第 192 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:192>)**

> From the seed-form decapsulation key, the algorithm reconstructs the PKE key pair and derives $\sigma$, which is used to compute the rejection key.

中文理解。由种子格式的解封装私钥重构 PKE 密钥对，并导出拒绝所用的 σ。**可保留。** 用 seed-form 或 seed-based 全篇择一即可。

**[第 195 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:195>)**

> It then decrypts the PKE ciphertext.

中文理解。随后解密 PKE 密文。**【可压缩或合并】风格选择。** 相邻两句都以 “It then” 开头，可合并为同一动作链，照原顺序交代解密和重算。

**[第 197 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:197>)**

> It then recomputes a candidate shared secret key and encryption randomness from the decrypted message, the hash of the encapsulation key, and the salt, and checks the received ciphertext by re-encryption.

中文理解。由解码消息、公钥哈希和盐重算候选密钥及随机性，并重加密检查。**【可压缩或合并】风格选择。** 可和上一句连起来，分别交代候选值和密文比较。

**[第 202 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:202>)**

> If decoding succeeds and the re-encryption check passes, the algorithm returns the candidate key.

中文理解。原句将返回候选密钥写成“解码成功且重加密检查通过”。**【技术条件】必须改。** 尽力解码时，接收方可以检查解密输出及重构密文。规范给的是可执行条件。另见本小节第 132 行。[HQC v5.1 §3.7](https://pqc-hqc.org/doc/hqc_specifications_v5.1.pdf)

英文建议

> The algorithm returns the candidate key if the decoded message is not $\bot$ and the reconstructed ciphertext matches the received ciphertext.

**[第 204 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:204>)**

> Otherwise, it returns the rejection key computed by $J$ from the hash of the encapsulation key, $\sigma$, and the full received ciphertext.

中文理解。其余情形用公钥哈希、σ 和完整收到的密文计算拒绝密钥。**【技术条件】保留。** 这些是隐式拒绝的实际输入。

**[第 210 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:210>)**

> Let $(\mathsf{ek},\mathsf{dk})\gets\mathsf{HQC\text{-}KEM.Keygen}()$ and $(K,\mathsf{ct})\gets\mathsf{HQC\text{-}KEM.Encaps}(\mathsf{ek})$.

中文理解。用标准算法生成密钥对，再标准封装得到 K 和密文。**可保留。** 确定正确性的概率空间。

**[第 212 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:212>)**

> For the selected parameter set, let $\delta_{\mathrm{HQC}}$ be an upper bound on the probability that decapsulation returns a key different from $K$.

中文理解。对所选参数集，δ 是标准解封装得到不同密钥的概率上界。**【技术条件】保留。** 第 6 节若用于身份派生和混合封装，须给分布对应或独立失败界。

**[第 215 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:215>)**

> Then

中文理解。下接标准 HQC 密钥不一致概率界。**可保留。** 可与前句合写，公式后的概率空间仍有作用。

**[第 222 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:222>)**

> where the probability is taken over the randomness of standard key generation and encapsulation.

中文理解。概率取自标准密钥生成与标准封装抽样。**【技术条件】保留。** 第 5 节的两种封装调用需要保留来源区别。

## 3.3 密码原语与编码

**[第 230 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:230>)**

> We use $H_{\mathrm{mix}}$, $H_{\mathrm{comb}}$, and $H_{\mathrm{tr}}$ to construct the internal message for mixed encapsulation, combine key contributions, and hash the session transcript, respectively.

中文理解。三个哈希分别用于混合消息、贡献组合及转录摘要。**可保留。** 这里给出职能对照。安全假设应由后文对应。

**[第 234 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:234>)**

> Their output lengths are specified by the cryptographic configuration.

中文理解。三个输出长度由套件配置指定。**可保留。** 第 5 节进一步约束混合消息和 HKDF 输入长度。

**[第 237 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:237>)**

> We use two pseudorandom function families, denoted by $\mathsf{PRF}$ and $\mathsf{F}$, for secret derivation.

中文理解。两类伪随机函数用于派生秘密。**可保留。** 可选以 “Secret derivation uses” 开头，技术含义相同。

**[第 239 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:239>)**

> For a fixed secret key, each family defines a deterministic mapping from input strings to output strings.

中文理解。固定密钥选定一个确定性函数。**【可压缩或合并】风格选择。** 可把确定性和密钥下标含义并入下一句。若两个 F 调用所需长度不同，另核对 F 的长度接口。

**[第 241 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:241>)**

> We write these evaluations as $\mathsf{PRF}_{k_{\mathrm{PRF}}}(x)$ and $\mathsf{F}_{k_{\mathrm{F}}}(x)$, respectively, where each subscript identifies the corresponding secret key and $x$ is the input string.

中文理解。给出带密钥函数的求值记号，x 为输入。**可保留。** 可承接上一句。

**[第 245 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:245>)**

> Key expansion uses $\mathsf{HKDF.Expand}$ [27]:

中文理解。密钥扩展调用 RFC 5869 的 Expand 接口。**可保留。** 规范使用连字符拼写，论文可保留统一的点式算法记号。

**[第 251 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:251>)**

> The function takes a pseudorandom key $\mathsf{PRK}$, context and application-specific information $\mathsf{info}$, and an output length $L$ in bytes, and returns the output keying material $\mathsf{OKM}$.

中文理解。输入是伪随机密钥、上下文或应用信息及字节长度，输出是密钥材料。**【可压缩或合并】风格选择。** 可用 “Given …, the function returns …” 减轻并列层级。保留 PRK 的语义和 L 的单位。

**[第 255 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:255>)**

> If the underlying hash function has an output length of $h_{\mathrm{HKDF}}$ bytes, then $\mathsf{PRK}$ must be at least $h_{\mathrm{HKDF}}$ bytes long and $L\le255h_{\mathrm{HKDF}}$.

中文理解。PRK 至少有底层哈希输出长度，申请的输出至多为其 255 倍。**【技术条件】保留。** 长度和伪随机性是不同约束。[RFC 5869 §2.3](https://www.rfc-editor.org/rfc/rfc5869.html#section-2.3)

**[第 261 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:261>)**

> A digital signature scheme $\mathsf{DSig}$ consists of three algorithms:

中文理解。数字签名有生成、签名、验证三个算法。**可保留。**

**[第 266 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:266>)**

> $(pk,sk)\gets\mathsf{DSig}.\mathsf{KeyGen}(1^\lambda)$ generates a verification key $pk$ and a signing key $sk$.

中文理解。生成验证公钥和签名私钥。**可保留。** 输出顺序与第 5 节算法 1 一致。

**[第 270 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:270>)**

> $\omega\gets\mathsf{DSig}.\mathsf{Sign}_{sk}(M)$ signs message $M$ using $sk$.

中文理解。用签名私钥对消息生成签名。**可保留。**

**[第 273 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:273>)**

> $b\gets\mathsf{DSig}.\mathsf{Verify}_{pk}(M,\omega)$ returns $1$ if $\omega$ is a valid signature on $M$ under $pk$, and $0$ otherwise.

中文理解。验证指定消息、公钥与签名，并返回布尔结果。**可保留。** 第 5 节按此检查身份材料。

**[第 277 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:277>)**

> A message authentication code allows parties sharing a secret key to verify message tags.

中文理解。共享秘密的双方可以验证消息标签。**【可压缩或合并】风格选择。** 可直接引入生成与验证公式，或说清 MAC 先生成认证标签、再由接收方验证。

**[第 279 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:279>)**

> For an authentication key $k_{\mathrm{MAC}}$ and a message $M$, the tag is

中文理解。给定 MAC 密钥和消息，定义标签计算。**可保留。**

**[第 284 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:284>)**

> The recipient recomputes the tag using the same key and message.

中文理解。接收方用同一密钥对同一消息重算标签。**可保留。** 第 5 节直接使用这一语义。

**[第 285 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:285>)**

> Tag verification succeeds if the computed tag equals the received tag.

中文理解。重算与收到的标签相等即通过验证。**可保留。**

**[第 290 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:290>)**

> Structured protocol inputs are encoded as byte strings before they are supplied to the cryptographic functions.

中文理解。密码函数接收编码后的字节串。**可保留。** 给出编码存在的原因。

**[第 292 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:292>)**

> We write $\mathsf{Encode}(x_1,\ldots,x_n)$ for the byte-string encoding of the ordered tuple $(x_1,\ldots,x_n)$.

中文理解。对有序元组定义 Encode 记号。**可保留。** 顺序有实际算法含义。

**[第 295 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:295>)**

> Field types and lengths are specified by the encoding rules, so that the encoded string can be uniquely parsed into the ordered fields.

中文理解。字段类型和长度规则使字节串可唯一解成字段。**【技术条件】保留。** 第 4 节匹配和第 5 节转录一致性都依赖唯一解析。

**[第 298 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:298>)**

> Each tuple has a unique canonical representation, and parsing rejects noncanonical encodings.

中文理解。每个元组有唯一的规范表示，解析拒绝非规范表示。**【技术条件】保留。** 唯一解析与唯一规范表示是两个方向的条件。可以合写，仍须保留拒绝规则。

**[第 301 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:301>)**

> Inputs encoded for distinct cryptographic purposes use distinct domain-separation tags.

中文理解。不同密码学用途采用不同的域分离标签。**【技术条件】保留。** 影响证明对各类输入的区分。

**[第 303 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:303>)**

> Each tag is included as a field in the corresponding encoded tuple.

中文理解。标签作为字段编码到元组内。**可保留。** 明确实际进入密码原语输入的方式。

## 第 3 节图表、公式与算法核对

- 表 2。核对了 I/E、身份时期配置、会话贡献以及两把确认密钥。表中 IM 指从已验证材料得到、去掉签名的描述符，支持第 4 节的部分匹配和第 5 节的公开转录。第 67–69 行区分暂定密钥与接受后的密钥。 [第 19 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:19>)

- XOF 三式。初始化、吸收、输出提取接口与第 5 节的种子转换相符。长度按字节计，提取同时保留状态和输出缓冲区。 [第 138 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:138>)

- 标准封装公式。G 的输入是公钥哈希、内部消息和盐，PKE 加密使用 G 导出的随机性。密文包括 PKE 密文及盐。 [第 176 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:176>)

- 标准正确性不等式。所衡量的是规范生成与封装分布中的密钥不一致概率。第 6 节若要用于派生种子和消息，需核对分布或另给上界。 [第 210 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:210>)

- HKDF 及 MAC 公式。L 按字节计，伪随机密钥的长度和分布是两个要求。MAC 的输入消息可由 Encode 得到，接收方按同样规则重算。 [第 245 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/03_preliminaries.tex:245>)

## 第 4 节开头

**[第 7 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:7>)**

> The model adapts the ID-eCK framework of Fujioka et al. [28].

中文理解。本文在 Fujioka 等人的 ID-eCK 框架上作适配。**可保留。** adapts 的强度合适。它容许后文说明新增接口和不同会话语义。

**[第 9 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:9>)**

> An active adversary controls communication and repository responses and obtains secret information through the queries defined below.

中文理解。敌手控制通信和存储库响应，并通过查询获得秘密。**可保留。** 章首概述职责，4.2 再给精确操作。

**[第 11 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:11>)**

> The model distinguishes key computation from acceptance because the session key is computed before key confirmation is complete.

中文理解。因为计算发生在确认完成之前，所以区分密钥计算与本地接受。**可保留。** 解释一个会影响测试和泄露时点的设计。

**[第 13 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:13>)**

> It also distinguishes the effects of disclosing the KGC's two secrets.

中文理解。两类 KGC 秘密的泄露效果不同。**【可压缩或合并】风格选择。** 下一句已经给出具体区别，可直接保留下一句作为段尾。

**[第 14 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:14>)**

> Disclosure of the master secret exposes derivable user secrets, whereas disclosure of the signing key allows the adversary to sign substituted identity material.

中文理解。主秘密使可派生的用户秘密暴露，签名私钥使敌手能够为替换材料签名。**可保留。** 两种泄露的实际含义，后文用不同规则处理。

## 4.1 系统与会话

**[第 24 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:24>)**

> The KGC follows the prescribed procedures for system initialization and identity provisioning.

中文理解。KGC 按指定过程初始化系统和配置身份。**可保留。** 在安全实验中交代 KGC 行为假设。

**[第 25 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:25>)**

> Users obtain the system parameters and the KGC's verification key over an authenticated channel and receive their long-term secret material over an authenticated and confidential channel.

中文理解。用户经认证渠道得到公开参数和验证公钥，经认证且保密渠道得到长期秘密。**可保留。** 分别交代完整性和保密要求，准确对应第 5 节配置。

**[第 28 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:28>)**

> The KGC publishes the identity public material it issues in a repository.

中文理解。KGC 把已签发身份公开材料发布到存储库。**可保留。** 为 4.2 规定存储库响应控制作铺垫。

**[第 30 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:30>)**

> At registration, the experiment designates each identity as honest or adversary-controlled.

中文理解。注册时确定身份诚实或由敌手控制。**可保留。** 可以用 “The registration query determines whether an identity is honest or adversary-controlled” 与表 4 更直接对应，属风格选择。

**[第 31 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:31>)**

> The adversary obtains the user secret material for the identities it controls.

中文理解。敌手获得其控制身份的用户秘密。**可保留。** 这句解释注册类别在安全实验中的实际后果。

**[第 32 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:32>)**

> Each identity may be registered only once, and subsequent secret exposure does not change its designation.

中文理解。每个身份仅能注册一次，后续泄露不重分类。**【技术条件】保留。** 两条均参与解释诚实注册和秘密暴露的区别。

**[第 33 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:33>)**

> Each registered identity has a single epoch configuration issued by the KGC in a given experiment under the registration rules in Section 4.2.

中文理解。单次实验内，同一已注册身份只有一个 KGC 签发的时期配置。**【可压缩或合并】风格选择。** 4.2 给出固定时期规则，这里可缩为一句并保留交叉引用。

**[第 39 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:39>)**

> In the security experiment, each user may run polynomially many local sessions, possibly concurrently.

中文理解。每个用户可并发运行多项式个本地会话。**可保留。** 说明会话数和并发边界。

**[第 40 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:40>)**

> For each session $\pi$, the experiment records the identities of its owner and intended peer, its role, the configuration used for each party, and the messages it sends and receives.

中文理解。实验记录所属方、预期对端、角色、配置和收发历史。**可保留。** 每项后续都有用途。

**[第 43 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:43>)**

> The experiment also records whether the session has computed its key, whether it has accepted, and whether it has aborted.

中文理解。实验还记录是否已计算密钥、接受或中止。**【技术条件】保留。** 三者是可在不同阶段出现的状态。可把三个 whether 压缩成一个并列列表，保留区分。

**[第 46 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:46>)**

> Before sending its first protocol message, a session validates both parties' identity public material against the selected identities, epochs, and $\mathsf{suiteID}$, as specified in Section 5.

中文理解。各会话首次发送前按所选身份、时期和套件验证双方材料。**可保留。** 算法 7、8 可对应到各自首个发送动作。

**[第 49 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:49>)**

> The identity public material must be valid at the time of validation.

中文理解。有效性按本次验证的时间判断。**【技术条件】保留。** 第 5 节使用半开区间和本地验证时间。可与前句合写。

**[第 50 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:50>)**

> Upon successful validation, the session fixes the resulting identity descriptors and $\mathsf{suiteID}$ for the remainder of the exchange.

中文理解。验证通过后，双方身份描述符和套件在该会话中固定。**【技术条件】保留。** 后续匹配与 \(T_0\) 对应依赖此规则。

**[第 54 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:54>)**

> A session completes key computation when it derives $\widetilde{\mathsf{SK}}$.

中文理解。导出暂定会话密钥即达到密钥计算状态。**【技术条件】保留。** 给测试资格及状态揭示明确判定点。

**[第 55 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:55>)**

> Table 3 gives the key-computation and local acceptance events for each role.

中文理解。表 3 汇总两个角色的密钥计算和接受事件。**可保留。** 参照表格能快速查双方差异。

**[第 82 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:82>)**

> Two local sessions $\pi$ and $\rho$ whose owners are registered as honest partially match, denoted $\mathsf{PartialMatch}(\pi,\rho)$, if they satisfy all of the following conditions.

中文理解。给诚实注册的两个会话定义部分匹配。**【可压缩或合并】风格选择。** “We write … when …” 可让形式定义读起来更自然。保持诚实注册主体和下列条件。

**[第 86 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:86>)**

> Each session's intended peer identity equals the other session's owner identity, and one session is an initiator while the other is a responder.

中文理解。两个会话互认身份且角色互补。**【技术条件】保留。** 先确定哪两个执行可以比较。

**[第 89 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:89>)**

> The sessions agree on both parties' identity descriptors, including their epochs, and on $\mathsf{suiteID}$.

中文理解。双方绑定的两份身份描述符、时期和套件一致。**【技术条件】保留。** 第 3 节表 2 对描述符只概括去掉签名，这里点明时期有助于判定配置是否一致。

**[第 91 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:91>)**

> For $M_1$, the initiator's sent copy and the responder's received copy yield the same initiator identity descriptor upon successful validation of the identity public material in each copy.

中文理解。两份 \(M_1\) 中的身份公开材料须成功验证，并得到相同的发起方描述符。**【技术条件】保留。** 这一项把签名表示和协议使用的身份内容区分开。可将主体整理为 “For the identity public material in \(M_1\), both sessions must obtain the same initiator identity descriptor after validation.”

**[第 93 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:93>)**

> All other fields have identical byte encodings.

中文理解。\(M_1\) 其余字段逐字节一致。**【技术条件】保留。** 这是规范编码和明示匹配范围的一部分。

**[第 94 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:94>)**

> The responder's sent $M_2$ and the initiator's received $M_2$ are byte-for-byte identical.

中文理解。发出的 \(M_2\) 与对应收到的 \(M_2\) 逐字节一致。**【技术条件】保留。** \(M_2\) 含确认标签，而 \(T_0\) 不含该标签，不能仅比较 \(T_0\)。

**[第 96 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:96>)**

> The sessions also have the same $T_0$.

中文理解。匹配还要求同一 \(T_0\)。**【技术条件】保留。** 它明示匹配关系与密钥派生读到同一个确认前转录。若未来想去掉，应验证全部依赖。

**[第 99 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:99>)**

> The sessions fully match, denoted $\mathsf{FullMatch}(\pi,\rho)$, if they partially match and both accept after completing their respective confirmation steps in the exchange.

中文理解。部分匹配且两边都本地接受，构成完全匹配。**【可压缩或合并】风格选择。** 两个角色的接受条件已经定义，可把句尾确认步骤压成 “and both have accepted”。完全匹配仍要求双方接受。

**[第 101 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:101>)**

> Suppose, for example, that the two sessions partially match and the network drops $M_3$ after the initiator successfully sends it.

中文理解。例子设定发起方已成功发送 \(M_3\)，网络随后丢弃。**可保留。** 直观说明第 4 节为何需要两种匹配状态。

**[第 103 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:103>)**

> The initiator has accepted, while the responder is still waiting for $M_3$, so the sessions are only partially matched at that point.

中文理解。此时发起方已接受，响应方在等 \(M_3\)，所以只部分匹配。**可保留。** 解释会话密钥已经可能存在，同时双边确认尚未完成。

**[第 107 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:107>)**

> Let $H$ denote the execution history up to the point of evaluation.

中文理解。\(H\) 表示截至判定点的历史。**可保留。** 与 4.3 的终点历史和接受事件前缀衔接。

**[第 108 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:108>)**

> The partner set of $\pi$ in $H$ is

中文理解。用当时已经成立的部分匹配定义伙伴集合。**【技术条件】保留。** 集合可以为空或含若干会话，后续新鲜性逐个检查。

**[第 115 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:115>)**

> The experiment retains established matching records in $H$ after a session accepts, aborts, or erases its secrets.

中文理解。接受、中止、擦除不会使既有匹配记录从历史移除。**【技术条件】保留。** 否则后来检查会漏掉此前的伙伴泄露。

**[第 117 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:117>)**

> Section 4.2 uses $\mathsf{EP}(\pi;H)$ to identify the partner sessions whose exposures are considered when evaluating the freshness of $\pi$.

中文理解。4.2 用伙伴集合确定要计哪些会话的泄露。**【可压缩或合并】风格选择。** 若保留它作为过渡，缩成 “Freshness accounts for exposures of all partners in this set.” 可少一次交叉引用。

**[第 121 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:121>)**

> If the $N_A$ values of honest initiator sessions are pairwise distinct, the $N_B$ values of honest responder sessions are pairwise distinct, and the encoding used to construct $T_0$ is injective, then each session has at most one partner.

中文理解。当前用两方各自随机数无碰撞和转录编码单射作为伙伴唯一性的充分条件。**【可压缩或合并】逻辑简化。** 当前就这一句而言，\(M_1\) 的 \(N_A\) 与 \(M_2\) 的 \(N_B\) 已逐字节比较，同行为角色的随机数互异即可推出各会话至多一个伙伴。保留第 3 节的编码假设及第 6 节其他用法。

**[第 124 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:124>)**

> Executions with nonce collisions remain part of the experiment.

中文理解。发生随机数碰撞的执行仍然纳入实验。**【技术条件】保留。** 说明前句是条件性唯一性，实验没有预先排除碰撞。

## 4.2 敌手模型与新鲜性

**[第 131 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:131>)**

> The adversary controls online protocol communications and the responses of the identity public material repository.

中文理解。敌手控制在线通信和身份公开材料存储库的响应。**可保留。** 本节用它规定查询的权限边界。

**[第 132 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:132>)**

> It can schedule sessions and deliver, modify, delay, replay, or drop protocol messages.

中文理解。敌手可调度会话并选择投递、修改、延迟、重放或丢弃消息。**可保留。** 列表清楚完整。

**[第 134 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:134>)**

> It chooses subsequent queries adaptively based on the information it has obtained.

中文理解。敌手根据已获得信息自适应查询。**可保留。** 自适应性有独立技术含义。

**[第 138 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:138>)**

> The experiment records long-term user secret material by identity and epoch, and ephemeral random inputs by session.

中文理解。长期秘密按身份和时期记录，临时输入按会话记录。**可保留。** 先说明两个索引维度。

**[第 139 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:139>)**

> For identity $\mathsf{ID}_i$ in epoch $e$, let $L_i^e$ denote the complete long-term secret material held by the user.

中文理解。\(L_i^e\) 表示用户持有的完整长期秘密。**可保留。** 暴露判定会直接用此记号。

**[第 141 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:141>)**

> It includes the identity decapsulation key $\mathsf{dk}_i^{I,e}$ and the long-term mixing secret $s_i^{\mathrm{mix},e}$.

中文理解。\(L_i^e\) 包括身份解封装密钥及长期混合秘密。**【技术条件】保留。** 两类秘密分别进入不同协议计算。

**[第 143 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:143>)**

> It also includes any identity root secret, seed, or equivalent material that the user retains and that suffices to reconstruct these secrets.

中文理解。用户若保留可重构这些秘密的根秘密或种子，也计入 \(L_i^e\)。**【技术条件】保留。** 第 5 节列出生成和交付路径，模型用此句包括等价秘密材料。

**[第 145 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:145>)**

> The experiment records the KGC master secret $\mathsf{msk}$ and signing key $sk_{\mathrm{KGC}}$ separately.

中文理解。实验分别记录 KGC 主秘密和签名私钥。**可保留。** 查询及新鲜性按不同影响处理。

**[第 148 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:148>)**

> The ephemeral random inputs subject to revelation include fresh mixing randomness and all independent random inputs used in ephemeral HQC key generation.

中文理解。可揭示输入含新鲜混合随机量和临时 HQC 生成所用的独立随机输入。**【技术条件】保留。** 临时种子和临时解封装密钥具有关联，证明要用。

**[第 150 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:150>)**

> They also include the messages and salts sampled independently during encapsulation.

中文理解。标准封装独立采样的消息及封装盐也计入。**【技术条件】需澄清。** §5 的三份封装密文都携带其盐。公开后，从密文可读到盐。模型可按既定接口记录和返回盐，证明的未知随机量需另行识别。建议在此把“独立采样”和“何时公开”说清。

英文建议

> These inputs include the independently sampled message in standard HQC encapsulation and the salts sampled during encapsulation. Each salt is public once its ciphertext is exposed on the network.

**[第 151 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:151>)**

> When a seed deterministically generates any such inputs, the seed is recorded as the corresponding random input.

中文理解。若随机输入由种子确定生成，记录相应种子。**【技术条件】保留。** 这决定查询揭示生成材料还是一列派生值。

**[第 153 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:153>)**

> The internal message in mixed encapsulation is derived from the long-term mixing secret, the session's mixing randomness, and the context, so it does not count as an additional independent random input.

中文理解。混合封装内部消息由长期混合秘密、临时混合随机量和上下文等派生。**【技术条件】术语可对齐。** §5 算法还把方向标签作为显式输入。只解释为何无独立抽样时现句可理解。若保留输入清单，建议补上方向标签。

**[第 156 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:156>)**

> The nonces $N_A$ and $N_B$ are public fields in $M_1$ and $M_2$, respectively.

中文理解。两次握手随机数随 \(M_1\)、\(M_2\) 公开。**【技术条件】保留。** 解释在网络可见后的数据范围。

**[第 160 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:160>)**

> In a registration query, the adversary specifies an unregistered identity $\mathsf{ID}_i$.

中文理解。敌手指定一个尚未注册的身份。**可保留。** 与表 4 查询参数一致。

**[第 161 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:161>)**

> The experiment assigns an epoch $e$ to that identity and generates the corresponding identity material as specified in Section 5.

中文理解。实验分配时期并按第 5 节生成材料。**可保留。** 将身份输入和时期确定者交代清楚。

**[第 163 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:163>)**

> The assigned epoch remains fixed throughout the experiment.

中文理解。时期在一次实验内固定。**【技术条件】保留。** 确定实验范围。

**[第 164 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:164>)**

> Table 4 lists the queries.

中文理解。表 4 列出查询。**可保留。** 简短有效的表格指引。

**[第 201 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:201>)**

> To start an initiator session, the adversary specifies the initiator and intended peer from the registered identities.

中文理解。启动发起方会话时，敌手指定已注册的发起方及预期对端。**可保留。** 明确选择由敌手控制，实验按协议推进。

**[第 202 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:202>)**

> To start a responder session, the adversary delivers an initial message to a registered recipient.

中文理解。敌手把首条消息交给指定的已注册响应方。**可保留。** 区分启动两个角色的方式。

**[第 204 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:204>)**

> The experiment reads the claimed initiator identity and epoch from the identity public material in $M_1$ and uses them as the responder's intended peer identity and epoch.

中文理解。响应方预期对端身份和时期取自 \(M_1\) 中声称的值。**【技术条件】保留。** 这新补的句子为后续认证与泄露判定给出输入。

**[第 206 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:206>)**

> In both cases, the experiment runs the corresponding procedure in Section 5, including its identity checks.

中文理解。两种启动都按第 5 节算法运行并执行身份验证。**可保留。** 接续上一句的身份声称和实际验证。

**[第 209 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:209>)**

> Each $\mathsf{Send}$ query completes one local phase and updates the session state before returning.

中文理解。一次 Send 跑完一个本地阶段才返回。**【技术条件】保留。** 明确查询可以在哪个粒度交错。

**[第 210 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:210>)**

> The adversary may then schedule another message delivery or issue a reveal query.

中文理解。返回后，敌手可安排下一次消息投递或揭示。**可保留。** 为下一个例子说明交错点，可与上一句连写。

**[第 211 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:211>)**

> For example, after the responder sends $M_2$ and while it awaits $M_3$, $\mathsf{SessionKeyReveal}$ can return the tentative session key held by the responder.

中文理解。\(M_2\) 已发、\(M_3\) 未到时，响应方的暂定密钥可以揭示。**【技术条件】保留。** 实例直接支撑未接受密钥的暴露语义。

**[第 216 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:216>)**

> The experiment retains the ephemeral random inputs generated by each session.

中文理解。实验保留已经产生的临时随机输入。**【技术条件】保留。** 描述实验记录与实现状态的区别。

**[第 217 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:217>)**

> $\mathsf{EphemeralKeyReveal}$ can therefore return these inputs from the experiment's records even after the implementation has erased them.

中文理解。相应会话输入经协议擦除后仍可由实验记录揭示。**【技术条件】保留。** 前向保密的额外条件依此检查全程泄露。

**[第 219 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:219>)**

> A reveal query for a nonexistent identity configuration or session returns $\bot$.

中文理解。对不存在的身份配置或会话发起揭示返回失败。**可保留。** 消解表 4 的无效输入情形。

**[第 220 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:220>)**

> $\mathsf{EphemeralKeyReveal}$ returns $\bot$ if the session has generated no ephemeral random inputs.

中文理解。尚未生成任何临时随机输入的会话返回失败。**【技术条件】保留。** 与成功揭示计入历史的规则对应。

**[第 222 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:222>)**

> $\mathsf{SessionKeyReveal}$ returns $\bot$ if the session holds no session key at the time of the query.

中文理解。会话在查询时没有持有密钥则返回失败。**【技术条件】保留。** 这里判断即时持有，适用于暂定密钥、中止及擦除。

**[第 226 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:226>)**

> The experiment evaluates exposure using the history $H$ up to the point of evaluation.

中文理解。累计泄露以截止当前判定点的历史为准。**可保留。** 与 4.3 的两个判定时点相容。

**[第 227 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:227>)**

> It accounts for the information the adversary has obtained and the public data available to it at that point.

中文理解。考虑敌手已取得的信息及当时可用的公开数据。**【技术条件】保留。** 关系到主秘密出现后实际何时可重构。

**[第 228 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:228>)**

> A reveal query that returns $\bot$ does not count as a successful reveal.

中文理解。揭示返回失败时不计为成功揭示。**【技术条件】保留。** 避免把调用记录误作取得秘密。

**[第 230 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:230>)**

> The long-term secret material for $(\mathsf{ID}_i,e)$ is exposed if the adversary has obtained the complete $L_i^e$ directly or can reconstruct it from that information using the protocol's derivation algorithms.

中文理解。直接取得 \(L_i^e\) 或能按现有信息和派生算法重构它，均视为已暴露。**【技术条件】保留。** “from that information” 可改为显式指向当前历史内可用的秘密和公开数据，避免指代范围模糊。

**[第 233 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:233>)**

> A subsequent session abort or secret erasure does not undo a prior exposure.

中文理解。后续中止或擦除无法撤销已经发生的暴露。**可保留。** 强调整个历史累计和当前持有的区别。

**[第 236 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:236>)**

> Once the adversary has obtained $\mathsf{msk}$, it can use the derivation algorithms in Section 5 to reconstruct the long-term secret material of any configuration whose public identity data are available to it.

中文理解。主秘密连同相应公开配置可重构用户长期材料。**【技术条件】保留。** 第 5 节算法确实用公开派生随机量、身份、时期及套件作为派生输入。

**[第 239 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:239>)**

> The experiment treats that material as exposed.

中文理解。可按这一方式重构的材料视为暴露。**【可压缩或合并】风格选择。** 可接在上一句作为结果，无须用单独句再重复主语。

**[第 240 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:240>)**

> The same rule applies to configurations generated under the same master secret for identities registered after its disclosure.

中文理解。主秘密泄露后仍适用于同一主秘密下新注册的配置。**【技术条件】保留。** 暴露随公开材料出现，而不局限于泄露当刻的已注册对象。

**[第 244 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:244>)**

> Let $U$ be the owner of the target session $\pi$ and $V$ its intended peer.

中文理解。U 为目标会话所属方，V 为预期对端。**可保留。** 后续条件直接用 U、V。

**[第 245 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:245>)**

> Let $\mathsf{EP}(\pi;H)$ be the partner set of $\pi$ in history $H$, as defined in Section 4.1.

中文理解。EP 使用 4.1 定义的当时伙伴集合。**可保留。** 在新鲜性公式前提醒读者是哪一种伙伴。

**[第 246 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:246>)**

> Each party's long-term secret material refers to the complete material for its identity and epoch bound to $\pi$.

中文理解。长期秘密按目标会话绑定的身份、时期配置解释。**【技术条件】保留。** 给跨节索引一致性。

**[第 250 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:250>)**

> A session $\pi$ is fresh in history $H$, denoted by $\mathsf{Fresh}(\pi;H)$, if and only if all five conditions below hold.

中文理解。新鲜当且仅当后列五项均满足。**可保留。** 条件合取明确。

**[第 254 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:254>)**

> Session $\pi$ has completed key computation, and the identities of its owner and intended peer are both registered as honest.

中文理解。目标已计算密钥且双方诚实注册。**【技术条件】保留。** 与 Test 调用时还需持有密钥的条件有不同作用。

**[第 258 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:258>)**

> The adversary has not obtained the session key of $\pi$ or of any partner session $\rho\in\mathsf{EP}(\pi;H)$ through $\mathsf{SessionKeyReveal}$.

中文理解。目标和所有伙伴都未被成功揭示会话密钥。**【技术条件】保留。** 与 4.1 伙伴集合直接相接。

**[第 261 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:261>)**

> Revelation of a tentative session key counts even if the partner session has yet to accept.

中文理解。伙伴虽未接受，其已揭示的暂定密钥也计入。**【技术条件】保留。** 对部分匹配阶段尤其必要。

**[第 264 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:264>)**

> If $\mathsf{EphemeralKeyReveal}(\pi)$ succeeds in $H$, $U$'s long-term secret material must remain unexposed in $H$.

中文理解。目标会话临时输入与本方长期秘密不能同时成功暴露。**【技术条件】保留。** 这是本方暴露约束。

**[第 268 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:268>)**

> For every $\rho\in\mathsf{EP}(\pi;H)$, if $\mathsf{EphemeralKeyReveal}(\rho)$ succeeds in $H$, $V$'s long-term secret material must remain unexposed in $H$.

中文理解。对每个伙伴，其临时输入揭示与对端长期秘密暴露不得同时成立。**【技术条件】保留。** “for every” 在可能有多伙伴的历史中有实质作用。

**[第 270 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:270>)**

> If $\mathsf{EP}(\pi;H)$ is empty, $V$'s long-term secret material must remain unexposed in $H$.

中文理解。无伙伴时，预期对端的长期秘密必须未暴露。**【技术条件】保留。** 单独保留无伙伴分支和其保证范围。

**[第 274 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:274>)**

> If either $\mathsf{SigningKeyReveal}$ or $\mathsf{CorruptKGC}$ succeeds in $H$, both parties' identity descriptors and $\mathsf{suiteID}$ used by $\pi$ must match the corresponding configurations honestly issued by the KGC.

中文理解。签名私钥暴露后，目标实际使用的描述符和套件必须对应 KGC 诚实签发的配置。**【技术条件】保留。** 这项条件限定签名私钥泄露情形的保证范围。

**[第 278 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:278>)**

> The experiment checks this condition against its records for the corresponding identities and epochs.

中文理解。实验用对应身份和时期的签发记录检查条件。**可保留。** 明确由实验掌握基准记录。

**[第 279 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:279>)**

> Substituted material may pass signature verification after signing-key exposure.

中文理解。签名私钥暴露后替换材料也可能通过签名验证。**可保留。** 解释采用实验签发记录的理由。

**[第 280 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:280>)**

> The comparison therefore uses only the identity descriptors and $\mathsf{suiteID}$.

中文理解。比较对象是描述符和套件。**【可压缩或合并】逻辑表达。** 这与第 84 项的 “must match” 重复，且 “therefore” 把“需要比较诚实记录”和“比较哪些字段”连在一起。可将比较对象和记录合入同一句，再保留替换材料能验签这一理由。

**[第 285 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:285>)**

> Freshness requires neither bilateral acceptance nor session-secret erasure.

中文理解。新鲜性不要求双边接受或擦除。**可保留。** 该句区分基本新鲜性与 4.3 前向保密的附加条件。

## 4.3 安全定义

**[第 293 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:293>)**

> The definitions below draw on the session model and matching rules in Section 4.1, together with the adversarial queries and freshness conditions in Section 4.2.

中文理解。4.3 使用 4.1 及 4.2 的既有定义。**【可删候选】风格选择。** 两节已经在本小节具体地方引用。如果要减字，保留紧接着的两句判断时点，删去这句目录式提示。句中的并列 and 本身合乎语法。

**[第 296 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:296>)**

> The experiments for session-key indistinguishability and forward secrecy check freshness at the end of execution.

中文理解。密钥不可区分性和前向保密在执行结束时判定新鲜性。**【技术条件】保留。** 与测试之后的查询形成直接逻辑关系。

**[第 297 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:297>)**

> The authentication experiment evaluates freshness at each local acceptance event.

中文理解。认证在各自接受事件时判断新鲜性。**【技术条件】保留。** 认证与密钥安全采用不同的历史时点。

**[第 301 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:301>)**

> Let $\Pi$ denote the protocol specified in Section 5.

中文理解。Π 指第 5 节的协议。**可保留。** 形式定义共同使用。

**[第 302 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:302>)**

> Two honest parties execute $\Pi$ using identity material that is valid at the time of each validation.

中文理解。两方诚实执行，材料在各次验证时有效。**【技术条件】保留。** 已与第 5 节时效检查衔接。

**[第 303 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:303>)**

> Each local transmission succeeds, and every protocol message is delivered promptly and without modification.

中文理解。本地发送成功并且消息及时且原样送达。**【技术条件】保留。** 本地发送成功和网络送达是独立条件。

**[第 305 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:305>)**

> A successful execution requires both parties to derive the same session key and accept.

中文理解。双方须产生相同会话密钥并接受。**可保留。** 正确性同时包含一致性与完成性。

**[第 306 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:306>)**

> Let $\mathsf{CorrectnessFail}$ denote the event that this requirement is violated.

中文理解。定义正确性失败事件为上述条件未满足。**可保留。**

**[第 307 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:307>)**

> This event includes protocol aborts or session-key mismatches resulting from a shared-secret mismatch in HQC-KEM.

中文理解。底层共享密钥不一致造成的协议中止或最终密钥不匹配计入失败。**【可压缩或合并】术语精化。** 如需让读者即刻明白具体发生在哪一步，可用“encapsulation and decapsulation yield different shared secrets”。统计事件范围保持本句及上句定义。

**[第 312 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:312>)**

> The protocol $\Pi$ is correct if the following bound holds for the honest execution described above.

中文理解。诚实执行下失败概率应为可忽略量。**【技术条件】保留。** 第 6 节应说明安全参数族或具体参数界如何满足它。

**[第 320 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:320>)**

> The adversary $\mathcal A$ interacts with the experiment through the queries in Section 4.2 and may invoke $\mathsf{Test}(\pi)$ to obtain a challenge for session $\pi$.

中文理解。敌手通过 4.2 查询和 Test 取得挑战。**可保留。** 定义中的操作入口。

**[第 322 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:322>)**

> At the time of the query, $\pi$ must have computed its session key and still hold it.

中文理解。查询当刻要求已计算且仍持有密钥。**【技术条件】保留。** 判断此刻能否给挑战。

**[第 323 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:323>)**

> The identities of its owner and intended peer must both be registered as honest.

中文理解。目标所属方与预期对端都必须诚实注册。**【技术条件】保留。** 正确限定测试对象。

**[第 324 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:324>)**

> For example, a responder that has sent $M_2$ may be tested while waiting for $M_3$.

中文理解。等待 \(M_3\) 的响应方可以被测试。**【技术条件】保留。** 该具体例子揭示定义覆盖的预接受阶段，也便于核对第 6 节定理。

**[第 325 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:325>)**

> At most one $\mathsf{Test}$ query may succeed in each execution, and an invalid query returns $\bot$.

中文理解。每次执行至多一次成功 Test，无效调用返回失败。**【技术条件】保留。** 固定次数和失败行为。

**[第 329 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:329>)**

> To answer a valid $\mathsf{Test}$ query, the experiment uses a hidden bit $b$ sampled uniformly from $\{0,1\}$ at initialization.

中文理解。实验初始化时均匀抽取隐藏比特 \(b\)。**可保留。** 抽取时点及均匀性清楚。

**[第 330 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:330>)**

> If $b=1$, the experiment returns the real session key held by $\pi$.

中文理解。\(b=1\) 返回目标实际持有的密钥。**可保留。**

**[第 331 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:331>)**

> If $b=0$, it returns an independently and uniformly sampled bit string of the same length.

中文理解。\(b=0\) 独立均匀抽取同长比特串。**可保留。** 独立性和长度须保留。

**[第 332 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:332>)**

> After receiving the challenge, the adversary may continue to issue the other queries in Section 4.2 before outputting its guess $b'$ for $b$.

中文理解。挑战后仍可调用其他查询，然后猜比特。**【技术条件】保留。** 允许后续泄露被终局判定。

**[第 336 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:336>)**

> Let $H_{\mathrm{end}}$ denote the execution history when the adversary outputs $b'$.

中文理解。输出猜测时的历史记为终局历史。**可保留。**

**[第 337 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:337>)**

> If the adversary made a valid $\mathsf{Test}(\pi)$ query and $\mathsf{Fresh}(\pi;H_{\mathrm{end}})$ holds, the experiment outputs $1$ when $b'=b$ and $0$ otherwise.

中文理解。有效测试且终局新鲜时，猜对输出 1，猜错输出 0。**可保留。** 挑战阶段和计分阶段区分清楚。

**[第 339 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:339>)**

> If no valid $\mathsf{Test}$ query was made or the test session fails the final freshness check, the experiment outputs an independent uniform bit, following the scoring convention of Dowling and Wimalasiri [29].

中文理解。无有效测试或终局不新鲜时，输出独立公平比特，并交代记分惯例来源。**【技术条件】保留。** 它使被排除的运行按公平基准计分。可考虑将来源放在后一短句，语义保持。

**[第 342 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:342>)**

> Let $\mathsf{Exp}^{\mathrm{AKE}}_{\Pi,\mathcal A}(\lambda)$ denote the output of this experiment.

中文理解。定义 AKE 实验输出记号。**可保留。** 下面优势公式使用此记号。

**[第 358 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:358>)**

> The protocol $\Pi$ satisfies session-key indistinguishability if this advantage is negligible in $\lambda$ for every probabilistic polynomial-time adversary $\mathcal A$.

中文理解。对所有概率多项式时间敌手，优势可忽略。**可保留。** 量词和隐含安全参数清楚。

**[第 364 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:364>)**

> The forward-secrecy experiment uses the same challenge procedure and applies additional checks at the end of execution.

中文理解。前向保密复用挑战流程并在结束时检查附加条件。**可保留。** 已避免将挑战过程复制一遍。

**[第 365 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:365>)**

> The final history must contain a peer session $\rho$ such that $\pi$ and $\rho$ fully match and the conditions below hold for the pair.

中文理解。终局存在一个和目标完全匹配且满足后列条件的伙伴。**【技术条件】保留。** 现句明确是存在量词。4.2 的基础新鲜性仍检查所有部分匹配伙伴的泄露。

**[第 369 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:369>)**

> Both sessions must have completed the erasures specified in Section 5.

中文理解。双方完成第 5 节规定的擦除。**【技术条件】保留。** 第 5 节保留已接受密钥并擦除其他会话秘密。

**[第 370 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:370>)**

> If either party's long-term secret material is exposed during the execution, its first exposure must occur after both sessions have completed those erasures.

中文理解。任一方长期秘密若暴露，首次暴露须在双方擦除后。**【技术条件】保留。** 是前向保密的暴露时点。

**[第 372 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:372>)**

> The ephemeral random inputs of both sessions, the KGC master secret, and the KGC signing private key must remain unrevealed throughout the execution.

中文理解。两会话临时输入及两类 KGC 秘密在全程未被揭示。**【技术条件】保留。** 建议在临时输入与 KGC 秘密有不同查询时用 “reveal query” 明确此处指什么。保留全程范围。

**[第 376 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:376>)**

> If the challenge was valid, the test session is fresh in the final history, and the additional conditions hold, the experiment outputs $1$ if $b'=b$ and $0$ if $b'\ne b$.

中文理解。有效测试、终局新鲜且附加条件成立时按猜测计分。**可保留。** 三项合取准确。

**[第 378 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:378>)**

> If any of these conditions fails, the experiment outputs an independent uniform bit.

中文理解。其余情形输出独立公平比特。**可保留。** 复用不可区分性实验的公平基准。

**[第 379 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:379>)**

> Let $\mathsf{Exp}^{\mathrm{FS}}_{\Pi,\mathcal A}(\lambda)$ denote the output of this experiment.

中文理解。记前向保密实验输出。**可保留。**

**[第 391 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:391>)**

> The protocol $\Pi$ satisfies erasure-based forward secrecy if this advantage is negligible in $\lambda$ for every probabilistic polynomial-time adversary $\mathcal A$.

中文理解。所有概率多项式时间敌手的前向保密优势均可忽略。**可保留。** 适用范围由上文附加条件界定。

**[第 397 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:397>)**

> The adversary drives session execution using the registration, message delivery, and reveal queries in Section 4.2.

中文理解。认证实验由敌手通过注册、消息投递和揭示操作驱动。**可保留。** 说明认证实验的接口与 Test 实验不同，宜写完整。

**[第 399 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:399>)**

> When the responder generates $\tau_B$, the experiment records $\mathsf{Origin}_B(T_0,\tau_B)$.

中文理解。响应方生成确认标签时记来源事件。**【技术条件】保留。** 这是生成时点，早于成功发送或后续本地接受。

**[第 400 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:400>)**

> When the initiator generates $\tau_A$, the experiment records $\mathsf{Origin}_A(T_0,\tau_B,\tau_A)$.

中文理解。发起方生成确认标签时记来源事件。**【技术条件】保留。** 其发生早于成功发送 \(M_3\) 和发起方接受。

**[第 402 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:402>)**

> The experiment records $\mathsf{Accept}_A$ and $\mathsf{Accept}_B$ when the initiator and responder, respectively, meet their local acceptance conditions in Section 4.1.

中文理解。任一方达到自己的接受条件时记录对应接受事件。**可保留。** 引用表 3 的两个不同条件。

**[第 404 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:404>)**

> For each event, the experiment records the local session and the session key already derived by that session.

中文理解。每个事件记录本地会话和它已导出的密钥。**【技术条件】需澄清。** 验证对应关系还会读取接受一侧的 \(T_0\)、已验标签和本地会话标识。可在此明确实验把这些值关联到事件或会话记录，也能说明后续擦除后如何判定。

英文建议

> For each event, the experiment records the local session, its transcript $T_0$, the confirmation tags used in the correspondence check, and the session key derived by that session.

**[第 407 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:407>)**

> For an acceptance event of session $\pi$ at time $t$, let $H_t$ denote the execution history up to and including that event.

中文理解。认证判定历史截至并包含本次接受。**【技术条件】保留。** 以接受时的新鲜性判断失败。

**[第 408 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:408>)**

> Authentication freshness is defined by the following predicate.

中文理解。认证新鲜性由下方谓词定义。**可保留。** 可与上一句接成一个自然段。

**[第 414 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:414>)**

> For each acceptance that satisfies authentication freshness, the experiment checks for a prior origin event of the intended honest peer.

中文理解。每个认证新鲜的接受都查找此前的诚实对端来源事件。**可保留。** “prior” 明确来源事件先发生。

**[第 415 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:415>)**

> For an origin event to correspond to an acceptance, the two sessions must name each other's owners as their intended peers and have complementary roles.

中文理解。相应会话相互指认对端且角色互补。**可保留。** 必要匹配关系明确。

**[第 417 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:417>)**

> For an initiator's acceptance, a corresponding event must be of type $\mathsf{Origin}_B$, and the two sessions must agree on $(T_0,\tau_B)$.

中文理解。发起方接受对应响应方的来源事件，并核对 \(T_0,\tau_B\)。**【技术条件】保留。** 与第 5 节所验标签对应。

**[第 419 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:419>)**

> For a responder's acceptance, a corresponding event must be of type $\mathsf{Origin}_A$, and the two sessions must agree on $(T_0,\tau_B,\tau_A)$.

中文理解。响应方接受对应发起方的来源事件，并核对 \(T_0,\tau_B,\tau_A\)。**【技术条件】保留。** 与第 5 节最后确认消息的输入相符。

**[第 423 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:423>)**

> Each acceptance that satisfies authentication freshness must correspond to exactly one such origin event, and the two events must record the same session key.

中文理解。每个合格接受须有唯一来源，两个事件记录的密钥一致。**【技术条件】保留。** 一个要求是对应的唯一性，另一个是双方获得同一密钥。

**[第 425 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:425>)**

> Injective agreement [30] requires that, in each direction, distinct acceptances satisfying authentication freshness correspond to distinct origin events.

中文理解。同一方向不同合格接受必须对应不同来源事件。**【技术条件】保留。** 与上一句分别约束单个接受和多个接受之间的关系，均有独立作用。

**[第 427 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:427>)**

> Let $\mathsf{BadAuth}$ denote the event that any of these requirements is violated.

中文理解。任一认证对应要求被违反即发生 BadAuth。**可保留。** 是下一定义的失败事件。

**[第 432 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:432>)**

> The protocol $\Pi$ provides mutual authentication and key confirmation if the following bound holds for every probabilistic polynomial-time adversary $\mathcal A$.

中文理解。任一概率多项式时间敌手引发 BadAuth 的概率应可忽略。**可保留。** 直接封闭定义 4。

## 第 4 节图表、公式与算法核对

- 表 3。A 在处理 M2 时得暂定密钥，验 τB 并成功本地发送 M3 后接受。B 在准备 M2 时得暂定密钥，验证 M3 携带的 τA 后接受。与算法 8–10 一致。 [第 58 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:58>)

- 伙伴集合公式。4.2 的会话密钥揭示检查对所有历史伙伴生效。4.3 前向保密的附加检查另规定存在一个符合条件的完全匹配伙伴。两个量词各有作用。 [第 109 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:109>)

- 表 4。注册和长期材料揭示按身份或时期索引，临时输入和会话密钥揭示按会话索引。如果希望 Send 的创建和投递形式都可直接实现，可确认新会话标识如何由实验分配并供后续查询引用。 [第 170 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:170>)

- 定义 1 的概率式。事件含双方未得到相同会话密钥，或一方未接受。诚实运行前提给出概率空间。 [第 312 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:312>)

- 定义 2 和 3 的优势公式。两个实验都让不具资格的执行获得公平比特。优势中的 2 为归一化因子。两项目标的差异进入实验的资格条件。 [第 348 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:348>)

- 认证新鲜性和定义 4。以接受时的历史判定新鲜性。无来源、有多个来源、同一来源被多次使用、或密钥不一致，都归入认证失败。建议明确实验能从接受记录读到用于核对的转录和标签。 [第 409 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/04_system_model.tex:409>)

## 第 5 节开头和图 1

**[第 7 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:7>)**

> The protocol consists of an offline identity-provisioning phase and a three-message online exchange, as illustrated in Fig. 1.

中文理解。协议分为离线身份配置和在线三消息交换。**可保留。** 这一句说明图和两小节的组织。

**[第 9 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:9>)**

> During provisioning, the KGC derives users' identity keys and signs the corresponding public identity records.

中文理解。配置时 KGC 派生身份密钥并签发公开材料。**可保留。** 概述可用 “signs the corresponding identity public material” 统一术语，若指签名原文则按算法 3 写 identity fields。风格选择。

**[第 11 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:11>)**

> The online exchange uses the provisioned identity keys and an ephemeral HQC key pair to derive a session key and perform key confirmation.

中文理解。在线阶段用身份密钥和一对临时 HQC 密钥导出会话密钥并确认。**可保留。** 这是两阶段作用的概要。可加 “the initiator’s” 使临时密钥归属提前清楚。

**[第 166 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:166>)**

> Protocol overview: offline identity provisioning and a successful three-message exchange.

中文理解。图 1 展示离线配置及一次成功握手。**可保留。** 图中 \(A\)、\(B\) 和算法号可定位。

**[第 167 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:167>)**

> Algorithm references identify the local computations.

中文理解。算法编号标示各本地计算。**【可删候选】风格选择。** 图中 “Alg.” 编号已足够明确。保留箭头与圆点的说明。

**[第 168 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:168>)**

> Arrows denote send operations; dots mark local acceptance.

中文理解。箭头是发送动作，圆点标示本地接受。**【技术条件】需澄清。** 图左也有配置流程箭头。若要解释发送与接受，仅用 “In the online exchange, arrows mark sends and dots mark local acceptance.” 明确范围。分号原句符合语法。

## 5.1 系统初始化与身份配置

**[第 179 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:179>)**

> The KGC initializes the system, derives user identity keys, and issues the corresponding identity public material.

中文理解。KGC 初始化、派生身份密钥及签发材料。**【可压缩或合并】风格选择。** 和章首较接近，若保留可把“初始化”作为承接，然后直接进入配置；验证后使用公钥这一点应保留。

**[第 180 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:180>)**

> An identity encapsulation key is used only after the corresponding identity public material has been validated.

中文理解。身份公开材料验证通过后才使用其中的封装公钥。**【技术条件】保留。** 把验证和实际使用顺序交代清楚。

**[第 185 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:185>)**

> For a security parameter $\lambda$, the cryptographic configuration is denoted by

中文理解。给安全参数指定套件配置元组。**可保留。** 给出后续算法共享的环境输入。

**[第 192 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:192>)**

> Here $\mathsf{par}_{\mathrm{HQC}}$ specifies the HQC parameter set.

中文理解。参数分量指定 HQC 参数集。**可保留。**

**[第 193 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:193>)**

> The component $\mathsf{aux}$ specifies the instantiation choices for the auxiliary primitives, whose interfaces are defined in Section 3.

中文理解。辅助分量指定各原语的具体实现选择，第 3 节给接口。**【可压缩或合并】风格选择。** 可用 “the instantiations of the auxiliary primitives” 替换较繁重的 “the instantiation choices for”，技术含义相同。

**[第 196 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:196>)**

> The remaining components specify the encoding rules, domain-separation tags, and length parameters, respectively.

中文理解。其余分量表示编码、域分离标签和长度。**可保留。** 严格对应元组顺序。

**[第 198 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:198>)**

> The identifier $\mathsf{suiteID}$ uniquely identifies this configuration and the protocol version.

中文理解。套件标识确定所用配置及协议版本。**【技术条件】保留。** 标识参与签名、转录和派生。

**[第 200 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:200>)**

> Algorithm 1 generates the public parameters, the master secret, and the KGC signing key pair.

中文理解。算法 1 产生公开参数、主秘密和 KGC 签名密钥对。**可保留。** 可以点明验证公钥被放入公开参数，但算法已经有这一点。

**[第 236 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:236>)**

> The public parameters $\mathsf{pp}$ are distributed through an authenticated initialization channel.

中文理解。公开参数经认证的初始化渠道分发。**可保留。** 与 4.1 的信任前提对应，说明公开不等于可篡改。

**[第 238 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:238>)**

> The KGC keeps $\mathsf{msk}$ and $sk_{\mathrm{KGC}}$ secret.

中文理解。KGC 保存主秘密和签名私钥。**【可压缩或合并】风格选择。** 相邻两句可明确公开交付与私密保存各自对象。用 “retains” 较利落，也便于关联第 4 节分别揭示的两项秘密。

**[第 241 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:241>)**

> For a registered identity $\mathsf{ID}_i$ in epoch $e$, Algorithm 2 uses $\mathsf{PRF}$, keyed by the $\lambda$-bit master secret $\mathsf{msk}$, to derive an $\ell_\xi$-bit identity root secret $\xi_i^e$.

中文理解。KGC 用主秘密作 PRF 密钥派生指定身份时期的根秘密。**【技术条件】保留，可压缩。** 用先说主体后说输入的句式。若解释可重构性，可在这儿指出算法 2 的派生输入包含公开随机量 \(\eta_i^e\)。

**[第 245 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:245>)**

> This root secret serves as the key for two domain-separated evaluations of $\mathsf{F}$, which produce an $\ell_{\mathrm{seed}}$-bit initial HQC seed and an $\ell_s$-bit long-term mixing secret, respectively.

中文理解。根秘密作为 F 的密钥，以域分离得到初始 HQC 种子和长期混合秘密。**【技术条件】保留并核实接口。** 若两个所需输出长度可以不同，算法应使 F 的输出长度选择明确，例如由套件和各调用的标签固定。若套件固定等长，交代一次即可。

**[第 248 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:248>)**

> The length $\ell_\xi$ is chosen to match the key-length requirements of $\mathsf{F}$, while $\ell_{\mathrm{seed}}$ matches the initial seed length required by the selected HQC specification.

中文理解。根秘密长度适配 F 密钥，种子长度适配 HQC。**【技术条件】保留。** 可拆为两个平行分句，避免一处 “match” 指两类不同约束。

**[第 252 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:252>)**

> To generate the identity encapsulation and decapsulation keys, the algorithm applies the seed conversion specified in Section 3.7 of the HQC specification [26] and invokes $\mathsf{HQC\text{-}PKE.Keygen}$.

中文理解。身份密钥生成采用 HQC 的种子转换，然后调用 PKE 密钥生成。**【技术条件】保留。** 引用仅覆盖种子转换与底层调用；身份根秘密、长期混合秘密及配置由本文定义。

**[第 256 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:256>)**

> Let $L_{\mathrm{seed}}=\ell_{\mathrm{seed}}/8$ denote the seed length in bytes.

中文理解。字节种子长度是位长度除以 8。**【技术条件】保留。** XOF 长度参数是字节。

**[第 257 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:257>)**

> The parameter $k$ is the code dimension of the selected HQC parameter set.

中文理解。\(k\) 是所选参数集的编码维度。**可保留。** 将 \(k/8\) 和种子的字节数区分。

**[第 258 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:258>)**

> Following the HQC specification, the appended value $k/8$ is represented as a single byte.

中文理解。按规范把附加的 \(k/8\) 编成单字节。**【技术条件】保留。** 影响种子转换的实际输入。

**[第 327 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:327>)**

> Algorithm 2 computes the PKE decryption key $\mathsf{dk}_{i,\mathrm{PKE}}^{I,e}$ internally and outputs the initial seed $\mathsf{seed}_i^{I,e}$ as the identity decapsulation key $\mathsf{dk}_i^{I,e}$.

中文理解。PKE 解密密钥为内部结果，算法输出初始种子作为身份解封装密钥。**【技术条件】保留。** 可压缩语句，仍应保留“哪一个对象作为解封装密钥交付”。此说明和第 3 节的种子表示相互对应。

**[第 332 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:332>)**

> The KGC delivers $(\mathsf{dk}_i^{I,e},s_i^{\mathrm{mix},e})$ to the user through an authenticated confidential enrollment channel.

中文理解。KGC 经认证且保密的注册渠道交付身份解封装密钥及长期混合秘密。**可保留。** 对 4.1 的信任条件给出具体交付对象。可把 “authenticated confidential” 写为 “authenticated and confidential”，属风格选择。

**[第 334 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:334>)**

> Any identity root secret $\xi_i^e$, or other material sufficient to reconstruct these secrets, retained by the user is included in $L_i^e$.

中文理解。用户留存且能重构长期材料的根秘密及等价表示计入 \(L_i^e\)。**【可压缩或合并】风格选择。** 原句嵌套长，而且 4.2 已精确定义保留条件。此处可用一句交叉引用将用户实际获得或保留的秘密与泄露查询衔接。

**[第 338 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:338>)**

> The identity fields to be signed are collected in

中文理解。公式给出待签名身份字段。**可保留。** 是后文公开记录和验证的源对象。

**[第 347 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:347>)**

> where $t_{i,\mathrm{start}}^e<t_{i,\mathrm{end}}^e$ define the validity interval.

中文理解。两个端点界定有效期。**【技术条件】保留。** 可选直接显示 \( [t_{i,\mathrm{start}}^e,t_{i,\mathrm{end}}^e) \)，与算法 4 对齐。限制端点的严格不等式保留。

**[第 349 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:349>)**

> In encodings and record constructions, $\mathsf{rec}_i^e$ abbreviates these six fields in the displayed order.

中文理解。记号表示依次展开的六个字段。**【技术条件】保留。** 平坦编码与把记录当一个已编码字段的结果可能不同。

**[第 351 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:351>)**

> Thus $(\mathsf{rec}_i^e,\omega_i^e)$ denotes a flat seven-field public record.

中文理解。公开材料由六个身份字段和一个签名字段构成。**【技术条件】保留，可合并。** “flat seven-field public record” 有实际编码含义。可一并交代公式记号与字段总数。

**[第 353 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:353>)**

> Algorithm 3 signs the identity fields together with the local $\mathsf{suiteID}$ to produce $\mathsf{IPM}_i^e$.

中文理解。算法 3 签名覆盖身份字段及套件。**【技术条件】保留，可精确。** 若将这一句写成完整的签名输入说明，可提及域分离标签，并说“以本地套件标识构造签名输入”，避免读者把套件当作公开记录的额外字段。

**[第 392 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:392>)**

> The KGC publishes $\mathsf{IPM}_i^e$.

中文理解。KGC 发布签发的身份公开材料。**可保留。** 算法只返回它，后续发布有独立作用。

**[第 393 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:393>)**

> Identity provisioning maintains at most one active record for each $(\mathsf{ID}_i,e)$, and renewal advances the epoch.

中文理解。实际配置每身份时期至多一条现行记录，更新推进时期。**【技术条件】保留。** 实际配置规则可与第 4 节单次实验固定时期并存。

**[第 397 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:397>)**

> A party validates identity public material against the identity $\mathsf{ID}^{\star}$ and epoch $e^{\star}$ selected for the session.

中文理解。按为会话确定的身份和时期验证公开材料。**可保留。** 明确“选定的配置”是校验基准。

**[第 399 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:399>)**

> Algorithm 4 checks that the record is authorized by the KGC and applicable to that identity, epoch, and validation time.

中文理解。算法验证 KGC 授权及当前身份、时期、时间的适用性。**【技术条件】措辞可精化。** 可说 “verifies the signature under the authenticated KGC verification key and checks …”。在第 4 节允许签名密钥泄露的情形下，这句应清楚表达算法验证的对象。

**[第 401 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:401>)**

> The same procedure is used for local and peer identity material.

中文理解。本地材料与对端材料使用同一验证过程。**可保留。** 第 4 节的双方描述符和协议调用都依赖成功验证。

**[第 402 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:402>)**

> If all checks pass, the algorithm returns $\mathsf{IM}_i^e$.

中文理解。全部检查通过才返回身份描述符。**可保留。** 强调验证输出与传输记录的区别。

**[第 404 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:404>)**

> Parsing checks the canonical encoding and the prescribed types and lengths of all seven fields under the selected configuration.

中文理解。检查七个字段的规范编码、长度与类型。**【技术条件】保留。** 用于精确解释解析器检查。可与下方失败句合并。

**[第 406 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:406>)**

> It separates the record into $\mathsf{rec}_i^e$ and $\omega_i^e$.

中文理解。解析把身份字段和签名取出来。**【可压缩或合并】风格选择。** 结合前句把解析、拆字段和失败顺接。变量仍与算法一致。

**[第 407 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:407>)**

> Parsing or format-check failure causes the algorithm to return $\bot$.

中文理解。解析或格式失败即返回底部符号。**【技术条件】保留。** 可作为同一段的失败分支。

**[第 408 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:408>)**

> The signed message is reconstructed using the local $\mathsf{suiteID}$, and the signature is verified using the authenticated $pk_{\mathrm{KGC}}$.

中文理解。以本地套件标识重构签名输入，并用认证后的 KGC 验证公钥验签。**【技术条件】保留。** 若与第 35 项合并，保留签名输入覆盖套件、公钥来源及验签三个要素。

**[第 411 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:411>)**

> Local policy determines whether revocation checking is enabled.

中文理解。本地策略决定是否检查撤销。**【技术条件】保留。** 第 4 节若使这一策略参与安全实验，需交代作为输入如何选定。

**[第 412 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:412>)**

> When enabled, $\mathcal{R}$ supplies the applicable authenticated revocation information.

中文理解。启用时使用经过认证的撤销信息。**【技术条件】保留。** 认证来源敏感，不宜作为防御性交代删除。

**[第 414 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:414>)**

> The check fails if this information is unavailable or invalid, or if the record has been revoked.

中文理解。启用时信息缺失、无效或记录已撤销即失败。**【技术条件】保留。** 可把主语写成 “The revocation check fails”，避免回指模糊。

**[第 416 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:416>)**

> When revocation checking is disabled, $\mathcal{R}=\bot$.

中文理解。禁用撤销检查时参数取底部符号。**【技术条件】保留。** 与算法接口一致。

## 5.2 在线认证密钥交换

**[第 492 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:492>)**

> Initiator $A$ and responder $B$ exchange three messages to establish a session key.

中文理解。发起方与响应方通过三条消息建立会话密钥。**可保留。** 从配置转到在线部分的简短回接。

**[第 493 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:493>)**

> Algorithms 5 and 6 specify mixed encapsulation and session-key derivation, while Algorithms 7–10 specify the local execution phases.

中文理解。算法 5、6 是密码子过程，算法 7–10 是本地执行阶段。**可保留。** 作为读图和查算法的导航有实际作用。

**[第 500 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:500>)**

> Each party forms the following ordered pair from its successful outputs of Algorithm 4:

中文理解。各方用成功验证的两份描述符组成有序对。**【技术条件】保留。** 对端顺序固定为 A、B。

**[第 506 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:506>)**

> Within $\mathsf{Encode}$, each grouped field list is expanded into its constituent fields in the displayed order.

中文理解。编码时把成组的字段列表依显示顺序展开。**【技术条件】保留，但可集中组织。** 与 5.1 中记录展平有关。建议在编码约定下用一处定义统摄这类列表，再在签发和混合封装处简短引用。

**[第 509 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:509>)**

> Algorithm 5 derives the internal HQC message from the sender's long-term mixing secret, fresh session randomness, public context, and direction label.

中文理解。混合封装的内部消息由长期混合秘密、新鲜随机量、公开上下文及方向标签派生。**【技术条件】保留。** 给出本节机制的实质，4.2 输入说明应一致。

**[第 511 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:511>)**

> It then samples an independent salt and applies the HQC computations specified in Section 3.2 [26].

中文理解。派生消息后独立采样盐，并复用 HQC 的后续运算。**【技术条件】措辞精化。** “applies the HQC computations” 范围偏宽。说明复用消息确定之后的 G、PKE 加密及密文形成步骤，便于准确看出标准封装与本文算法的边界。

英文建议

> It samples an independent salt and uses the key derivation and encryption steps of HQC encapsulation with the derived message.

**[第 514 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:514>)**

> The output of $H_{\mathrm{mix}}$ has length $\lceil k/8\rceil$ bytes, matching the internal HQC message length.

中文理解。Hmix 输出正好是 HQC 内部消息长度的字节串。**【技术条件】保留。** 这是调用底层算法的输入类型约束。

**[第 515 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:515>)**

> The parameter $\ell_{\mathrm{salt}}$ denotes the HQC salt length in bits.

中文理解。此处的盐长度参数按位计。**【技术条件】保留。** 与上一句消息按字节计的单位区分。

**[第 548 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:548>)**

> The recipient processes the ciphertext using standard HQC decapsulation with the corresponding identity decapsulation key.

中文理解。接收方用对应身份解封装密钥调用 HQC 解封装。**【技术条件】保留。** 明确本文的改动位于发送方生成内部消息，接收方采用的算法与密钥类型清楚。

**[第 553 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:553>)**

> Table 5 specifies the three contributions and their public source information.

中文理解。表 5 汇总三项贡献与其公开来源数据。**可保留。** 明确“公开”修饰来源字段，可用 “public fields associated with each key contribution” 降低误解。

**[第 554 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:554>)**

> The contribution index determines their order in the combiner.

中文理解。组合时按贡献索引顺序。**【技术条件】保留，可合并。** 与后面的组合算法相连，强调顺序有用。若精简，可在算法导读只出现一次。

**[第 580 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:580>)**

> For each party, the role, identity descriptor, and nonce form a transcript component:

中文理解。角色、身份描述符和会话随机数组成各方转录分量。**可保留。** 帮助对应 \(T_0\) 的输入。

**[第 586 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:586>)**

> where $\mathsf{role}_A=\mathsf{initiator}$ and $\mathsf{role}_B=\mathsf{responder}$.

中文理解。固定 A 发起、B 响应。**可保留。** 公式需要具体对应角色。

**[第 589 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:589>)**

> Each party constructs the public session record from its fixed identity descriptors and the exchanged fields:

中文理解。各方用其固定描述符和交换字段构造公开会话记录。**可保留。** 明确选择字段，能解释匹配时为何比较验证后的描述符。

**[第 596 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:596>)**

> Algorithm 6 encodes the public source information into the descriptors $c_j$ and computes the transcript hash $\mathsf{th}$.

中文理解。算法 6 得到公开来源描述符和转录摘要。**可保留。** 建议首次使用 \(c_j\) 时直接称 source descriptor（来源描述符）以区分身份描述符。

**[第 598 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:598>)**

> It combines the contributions and their source descriptors in contribution-index order to obtain $\mathsf{PRK}$.

中文理解。以确定顺序组合贡献和来源描述符得到 PRK。**【可压缩或合并】风格选择。** 与第 56 项有关。可集中为对算法 6 的一句，保留顺序、贡献和来源描述符。

**[第 600 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:600>)**

> Using $\mathsf{PRK}$ as its input key, $\mathsf{HKDF.Expand}$ [27] derives the tentative session key and two confirmation keys.

中文理解。HKDF 扩展 PRK 得暂定会话密钥和两把确认密钥。**可保留。** 分清暂定会话密钥和确认密钥。

**[第 601 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:601>)**

> Each expansion binds its output to $\mathsf{th}$, an output-specific domain separation label, and the configured key length.

中文理解。扩展输入包含转录摘要、该输出专用域分离标签和配置长度。**【可压缩或合并】措辞精化。** 建议直接写出算法对信息输入字段的构造。

英文建议

> Each expansion encodes the transcript hash, an output-specific domain-separation tag, and the configured key length in its $\mathsf{info}$ input.

**[第 604 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:604>)**

> The corresponding byte lengths are

中文理解。显示公式把长度变换为字节。**【技术条件】保留。** 这是 RFC 5869 实际输入单位。

**[第 609 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:609>)**

> where $\ell_{\mathsf{SK}}$ and $\ell_{\mathrm{MAC}}$ are multiples of eight.

中文理解。两个比特长度都是 8 的倍数。**【技术条件】保留。** 这是转换成整数个字节的前提。

**[第 610 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:610>)**

> The combiner output length and expansion lengths satisfy the interface requirements in Section 3.3.

中文理解。组合器和扩展长度满足 3.3 的接口。**【技术条件】保留。** 这项是配置条件。可把 “satisfy” 改为 “The configuration must ensure that …”，并让读者能直接对照两个量的上、下界。

**[第 652 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:652>)**

> The session identities, epochs, and cryptographic suite remain fixed during execution.

中文理解。执行中固定身份、时期和套件。**【可压缩或合并】风格选择。** 与下一句合并为算法如何用已固定的配置验证一次，保留固定绑定。

**[第 653 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:653>)**

> Algorithms 7 and 8 validate the identity public material against these selected values using Algorithm 4.

中文理解。算法 7、8 用算法 4 按所选配置验证材料。**可保留。** 清楚连到双方本地执行。

**[第 656 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:656>)**

> The two calls to $\mathsf{MixEncaps}$ use the following ordered input lists:

中文理解。两次混合封装的有序实参用公式集中给出。**可保留。** 有助于核对两条方向。

**[第 663 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:663>)**

> where $(\nu,i,j)\in\{(1,A,B),(2,B,A)\}$.

中文理解。贡献 1 是 A 到 B，贡献 2 是 B 到 A。**【技术条件】保留。** 发送方混合秘密和接收方身份公钥的归属由此确定。

**[第 664 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:664>)**

> The key-derivation calls use

中文理解。给两个角色的密钥派生实参。**可保留。** 表述与状态算法对应。

**[第 671 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:671>)**

> Here, $\widehat K_j$ denotes the local decapsulation output corresponding to contribution $K_j$.

中文理解。带帽记号是某贡献的本地解封装输出。**【技术条件】保留。** 区别于发送侧计算的贡献，正确性证明将比较两者。

**[第 673 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:673>)**

> A call written with $\mathcal X_\nu$ or $\mathcal Y_i$ passes the entries of that list as separate arguments in the displayed order.

中文理解。列表记号作为分开的实参传入。**可保留。** 有助于区分“算法调用展开”和“编码字段展开”，两者分别作用于不同位置。

**[第 676 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:676>)**

> Message parsing checks the canonical encoding and the field types and lengths specified by the configuration.

中文理解。消息解析检查规范编码、字段类型和长度。**【技术条件】保留。** 第 3 节给一般规则，这里让算法中简写的 Parse 有明确含义。

**[第 677 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:677>)**

> Received copies of $\mathsf{suiteID}$, $\mathsf{ID}_B$, and $e_B$ are distinguished by primes.

中文理解。收到的套件、响应方身份和时期以撇号区分。**【技术条件】保留。** 防止把收到值与已固定值混为一项。

**[第 679 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:679>)**

> In Algorithm 8, $\mathsf{IPM}_A^{e_A}$ is obtained from the received $M_1$, whereas $\mathsf{IPM}_B^{e_B}$ is supplied locally.

中文理解。响应方从 \(M_1\) 取 A 的公开材料，B 的公开材料由本地提供。**【技术条件】可补足算法接口。** 可在算法 8 输入或 Parse 注释里说明如何取出所声称的 \((\mathsf{ID}_A,e_A)\)，与第 4 节的预期对端取值一致。原句已经足以明确两个材料的来源。

**[第 681 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:681>)**

> The lengths $\ell_N$ and $\ell_r$ are fixed by the configuration.

中文理解。随机数及混合随机量长度由套件配置固定。**可保留。** 与下面的均匀采样调用互补。

**[第 685 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:685>)**

> The session aborts if a check fails or a local transmission fails.

中文理解。检查失败或本地发送失败即中止。**【技术条件】保留。** 两种原因都影响正确性实验与接受时点。

**[第 686 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:686>)**

> Each abort erases the session secrets and their copies, terminates the session, and returns $\bot$.

中文理解。中止擦除会话秘密及其副本、终止会话并返回失败。**【技术条件】保留。** 第 4 节对实验记录的保留另有规定。

**[第 855 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:855>)**

> Session secrets include ephemeral decapsulation keys and their reconstruction material, fresh mixing randomness, encapsulation randomness, key contributions, derivation intermediates, confirmation keys, and tentative session keys.

中文理解。列举擦除范围，包括临时解封装材料、封装和混合随机量、贡献、派生中间值、确认密钥以及暂定密钥。**【技术条件】保留。** 4.3 擦除后泄露长期材料的目标依赖它。

**[第 858 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:858>)**

> These erasure rules also cover retained internal copies; long-term identity secrets are excluded.

中文理解。擦除覆盖内部副本，长期身份秘密排除在这套擦除规则之外。**【技术条件】保留，可合写。** 这是前向保密范围。分号原句语法成立，按论文风格可拆成两句。

**[第 863 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:863>)**

> A successful local transmission does not imply delivery to the peer.

中文理解。本地发送成功和对端收到消息是两个独立事件。**【可压缩或合并】风格选择。** 此区别有实质作用，4.1 已用丢失 \(M_3\) 的例子解释。可把这里的三句话压成接受条件与表 3 的简短对照。

**[第 864 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:864>)**

> The initiator accepts after verifying $\tau_B$ and successfully transmitting $M_3$; the responder accepts after receiving and verifying $M_3$.

中文理解。A 在验标签并成功本地发送后接受，B 在验最后消息后接受。**【可压缩或合并】风格选择。** 算法 9、10 和第 4 节表 3 都已明确。若保留一句，写明 B 验的是 \(M_3\) 携带的 \(\tau_A\)。

**[第 866 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:866>)**

> Consequently, loss of $M_3$ can leave $A$ accepted while $B$ awaits confirmation.

中文理解。\(M_3\) 丢失可能使 A 已接受、B 仍等待。**【可删候选】风格选择。** 第 4 节部分匹配后的同一例子已经服务于模型。删去此处重复句，两方时点和丢包后果仍有明确定义。

## 第 5 节图表、公式与算法核对

- 图 1。三条消息字段与算法 7–9 一致。图右分别标出 A 本地发送后的接受和 B 验证标签后的接受。图题的消息箭头说明应限定在在线部分。 [第 118 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:118>)

- 算法 1 KGC.Setup。输入安全参数。输出公开参数、主秘密和签名私钥，验证公钥通过公开参数输出。 [第 204 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:204>)

- 算法 2 KGC.IdentityKeyGen。身份、时期、套件和公开派生随机量进入根秘密的 PRF。两个域分离调用产生 HQC 初始种子和混合秘密。XOF 附加字节及长度与 HQC v5.1 对齐。若 F 两种输出长度可不同，确认长度怎样由套件及标签确定。 [第 262 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:262>)

- 算法 3 KGC.IssueIPM。签名原文含域分离标签、套件和六个身份字段。公开记录含六个字段和签名，验证时从本地配置重构签名原文的套件字段。 [第 357 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:357>)

- 算法 4 ValidateIPM。先规范解析，再检查身份、时期、半开有效区间、签名和启用的撤销规则，成功返回描述符。第 4 节若把撤销输入纳入实验，需说明其来源和认证方式。 [第 419 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:419>)

- 算法 5 MixEncaps。方向标签、长期混合秘密、临时混合随机量和公开上下文进入 Hmix。随后独立采样盐，调用 G 和 PKE 加密并形成密文。盐随密文携带，内部消息由派生得到。 [第 519 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:519>)

- 算法 6 DeriveSessionKeys。三项贡献的来源方向与表 5 一致。T0 由公开字段和已验证描述符编码得到，确认标签随后产生。扩展输入区分输出用途，并正确区分编码的比特长度与传给 HKDF 的字节长度。 [第 614 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:614>)

- 算法 7 InitiatorStart。验证两份材料后生成 A 的临时密钥、随机数和第一项贡献。M1、stA 的输出与后续处理衔接。 [第 689 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:689>)

- 算法 8 ResponderReply。先核对本地套件和 B 的身份时期，随后验证双方材料。发起方的身份及时期在实验中取自 M1 的声称，建议把相应解析赋值直接写清。B 解封装第一项，生成其余两项、暂定密钥和 τB。 [第 729 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:729>)

- 算法 9 InitiatorFinish。本地解封装第二、三项，导出暂定密钥、验证 τB、生成 τA、本地发送成功后接受并擦除其余会话秘密。A 的来源事件早于接受事件。 [第 779 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:779>)

- 算法 10 ResponderFinish。解析 M3，重算并验证 τA 后接受。擦除时保留已接受的 SK。第 4 节实验记录可按其规定另行保留。 [第 824 行](<C:/Users/24127/Desktop/HQCAKE_CJE/sections/05_protocol.tex:824>)

## 下一轮

优先确认 3.2 的接口纠正、4.2 盐的公开时点和第 4、5 节的记录接口措辞。其余处可按篇幅采用。第 6 节重整时再核对每个贡献的正确性概率界与 4.3 的测试范围。

## 版本记录

- sections/03_preliminaries.tex 的 SHA-256 为 8B928E5E76BF343323F2F6CF9D4D1C961783F10AC9ED10C2D62632F4C3A054D7。
- sections/04_system_model.tex 的 SHA-256 为 CA84F5FF0A12EA267716648229D7D935EEA0BA01D613D666345BADA664FB662D。
- sections/05_protocol.tex 的 SHA-256 为 9ADB436B8B84A6CB9B746B42A9C43321D7BAB42AECB7294349D828AA2F8BED38。
- build/main.pdf 的 SHA-256 为 13B2BE926B6D05B41A7DB970DACE3BB35DF5D641CC0FA7A7E64A588EFE890251。

此次核对了现行源码、PDF 的编号和构建日志。第 6、7 节已有四个未定义引用目标。审阅期间未重新编译或实施改稿。
