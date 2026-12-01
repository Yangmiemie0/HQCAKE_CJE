# HQC-AKE Section 6：Lemma 2 / Lemma 3 计算安全归约审计

**审计日期：** 2026-10-09  
**主审对象：** `main.pdf`，重点为 Sections 3–6，尤其 Equations (54)–(60)、Lemmas 1–5、认证/AKE/PFS/QROM 定理。  
**审计边界：** 本报告不修改协议、正文、LaTeX 或安全模型；其任务是判断当前论证是否已经成立，并给出能够或不能够完成的归约路径。

## 0. 标记与总判定

- **[V]** 已有严格依据或本审计已完成核验。
- **[I]** 合理推导，存在可行证明路线，但论文尚未给出完整形式化证明。
- **[U]** 依据不足，当前无法确认。
- **[F]** 已确认的证明错误、模型矛盾或当前文字下不可成立的结论。

### 0.1 核心结论

1. **[I] Lemma 2 的经典 ROM 主张具有可证明路线。** 正确证明对象不是口语化的“输入里至少有一个秘密，所以输出安全”，而是：在目标安全事件的有效停止时刻以前，攻击者未查询精确点
   \[
   X^\star=\operatorname{Encode}(DST,s_{\mathrm{mix}}^\star,r_{\mathrm{mix}}^\star,ctx^\star)
   \]
   的条件下，目标随机预言机值可与一个独立均匀值耦合。需要显式定义 `BadHit_mix`、停止时刻、后续泄露导致的失效，以及自适应查询的逐查询条件分布。现有 proof sketch 没有完成这些工作。

2. **[I] Lemma 3 的 K1/K2 挑战嵌入并非原则上不可能。** HQC IND-CCA2 challenger 不提供挑战密文的内部消息 \(m^\star\)，但在 Lemma 2 已将目标 `H_mix` 点“穿孔”（puncture）、且 `BadHit_mix` 与 `Bad_mixReuse` 均未发生时，归约不需要知道或编程 \(m^\star\)：挑战密文中的内部消息本身就是所需的独立均匀消息。这个“未查询点上的延迟耦合”必须明确写出。

3. **[F] “目标内部消息具有标准 HQC 分布”本身不足以推出完整自适应多会话归约。** 还必须证明：挑战公钥嵌入、所有 reveal/Send 查询、挑战密文重放、禁止对 \(ct^\star\) 调用 Decaps、协议后续 MAC/KDF 计算，以及跨会话 key consistency 都可模拟。当前 Lemma 3 只陈述了分布相同和一个全局表，尚未给出可执行的 reduction，因此现有 proof sketch 不能作为 Lemma 3 的完整证明。

4. **[F] 当前 AKE 实验按文字定义存在 Test 后泄露漏洞。** Section 4.5 只写明“prior `SessionKeyReveal`”使 freshness 失效；`Test(π)` 只在调用时检查 fresh，未规定测试会话必须在攻击者最终输出前持续保持 fresh，也未禁止 Test 后对测试会话或接受的 engaged partner 调用 `SessionKeyReveal`。因此攻击者可以：先 `Test(π)`，再 `SessionKeyReveal(π)`，比较两者并以几乎 1 的概率判断挑战位。此问题在任何 Lemma 2/3 归约之前就使当前文字下的 AKE theorem 不成立。

5. **[I] 修复上述模型问题、补上目标点穿孔与查询模拟后，K1/K2/K3 的单挑战归约均有可行结构。** K3 最直接；K1/K2 还需要目标接收方身份公钥嵌入、KGC 签名模拟、发送方 mixing 输入隐藏，以及精确的重放一致性处理。

6. **[F] Equations (58)–(60) 的当前数值界不完整。** 至少缺少挑战 HQC 公钥与其他诚实 HQC 公钥碰撞的坏事件或相应的多用户 KEM 假设；也未明确 \(q_D\)、HQC 内部随机预言机查询数和目标选择损失怎样进入底层 HQC Theorem 6.3。Equation (56) 的 `max` 形式在自适应泄露下也尚未得到正式证明，当前应标为 **[U]**，而不是已验证界。

7. **[V] 16 行泄露矩阵只证明 Exposure Accounting。** 它能推出某个 \(HH_h\) 为真，但不能替代 Lemmas 1–4 的 Computational Hiding。Lemma 3 若未完成，One-Hidden-Contribution combiner、AKE、认证和 KCI 的计算结论都没有闭合。

8. **[I] 当前发现首先要求修改安全模型表述和补全证明，不迫使修改 MixEncaps 或三源协议结构。** 若作者要支持 `FullStateReveal`、Test 后仍允许 freshness-destroying 泄露、或由 `EphemeralKeyReveal` 返回 \(m_j,K_j,PRK\) 等派生状态，则需要重新设计模型甚至协议；在论文当前明确排除这些能力的边界内，尚未发现必须重设计协议的不可修复障碍。

---

## 1. 证明对象、协议变量和假设

### 1.1 KGC 身份密钥与长期 mixing secret

对身份–epoch 对 \((ID_i,e)\)，KGC 采样公开多样化值 \(\eta_i^e\)，并计算

\[
\xi_i^e=\operatorname{PRF}_{msk}(\operatorname{Encode}(DST_{seed},suiteID,ID_i,e,\eta_i^e)).
\]

由同一根 \(\xi_i^e\) 经域分离函数 \(F\) 得到

\[
seed_{I,i}^e=F_{\xi_i^e}(DST_{HQC}),\qquad
s_{\mathrm{mix},i}^e=F_{\xi_i^e}(DST_{mix-key}).
\]

`seed_I` 作为 HQC-2025 `seed_KEM` 进入标准 KeyGen 主体，生成 \((ek_{I,i}^e,dk_{I,i}^e)\)。长期域

