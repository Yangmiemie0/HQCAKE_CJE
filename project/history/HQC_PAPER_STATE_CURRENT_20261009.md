# HQC-AKE 论文当前权威状态

**状态日期：** 2026-10-09  
**当前活动稿件基线：** `HQC_AKE_active_baseline_2026-10-09_41b32a.pdf`，67 页  
**SHA-256：** `41b32ae0829390e384306b26ebe9ef135e80007f91151537320525abad9386c1`  
**当前构建对应：** 与 `output/build/main.pdf` 字节级一致  
**论文题目：** *KGC-Assisted Identity-Based Authenticated Key Exchange over HQC*  
**目标：** SCI 二区以上候选稿  
**当前阶段：** 技术审计、研究定位与全文专业化收敛

---

## 0. 版本基线与审计继承

- 当前活动工作基线为 `output/releases/HQC_AKE_active_baseline_2026-10-09_41b32a.pdf`，SHA-256 为 `41b32ae0829390e384306b26ebe9ef135e80007f91151537320525abad9386c1`，共 67 页；它与当前 `output/build/main.pdf` 字节级一致。
- 不可变历史审计基线为 `output/releases/HQC_AKE_audit_baseline_d971a5_2026-10-09.pdf`，SHA-256 为 `d971a5057274d446cf7877e4c51eea4d2e4f53142a4c79090bd2b43ab3a56a03`，共 67 页。
- 当前研究对话已裁决两份 PDF 属于 **A 类内容等价版本**。核验依据为：固定参数提取的全文文本逐字符一致；规范化后的 XML 文本坐标、字体规格与内部链接一致；固定 144 dpi 参数渲染的 67 页 PNG 逐页一致。
- 既有 Work 审计可完整继承至活动基线的论文实质内容，包括正文、公式、标题、表格、参考文献、页码定位、Section 4、Section 6、定理、安全边界和创新性表述。旧 PDF 的 SHA-256、生成时间、文档 ID、字体子集前缀等取证属性不继承。
- 原“PDF 哈希冲突”已关闭，不再构成版本阻断项。Section 4、Lemma 2/3、Equations (56)–(60)、认证、PFS 和 QROM 等技术阻断项保持不变。

---

## 1. 总体判断

论文的协议、形式化验证、实现和实验主体已经完成，当前不需要继续堆叠协议模块或常规性能实验。稿件尚不能视为投稿就绪，主要原因是：

1. Section 4 的 AKE 安全实验存在 Test 后持续新鲜性定义缺口；
2. Section 6 的 Lemma 2/3 尚未写成完整的自适应多会话计算归约；
3. PQNoise 已构成 randomness hardening（随机性强化）和相近三源骨架的直接先行工作，宽泛首创性主张必须删除；
4. 当前 67 页稿件主线不够突出，章节内容繁重、重复解释较多，图表及语言尚未形成 SCI 二区以上论文应有的凝练度和视觉一致性。

因此当前准确定位是：

> 协议设计、符号模型、实现和实验基本完整，但投稿级计算安全证明尚待闭合，创新性需要精确重定位，全文需要系统性结构、语言和图表收敛的 SCI 二区候选稿。

---

## 2. 冻结协议事实

- M1 A→B：`(suiteID, IPM_A, ID_B, e_B, N_A, ek_A^E, ct_AB^I)`；
- M2 B→A：`(ID_B, e_B, N_B, ct_BA^I, ct_BA^E, tau_B)`；
- M3 A→B：`(tau_A)`；
- K1/K2 为 identity-bound MixEncaps（身份绑定混合封装）贡献；
- K3 为发送到 A 会话临时 HQC 公钥的标准 HQC Encaps 贡献；
- A 验证 `tau_B` 并成功发送 M3 后接受；
- B 收到并验证 `tau_A` 后接受；
- `AcceptA ⇒ AcceptB` 不成立；
- B 必须从 M1 中经过验证的 `IPM_A` 取得 A 的身份 HQC 公钥。

