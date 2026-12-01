# HQC-AKE 专项 Primary-Source Audit

审查日期：2026-10-09。审查对象：*KGC-Assisted Identity-Based Authenticated Key Exchange over HQC*。

## 1. 结论与证据等级

**当前应把 MixEncaps 定位为已有 randomness hardening / NAXOS-style static–ephemeral entropy combination 思想在 HQC 内部消息生成位置的具体实例化。双向静态 KEM 加一个临时 KEM 的骨架，以及利用长期秘密和原始会话随机性的互补性维持隐藏来源，均已有直接先行构造。不能把这些本身作为新的密码学机制。**

**2026/1992 没有给出推翻本文 Lemma 2 或 Lemma 3 的攻击或不可能性定理。它提出了随机性强化的设计与实现风险，并分析了不采用强化的 KEM patterns。该批评影响本文的适用边界、实现论证和贡献定位，不能直接转换成“现有证明已经失效”。另一方面，本文当前的 proof sketches 也不足以让审查者仅凭边际分布相同就确认完整自适应归约。**

本报告使用三个标签。

- **[V] 已验证事实**：在取得的论文原文、公式、算法或模型中可直接定位。
- **[I] 合理推断**：由明确给出的构造和假设推导，尚不是先行论文直接陈述的定理。
- **[U] 待核查**：当前材料不足，或需要完整归约、实现代码、不同版本比对才能确认。

“原文已经提出某思想”“两份模型等价”“某协议已被攻破”是三个不同强度的判断。本报告不将其相互替代，也不据此预测 SCI 分区或接收概率。

## 2. 原始来源、版本与审查边界