\[
L_i^e\supseteq\{dk_{I,i}^e,s_{\mathrm{mix},i}^e\},
\]

若实现保留 \(\xi_i^e\) 或 \(seed_{I,i}^e\)，它们也属于同一泄露域。

- **[V] 协议实际定义：** 上述关系见 Section 5.2, Equations (22)–(29)。
- **[V] 显式假设：** root PRF 与 \(F\) 的 PRF 安全；不同 DST 的语义分离。
- **[I] 隐含证明条件：** 为把 HQC challenger 的 \(ek^\star\) 嵌入身份公钥，必须先在目标身份未泄露的分支中把 `seed_I` 与 `s_mix` 解耦为独立均匀值；并且目标身份长期状态在归约有效期内不能被要求输出。

### 1.2 MixEncaps 与标准 HQC Encaps

MixEncaps 首先计算

\[
m=H_{mix}(\operatorname{Encode}(DST_{mixj},s_{mix},r_{mix},ctx)),
\]

其中输出长度等于所选 HQC 参数集的内部消息长度。随后采样新 `salt`，执行 HQC-2025 的标准 \(H/G\) 处理、PKE Encrypt 和标准密文编码。接收方始终调用未修改的标准 HQC Decaps，包括重加密检查和 implicit rejection。

标准 HQC Encaps 则独立均匀采样

\[
m\leftarrow\{0,1\}^{|k|},\qquad salt\leftarrow\{0,1\}^{128}.
\]