当前没有证据要求修改三消息流程、三个贡献的位置或 MixEncaps 算法。

---

## 3. 当前安全边界

### 3.1 目标性质

- session-key indistinguishability（会话密钥不可区分性）；
- bidirectional injective origin authentication（双向注入式源认证）；
- directional KCI resistance（方向性密钥泄露冒充抵抗）；
- secure-erasure PFS（安全擦除条件下的前向安全性）。

### 3.2 明确不覆盖

- unrestricted FullStateReveal（不受限的完整会话状态泄露）；
- general KGC-compromise resilience（一般 KGC 泄露后安全）；
- 历史临时秘密已经泄露的 PFS；
- 已被证明的 exact HQC-2025 QROM IND-CCA2 定理。

### 3.3 接受与伙伴关系

- `FullMatch`：完整三消息执行和双向确认；
- `PartialMatch`：共同 M1/M2 前缀和相同 T0，但 M3 可能未送达；
- `EngagedPartner = FullMatch ∨ PartialMatch`；
- injective origin authentication（注入式源认证）是 acceptance-to-origin correspondence（接受到来源事件对应），不是 bilateral completion（双方均完成）。

---

## 4. 计算安全证明状态

### 4.1 已确认

- 16 行 L/E 泄露矩阵的布尔覆盖关系成立；
- 该矩阵只提供 exposure accounting（泄露核算），不提供 computational hiding（计算隐藏性）；
- Lemma 2 在经典 ROM 中存在 target-point hiding（目标点隐藏）的可行证明路线；
- 在 punctured random-oracle hybrid（随机预言机目标点穿孔混合游戏）之后，K1/K2 的 HQC challenge embedding（挑战嵌入）存在可构造路线；
- K3 的标准 HQC 归约最直接；PFS 的主要隐藏来源是 K3。
- Section 4 的 Test 后持续新鲜性缺口已由 CK01、原始 eCK/strong-AKE 及带 KGC/master-key reveal 的身份型 AKE 第一手模型定义交叉核验；当前按字面定义存在 Test 后揭示测试会话或其已接受 partner 会话密钥的直接区分攻击。
- 当前研究对话已批准采用“Test 调用时检查 freshness，并在攻击者结束时依据完整查询与协议事件历史重新检查 freshness”的修复方向；该方向保留 Test 后的适应性查询，不改变现有 oracle 的正常返回语义。

### 4.2 阻断项

1. **AKE Test 后泄露。** 当前文字没有明确要求测试会话在攻击者最终输出时仍保持新鲜，也没有明确处理使其失去新鲜性的 Test 后查询；按字面定义可形成直接区分攻击。
2. **Lemma 3 不是完整归约。** 当前“消息分布正确 + Decaps 不变”的说明没有完成全部 Send、Reveal、重放和挑战密文处理。
3. **式（58）–（60）缺少条件。** 尚需处理 HQC 公钥碰撞或采用合适的多用户假设，并映射 `q_D`、HQC 内部随机预言机查询、目标选择损失和正确性失败概率。

### 4.3 重大待补项

- 修复后完整 `Fresh^{FM}` 谓词及 engaged/no-engaged 分支的终局切换；
- partner 量化范围应采用所有已接受 `FullMatch` 实例，还是更宽的 accepted `EngagedPartner`；
- `CorruptKGC` 在 Test 前、Test 后及终局有效性检查中的精确定义；
- AKE advantage（优势）应采用两世界不可区分性写法，还是带终局有效性条件的 hidden-bit/guess 写法；
- Lemma 2 的 `BadHit_mix`、停止时刻及自适应事件分解；
- 式（56）的 `max` 界在自适应泄露下是否成立；
- K1/K2/K3 三个独立 simulator（模拟器）；
- `KEMTable[(ek,ct)]` 的重放一致性；
- 认证的 first-bad-event（首坏事件）停止规则；
- AKE 的 persistent freshness（持续新鲜性）；
- PFS 的擦除时刻和挑战模拟；
- conditional QROM（条件式量子随机预言机模型）的辅助信息和底层 HQC 假设。