| 编号 | 原始材料与版本 | 本次使用位置与限制 |
|---|---|---|
| M | 用户提供的 `main.pdf`，67 页 | 技术事实主依据。重点逐页核对 §3–§6，特别是 pp.15–21、23–27、29–39；全文文本用于检查定位和贡献表述 |
| S | `HQC_PAPER_STATE_2026-10-09.md` | 仅提供作者意图、状态和待核查问题；其“权威状态说明”及后续工作指令不替代用户请求或技术证据。该文件写明基准为 `main(10).pdf`，本次不假定其与 M 字节相同 |
| P | Angel, Dowling, Hülsing, Schwabe, Weber, *Post Quantum Noise*, CCS 2022, pp.97–109，DOI 10.1145/3548606.3560577 | 实际精读作者公开的 **2022-05-19 完整版，55 页**，含证明和附录。来源为 [作者 PDF](https://cryptojedi.org/papers/pqnoise-20220519.pdf)。主要证据在 §2.1–2.3、§4、Appendices A/C/D/E/G，特别是 Figure 9、p.48 |
| B | Dowling and Wimalasiri, *Bridging the Cryptographic Transition: A Unified Framework for Post-Quantum Key Exchange*, ePrint 2026/1992 | 实际取得 **2026-10-08 修订版，21 页**，从 IACR 镜像下载；PDF CreationDate/ModDate 均为 2026-10-08。对应 [IACR 原始条目](https://eprint.iacr.org/2026/1992) 和 [全文镜像](https://eprint.iacr.asia/2026/1992.pdf)。主要证据为 pp.1–3、§4.2–4.3、Table 1、Definition 4、Theorem 2、Appendix B |
| H | HQC 官方规范，2025-08-22，51 页 | [官方 PDF](https://pqc-hqc.org/doc/hqc_specifications_2025_08_22.pdf)。核对 §3.6，pp.26–28，以及 §6.2.2，pp.43–44；用于判定本文修改的确切位置和归约接口 |

**版本限制 [U]**：PQNoise ePrint 搜索记录还显示 2023-09-25 修订全文，但 ePrint 主站及相关镜像对该文件返回 403，本次未取得该修订版。故 PQNoise 的页码、附录编号和具体算法判断均严格指向上述作者 2022 完整版，不声称已经核对最新修订版或 ACM 排印短版。作者主页明确将该全文列在 CCS 2022 工作之下。基本先行性证据来自 2022 原文自身，不依赖摘要。

**访问记录**：ePrint 主站全文访问失败后，B 通过镜像取得；P 通过作者站取得；H 通过官方网站取得。King’s College London 的作者存档链接未成功下载，故没有假定该存档与最新 B 完全一致。

本报告没有检查 C 源代码、Tamarin 源模型和原始实验日志。M 中“33 个引理”“MixEncaps 平均增量低于 1%”等属于**论文报告结果**，不是本次独立复现实验。所用关键公式页已渲染核对，避免将文本提取错误当作数学表达。

来源指纹，便于后续复核。

```text
M SHA-256 d971a5057274d446cf7877e4c51eea4d2e4f53142a4c79090bd2b43ab3a56a03
P SHA-256 e83141f0fbb2a4f41ff15b98fd5e5d41bb17ca081822fb527a32a82374a586b5
B SHA-256 8a84ab151178f312e424871a8d9e080122ebf5b76adc125c64c944ee13881e5f
```

## 3. 本文研究问题与安全机制的准确重述

### 3.1 身份层

**[V，M §5.2，pp.22–23]** KGC 从身份、epoch 和公开 diversification value 派生 root，再通过域分离派生 HQC KeyGen seed 和独立的 `s_mix` 分支；KGC 签名 IPM，将身份、epoch、有效期与 HQC 公钥绑定。用户长期泄露域包含 identity decapsulation key 和 mixing secret，保留的 root/seed 也属于该域。

这里是 KGC-authorized identity-bound public material。公钥不是仅从身份字符串公开计算，KGC 存在 escrow。签名 IPM 认证身份与公钥的绑定；它不是用户私钥持有证明，也不直接证明在线消息来自公钥所有者。

### 3.2 在线结构与 MixEncaps

**[V，M §5.3–5.5，pp.23–27]** 三个贡献为：

\[
K_1:A\rightarrow pk_B^I,\qquad
K_2:B\rightarrow pk_A^I,\qquad
K_3:B\rightarrow pk_A^E.
\]

前两个贡献的内部消息由

\[
m_j=H_{mix}(\operatorname{Encode}(DST_j,s_{mix,U},r_{mix,U},ctx_j))
\]

产生。其输出长度是所选 HQC 的消息维度，HQC-3 为 192 bits，HQC-5 为 256 bits，而不是所有参数均为 256 bits。其后独立采样 salt，并保留标准 G/H、PKE Encrypt、ciphertext 格式与 Decaps 路径。`ctx_1` 和 `ctx_2` 先于各自 ciphertext 固定。

**[V，H §3.6，pp.27–28]** 标准 HQC Encaps 的入口独立采样 `m` 与 `salt`，随后从公钥摘要、`m` 和 `salt` 派生共享密钥和加密随机性。因此本文改变的是 **标准 Encaps 内部消息采样位置**。准确术语应为“保留接收侧标准接口的发送侧 wrapper”，不能说整个 Encaps 算法完全未变。

Hcomb 首先结合三源与 source-local contexts，HKDF.Expand 再使用完整 transcript digest 派生应用密钥和两个方向的确认密钥。A 验证 B 的 tag 并发送 M3 后接受；B 收到并验证 M3 后接受。丢弃 M3 可以造成不对称接受。

### 3.3 泄露和证明边界

**[V，M §4，pp.15–21]** `EphemeralKeyReveal` 返回原始会话秘密随机性，包含 `r_mix`、临时 KeyGen 随机性和标准 Encaps coins；不直接返回派生的 `m_j`、`K_j`、PRK 或确认密钥。`FullStateReveal` 不在主模型中。双方长期域、双方会话域和任意派生状态不是同一种泄露。

本文对 engaged session 使用下列 exposure-accounting 关系：

\[
\operatorname{Exp}(K_1)=L_B\lor(L_A\land E_A),
\]
\[
\operatorname{Exp}(K_2)=L_A\lor(L_B\land E_B),
\]
\[
\operatorname{Exp}(K_3)=E_A\lor E_B.
\]

这些关系中的“未暴露”是候选来源资格，不自动等于计算不可区分。证明链为 identity derivation hybrid → MixEncaps-input hybrid → HQC key hybrid → combiner → KDF/confirmation。经典 ROM 是主结论；QROM 对 exact HQC-2025 接口另设条件假设。

PFS 要求历史会话 FullMatch、双向确认及双方安全擦除，且历史临时域未先泄露。主计算定理不容忍 KGC compromise。符号层 post-session KGC 实验不能扩大这些计算结论。

## 4. 原始文献逐项技术对照

| 比较维度 | 本文 M | PQNoise P | Unified KEX B | 判断 |
|---|---|---|---|---|
| 研究对象 | KGC/HQC 具体三消息 AKE | Noise secure-channel patterns 的 KEM 化，包含阶段化 payload 安全 | DH/KEM 基础交换模式与 KIND 抽象 | 模型目标不同，不能直接排名 |
| 直接相近构造 | 双向 identity KEM，加 B→A 临时 KEM | Appendix G Figure 9 的 KK pattern 已有两个静态方向 KEM 和一个临时 KEM | Appendix B Figure 14 的 KKX 有双向静态封装；§2 的 KKE 另含一个临时方向 | 三源骨架不是独立首创 [V] |
| 长期秘密 | `dk^I` 与单独 `s_mix`，由 KGC 同 root 的域分离分支产生 | 静态 KEM secret 与单独的 `seec_sk`；可选 key evolution | 静态 KEM secret，普通 Encaps 不引入 sender mixing secret | “单独 mixing secret”也不是首次出现 [V] |
| 临时随机性用途 | 仅 K1/K2 的 m 经过混合；临时 KeyGen 和 K3 普通执行 | SEEC 可用于临时 KeyGen 和各次 Encaps；默认描述将概率算法随机性强化，静态 KeyGen 除外 | 普通随机 KeyGen/Encaps | 本文采用局部、选择性强化 [V] |
| 强化具体构造 | domain-separated RO hash，带 `ctx` | 通用 SEEC；Appendix E 提供 `PRP_sk(r)` 实例及 Theorem 12 | 主动不使用 randomness hardening | 实例不同，安全思想相同 |
| 原始 coins 泄露 | 原始会话随机性域 E，不直接泄露派生 m | `ORevealRandomness` 返回 session rand；SEEC 的 `getCoins` 返回输入 coins | `OCorruptRand` 返回 session randomness | 必须按返回对象比较 |
| 派生状态泄露 | 主实验排除 FullStateReveal | `OReveal` 可返回 session state；目标、伙伴及 replay-induced sessions 按相应规则失去 freshness | `OReveal(i,s,ℓ)` 可直接返回某一 KEX source key；clean 禁止目标及相关 source-sharing reveals | 不能称本文模型包含或强于后二者 |
| 核心安全目标 | final SK indistinguishability，freshness-qualified injective origin authentication | fACCE 阶段化 confidentiality/authenticity | 某个索引 source key 的 KIND；相关 implicit authentication 和 FS | 显式 origin authentication 不由 KIND 自动给出 |
| 证明组合层 | RO combiner + HKDF.Expand + directional KMAC | PRHO/hash-object + AEAD；NHO 证明使用 dual-PRF 等接口 | primitive KEX 归约，再用于外围协议 game hop | 组合定理不可直接移植 |
| 双方原始随机性暴露 | E_A+E_B 可 fresh，依靠 K1/K2 | SEEC 正用于 MEX 情形；相关 patterns 有先行保障 | 非强化 KEM pattern 不允许所有来源在该暴露下仍 hidden | 相比 B 的优势来自不同设计假设，已在 P 存在 |
| forward secrecy | 标准临时 K3，擦除及历史会话条件 | 临时 KEM 与阶段化安全条件 | E-patterns 支持相应 FS，按 clean 定义 | 同名性质须对齐实验 |
| 身份管理 | epoch、signed IPM、KGC escrow | 所核对框架没有本文 KGC provisioning 结构 | 所核对 patterns 没有本文 KGC provisioning 结构 | 可保留具体集成差异，不能据此证明首创 |
| 后量子证明语言 | classical ROM 主证明 + conditional QROM | 抽象定义使用 QPT 安全接口，包括 KEM/SEEC/PRF 等 | KEM Theorem 2 面向 QPT，依赖量子安全 IND-CCA/IND-1CCA | 不等同于给 HQC-2025 实例完成 QROM 证明 |

证据定位：P §2.1–2.3，pp.3–6；§4.1–4.2，pp.9–12；Appendix C，pp.22–23；Appendix D.4，pp.26–27；Appendix E，p.27；Appendix G Figure 9，p.48。其三源骨架也逐项核对了 Algorithm 13（pqKK），p.37，lines 15–16（A→B 静态封装）、24–25（强化临时 KeyGen）、54–55（B→A 临时封装）、63–64（B→A 静态封装），并非仅依据示意图。B §2，pp.3–4；§4，pp.6–10；Theorem 2，p.11；Appendix B，p.16。

特别需要纠正一种读法：P 的 SEEC 并不声称解决任意恶意选择、任意低熵或任意分布的 RNG 故障。Appendix C 明确让输入 coins 独立随机采样，并区分 predictable randomness 与 non-uniform randomness。本文同样独立均匀采样 `r_mix`。因此两者均不能仅凭当前模型宣称抵抗所有“坏 RNG”。

## 5. 对五个核心问题的回答

### Q1. MixEncaps 是否属于 Randomness Hardening 的具体实例化？

**是，在机制层面可以确认 [V+I]；正式满足完整 SEEC game 仍需独立验证 [U]。**

对应关系为 `s_mix ↔ SEEC long-term secret`、`r_mix ↔ fresh original coins`、`m ↔ hardened input supplied to the KEM path`。P §2.2 明确把 NAXOS trick、twisted PRFs 等纳入 SEEC 家族；Appendix C 定义要求至少一个适当的输入域不暴露时输出保持伪随机。

“混合的是内部消息而不是所有 RNG 输出”不改变技术归属。标准 HQC 本来将随机采样 m 用作封装的秘密输入；本文在这一位置加入长期秘密依赖，正是强化的功能。`ctx` 与域分离解决绑定、复用和组合问题，不足以使基本思想脱离既有家族。

但 Lemma 2 是当前 AKE 实验中的 target-specific ROM hybrid，并不是已经给出的完整 SEEC-security theorem。多调用输出、adaptive reveals、不同 ctx、输出长度以及 quantum oracle interface 都需要映射，不能简单写“由 PQNoise SEEC 定理立即成立”。

### Q2. PQNoise 与 MixEncaps 有什么实质区别？

实质区别主要位于实例化、强化范围和协议组合层，**不在“首次让长期秘密保护临时随机性”这一原则**。

1. **强化位置不同 [V]**。本文只改两个 HQC Encaps 的 m；P 使用通用 SEEC，可强化临时 KeyGen 和 Encaps。本文 K3 不强化。
2. **函数与假设不同 [V]**。本文依赖 Hmix 的 ROM；P 的 PRP-SEEC 使用长期 PRP key 和随机输入，隐藏 coins 时利用 permutation 对均匀输入的保持性。普通 PRF 的 key security 不能自动替代此双分支要求。
3. **组合层不同 [V]**。本文把三源一次结合，再做 final transcript-bound expansion 和双向确认；P 逐阶段吸收来源，通过 hash-object/AEAD 保护 payload 和后续静态材料。
4. **身份和信任不同 [V]**。本文加入 KGC 派生、epoch 与 signed IPM，但 escrow 与 KGC compromise 是额外边界，而非无条件安全增益。
5. **泄露模型不同 [V]**。P 明确处理 session-state reveal 和 replay freshness；本文主实验不允许 FullStateReveal。这一点应如实比较，不能把“更细的 L/E 域”当作更强模型。

P Figure 9 的静态材料会经历阶段化加密，本文以公开 HQC ciphertext 和最终确认组合处理。两者不是逐消息相同的协议；结构相似足以否定宽泛首创性，却不足以直接继承全部安全定理。

### Q3. 三源泄露覆盖是否有独立技术贡献？

**作为独立新机制，当前证据不支持；作为本文实例的显式分析与验证，可以保留 [I]。**

P 的 KK pattern 是直接相关 prior art。将该 pattern 的长期域统一为“static KEM secret + SEEC key”，原始会话域统一为该会话的 coins，可推导静态方向的基本恢复条件：

\[
\operatorname{Rec}(S_{AB})\supseteq L_B\lor(L_A\land E_A),\qquad
\operatorname{Rec}(S_{BA})\supseteq L_A\lor(L_B\land E_B).
\]

这与本文 K1/K2 的 accounting 逻辑相同。这里的 Rec 表示列出充分恢复途径；并不把图中的来源忽略其 AEAD 外层，也不声称上述式子穷尽 P 的全部攻击面。

**[I]** P 还强化临时 KeyGen 和临时 Encaps，因此单看临时 KEM 的直接恢复途径，其依赖可呈现

\[
(L_A\land E_A)\lor(L_B\land E_B),
\]

而本文普通 K3 为 `E_A∨E_B`。这是从强化接口作出的来源层推导，不是 P 原文的编号 exposure theorem。不能据此宣称本文对 P 有更强覆盖。

对本文四个二值域，令 `HH_h=¬Exp(K_h)`。本次检查全部 16 行，确认

\[
HH_1\lor HH_2\lor HH_3
\iff \neg(L_A\land E_A)\land\neg(L_B\land E_B).
\]

这是**本构造的逻辑事实 [V，独立枚举]**。没有证明图结构本身新颖，也没有证明来源在攻击者完整视图下隐藏。

| 核心允许泄露 | 本文候选来源 | 普通、未强化三 KEM 的情况 | 与 P 的关系 |
|---|---|---|---|
| L_A+L_B | K3 | 临时 KEM仍可隐藏，需原始临时域不泄露 | 依靠 ephemeral KEM 获得 FS 的已有思路 |
| E_A+E_B | K1、K2 | sender coins 可重现所有来源 | P 的 SEEC/MEX 动机已直接覆盖 |
| L_A+E_B | K1 | 普通 A→B 来源仍可能隐藏 | 不是本文独有的交叉域逻辑 |
| L_B+E_A | K2 | 普通 B→A 来源仍可能隐藏 | 同上 |

本文 §6.6 的 ablation 能证明在**固定当前消息流、当前组件及当前模型**中去除某组件会失去目标性质。它不能证明所有 AKE 必须恰有三个 KEM、不能证明全球最小消息数、也不能证明结构首次出现。

因此可以保留“我们给出本 HQC/KGC 实例的 exposure matrix 与组件必要性分析”，应弱化“新的三源互补泄露机制”“三源覆盖超越已有 KEM-AKE”等表述。

### Q4. Randomness Hardening 的批评是否影响 Lemma 2/3？

**影响风险解释与证明义务；没有从目标文献中验证到直接否定这些引理的结论。**

**[V，B Introduction，pp.1–2；§2，p.3]** B 批评将 static secrets 放入 entropy source 增加 implementer 可见的安全敏感接口，并选择在模型中反映 DH/KEM 差别而不以 hardening 修补。全文相关段落没有给出针对 SEEC、本文 Hmix 或 HQC 的具体破坏算法，也没有证明所有 secret-dependent KEM input 不安全。

**[V，B §4.3 Remark 4，p.8；Definition 4，pp.9–10；Theorem 2，p.11]** B 的原始随机性暴露结论针对其普通 KEM 构造。若所有实际 Encaps coins 都泄露，可以重现各来源。本文泄露的是强化前的原始随机性，并保留未泄露 s_mix，因此其 E_A+E_B 与普通 KEM 的全 Encaps-input 暴露不是相同事件。本文不能称自己“推翻 B 的不可能性”；B 也不能被援引为“本文 ROM 引理必然错误”。

#### Lemma 2 的当前评价

**[I]** 在经典 ROM、至少一个独立均匀输入切片隐藏、严格编码及全局一致模拟下，隐藏点替换的思路合理。长期域已泄露时，证明必须依赖隐藏 `r_mix`，不能重置已经交给攻击者的 s_mix。M 已明确区分两个分支，这是正确的必要处理。

**[U]** 目前 sketch 未完整说明 target input 与全部其它 Hmix 调用、公开 ciphertext/salt、后续 reveals 以及攻击者自适应查询的联合分布。需要定义真实/理想两个 game，说明在首次查询完整隐藏点前视图为何相同，以及 bad-event 的准确计数。公开 ciphertext 提供候选验证能力，不意味着可以跳过 hidden-point hybrid；“有一项未知”也不能在没有条件分布分析时自动导出精确 `q/2^ℓ`。

更强攻击能力若暴露 m，本来要求隐藏的 K1/K2 可由公开公钥与 salt 经标准 G 重现。HQC 官方 Encaps 算法提供这一直接恢复路径。原始 E 泄露和 m 泄露的区别不是措辞，而是安全机制实际依赖。

#### Lemma 3 的当前评价

**[V]** HQC 官方接口确认：当 m 和 salt 独立均匀，且 key distribution/后续路径正确，封装分布可以回到标准接口。标准 Decaps 兼容性本身只支持正确性/接口兼容，不能独立证明 chosen-ciphertext security。

**[U]** “m 的边际分布正确”仍不足以确认整套 reduction。至少需要可执行的 simulator 处理以下事项。

- HQC challenge 提供 `(ek*,ct*,K_b*)` 时，如何将 ct* 放入目标 MixEncaps，而同时模拟原始 `r_mix`、独立 s_mix 和未知 challenge m 的关系。
- 如何响应长期和临时 reveal；特别是 s_mix 已知但 r_mix 隐藏的分支，以及反向分支。
- 何时将 Hmix 隐藏点视为 bad event，何时可 lazy-sample；是否需要 HQC 内部 RO 的额外模拟能力。
- 同一 `(ek,ct)` 在 nonpartner sessions 重放时必须使用同一 key，且不能向 IND-CCA challenger 请求 challenge ciphertext 的 Decaps。
- 全局 source table 如何同时保持所有实例、确认 tags、SessionKeyReveal、source-sharing transcripts 一致。仅写“maintains a table”不是完整归约。

这些是待完成的证明审计，不是本报告已经找到的攻击。M 已有 source table、mixReuse 和角色 selector，是有用的防错设计，但不能代替模拟细节。

#### 对后续归约的影响

**[I]** 如果 Lemma 2/3 在给定模型下可完整证明，B 的设计批评不会自动使 Hcomb/KDF/MAC hybrids 失效。反之，若某个 eligible source 不能在完整视图中替换为 hidden uniform，则 Lemma 4、认证、AKE、KCI 等依赖链不能单独靠 exposure matrix 成立。

对 QROM，未知输入上的 quantum queries 不能按经典“查看 query list 后 abort”直接处理。M 虽引用 secret-slice bound，并把 exact HQC-2025 QROM 接口列为条件假设，仍需核对引理是否允许当前 ciphertext 辅助信息、共享长期切片、多次调用和 adaptive reveals。这里维持 conditional 表述，不能宣称审计已建立 QROM 结论。

### Q5. 创新性表述保留、弱化或删除建议

| 主张类型 | 建议 | 依据与所需条件 |
|---|---|---|
| 首次把长期秘密和临时随机性混合用于 KEM | 删除 | P §2.2 明确给出该思想及更早来源 |
| MixEncaps 是全新的随机性强化机制 | 弱化为 HQC-specific instantiation | 本文的具体注入位置和 ctx 有差异，基本机制已有 |
| 首次三源 KEM-AKE / 首次双向静态加临时 KEM | 删除 | P Figure 9 是直接反例；B 也列相应骨架 |
| 新的互补泄露覆盖优于 PQNoise | 删除或留待另行严格证明 | 当前来源层对应并不支持更强；模型还不同 |
| 本文给出显式的 16 行 exposure accounting 和 ablation | 保留，限定本构造 | 可直接核对，且有助于可审查性；不等于新安全原理 |
| HQC 内部消息层的 domain-separated hardening wrapper | 保留具体描述 | M/H 算法位置可验证；“首次 HQC 实例”需更广搜索 |
| KGC、epoch、signed IPM 与该 AKE 的具体集成 | 保留为具体设计贡献 | 两目标文献未包含该 provisioning；全领域首创尚未证明 |
| 三消息、双向显式确认和不对称接受语义 | 保留本协议事实 | 不宣称首次三消息或首次 confirmation |
| 完全标准 HQC 封装且安全性直接继承 | 修正 | 仅 receiver interface 和后续路径标准，m sampling 已改 |
| 经典 ROM 中给定模型下的安全分析 | 保留限定，优先补归约 | 不把当前 sketch 直接描述为独立审计通过 |
| ID-eCK-style/KEM-aware adaptation | 保留 | 不声称定义等同全部 ID-eCK，或全面强于 fACCE/KEX |
| 安全擦除条件下历史会话 PFS | 保留边界 | 不扩大到历史临时泄露、FullStateReveal 或一般 KGC compromise |
| conditional QROM extension | 保留 conditional，篇幅可后续评估 | 缺 exact HQC-2025 实例化结论时不能去掉假设 |
| Tamarin 和 C/TCP 实现证据 | 保留为互补验证/工程贡献 | 本次未独立复现；不代替计算归约，也不宣称异平台优越性 |

## 6. 风险清单

“高”表示应在投稿前解决，不等于已经证实协议可攻破。

| ID | 等级 / 状态 | 风险与依据 | 关闭条件 |
|---|---|---|---|
| R01 | 高，[V] | P 未进入当前 Related Work/References；相近 KK 构造直接影响读者判断。M §2 与参考文献表 | 加入确切版本引用及静态/临时三源结构对照；删除宽泛首创性 |
| R02 | 高，[I] | 三源覆盖被当作独立新机制，先行 SEEC/MEX 与 KK pattern 重叠 | 将机制来源归属与本实例分析贡献分开；若要更强主张，先提供共同模型的分离结果 |
| R03 | 高，[U] | Lemma 2 的联合自适应 hidden-point simulation 尚不完整 | 给出两个正式 games、查询/暴露处理及坏事件计数 |
| R04 | 高，[U] | Lemma 3 从正确 m 分布跳到 IND-CCA challenge embedding | 给出 source-specific simulator，包括全部 reveal 与 replay cases |
| R05 | 高，[V+I] | 派生 m / K / PRK 的内存泄露不在 E 域内；实际泄露可绕过 hardening | 明确 threat model 与实际状态生命周期；代码审计才能确认擦除与未复制敏感状态 |
| R06 | 中高，[V] | B 批评被误述为攻击或不可能性；或被完全忽略 | 忠实描述其设计立场、非强化构造及适用范围，并承认本文实现责任 |
| R07 | 中高，[U] | QROM secret-slice lemma 在当前辅助信息和多会话环境中的适用性 | 核对精确引理前提与编程步骤；保持底层 HQC 条件假设 |
| R08 | 中，[V] | P 有 state reveal / replay freshness，B 有 source-key Reveal；本文模型比较容易过度 | 逐查询列返回对象与 freshness 约束，不以模型名称排序强弱 |
| R09 | 中，[V+I] | 均匀但可预测 coins 被误扩展成任意坏 RNG 防护 | 保留 fresh independent sampling；若要扩大，先定义并证明新的 entropy model |
| R10 | 中，[V] | “独立三源”易误解为三套独立硬度假设 | 明确三源使用同一 HQC primitive，独立性仅在具体 hybrids 和来源资格条件下讨论 |
| R11 | 中，[V] | ablation 被解释为全局最小性 | 只声称固定当前构造的必要性，不宣称一般下界 |
| R12 | 中，[U] | PQNoise 2023 修订版未比对 | 后续取得完整修订版，确认算法/模型/证明变化；保留本次 2022 版本边界 |
| R13 | 中，[V] | KGC 签名授权被误写为传统 identity-derived public key 或 user PoP | 维持 identity-bound/KGC-assisted 语义与 escrow 说明 |

额外的实现责任 [I]：hardening 会让长期 mixing secret 进入在线 hash/XOF 路径，可能增加它的内存驻留、复制和 side-channel 接触面。B 的批评与此有关；本次没有源代码证据证明存在漏洞，也没有证据证明这些风险已被消除。正确性和低计算增量不能回答此问题。

## 7. 论文整改建议与优先顺序

本阶段仅给整改任务，不生成或修改 Abstract、Introduction、Contributions、Related Work 的替换文本。

### 优先级 A：先关闭归约与归属问题

1. 为 PQNoise 和 B 建立原文定位表；明确引用版本。把 Figure 9 KK pattern 列为最接近 prior art，而不是仅泛引“KEM-based AKE”。
2. 单独写出 Lemma 2 两个 leak branches 的游戏和 bad events；核对同时存在其它 identity/session leakage 时的条件分布。明确 Hmix 与 HQC 内部 oracles 的分离。
3. 为 K1、K2、K3 分别给出可执行 simulator。重点解释 challenge ciphertext replays、后续 reveals、其它会话确认与 SessionKeyReveal，以及如何处理不知道 challenge m 的接口限制。
4. 将“coverage accounting”和“computational hiding”分开。表格是前者，Lemma 2/3 承担后者；不能用一个解释另一个。

### 优先级 B：修正比较与边界

5. 用同一语义列出 original coins、hardened m、decapsulation key、mixing secret、KEM source key、PRK 和 final SK。逐个说明攻击者可通过什么查询获得，何时允许。
6. 对 B 明确写出：本文有意采用其所不采用的 secret-dependent hardening；覆盖差异来自该假设和泄露接口，不来自对普通 KEM 限制的无条件突破。
7. 对 P 不声称整体更强。若未来需要比较强弱，应固定共同的 session/reveal/acceptance experiment 后证明分离，而不是只比较安全性质名称。
8. 保持 FullMatch/PartialMatch、AuthFresh 的事件前缀、PFS 擦除、KGC compromise 与 conditional QROM 的限定。状态说明可以帮助一致性检查，但不能覆盖 main.pdf 中实际缺失的证明。

### 优先级 C：重新定位技术贡献

9. 贡献中心转为可审查的具体对象：HQC m-level wrapper、KGC/epoch 身份材料集成、明确确认与接受语义、该实例的条件化计算分析，以及符号/实现/网络证据。
10. 保留本实例的 exposure matrix 与 ablation，用作解释和验证；删除“基本三源机制首创”以及“首创 randomness hardening”。
11. 工程数据按论文已测事实报告。若准备回应实现风险，检查 sensitive-state lifetime、m/seed/r 的清理、共享缓冲区和重放一致处理；不能把尚未开展的代码审计写成已完成。

## 8. 尚未解决的问题和本报告能确认的范围

**可以确认**：MixEncaps 的技术家族归属；PQNoise 的直接三源先行骨架；本文真实 L/E 与派生状态边界；B 批评的性质与非强化构造范围；本文 16 行布尔覆盖关系；标准 HQC 入口的 m/salt 语义。

**不能据此确认**：本文所有计算定理已完成严格归约；本文已经被攻破；所有 hardening 都不安全；本文模型全面强于 P/B；HQC/KGC 具体集成为全领域首次；所选 SCI 目标一定可接收。

本报告没有发现可据已核查原文直接断言的 Lemma 2/3 反例，但已经确定了必须削弱的创新性表述，并列明投稿前应补齐的证明义务。合理的下一步是完成这些 simulator 和版本核查，再决定具体贡献措辞，而不是通过强化叙事绕过技术审查。