- **[V] 唯一算法差异是内部 \(m\) 的生成方式。** 这可由论文 Section 5.3 与 [HQC 2025 官方规范](https://pqc-hqc.org/doc/hqc_specifications_2025_08_22.pdf) 的 Encaps 算法逐行核对。
- **[F] “Decaps 未改动”不等于“MixEncaps 自动继承 IND-CCA2”。** 标准 IND-CCA2 challenge 的密文由 challenger 内部的未知 \(m^\star\) 生成；协议还公开一个可查询的 `H_mix`，需要额外证明该未知 \(m^\star\) 可与目标 `H_mix` 点耦合。

### 1.3 三个贡献与泄露查询

\[
K_1=K^I_{AB},\qquad K_2=K^I_{BA},\qquad K_3=K^E_{BA}.
\]

- \(K_1\)：A 以 \((s_{mix,A},r_{mix,A},ctx_1)\) 对 B 的身份 HQC 公钥执行 MixEncaps。
- \(K_2\)：B 以 \((s_{mix,B},r_{mix,B},ctx_2)\) 对 A 的身份 HQC 公钥执行 MixEncaps。
- \(K_3\)：B 对 A 的会话临时 HQC 公钥执行标准 HQC Encaps。

查询接口：

| 查询 | 返回内容 | 审计结论 |
|---|---|---|
| `IdentityKeyReveal(ID,e)` | 完整 \(L_i^e\)，含身份 HQC 解封装密钥和 `s_mix`；保留的 root/seed 也在此域 | **[V]** |
| `EphemeralKeyReveal(π)` | 原始会话随机性：`r_mix`、临时 HQC KeyGen 随机性、该实例发起的 Encaps 随机性及其他会话币 | **[V]** |
| 同一查询不返回 | \(m_j,K_j,PRK,K_{cfm,*},SK\) 等派生值 | **[V]**；这是证明可行的关键模型边界 |
| `SessionKeyReveal(π)` | 已接受实例的 \(SK_\pi\) | **[V]** |
| `FullStateReveal(π)` | 主实验明确排除 | **[V]**；因此不能声称抵抗一般 session-state leakage |

由此得到论文的充分暴露关系：

\[
\begin{aligned}
\operatorname{Exp}(K_1)&=L_B\lor(L_A\land E_A),\\
\operatorname{Exp}(K_2)&=L_A\lor(L_B\land E_B),\\
\operatorname{Exp}(K_3)&=E_A\lor E_B.
\end{aligned}
\]

### 1.4 Partnership 与 freshness

- **FullMatch [V]：** 双方身份、角色、epoch、验证后的身份描述符互相匹配；M1/M2/M3 具有对应的诚实发送/接收关系；双方使用同一 T0 并完成相应确认语义。
- **PartialMatch [V]：** 相同身份/角色/epoch/描述符；B 收到 A 的 M1，A 收到 B 针对此 M1 生成的 M2；双方形成相同 T0；不要求 B 收到 M3 或接受。
- **EngagedPartner [V]：** `FullMatch OR PartialMatch`。
- **Engaged freshness [V]：** 排除 CorruptKGC、测试实例或已接受 engaged partner 的 SessionKeyReveal，并要求
  \[
  \neg(L_A\land E_A)\land\neg(L_B\land E_B).
  \]
- **No-engaged prefix freshness [V]：** A 接受前保护 K1：\(\neg L_B\land\neg(L_A\land E_A)\)；B 接受前保护 K2：\(\neg L_A\land\neg(L_B\land E_B)\)。认证证明声称在首个 freshness-qualified bad acceptance 处停止。
- **Persistent AKE freshness [F]：** 论文没有明确要求 freshness 一直保持到攻击者输出。只在 Test 调用时检查 fresh、并只排除 “prior” SessionKeyReveal，不足以定义安全 AKE 实验。

### 1.5 明示假设与证明中隐含需要的条件

| 类别 | 论文明示内容 | 审计状态 |
|---|---|---|
| HQC | 精确 HQC-2025 KEM 的 classical-ROM IND-CCA2；正确性失败率 \(\delta_{HQC}\) | **[V]** 官方规范 Theorem 6.3 给出依赖 \(q_{RO},q_D,\delta\) 的界 |
| 随机预言机 | `H_mix`, `H_comb`, `H_tr` 相互域分离，并与 HQC 内部 H/G/J/XOF 分离 | **[V]** |
| 身份派生 | root PRF 与 F 的 PRF 安全 | **[V]** |
| 认证与派生 | KGC 签名 EUF-CMA、KMAC PRF、HKDF.Expand multi-query PRF | **[V]** |
| 编码 | `Encode` 规范、类型化、长度分隔、单射 | **[V]** |
| 目标持续有效 | Test 后 freshness-destroying 查询导致实验失效或被禁止 | **[F]** 当前未定义，归约必需 |
| HQC key collision | 挑战公钥不与可泄露的其他诚实 HQC 公钥发生危险碰撞，或采用多用户自适应腐化 KEM 假设 | **[U]** 当前未定义、无界 |
| 状态机 | 每个本地实例只在协议规定状态处理一次对应输入；挑战临时公钥的解封装次数受控 | **[I]** 协议叙述支持，但安全实验未算法化 |
| RO 接口共享 | HQC IND-CCA2 reduction 可访问与攻击者一致的 HQC 内部 ROM 接口 | **[I]** `Adv^{IND-CCA2,ROM}` 暗含，但未写出模拟接口 |

### 1.6 Lemmas 1–5 的依赖图

```text
Lemma 1: target identity seed / s_mix pseudorandomness
   ├── Lemma 2 的“L 未泄露”分支
   └── Lemma 3 的目标身份 HQC 公钥嵌入（K1 recipient B / K2 recipient A）

Lemma 2: 目标 MixEncaps 内部 m 的隐藏点替换
   └── Lemma 3 的 K1 / K2 标准 HQC challenge 分布

Lemma 3: 至少一个 K_h 可替换为独立均匀 KEM key
   └── Lemma 4: H_comb 的 one-hidden-contribution 替换
          └── HKDF PRF → SK / confirmation keys

Lemma 5: Freshness ⇒ HH1 ∨ HH2 ∨ HH3
   └── 只选择使用哪条 Lemma 1–4 计算链；自身不提供不可区分性
```

---

## 2. Lemma 2：正式游戏审计

### 2.1 准确证明目标

固定一个诚实发送方 U 的目标 MixEncaps 调用、目标上下文和目标安全停止时刻 \(\tau\)。令

\[
X^\star=\operatorname{Encode}(DST,s_U,r_U,ctx^\star).
\]

应证明的是攻击者在以下两个实验之间的视图区分优势可忽略：

- **Real：** 目标调用使用 \(m^\star=H_{mix}(X^\star)\)，随机预言机对所有查询保持全局一致。
- **Punctured-Ideal：** 目标调用使用独立均匀 \(\widetilde m\)，而攻击者对所有 \(x\neq X^\star\) 的 `H_mix` 查询与 Real 相同；若查询 \(X^\star\)，置 `BadHit_mix` 并停止/回退到 Real。

这个目标比“m 是均匀的”更强：它要求在公开 pk、salt、ct、协议标签、其他会话和允许的泄露存在时，仍能把目标输出从其精确 `H_mix` 输入上解耦。

### 2.2 可执行 Game Hops

| Game | 定义与模拟 | 依据 | 损失/状态 |
|---|---|---|---|
| G2.0 Real | 完整真实协议与真实随机预言机 | 定义 | **[V]** |
| G2.1 Target selection | 预先猜测目标角色、实例、源和必要身份 epoch；猜错则中止 | 单挑战归约标准技术 | **[I]**；损失必须由 \(\Lambda_{d,h}\) 明确承担 |
| G2.2 Identity branch | 若直到相关停止时刻 \(L_U\) 未泄露，使用 Lemma 1 将目标 `seed_I,s_mix` 解耦；其他身份及其他会话正常模拟 | PRF root/F | **[I]**；需写出后续 reveal 的停止规则 |
| G2.3 BadHit monitor | 对每个自适应 `H_mix(x)` 查询，检测 \(x=X^\star\)。除目标点外正常 lazy sampling | 随机预言机延迟采样 | **[I]** |
| G2.4 Puncture | 在未发生 BadHit 时，目标调用直接使用独立 \(\widetilde m\)，不需要向攻击者的 RO 表写入目标点 | 未查询点上的 RO 值均匀独立 | **[I]**；这是 Lemma 3 所需的接口 |
| G2.5 Ideal | 以 \(\widetilde m\) 生成后续 HQC 路径；所有其他行为保持一致 | identical-until-bad | **[I]** |

### 2.3 分支一：长期秘密未泄露、临时随机性可泄露

在 \(L_U\) 未于停止时刻前泄露时，Lemma 1 允许把 \(s_U\) 视为独立均匀 \(\ell_s\)-bit 值。即使 `EphemeralKeyReveal` 返回 \(r_U\)，在首次精确查询以前，攻击者视图中关于 \(s_U\) 的条件分布仍为均匀：

\[
\Pr[BadHit_{mix,S}]\le \epsilon_{ID,U}+q_{mix}2^{-\ell_s}.
\]

- **[V] 公开 HQC pk、salt、ct 只在候选 \(X\) 已经被查询并得到候选 m 后提供验证。** 攻击者可用公开 salt 重新计算 \(\theta\) 和 ciphertext 检查候选，但仍必须先猜中精确 `s_mix`。
- **[I] 同一 `s_mix` 跨会话复用不自动增加为 \(Q_{mix}q_{mix}/2^{\ell_s}\)。** 对固定目标点，每个查询只包含一个候选 s；在首次命中任何相关隐藏点前，不同 ctx/r 下的 RO 输出向量与 s 独立。若证明要同时保护“任一目标调用”而不是已选目标，则目标选择或 union bound 必须另计。
- **[I] Lemma 1 必须与停止时刻绑定。** 若归约在完整 AKE 实验结束前必须回答目标 \(L_U\) 的泄露，而该泄露仍被算作有效攻击，则不能继续使用该分支。

### 2.4 分支二：长期秘密已泄露、临时随机性隐藏

当 \(s_U\) 已知但目标 \(E_U\) 未泄露时，\(r_U\leftarrow\{0,1\}^{\lambda}\) 仍为独立均匀值：

\[
\Pr[BadHit_{mix,R}]\le q_{mix}2^{-\lambda}.
\]

- **[V]** 该分支不需要重随机化已泄露的 `s_mix`。
- **[I]** 必须保证目标 `r_mix` 没有通过别的接口、派生状态或实现状态泄露；这正是论文排除 `FullStateReveal` 并规定 E 只返回原始会话随机性的原因。
- **[F]** 若 Test 后允许再调用目标 `EphemeralKeyReveal`，而长期秘密已在 Test 前泄露，则攻击者得到完整 \(X^\star\)，查询 `H_mix` 并重算目标贡献；因此 persistent freshness 不是文字细节，而是计算证明必要条件。

### 2.5 自适应泄露、后续泄露与停止时刻

应分别定义两类停止规则：

1. **认证：** 在首个 `Badauth,*` 发生的时刻立即停止实验并输出该事件。之后的 peer-key reveal 不再需要模拟。论文已有这一证明意图，但 Lemma 2 没把它写入游戏。
2. **AKE：** 测试实例必须在攻击者最终输出时仍满足 freshness；一旦后续查询使其不 fresh，实验应返回 0/中止，或者相关查询应被禁止。

如果没有这两个规则，归约可能在挑战后被迫同时输出 \(s_U\) 和 \(r_U\)，此时既无法隐藏目标点，也无法回答与未知 \(m^\star\) 一致的 RO 查询。

### 2.6 Bad Events 与当前优势界

建议至少分开以下事件：

- `BadHit_mix`: 攻击者查询精确 \(X^\star\)。
- `BadBoth`: 在有效停止时刻前同时获得 \(L_U,E_U\)；对 fresh target 应使实验无效，而不是当作可忽略事件。
- `Bad_mixReuse`: 另一个诚实 MixEncaps 内部调用使用相同完整 \(X^\star\)；它主要阻碍 Lemma 3 的未知消息挑战模拟。
- `Bad_rootColl`: 目标 root 与其他身份 root 的碰撞。
- `Bad_HQCKeyColl`: 挑战 HQC 公钥与另一可泄露诚实公钥/密钥对发生危险碰撞。

**对 Equation (56) 的结论：**

\[
\epsilon_{Mix,U}^{ROM}=\max\{\epsilon_{ID,U}+q_{mix}2^{-\ell_s},q_{mix}2^{-\lambda}\}
\]

目前为 **[U]**。对预先固定、互斥且在停止时刻不改变的两类分支，`max` 可以作为统一上界；但论文没有证明在自适应 reveal 下如何进行事件分区、如何保持两游戏中分支概率一致、以及 selector 是否还需猜测分支。安全的暂定写法应使用显式事件分解或更保守的加法界，直到给出完整 adaptive partition proof。

---

## 3. Lemma 3：K1/K2/K3 挑战嵌入

### 3.1 关键问题：不知道 \(m^\star\) 是否致命

标准 HQC IND-CCA2 challenger 给归约：

\[
ek^\star,\quad (ct^\star,K_b^\star),\quad
\mathcal O_{Decaps}(ct)\ \text{for }ct\neq ct^\star,
\]

其中 \(b=0\) 时 \(K_b^\star\) 是挑战封装真实密钥，\(b=1\) 时是独立均匀密钥。它不提供挑战内部 \(m^\star\)。

**[I] 可行解法：** 在 G2.4 之后，目标 `H_mix` 点没有被攻击者查询，目标调用只需要一个独立均匀 HQC message。归约把 challenger 生成 `ct*` 时使用的未知、均匀 \(m^\star\) 解释为该目标消息；它无需知道 \(m^\star\)，也无需把 `H_mix(X*)` 编程成该值。若攻击者查询 \(X^\star\)，归约中止并由 `BadHit_mix` 计费；若另一诚实调用需要相同 \(X^\star\)，由 `Bad_mixReuse` 计费。

因此，**正确的结论不是“消息分布正确，所以自动继承 IND-CCA2”**，而是：

> 消息分布正确 + 目标点未查询 + 无相同输入的第二次诚实调用 + 所有挑战公钥/密文查询可模拟，才允许标准 HQC challenge embedding。

### 3.2 共同 reduction 接口

对每个源 \(h\in\{1,2,3\}\)，构造 \(\mathcal B_h\)：

1. **输入：** HQC IND-CCA2 的 \(ek^\star\)、挑战对 \((ct^\star,K_b^\star)\)、除 \(ct^\star\) 外的 Decaps oracle，以及与 challenger 一致的 HQC 内部 ROM 接口。
2. **目标：** 用协议攻击者对“真实 \(K_h\)”与“独立均匀 \(K_h\)”游戏的区分，猜测 HQC challenge bit。
3. **状态：** 保存所有诚实密钥、会话状态、RO 表、KGC 签名状态，以及全局 `KEMTable[(ek,ct)] = K`。
4. **挑战项：** 对挑战源写入
   \[
   KEMTable[(ek^\star,ct^\star)]=K_b^\star.
   \]
   所有本地会话、partner 和后续 replay 都使用同一值。
5. **禁止接口：** 不向 Decaps oracle 查询 \(ct^\star\)；若协议需要解封装该密文，直接读表中 \(K_b^\star\)。

### 3.3 K1 reduction

目标贡献：

\[
(K_1,ct^I_{AB})\leftarrow MixEncaps(ek^I_B,s_{mix,A},r_{mix,A},ctx_1).
\]

**嵌入：**

- 把 \(ek^\star\) 设为目标 B 的身份 HQC 公钥 \(ek^I_B\)。
- 在 Lemma 1 的目标接收方身份 hybrid 后，B 的 `seed_I` 分支与 `s_mix,B` 分支独立；归约可为 B 采样 `s_mix,B`，并由自己持有的 KGC 签名密钥签署包含 \(ek^\star\) 的 IPM，无需知道挑战 `seed_I` 或 \(dk_B^I\)。
- 把挑战 \(ct^\star,K_b^\star\) 作为目标 A 调用的 \(ct^I_{AB},K_1\)。

**允许/禁止的泄露：**

- `IdentityKeyReveal(B)`：由 \(HH_1\) 的 \(\neg L_B\) 禁止；否则 reduction 无法输出挑战 \(dk_B^I\)。
- `IdentityKeyReveal(A)`：可允许，但此时 freshness 必须保持 \(E_A\) 隐藏；归约知道 A 的长期状态。
- `EphemeralKeyReveal(A)`：可允许于 \(L_A\) 隐藏分支，返回已采样的 \(r_{mix,A}\) 及论文定义的原始随机性；它不返回 \(m_1\) 或 \(K_1\)。
- `EphemeralKeyReveal(B)`：可按模型正常回答；K1 接收方的解封装密钥属于 \(L_B\)，不属于 \(E_B\)。

**状态：** **[I] reduction 可构造**；当前论文未给出上述接口级模拟。

### 3.4 K2 reduction

目标贡献：

\[
(K_2,ct^I_{BA})\leftarrow MixEncaps(ek^I_A,s_{mix,B},r_{mix,B},ctx_2).
\]

完全对称地：

- 嵌入 \(ek^\star=ek^I_A\)；目标接收方 A 必须满足 \(\neg L_A\)。
- 目标发送方 B 满足 \(\neg(L_B\land E_B)\)。
- `IdentityKeyReveal(A)` 禁止；B 的长期或临时域可单独泄露，但不能同时泄露。
- `ctx_2` 包含先前的 \(ct^I_{AB}\)，但不包含它要生成的 \(m_2\) 或 \(ct^I_{BA}\)，因此没有同组件循环依赖。

**状态：** **[I] reduction 可构造**；与 K1 一样依赖 punctured `H_mix` 和无重复目标输入。

### 3.5 K3 reduction

目标贡献：

\[
(K_3,ct^E_{BA})\leftarrow HQC.Encaps(ek^E_A).
\]

- 嵌入 \(ek^\star=ek_A^E\)，把 \(ct^\star,K_b^\star\) 作为 B 的标准 Encaps 输出。
- \(HH_3=\neg E_A\land\neg E_B\) 保证 reduction 不需要输出挑战临时 KeyGen 随机性/私钥，也不需要输出产生挑战封装的 sender coins。
- A 的身份长期状态可以泄露，因为归约独立生成并知道它。
- 不涉及 `H_mix`、Lemma 1 或 `Bad_mixReuse`。

**[V/I] 这是三者中最标准的归约。** 在补齐目标选择、query simulation、key-collision 事件和 persistent freshness 后，标准 HQC IND-CCA2 足以承担核心替换；现有一行 proof sketch 仍不足以算作形式证明。

### 3.6 查询模拟表

| 查询/事件 | reduction 的响应 | 失败条件 |
|---|---|---|
| `H_mix(x)` | 若 \(x\neq X^\star\)，按全局 RO 表回答；若相等，置 `BadHit_mix` 并中止 | Lemma 2 的 hidden-point 损失 |
| HQC 内部 H/G/J/XOF | 转发/共享 challenger 所属 ROM；其他协议层 RO 独立模拟 | 必须明确 challenger 接口 |
| `Send` 触发目标封装 | 插入 \((ct^\star,K_b^\star)\) | 目标/角色/源猜测错误则中止 |
| `Send` 触发其他诚实封装 | 归约知道 pk、m/coins，可执行公开 Encaps/PKE 算法 | 若需要同一 \(X^\star\) 的第二个 MixEncaps，置 `Bad_mixReuse` |
| 挑战 pk 下解封装 \(ct\neq ct^\star\) | 调用 IND-CCA2 Decaps oracle | 受 \(q_D\) 约束 |
| 挑战 pk 下解封装 \(ct=ct^\star\) | 不调用 oracle；返回 `KEMTable` 中的 \(K_b^\star\) | 若真实 KEM correctness 失败，计 \(\delta_{HQC}\) |
| 其他 pk 下解封装 | 使用已知 dk 本地执行 | 无 |
| 挑战 ct 重放 | 对所有会话使用相同 \(K_b^\star\)，再按各自 T0/c_i 计算 combiner/KDF/tags | 全局表必须按 `(ek,ct)`，并排除危险 key collision |
| `IdentityKeyReveal` | 非挑战接收密钥正常返回；挑战接收密钥的 reveal 使相应 HH 失效并中止 | K1: B；K2: A |
| `EphemeralKeyReveal` | 返回已采样的原始 coins；K3 的 A/B 目标 ephemeral reveal 使 HH3 失效 | 不得返回派生 m/K/PRK |
| `SessionKeyReveal` | reduction 已知所有贡献；包含挑战源的会话用 \(K_b^\star\) 继续计算并返回 SK | 测试实例/受保护 engaged partner 的 reveal 必须使实验无效 |
| `Test` | 用已模拟会话的 SK 或最终 KDF hybrid 值响应 | 测试会话必须持续 fresh |

### 3.7 Replay consistency

**[V] 使用 `KEMTable[(ek,ct)]` 是必要方向，但不是完整证明。** 对挑战密文：

- 相同 \((ek^\star,ct^\star)\) 在任何后续会话中必须产生同一 \(K_b^\star\)。
- 不得向 Decaps oracle提交 \(ct^\star\)，包括重放时。
- 不同会话即使共享一个 KEM source，也会因 \(c_i,T_0,th\) 不同而进入不同 combiner/KDF 输入；`SessionKeyReveal` 只暴露最终 SK，并不直接暴露挑战 KEM key。
- 若模型允许 `FullStateReveal` 返回 KEM source，则挑战密文重放会直接泄露 \(K_b^\star\)；论文已明确排除该接口。

### 3.8 当前 bounds 的缺失项

在修复后的目标特定归约中，合理的界形状为

\[
\begin{aligned}
\Delta_{K_1}&\le \epsilon_{ID,B}+\epsilon_{Mix,A}
+\Pr[Bad_{mixReuse}]+\Pr[Bad_{HQCKeyColl}]\\
&\quad+Adv^{IND\text{-}CCA2,ROM}_{HQC}(q_D,q_{RO})+\delta_{HQC},\\
\Delta_{K_2}&\le \epsilon_{ID,A}+\epsilon_{Mix,B}
+\Pr[Bad_{mixReuse}]+\Pr[Bad_{HQCKeyColl}]\\
&\quad+Adv^{IND\text{-}CCA2,ROM}_{HQC}(q_D,q_{RO})+\delta_{HQC},\\
\Delta_{K_3}&\le \Pr[Bad_{HQCKeyColl}]
+Adv^{IND\text{-}CCA2,ROM}_{HQC}(q_D,q_{RO})+\delta_{HQC}.
\end{aligned}
\]

然后再由 selector 乘以目标身份/会话猜测损失。论文的 \(\Lambda_{d,h}\) 数量级看起来是保守的，但目前没有 reduction 将每个因子与一个具体猜测对应起来，因此为 **[I]**。

`Bad_HQCKeyColl` 不能仅由 identity root collision 自动覆盖：挑战身份公钥还可能与另一身份或临时 HQC 公钥碰撞。可选择：

1. 明确假设/证明 HQC KeyGen 的公钥碰撞概率界；
2. 全局中止并加入碰撞项；或
3. 直接采用支持多用户、适应性腐化的 KEM 安全接口。

---

## 4. 先行证明技术能否直接套用

### 4.1 NAXOS 与 session-state 批评

[NAXOS 原论文](https://eprint.iacr.org/2006/073) 把长期秘密与会话随机性一起输入随机预言机，证明在 eCK 风格的 `EphemeralKeyReveal` 下仍有安全性。它提供的是“隐藏输入点 + 目标会话猜测 + RO 查询提取”的先例，不是 HQC chosen-message wrapper 的现成定理。

[Cremers 对 NAXOS 的分析](https://eprint.iacr.org/2008/376) 证明 `SessionStateReveal` 严格强于只返回原始随机性的 `EphemeralKeyReveal`，并给出允许 session-state reveal 时对 NAXOS 的攻击。

- **[V] 对本文的影响：** 该批评不直接推翻论文当前 E-query 边界，因为论文明确不由 E 返回 \(m_j,K_j,PRK\)，并排除 `FullStateReveal`。
- **[V] 表述边界：** 不能把 Lemma 2/3 宣称为一般 session-state leakage resilience；若扩大查询接口，现有证明失效。

### 4.2 PQNoise

[PQNoise 原论文](https://eprint.iacr.org/2022/539) 的可直接核查组件为：

- Definition 14：SEEC 语法 `GenKey`, `GenRand(sk,r)`。
- Definition 15 与 Experiment 5：挑战输出在“长期 key 与目标 coins 不同时泄露”的条件下应与均匀随机不可区分；允许多次普通查询、key reveal 与 coins reveal。
- Algorithm 3 / Theorem 12：PRP-SEEC 具体实例及其安全界。
- Theorems 2、4：两方向真实性；Theorems 6、8、10：不同阶段的机密性。
- Appendix A 的 Game 4 → Game 5：先用 SEEC 把目标 KEM 随机性替换为真随机，再嵌入 IND-CCA challenge；对挑战 ciphertext 的后续重放使用同一 KEM key，随后继续处理 hash-object/replay 泄露。

**适用性判断：**

- **[V]** PQNoise 提供了“randomness hardening hybrid 必须先于 KEM challenge hybrid”的明确先例。
- **[V]** 它还明确处理了目标身份/会话猜测、Decaps oracle 次数和 replay 中复用同一 key；这些正是当前 Lemma 3 缺少的部分。
- **[F] 不能直接引用 PQNoise 定理证明本文。** PQNoise 的 SEEC 输出被当作概率算法的完整随机性接口；MixEncaps 只改写 HQC 内部消息 m，而 salt 仍独立采样，且 `ctx`、KGC 相关身份派生、三源 combiner、PartialMatch 和本文 reveal 语义均不同。
- **[I]** MixEncaps 可被证明为“context-bound、target-specific ROM-SEEC 类实例”，但需单独给出定义和组合定理；Definition 15 不能仅凭构造相似直接套用。

### 4.3 ePrint 2026/1992

[Dowling–Wimalasiri 2026/1992](https://eprint.iacr.org/2026/1992) 的 KEM 分析中，Theorem 2（TTE.KEX Security）针对 Definition 4 的 clean predicate，把三个 KEM key 分情况替换；其证明：

- 显式猜测测试与 partner 会话，产生 \(n_P^2n_S^2\) 损失；
- 显式排除诚实 KEM key collision；
- 对 ephemeral KEM key 使用 IND-1CCA challenge；
- 对 static recipient key 下的源使用 IND-CCA，所有 \(ct\neq ct^\star\) 的解封装转发给 oracle。

**[V] 可借鉴：** target/partner guessing、key-collision bad event、static-key Decaps oracle 模拟、ephemeral 单次解封装接口。

**[F] 不可直接套用：** 该定理分析的是标准 KEM 随机性与其 clean predicate，没有 `H_mix(s_mix,r_mix,ctx)` 关系，也没有允许 sender coins 泄露后仍依赖 sender long-term mixing secret 的分支。它不能替代 Lemma 2。

### 4.4 更接近的 KEM-AKE replay 技术

[Brendel et al., ePrint 2021/769](https://eprint.iacr.org/2021/769) 的 Theorem 5 附录证明中，Game C.3 先把 tPRF 产生的 encapsulation randomness 换成独立随机值；Game C.4 随后把挑战 pk、ct、key 嵌入半静态 KEM，并明确规定：

- 对 \(c\neq c^\star\) 调用 Decaps oracle；
- 对 partner 和所有接收同一挑战 ciphertext 的会话使用相同挑战 key；
- 依赖 clean predicate 保证挑战 secret key 不会被要求输出。

**[V]** 这是本文 K1/K2 修复归约最接近的模板。  
**[F]** 仍不能直接引用为本文定理，因为其 tPRF 安全接口、会话结构、签名/partner 定义和 KDF 安全条件与本文不同。

### 4.5 FSXY KEM-AKE

[Fujioka–Suzuki–Xagawa–Yoneyama](https://eprint.iacr.org/2012/211) 的 Theorem 1 给出基于 CCA-secure KEM 的 CK+ generic AKE；Theorem 2 扩展到 id-CK+。其 proof 分事件猜测 test/matching session，并对 SessionStateReveal、Corrupt、Test 分别模拟。

- **[V]** 该工作证明“CCA KEM 可作为强 AKE 的底层源”，并提供多会话事件分解方法。
- **[F]** 其 generic construction、KEM key schedule 和 freshness 与本文三源 MixEncaps 不同；不能从 “KEM 是 IND-CCA” 直接推出本文 Lemma 3。

---

## 5. 对后续定理的影响

| 后续结论 | 对 Lemma 2/3 的依赖 | 当前判定 |
|---|---|---|
| One-Hidden-Contribution Combiner | Lemma 4 只有在某个 \(K_h\) 已被严格替换为独立均匀值后才能应用 | **[I]** Lemma 4 自身思路正确；前提尚未由现稿 Lemma 3 建立 |
| Session-Key Indistinguishability | Lemma 5 选源 → Lemma 3 隐藏源 → Lemma 4 → HKDF | **[F]** 当前 AKE 模型有 Test 后 reveal 攻击；修复模型后仍依赖补全 Lemma 3 |
| Bidirectional Injective Origin Authentication | engaged 分支依赖任一隐藏源；no-engaged 分支依赖 K1/K2 在首个 bad accept 前隐藏 | **[I]** first-bad stopping 可避免接受后的 reveal；但必须把停止规则接入 Lemma 2/3 games |
| KCI Resistance | 作为方向性认证 corollary，依赖相应 K1/K2/K3 source reduction | **[I]** 不是由泄露矩阵单独推出 |
| Secure-Erasure Forward Secrecy | 长期 \(L_A+L_B\) 后只依赖 K3、Lemma 4、KDF | **[I/V]** 不依赖 Lemma 2；K3 标准归约最稳健，但仍需完整挑战模拟与 key-collision/selector 项 |
| Conditional QROM Extension | 量子 hidden-slice bound + 精确 HQC-2025 QROM IND-CCA2 bottom assumption | **[U]** 论文明确承认 HQC bottom assumption 未由已发布规范给出；此外 ciphertext 作为与 RO 输出相关的量子辅助信息是否满足所引 hidden-slice lemma 的精确条件尚未验证 |

### Exposure Accounting 与 Computational Hiding

- **[V] Exposure Accounting：** Equations (5)–(12) 和 Table 3 是布尔覆盖证明；它只说明每个 fresh pattern 至少有一个“按定义未充分暴露”的候选源。
- **[I] Computational Hiding：** 必须为被选源给出一个可执行的 reduction，证明攻击者视图在所有允许查询下仍无法区分真实源与均匀源。
- **[F]** 从 `Fresh ⇒ HH1 ∨ HH2 ∨ HH3` 直接跳到 session key pseudorandom 是循环论证；若 Lemma 3 未完成，Lemma 4 的“suppose preceding hybrid has replaced...”前提没有来源。

---

## 6. 已确认成立的步骤

1. **[V]** MixEncaps 在 `H_mix` 目标点未查询时，其目标消息边际分布与标准 HQC 的均匀消息分布一致；ctx 含公开 pk/nonce/ciphertext 不改变随机预言机输出的均匀性。
2. **[V]** HQC challenge ciphertext 自带公开 salt，且标准 Encaps 的 \(m,salt\) 独立均匀；因此在 punctured hybrid 中它与目标 MixEncaps 的理想分布匹配。
3. **[V]** `Bad_mixReuse` 的界
   \[
   (Q_{mix}-1)2^{-\lambda}
   \]
   是保守有效的目标特定界：完整输入相同至少要求另一诚实调用的 \(r_{mix}\) 等于目标值。
4. **[V]** `(ek,ct)→K` replay table 是挑战密文一致性所必需的；PQNoise 与后续 KEM-AKE 证明采用同类处理。
5. **[V]** K1/K2 的 eligibility 同时提供了标准 CCA embedding 所需的“接收方 decapsulation key 未泄露”和 MixEncaps 所需的“发送方 s/r 未同时泄露”。
6. **[V]** K3 的 \(HH_3=\neg E_A\land\neg E_B\) 正好排除挑战临时 secret key 与挑战 Encaps coins 的泄露。
7. **[V]** PFS 的主隐藏源 K3 不依赖 randomness hardening；长期身份状态事后泄露不向 reduction 索取已擦除的临时解封装密钥或 sender coins。

---

## 7. 尚未完成的证明义务与风险清单

### 阻断级

1. **[F] AKE Test 后 reveal。** 按现定义存在直接区分攻击；必须先修复实验，AKE theorem 才有可证明对象。
2. **[F] Lemma 3 当前 proof sketch 不是 reduction。** 未写出未知 \(m^\star\) 下的 `H_mix` 处理、Decaps oracle 限制、reveal/Send 模拟和挑战重放。
3. **[F] 当前 Equations (58)–(60) 缺少 HQC key-collision/multi-user 条件。** 单用户 IND-CCA2 不自动覆盖挑战 pk 与其他可腐化 key 的碰撞。

### 重大但可补

4. **[U] Equation (56) 的 `max` 界。** 需正式 adaptive partition 或改用保守界。
5. **[I] selector 因子。** Equation (71) 需要逐个说明猜测对象、成功概率及为何 KDF/KMAC 无额外猜测。
6. **[I] HQC ROM 接口。** 需要把 HQC Theorem 6.3 的 \(q_{RO},q_D\) 明确映射到协议模拟，并保证协议层 RO 与 HQC 内部 RO 的域分离。
7. **[I] correctness loss。** 使用挑战 key 模拟接收方对 \(ct^\star\) 的 Decaps 只在 KEM correctness 成功时一致；应说明同一密文多次重放为何只需一次 \(\delta_{HQC}\)，或按实际调用数给 union bound。
8. **[I] 状态机。** 应算法化说明一个实例对重复/乱序 `Send` 的处理；否则 ephemeral challenge pk 下允许多少次 Decaps 不明确。
9. **[I] 后续泄露。** 认证用首坏事件停止；AKE 用 persistent freshness；PFS 用擦除时刻。三者不能共用一个未注明时间的 Lemma 2 条件。

### 结论边界

10. **[V]** NAXOS session-state 批评不否定当前窄 E-query 模型，但禁止扩大泄露声称。
11. **[U]** Conditional QROM extension 不能在 classical reduction 尚未补全时独立成立；Saito–Xagawa–Yamakawa hidden-slice lemma 对当前 correlated auxiliary ciphertext 的精确适用条件仍需单独验证。

---

## 8. 整改建议：改什么，不改什么

### 8.1 必须修改安全模型表述

1. **[F]** 明确 AKE challenge session 必须在攻击者输出时仍 fresh；或规定 Test 后任何使测试会话不 fresh 的查询导致实验返回 0。至少覆盖测试实例、已接受 engaged partner、\(L_i\land E_i\) 和 CorruptKGC。
2. **[I]** 把认证实验定义为在第一个 freshness-qualified bad acceptance 立即停止，避免事后 reveal 造成无法模拟的完整视图。

### 8.2 必须补全证明

1. 为 Lemma 2 定义 `BadHit_mix`、目标点穿孔游戏、两类停止时刻和自适应 RO 查询概率。
2. 为 Lemma 3 分别写出 \(\mathcal B_1,\mathcal B_2,\mathcal B_3\)，包含本报告第 3.6 节的每个查询接口。
3. 加入 `Bad_HQCKeyColl` 或改用明确的 multi-user/adaptive-corruption KEM 安全假设。
4. 把 \(q_D,q_{RO}\)、target/partner/source guessing 和 \(\delta_{HQC}\) 显式带入最终界。
5. 说明挑战 \(m^\star\) 未知时，归约通过 punctured RO 而不是通过“编程为未知值”完成耦合。

### 8.3 暂不需要修改协议结构

- **[I]** 在当前 narrow reveal model、域分离 ROM 和精确 HQC-2025 IND-CCA2 假设下，没有发现迫使修改三消息流程、三源位置或 MixEncaps 算法的不可修复障碍。
- **[I]** 可以只补模型与证明，而不把 MixEncaps 改成新的 KEM；但把它形式化为一个 context-bound hardened-encapsulation primitive 会显著减少主 AKE proof 的复杂度。

### 8.4 何时必须修改协议或底层假设

- 若要支持 `FullStateReveal` 或让 E-query 返回 \(m,K,PRK\)：需重新设计状态/擦除策略或协议，现有 NAXOS-style 论证不够。
- 若无法证明挑战 pk 的多用户模拟：需采用 multi-user IND-CCA2 假设或增加 key-uniqueness/robustness 条件。
- 若要保留端到端 QROM 定理：需为精确 HQC-2025 提供所需 QROM IND-CCA2 假设，并证明量子 hidden-slice 与 ciphertext 辅助信息的组合条件。

---

## 9. 最终审计意见

**当前状态不是“Lemma 2/3 已被否证”，而是：Lemma 2 有可形式化的 ROM 隐藏点证明；Lemma 3 在一个明确的 punctured hybrid 中有可构造的 K1/K2/K3 challenge embedding；但论文现有 proof sketch 尚未完成这些归约。**

对投稿级严格性而言，必须把以下两点视为阻断项：

1. AKE 实验的 Test 后 freshness 漏洞是当前文字下的真实模型错误；
2. Lemma 3 不能用“消息分布正确 + Decaps 不变”代替完整的自适应多会话 IND-CCA2 模拟。

修复 persistent freshness、加入 punctured `H_mix` 游戏、逐项模拟查询并补上 key-collision/selector/query-budget 后，现有协议结构看起来仍有机会支持所需的经典 ROM 结论。认证、KCI 和 AKE 必须等待该证明闭合；PFS 主要依赖 K3，受 Lemma 2 缺口影响较小，但仍需补全标准 KEM challenge embedding 的多会话细节。Conditional QROM extension 在这些经典问题解决前应继续保持“条件性、未完成验证”的表述。