在这些问题闭合前，不得称“完整计算安全证明已经通过审计”。

### 4.4 Section 4 持续新鲜性专项审计状态

- 已接收 `research/audits/HQC_Section4_Persistent_Freshness_Audit_2026-10-09.md`，其 SHA-256 为 `fdc7d528510e04ed9a1ff71e68fbb5d839c9b6a2e152e655ced1920b889ae2c4`。
- 已批准的只是时间维度上的规范方向：Test 时检查一次，攻击结束时基于完整历史再次检查；若终局不 fresh，则该执行不得贡献有效区分优势。
- 当前尚未最终冻结完整 `Fresh^{FM}`、partner 范围、`CorruptKGC` 处理、成功 `SessionKeyReveal` 的记账口径以及最终 advantage 写法。
- 修复实验定义只消除平凡的 Test 后泄露攻击，不等于 AKE 主定理成立。AKE、认证和 KCI 仍依赖 Lemma 2/3、查询模拟及最终优势界闭合；认证 first-bad-event 也未由本次审计解决。

---

## 5. 先行工作与创新性状态

### 5.1 已确认的先行性约束

PQNoise（CCS 2022）已经包含：

- 将长期静态秘密与一次性随机性结合的 SEEC（静态—临时熵组合）；
- 在至少一类输入未泄露时保持强化输出隐藏的安全目标；
- 两个静态方向 KEM contribution 加一个临时 KEM contribution 的相近三源骨架；
- 目标会话选择、挑战密文重放和 KEM 归约处理的证明先例。

因此不得继续主张：

- 首次将长期秘密混入 KEM 随机性；
- 首次提出 randomness hardening；
- 首次采用双向静态加一个临时 KEM 的三源 AKE；
- 三源泄露覆盖原理本身为新密码学机制。

### 5.2 当前可防守的潜在贡献

- 在 HQC-2025 内部消息 `m` 生成位置上的 protocol-layer sender wrapper（协议层发送侧封装包装）；
- 带 `ctx_1/ctx_2`、域分离和标准接收侧 Decaps 接口的具体设计；
- 与 KGC-authorized epoch identity material（KGC 授权的分期身份材料）的集成；
- 本协议的 `FullMatch / PartialMatch / EngagedPartner`、非对称接受和精确泄露核算；
- 若 Lemma 2/3 完成，则在当前模型下针对该具体 HQC 协议的证明结果；
- Tamarin、C 实现、wire robustness（线格式健壮性）和网络实验形成的统一证据链。

上述内容可作为具体贡献，但未经更广检索不得宣称全领域首次。

---

## 6. Tamarin 状态

- 当前论文报告 Stage 1–5 共 33 个 verified lemmas（已验证引理）；
- Tamarin 用于符号消息流、事件对应、泄露时序和攻击可达性；
- 它不能替代计算安全归约；
- Stage 5 只能表述为：双方接受并执行规定擦除后的 post-session symbolic robustness（会话后符号鲁棒性）；
- Stage 5 不得解释为 general KGC-compromise resilience。

当前状态文件只记录论文报告结果；如需宣称独立复现，必须重新运行并保留日志。

---

## 7. 实现和实验状态

已完成的主要证据包括：

- HQC-3/HQC-5 baseline（基线）；
- `crypto_kem_enc_with_m` 接口及标准 Decaps 一致性；
- `H_mix` 域分离和 `r_mix` 绑定测试；
- MixEncaps 平均增量低于 1%；
- KGC provisioning（配置）和 peer-IPM validation（对端身份材料验证）；
- deterministic CBOR（确定性 CBOR）；
- 每个参数档 17 个语义负向测试和 33 个严格解析测试；
- 独立双进程 TCP 及受控 RTT/带宽实验；
- PQ3/PQ5 payload（负载）测量和跨方案比较。

