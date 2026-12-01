# HQC Section 4 Persistent Freshness Audit

**日期：** 2026-10-09  
**范围：** 仅审计 AKE key-indistinguishability experiment 中 **Test** 后的持续新鲜性。三份项目控制文件仅用于固定现有符号、接口和工作边界；本报告的任务与范围以本轮用户请求为准。未修改任何论文源文件、协议或安全证明。

## 1. 当前缺口

- **[F] 当前实验存在可执行的直接区分攻击。** Section 4 第 104 行及第 343–350 行只要求 Test(π) 调用时测试实例已接受且 fresh；胜利条件仅检查 b′ = b，没有在攻击者最终输出时重新检查 freshness，也没有规定 Test 后不得使测试实例失去 freshness。第 191–193 行使用 “a prior SessionKeyReveal”，其字面范围也只排除了 Test 前的泄露。
- 攻击者对已接受且 fresh 的 π* 调用 Test(π*) 得到 T，随后调用 SessionKeyReveal(π*) 得到 SKπ*；若 T = SKπ* 就猜“真实”，否则猜“随机”。若会话密钥长度为 ℓ，则

  $$
  \Pr[\mathsf{correct}]
  =1-2^{-(\ell+1)},\qquad
  \left|\Pr[b'=b]-\frac12\right|
  =\frac12-2^{-(\ell+1)}.
  $$

  该优势接近 1/2，且与底层密码原语无关。
- **[V] 同样的攻击适用于任何已接受的 FullMatch partner。** 协议正确性要求 FullMatch 双方持有同一会话密钥；因此 Test(π*) 后成功揭示该 partner 的会话密钥也可直接比较。
- **[F] “调用 Test 时 fresh”不是持续新鲜性。** 泄露历史是累积的，FullMatch 关系也可能由 Test 后的 Send 事件确定；只检查调用时状态不能约束完整攻击轨迹。

## 2. 第一手定义依据

- **[V] CK01 采用查询限制方式。** Canetti–Krawczyk 在 Section 3.1、Definition 1 中要求测试会话在 test-session 时 completed、unexpired、unexposed；攻击者获得挑战后可以继续运行，但不得 expose 测试会话，明确包括测试会话或 matching session 上的 session-state reveal、session-key query 及相关 corruption。[Canetti–Krawczyk, EUROCRYPT 2001, pp. 460–461](https://iacr.org/archive/eurocrypt2001/20450451.pdf)
- **[V] 原始 eCK/strong-AKE 框架采用最终检查方式。** LaMacchia–Lauter–Mityagin 明确规定：攻击者获胜要求测试会话在实验结束时 fresh，并特别说明 freshness 在实验结束时而非 Test 时决定。其 freshness 同时覆盖测试会话与 matching session，并按 matching/non-matching 情形约束长期与临时秘密的组合。[LaMacchia–Lauter–Mityagin, ePrint 2006/073, Section 2.1 and Definitions 1–3](https://eprint.iacr.org/2006/073)
- **[V] 带 KGC/master-key reveal 的身份型扩展也采用持续新鲜性。** Fujioka–Suzuki–Ustaoglu 的 shared ID-AKE 模型允许 MasterKeyReveal，将其计作双方 static-key reveal；Test 不终止实验，攻击者仅在测试会话于执行结束时仍 fresh 且猜测正确时获胜。[Fujioka–Suzuki–Ustaoglu, Pairing 2010, Definition 3](https://doi.org/10.1007/978-3-642-17455-1_12) Choo–Nam–Won 的身份型模型同样要求测试实例保持 fresh 直到攻击阶段结束，并将 Corrupt(KGC) 定义为返回 KGC master secret。[Choo–Nam–Won, Section 2, Definitions 2–3](https://eprint.iacr.org/2014/358.pdf)
- **[V] 这些来源共同支持的是时间维度规则：** Test 后不能通过新增查询取得使挑战平凡可解的秘密。它们并不自动证明本文特有的 (L_A, L_B, E_A, E_B) freshness 谓词正确；该谓词仍是本文模型自身的定义选择。

## 3. 两种修复方式比较

| 项目 | 最终输出时仍须 fresh | Test 后拒绝致失鲜查询 |
|---|---|---|
| 形式 | Test 时检查一次，攻击结束时依据完整历史再检查一次 | Test 后对每个候选查询预判；若执行后不 fresh，则拒绝或终止 |
| 第一手依据 | 原始 eCK 明确采用；身份型 eCK 扩展也常采用 | CK01 明确采用；部分身份型 AK 模型采用 |
| 无害的后续查询 | 保留全部适应性，只在最终历史不合法时排除该执行 | 允许，但必须准确判断查询是否影响测试会话 |
| 动态 FullMatch | 最终量化所有 FullMatch，覆盖 Test 后形成 partner 的情况 | 只检查 reveal 查询不够；每次 Send 后也须重新检查 |
| 可观察行为 | 不改变 oracle 的正常返回语义 | 返回 ⊥ 或拒绝可被观察，并可能泄露 partnering/eligibility 信息 |
| 证明负担 | 证明中可把首次失鲜视为终止点，规范实验仍保持完整 | 模拟器必须一致实现拒绝逻辑和动态 partnering 判断 |

- **[I] 若 freshness 对历史单调、partnering 已固定、且拒绝逻辑使用完全相同的谓词，两种方式可限制出相同的合法攻击轨迹。** 本文的 FullMatch 可能在后续消息处理后才确定，因此不能未经说明直接认定二者等价。
- **推荐采用“Test 时 fresh + 最终输出时仍 fresh”。** 该方式最接近原始 eCK，也不改变现有 oracle 的返回行为。若实现中另行拒绝非法查询，应把拒绝视为等价实现，并仍保留最终检查作为规范定义。

## 4. 推荐的形式化定义

令 H_t 为截至时刻 t 的完整查询与协议事件历史。只有实际返回会话密钥的 SessionKeyReveal 才记为成功泄露；返回 ⊥ 的调用不计作 key reveal。定义

$$
\mathsf{FM}_{H}(\pi)
:=\{\pi' :
\mathsf{FullMatch}_{H}(\pi,\pi')=1
\land \mathsf{Accepted}(\pi')\}.
$$

为避免依赖尚未证明的 partner 唯一性，定义量化集合中的所有实例。对 FullMatch 分支，L_A、L_B 表示测试 transcript 固定的两个 identity–epoch 长期状态已被 IdentityKeyReveal 返回；E_A、E_B 表示相应测试实例或 FullMatch 实例的原始临时随机性已被 EphemeralKeyReveal 返回。候选谓词为

$$
\begin{aligned}
\mathsf{Fresh}^{\rm FM}_{\rm AKE}(\pi;H):={}&
\mathsf{Accepted}(\pi)
\land \neg\mathsf{KGCRev}(H)\\
&\land \neg\mathsf{SKRev}(\pi,H)
\land \forall \pi'\in\mathsf{FM}_{H}(\pi):
       \neg\mathsf{SKRev}(\pi',H)\\
&\land \neg(L_A\land E_A)
\land \neg(L_B\land E_B).
\end{aligned}
$$

IdentityKeyReveal 必须匹配测试 transcript 中确切的 (ID, e)；其他 epoch 不自动计为 L_A 或 L_B。无 FullMatch 或无 engaged peer 时，继续调用 Section 4 现有的相应基础 freshness 分支；本轮只增加同样的最终历史复核，不改变该分支的实质条件。

**Test 调用条件。** 至多调用一次。对时刻 t_T 的实例 π*，仅当它属于现有模型允许测试的诚实实例、已经接受，并满足当前历史 H_tT 上的基础 freshness 谓词时返回挑战；否则返回 ⊥。挑战为 SKπ* 或独立同长度均匀串。

**最终输出条件。** 攻击者输出后，以完整历史 H_fin 和此时的 FullMatch 关系重新计算 freshness。推荐使用两个世界的不可区分性写法：在 b = 0 世界返回真实键，在 b = 1 世界返回随机串；若最终不 fresh，则两个实验均输出固定值 0，否则输出攻击者的判别位 d。定义

$$
\operatorname{Adv}^{\rm AKE}_{\Pi}(\mathcal A)
=\left|
\Pr[\mathsf{Exp}^{0}_{\Pi,\mathcal A}=1]
-\Pr[\mathsf{Exp}^{1}_{\Pi,\mathcal A}=1]
\right|.
$$

**[I] 若保留当前 hidden-bit/guess 记法，也必须明确限定合法攻击者在最终输出时保持测试会话 fresh，或令最终不 fresh 的执行只贡献独立随机猜测。** 不能把“最终不 fresh”简单定义为失败后继续使用当前绝对优势 |Pr[b′ = b] − 1/2|；否则总是制造失鲜的攻击者会因成功概率为 0 而产生伪造的 1/2 绝对优势。

## 5. 允许/禁止查询表

下表针对已有 FullMatch 的分支；“最终允许”表示完整历史仍满足上述谓词。查询发生在 Test 前还是后，不改变累计泄露集合的判定。

| 查询或累计泄露 | Test 前 | Test 后（推荐最终检查方式） | 结论 |
|---|---|---|---|
| SessionKeyReveal(π*) 成功 | Test 返回 ⊥ | 最终执行无效 | **[V] 禁止** |
| SessionKeyReveal(π′) 成功，π′ ∈ FM(π*) | Test 返回 ⊥ | 最终执行无效 | **[V] 禁止** |
| 对未接受实例调用 SessionKeyReveal 并返回 ⊥ | 允许 | 允许 | **[I] 不应视为泄露；需消除“queried”歧义** |
| 其他非 FullMatch 会话的 SessionKeyReveal | 允许 | 允许 | **[V] 已知会话键攻击能力应保留** |
| CorruptKGC | 此后不得成功 Test | 最终执行无效 | **[V] 禁止** |
| L_A、L_B、L_A + L_B | 允许 | 允许 | **[V] 只要最终未再取得对应 E_A 或 E_B** |
| E_A、E_B、E_A + E_B | 允许 | 允许 | **[V] 只要最终未再取得对应 L_A 或 L_B** |
| L_A + E_B、L_B + E_A | 允许 | 允许 | **[V] 本文现有交叉泄露组合** |
| L_A + E_A 或其任意超集 | Test 返回 ⊥ | 最终执行无效 | **[V] 禁止** |
| L_B + E_B 或其任意超集 | Test 返回 ⊥ | 最终执行无效 | **[V] 禁止** |
| Test 前取得 L_A，Test 后取得 E_A（B 对称） | 单次查询可以发生 | 第二次查询使最终执行无效 | **[V] 顺序不能绕过累计判定** |
| 其他 identity、其他 epoch、其他 session 的长期或临时秘密 | 允许 | 允许 | **[I] 前提是不会被现有 partnering/epoch 规则归入测试会话** |
| Send、重放与乱序交付 | 允许 | 允许 | **[V] 最终检查使用完整历史形成的 FullMatch 集合** |

若采用“拒绝查询”变体，表中“最终执行无效”的查询应在执行前被拒绝；而且每次 Send 后也必须重新检查先前泄露与新形成 FullMatch 的组合。只拒绝显式 reveal 查询并不充分。

## 6. 是否需要修改协议

- **[V] 该直接比较攻击是安全实验定义错误，不是协议消息流或密钥计算的攻击。** 任何协议若允许攻击者在 Test 后直接获得同一真实会话密钥，都会被相同方法区分；协议本身无法阻止实验 oracle 主动提供密钥。
- **[V] 就本轮确认的问题而言，只需修复 Section 4 的实验定义：** 增加最终 freshness 检查，并把限制扩展到测试实例及其所有已接受 FullMatch partner；无需改变协议结构。
- **[I] 修复定义只消除平凡攻击，并不自动建立会话密钥不可区分性。** 既有证明随后必须以修复后的合法攻击轨迹为输入重新核对，但这不构成本轮的协议修改结论。

## 7. 留给下一轮的问题

- **[U]** 最终正文应统一使用 FullMatch partner 还是更宽的 accepted EngagedPartner。按当前三消息接受规则，未接受的 PartialMatch 上 SessionKeyReveal 返回 ⊥；二者是否在所有边界执行上等价，应单独形式化。
- **[U]** 若 Test 后才出现 PartialMatch 或 FullMatch，现有 no-engaged 与 engaged freshness 分支如何切换，需要在完整实验伪代码中明确；本轮不审计其认证含义。
- **[U]** SessionKeyReveal 的 freshness 触发条件应写成“成功返回 SK”还是“只要发出查询”。建议采用前者，并在查询定义与 freshness 定义中保持一致。
- **[U]** 将最终 freshness 写入正式实验后，需要检查所有使用 AKE advantage 的后续游戏是否以同一个终局有效性条件为准；本报告不评价那些归约。