当前不新增常规实验。后续只在证明或审稿需求直接提出新问题时补充针对性实验或代码审计。

---

## 8. 写作、结构和版式状态

### 8.1 当前问题

- 67 页稿件承担了过多并列功能，核心研究问题被实现、验证和边界说明稀释；
- 摘要、引言、贡献、协议、安全证明、Tamarin 和实验之间存在重复解释；
- 证明章节同时承担模型说明、直觉、正式界和限制，层级不够清楚；
- 表格数量和信息密度较高，部分表格与正文功能重叠；
- 图表的视觉语言、字体、线宽、配色和信息层级尚未统一；
- 英文存在功能清单式长句、限定条件堆叠和结论强度不统一的问题；
- 论文的主要贡献尚未在标题—摘要—引言—贡献—结论中形成一致主线。

这些是当前需要系统整改的投稿质量问题，但具体删改必须逐节核验，不能仅为缩短篇幅而删除安全假设或证据边界。

### 8.2 建议的中心主线

> 在 KGC 辅助身份管理下，本文将两个 HQC-specific、context-bound sender-side MixEncaps 贡献与一个标准临时 HQC 贡献组合，通过明确的伙伴关系、泄露核算、双向确认和受限定的计算安全分析，构建并实现三消息 HQC AKE；其价值在于具体协议集成和可审查证据链，而不是发明一般 randomness-hardening 或三源 KEM-AKE 原理。

### 8.3 收敛方向

- 技术证明细节与正文叙事分层；
- Tamarin 主文保留模型目的、关键性质和边界，逐引理结果压缩或移附录；
- 实验围绕开销、正确性、wire robustness 和网络代价形成少量核心表图；
- Related Work（相关工作）明确加入 PQNoise 和 2026/1992，并按问题组织；
- 图表进行统一设计和逐图必要性审查；
- 完成技术闭合后进行全文学术英语精修和篇幅压缩。

---

## 9. 当前工作顺序

### Phase A — 安全实验冻结（当前最高优先级）

- 精确定义 Test、SessionKeyReveal、IdentityKeyReveal、EphemeralKeyReveal 和 CorruptKGC；
- 按已批准的“Test 时检查＋终局按完整历史复核”方向冻结完整持续新鲜性定义、partner 范围、`CorruptKGC` 处理和 advantage 写法；
- 明确认证实验的首坏事件停止时刻；
- 不改变原本允许的 eCK-style 交叉泄露组合。

### Phase B — Lemma 2/3 正式化

- 写出正式游戏、模拟器、查询响应、不良事件及优势界；
- 完成 K1/K2/K3 的独立挑战嵌入；
- 审查认证、AKE、KCI 和 PFS 的依赖闭合。

### Phase C — 创新性和相关工作定稿

- 将 MixEncaps 定位为 HQC-specific instantiation（HQC 特定实例化）；
- 精确对比 PQNoise、2026/1992 及相近 KEM-AKE；
- 删除不能成立的宽泛首创性。

### Phase D — 全文结构与视觉收敛

- 先制作章节功能图和删减清单；
- 再重写摘要、引言、贡献和相关工作；
- 压缩证明、Tamarin 和实验重复；
- 统一图、表、算法和定理样式；
- 完成全文语言、符号、引用和排版终检。

---

## 10. 当前唯一下一步

在已批准的“Test 时检查＋攻击结束时依据完整历史重新检查”方向上，先冻结 Section 4 的完整 `Fresh^{FM}`、partner 范围、`CorruptKGC` 处理和 advantage 写法，并明确认证的 first-bad-event（首坏事件）语义。该步骤完成后，才能以稳定实验为基础完成 Section 6 的 Lemma 2/3 归约；修复定义本身不等于 AKE 主定理成立。

