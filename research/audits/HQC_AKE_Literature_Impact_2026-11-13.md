# HQC-AKE 近期文献、规范更新与现稿影响调研

调研日期：2026-11-13（北京时间）。目标稿件：KGC-Assisted Identity-Based Authenticated Key Exchange over HQC（基于 HQC 的密钥生成中心辅助身份基认证密钥交换）。暂定目标：Chinese Journal of Electronics（《电子学报》英文版，CJE）。本文是独立报告，建议不是已批准的修订决定。

## 1. 主要判断和证据边界

**研究仍有开展价值，但三路 KEM、静态与临时秘密混合、前向安全性不能单独支撑创新性。** PQNoise 已明确研究静态与临时熵组合。2025—2026 年的多输入密钥派生、认证前向安全 KEM 与绑定性质研究，进一步提高了比较和证明要求。本文需要说明：在明确的 KGC 信任、身份材料认证和泄露接口下，HQC 专用机制带来了什么可证明差异，以及增加多少代价。[S01—S06]

本轮没有获得足以认定当前协议被这些论文攻破的证据，也没有获得足以认定新颖性已经闭合的证据。摘要中的更强性质不能直接证明本稿被全面包含；名称不同也不能证明技术差异。下面区分已核验事实、合理推断、开放问题和已确认问题。

**阅读层级：** PQNoise 取得作者公开的 2022-05-19 全文，核对导言、组合机制和相关安全说明；Keeping Up with the KEMs 取得作者全文，核对攻击示例与绑定定义。其他核心新论文主要核对 IACR、出版社和作者页面的摘要、版本及出版信息，未完成全部证明精读。部分 PDF 访问受到挑战页限制，没有绕过，也没有声称完整证明已核验。PQNoise 作者 PDF 早于其 ePrint 最后修订版，逐定理比较仍须固定最终版本。

### 1.1 现稿绑定

- 唯一活动工程：C:/Users/24127/Desktop/HQCAKE_CJE。
- 已读取状态、矩阵、连续性规则、研究决定、守则及修订日志，针对性读取摘要、引言、相关工作、协议、安全分析和实验口径。
- 实际 build/main.pdf：264,628 字节，修改时间 2026-11-12 22:13:10；SHA-256：FD315A449942200715731492BB626CC2AD48FDBF0ED6F53D9E4169C214EEC237。
- 状态文件登记的 PDF 是同日 11:59:10、262,128 字节、SHA-256 以 242B1ED3 开头的较早快照。这是已核验的版本记录差异；本轮不自动替换技术审计基线，不声称两份 PDF 内容等价。
- 本地 hqc_specifications_v5.1.pdf：2,027,078 字节；SHA-256：45BE0BC16B6A44836A5F6D9F7BAFBAF39E368D0BCEAC6AA1FEA64D1320471B2F。
- 有效决定 D-015：当前先核对 §5.1，再继续 §5.2；6-3 暂停、6-4 未启动，实验后置。本报告不改变顺序。

### 1.2 检索方法

重点覆盖 2024—2026 年，保留更早但机制接近的 PQNoise、KEMTLS 和 QROM 归约基线。检索身份基 AKE、KGC 信任、KEM 认证、随机性加固、长期/临时交叉泄露、KCI（密钥泄露冒充抵抗）、PFS（前向安全性）、PCS（泄露后安全性）、ROM/QROM（经典/量子随机预言机模型）、多输入派生、HQC 更新与攻击。

优先原论文、作者全文、正式出版社、会议录用表、HQC 和 NIST 官网；学术接口补核元数据。筛选依据是机制接近程度、证明/攻击价值和来源可靠性，不按影响因子替代技术评价，不以场景拼接论文凑数。首轮建立基线，后续周报以增量为主。未检出不证明不存在，检索不保证穷尽全部新工作。

## 2. 核心文献及影响

### S01：Post Quantum Noise（后量子 Noise 框架）

出处：ACM CCS 2022；DOI 10.1145/3548606.3560577；ePrint 2022/539，最后修订 2023-09-25。作者 Yawning Angel、Benjamin Dowling、Andreas Hülsing、Peter Schwabe；第五位作者在 2022 作者版使用 Florian Weber，现 ePrint 显示 Fiona Johanna Weber，应按所引版本著录，不因姓名变化认定元数据错误。阅读：作者全文关键段落，非全部归约复核。

**已有工作：** SEEC（静态与临时熵组合）把长期秘密与临时随机性结合；哈希对象用于处理不同泄露组合；在 fACCE（灵活认证与机密信道建立）模型中分析握手模式。作者 PDF §1、§2.2、§2.3 已明确呈现这些思路。

**本文差异：** KGC 派生的 HQC 身份密钥与独立混合秘密、签名身份材料、固定贡献方向和 FullMatch / PartialMatch（完全匹配／部分匹配）语义。差异是否带来新保证，须落到具体模式、泄露时序和接受事件。

**缺失证据：** 将本稿 ExpK1、ExpK2、ExpK3 与 PQNoise 的未泄露秘密组合、阶段逐格比较；判断“混合 HQC 内部消息”能否实例化其抽象。不能把秘密混合本身称为首次，也不能仅凭模型名不同宣称本稿更强。影响 §1—2、§5 和 §6，列为最优先比较对象。

来源：
- https://eprint.iacr.org/2022/539
- https://cryptojedi.org/papers/pqnoise-20220519.pdf

### S02：Keeping Up with the KEMs（KEM 的更强安全定义与协议自动分析）

完整题名：Keeping Up with the KEMs: Stronger Security Notions for KEMs and Automated Analysis of KEM-based Protocols。Cas Cremers、Alexander Dax、Niklas Medinger；ACM CCS 2024，1046–1060；DOI 10.1145/3658644.3670283。阅读：作者全文 §3 攻击示例、§4 绑定定义。

**已有工作：** 区分公钥、密文、输出密钥之间的多种绑定，分别考虑诚实密钥、泄露密钥与恶意构造密钥。其三 KEM 示例说明某些重封装问题不由通常的机密性定义自动排除；原文明确该示例在 Kyber 实例下不成立。

**本文影响：** 这不是已针对本稿的攻击。应检查身份、公钥、角色、时期、密文、确认标签和导出上下文之间的绑定，并核对归约允许的密钥来源。KGC 签名限制密钥替换，但不能自动证明所有贡献与会话的绑定。新版 HQC 吸收完整公钥有帮助，仍须对应所需命题。Tamarin（符号验证工具）抽象也需说明保留什么性质。

**缺失证据：** 尚无本稿所需绑定性质清单及逐条归约映射，不应直接增加未经核验的“强绑定假设”。影响 §4—7。

来源：https://www.alexanderdax.org/assets/Kem/KEM.pdf

### S03：Key Derivation Functions Without a Grain of Salt（无需盐值的密钥派生函数）

Matilda Backendal、Sebastian Clermont、Marc Fischlin、Felix Günther；EUROCRYPT 2025，393–426；DOI 10.1007/978-3-031-91101-9_14；ePrint 2025/657 于 2026-06-16 修订。阅读：摘要、出版信息及公开页面内容，未逐项核验定理适用条件。

**已有工作：** 建模多个可能相关的秘密输入，讨论至少一个输入足够好的密钥派生目标，并分析实际协议组合。

**本文差异与影响：** 三个贡献属于同一握手，不能只说“一个保密，所以最终密钥安全”；须明确对攻击者完整视图的条件分布、查询时序、编码、域分离及先前泄露影响。

**缺失证据：** 该文不替本稿完成内部消息隐藏、KEM 贡献隐藏和会话归约；现有 HKDF（基于哈希的密钥派生函数）调用能否直接适用其定理仍待核对。题名的盐值是 KDF 语境，不能据此删除 HQC 封装中的 salt（盐值）。影响 §3.3、§6 单隐藏来源组合，建议精读。

来源：
- https://eprint.iacr.org/2025/657
- https://link.springer.com/chapter/10.1007/978-3-031-91101-9_14

### S04：Post-Quantum Internet Key Exchange via Authenticated Forward-Secure KEM（通过认证前向安全 KEM 实现后量子互联网密钥交换）

Yunlei Zhao、Biming Zhou、Zhixiang Zhao、Yifan Dong、Cheng Huang、Haodong Jiang；CRYPTO 2026；ePrint 2026/1581，2026-08-03 首发、08-14 修订，标为会议论文的重要修订版。阅读：原始摘要与出版/作者元数据，尚未取得可审阅全文。

**已有工作：** 摘要提出 AFS-KEM（认证前向安全密钥封装机制），主张至多两个标准 KEM 密文、强秘密状态泄露抵抗和前向安全性，并基于 ML-KEM 原生结构给出 ROM 与 QROM 分析。

**本文影响：** 这是本轮最应补入的直接比较对象之一，“后量子认证＋前向安全＋泄露抵抗”的笼统贡献更难成立。本文须说明 HQC/KGC 环境为何需要自己的处理。两个密文不是“两消息”，不能据此直接判定本稿三消息劣势；模型名称中的 post-id 也不等于传统身份基体系。

**缺失证据：** 全文中的泄露接口、注册前提、接受/匹配、错误行为、擦除和归约损失尚须核对；ML-KEM 结构不能直接移植成 HQC 定理。目前是重要比较压力，尚不能认定全面支配或证明失效。影响 §1—2、§4、§6 和之后的性能比较。

来源：https://eprint.iacr.org/2026/1581；作者页 https://bimingzhou.github.io/

### S05：Bridging the Cryptographic Transition（连接密码迁移的统一后量子密钥交换框架）

完整题名：Bridging the Cryptographic Transition: A Unified Framework for Post-Quantum Key Exchange。Benjamin Dowling、Bhagya Wimalasiri；ePrint 2026/1992，2026-09-12 首发、10-08 修订。CCS 2026 官方录用表已列入，日程为 11 月 18 日；截至本轮 11 月 13 日不能说已做完会议报告。阅读：摘要、版本、官方录用表/日程。

**本文影响：** 本稿已引用，但引用存在不等于比较充分。应核对统一框架的安全目标、迁移接口与本稿模型关系。当前摘要不足以判定本稿是其直接实例，也不足以声称本稿更强。取得全文后进入模型对照表，先不增加优劣断言。影响 §2、§4、§6。

来源：
- https://eprint.iacr.org/2026/1992
- https://www.sigsac.org/ccs/CCS2026/program/accepted-papers.html
- https://www.sigsac.org/ccs/CCS2026/program/schedule.html

### S06：Post-Quantum TLS 1.3 Handshake from CPA-Secure KEMs with Tighter Reductions（从 CPA 安全 KEM 构造具有更紧归约的后量子 TLS 1.3 握手）

Jinrong Chen、Biming Zhou、Rongmao Chen、Haodong Jiang、Yi Wang、Xinyi Huang、Yunlei Zhao、Moti Yung；EUROCRYPT 2026；ePrint 2025/1748，2026-03-23 修订。阅读：IACR 摘要、出版元数据。

**已有工作与影响：** 关注从较弱原语条件构造握手与改进归约损失。对本稿的价值是说明可评价贡献还包括原语假设、多用户/多会话损失和量子查询代价，而非只是功能列表。它不是身份基 HQC 的直接替代品。

**缺失证据：** 本稿应先闭合现有归约，再讨论紧致性；不能把此处 CPA 安全结论直接替换成本稿只需 CPA 安全，也不能由其他实例的 QROM 结果推出具体 HQC 版本安全。影响 §2、§6。

来源：https://eprint.iacr.org/2025/1748；作者页同 S04。

### S07：Proving Authenticated Key Exchange via Memory-Efficient Reductions（通过内存高效归约证明认证密钥交换）

Jiaxin Pan、Runzhi Zeng；ePrint 2025/2015，2026-09-11 修订；作者页标为 ASIACRYPT 2026，本轮按已录用/待会议发表处理。阅读：摘要与作者元数据。

**已有工作与影响：** 把归约内存开销及相关模型关系纳入 AKE 分析，说明安全强度不能只由模型标签决定。这是证明质量参考，不是要求本稿新增内存紧致证明。先交代对手时间、查询数、用户/会话数与损失；本轮未建立其模型与本稿的蕴含关系。影响 §4—6，优先级低于 S01—S04。

来源：https://eprint.iacr.org/2025/2015；https://sites.google.com/view/jiaxinpan/publications

### S08：Breaking RHQC's Post-Compromise Security（攻破 RHQC 的泄露后安全性）

Philippe Gaborit、Philippe Krejčí、Cristina Onete；PQCrypto 2026，242–274；DOI 10.1007/978-3-032-22698-3_8。被分析的 RHQC 为 ISIT 2025 编码型棘轮工作。本稿已有引用。阅读：出版社摘要与出版信息。

**已有工作与影响：** 攻击针对 RHQC 的泄露后恢复，不是宣告标准 HQC 困难问题失效。对本稿的教训是区分历史会话擦除后的前向安全与端点泄露后的未来会话恢复。当前单次 AKE 的 PFS 不能写成 PCS。

**边界：** 本轮未复现该攻击，也未将其映射为本稿攻击。可支持边界和比较动机，不能证明本稿优于所有棘轮协议。影响 §2、§6、§7 和结论。

来源：https://link.springer.com/chapter/10.1007/978-3-032-22698-3_8

### S09：Breaking Optimized HQC（针对优化 HQC 的缓存计时完整解密预言机密钥恢复）

完整题名：Breaking Optimized HQC: The First Cache-Timing Full Decryption Oracle Key-Recovery Attack in Post-quantum Cryptography。Haiyue Dong、Qian Guo；CRYPTO 2026，2026-08-16 上线，224–255；DOI 10.1007/978-3-032-35398-6_8。阅读：出版社摘要及版本脚注，未复现。

**已核验事实：** 作者报告某些编译优化使官方 AVX2 实现出现秘密相关控制流，利用同机共享库缓存观测及后处理恢复密钥。少于 10 秒指在线轨迹收集，不是完整攻击总时间。脚注绑定特定 next-release 提交 296425bd 和编译配置。

**本文影响与边界：** 应登记实际提交、编译器/选项，区分源代码与二进制的常数时间性质。仅有 liboqs 0.16.0 版本名不足以判断受影响；本轮没有核验最新修复状态，也没有认定本稿二进制有漏洞。模型可明确不覆盖侧信道，实现安全表述需受限。影响 §8，不是自动重写数学协议的依据。

来源：https://link.springer.com/chapter/10.1007/978-3-032-35398-6_8

## 3. 身份基与认证密钥交换的研究方向

以下是样本支持的归纳，不是领域统计或“研究主流已完全改变”的结论。

| 方向 | 依据 | 对本稿的意义 |
|---|---|---|
| KEM 认证、前向安全与强泄露抵抗 | S01、S04、S06 | 必须比较具体接口和定理，基础功能已有高水平先例 |
| 多秘密输入、随机性加固与绑定 | S01—S03 | 一个来源隐藏须落实到完整视图和查询时序 |
| 精细泄露模型、量子查询和归约资源 | S04—S07、S10 | 不按模型标签排强弱，模型蕴含需要论证 |
| KGC/PKG（私钥生成中心）的信任与控制权 | S11—S12 | 纯身份基、签名身份记录和恶意中心是不同边界 |
| 实现错误、侧信道和复现 | S09、HQC 规范 | 原语安全、协议证明和实现安全分别核验 |
| 匿名、棘轮、混合迁移 | S08、S13—S16 | 相关前沿，不据此自动给本文加功能 |

### 身份基方向的专题补充

**S11：Malicious Private-key Generator in Identity-based Authenticated-key Exchange（身份基认证密钥交换中的恶意私钥生成中心）。** Kazuma Wariki、Atsushi Fujioka、Kazuki Yoneyama、Akira Nagai、Koutarou Suzuki、Kan Yasuda；Journal of Information Processing 2026，34:557–568；DOI 10.2197/ipsjjip.34.557。作者、题名和卷页已核对，出版信息有 IPSJ 来源支持。作为 KGC 信任的专题补充，不能与 CRYPTO 等量看待；未完成 2026 全文模型复核，不声称它给出后量子 HQC 恶意中心定理。后续核对中心随机性、主公钥替换、托管及对手能力。

来源：https://doi.org/10.2197/ipsjjip.34.557；https://www.ipsj.or.jp/english/jip/info/accept/march.html

**S12：Identity-Based Authenticated Key Exchange Scheme Considering Maximum Leakage and Hybrid Attacks（考虑最大泄露与混合攻击的身份基认证密钥交换）。** Akihito Hasegawa、Atushi Fujioka；IEICE 技术报告 ISEC2025-143，2026-03-09 发布、03-17 报告，368–375。原始摘要主张 pROM（可编程随机预言机模型）下的 id-CK+ 安全，讨论协议执行后获得量子能力的攻击。它是技术研讨会报告，未按顶会/高水平期刊计入核心清单。事后获得量子能力与执行期间可量子查询随机预言机不等价。“最大泄露”与本稿模型的强弱关系未核验。

来源：https://ken.ieice.org/ken/paper/20260317IcUb/eng/

严格身份基 AKE 的新样本尚不足以支持“没有竞争论文”或“顶级研究已经不做身份基”的判断。可以确认的是，本稿还必须比较通用后量子 KEM-AKE，而非只比较题名中带身份基的场景协议。

### 其他跟踪项

| 编号 | 工作及状态 | 用途与限制 |
|---|---|---|
| S10 | Tighter Security for Generic Authenticated Key Exchange in the QROM（QROM 中通用 AKE 的更紧安全性），Jiaxin Pan、Benedikt Wagner、Runzhi Zeng；ASIACRYPT 2023，ePrint 2023/1380 | 本稿已有引用；具体原语条件需映射。当前 bib 条目作者 Jelle Pan / Rui Zeng 与核验记录不同，是待确认书目信息问题，未修改 |
| S13 | Anonymous Authenticated Key Exchange（匿名 AKE），Escribano Pablos 等；ACNS 2025；DOI 10.1007/978-3-031-95761-1_18 | 匿名与授权集合是不同目标，不自动增加身份隐私主张 |
| S14 | Quantum-safe hybrid key exchanges with KEM-based authentication（基于 KEM 认证的抗量子混合密钥交换），Battarbee 等；EPJ Quantum Technology 2025，12:128；DOI 10.1140/epjqt/s40507-025-00425-3 | 机制相关的补充，不能以期刊指标代替模型比较 |
| S15 | HqcLethe: Streaming HQC Encapsulation for Tiny Stateless Servers（面向微型无状态服务器的流式 HQC 封装），Wind Wong、Klaus v. Gleissenthall；arXiv 2610.36808，2026-10-27 | 页面说明拟投稿，只作预印本跟踪，不列为已录用顶会，不照搬跨平台性能 |
| S16 | KEM 认证 EDHOC、HQC/TLS 和 HQC/IKEv2 的 IETF 草案 | 是部署讨论，不是 RFC 或本稿安全定理。HQC/IKEv2 2026-10-24 草案仍明确基于 2025-08-22 规范 |

S10 来源：https://eprint.iacr.org/2023/1380 。S13/S14 为对应 DOI 的出版社页面。S15：https://arxiv.org/abs/2610.36808 。S16：https://datatracker.ietf.org/doc/html/draft-ietf-lake-authkem-edhoc-01 ；https://datatracker.ietf.org/doc/html/draft-reddy-ipsecme-ikev2-hqc-00 ；https://datatracker.ietf.org/doc/html/draft-preussmattsson-tls-hqckem-03 。

另检出 Memory-Efficient HQC Implementations on Cortex-M3 and Cortex-M7（Cortex-M3/M7 上的内存高效 HQC 实现），ePrint 2026/2782，检索称 2026-11-05 发布。**原始页面本轮未成功取得，仅见镜像/聚合检索结果，因此列为候选待核验，不用其性能或安全声明支持正文。** 后续取得原站或作者版本，先核对规范日期。

## 4. HQC 最新规范与标准化

### 4.1 版本和日期

**官网资源页列出 2026-11-09；本地 PDF 首页为 Version 5.1（版本 5.1，2026/11/09）。** 此前对话若写成最新“11 月 5 日”，应以此纠正。修改记录将 2026-10-12 与 11-09 合列在 5.1 下；5.0 日期为 **2025-08-22**，不能把 2026-10-12 记为 5.0。

来源：https://pqc-hqc.org/resources.html ；https://pqc-hqc.org/doc/hqc_specifications_v5.1.pdf

团队规范、实现提交、NIST 草案和最终 FIPS 是不同事件。NIST 当前所选算法页仍写 HQC 的 FIPS 即将发布；2025-03-11 公告计划 2027 年发布最终标准，这是历史计划，不是确定发布日期。本轮没有核验到已发布最终 HQC FIPS，也没有找到新的确定最终发布日期。因此可写“被选中进行标准化”，不能写“最终标准已发布”。

来源：https://csrc.nist.gov/projects/post-quantum-cryptography/post-quantum-cryptography-standardization/selected-algorithms ；https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption

### 4.2 本地规范的关键影响

| 核验事实 | 本稿影响 | 本轮状态 |
|---|---|---|
| 5.1 细化 DFR（解码失败率）分析、调整权重 | 参数、正确性与性能需绑定同一版本；模型估计不等于实测极小错误率 | 未迁移完成 |
| 默认 KEM 私钥为 32 字节种子；解封装再展开或使用缓存 | 区分序列化私钥、展开缓存、混合秘密及总状态；缓存策略影响性能 | 未重新实验 |
| 标准 Keygen/Decaps（密钥生成／解封装）吸收 seedKEM 与 k/8 参数字节 | §5.1 核对完整输入、字节编码、输出长度和采样顺序；k 是对应编码参数 | 当前优先核对 |
| GF(256)（256 元有限域）使用多项式 x^8+x^4+x^3+x+1 | 编码/译码与实现兼容性不能只靠改年份 | 未核验具体代码 |
| 5.0 的历史变化涉及带盐变换、隐式拒绝、公钥吸收及采样/派生 | §5.2、§6 要逐步对应，不能全记成本周新改动 | 保留历史区别 |

依据：本地规范修改记录、§3.7 伪代码及 §6.1。官方仓库可定位，但本轮未确认最新标签/提交、修复状态及与 liboqs 的映射。

官网对象长度索引，单位字节：

| 参数集 | 封装公钥 | 默认种子私钥 | 密文 | 共享秘密 |
|---|---:|---:|---:|---:|
| HQC-1 | 2241 | 32 | 4433 | 32 |
| HQC-3 | 4514 | 32 | 8978 | 32 |
| HQC-5 | 7237 | 32 | 14421 | 32 |

来源：https://pqc-hqc.org/ 。这是原语对象长度，不能当作完整握手长度或整个用户状态；还需计身份材料、签名、随机数、时期、临时公钥、确认标签和编码。

### 4.3 现稿两处具体技术核对

**位置一：sections/05_protocol.tex，约 215—217 行，种子扩展原式完整保留：**

    \State $\sigma_i^{I,e}\gets
      \mathsf{XOF}_{\mathrm{HQC}}
      (\mathsf{seed}_i^{I,e},\ell_{\mathrm{seed}})$

【技术条件】中文理解：将身份密钥种子扩展成 HQC 后续材料。**必须核对，非风格选择：** 此处没有显式体现标准中的 k/8 字节；先检查 XOF 抽象定义是否已内含该动作，不能只因字符缺失就断言实现错误。需要交代完整输入、编码与输出，再核对采样次序。影响密钥对和兼容性，不能作为普通润色直接改。D-015 要求区分本文的 KGC.IdentityKeyGen（KGC 身份密钥生成）包装与标准无外部输入的 Keygen，不虚构标准 KeyGenFromSeed 接口。

**位置二：sections/06_security_analysis.tex，104—106 行，引理 3 首句完整保留：**

“After Lemma~2, the internal message underlying either identity-related contribution has the distribution used by standard HQC encapsulation; the remaining HQC-2025 operations are unchanged.”

中文理解：经过引理 2，两条身份相关贡献的内部消息具有标准封装分布，其余 HQC-2025 操作不变。

【技术条件】**必须核对，非风格选择：** 该句依赖引理 2，且绑定 HQC-2025。当前对齐目标为 2026-11-09 版本，应核对内部消息、盐值、公钥吸收、派生、失败分支与模拟。仅改年份不能使归约成立。影响引理适用范围、主定理及条件 QROM，未经确认不改。

补充：实际 references.bib 中 HQC2026 已写为 “Version 5.1, 9 November 2026”。不把此条误报为仍是 10 月版本，也不把引用更新当作证明和实现完成迁移。

## 5. 创新性与证明的集中判断

| 主张 | 已有工作 | 本文可能的差异及结果 | 缺失证据 |
|---|---|---|---|
| 长期秘密混入随机性 | PQNoise 的 SEEC | HQC 内部消息处理与 KGC 派生关系 | 抽象映射及隐藏归约 |
| 多贡献，一个隐藏来源 | PQNoise、多输入 KDF | 固定贡献方向、相关性与泄露路径 | 条件视图、时序、编码和组合证明 |
| 泄露抵抗、PFS | AFS-KEM、通用 AKE | 特定身份体系下的允许泄露组合 | 逐格模型对照与主定理闭合 |
| 身份认证 | 纯身份基、签名身份记录、KEM 认证 | KGC 离线生成/签署材料 | 公钥来源、托管和中心泄露边界 |
| HQC 实例与工程 | 标准、优化和攻击研究 | 专用构造与可复核端到端观察 | 固定提交/编译配置、完整成本、重测 |

**合理推断：** 最有希望的定位是受明确 KGC 辅助身份绑定需求约束的 HQC 专用构造及可复核泄露分析。若最终只是通用模式的直接实例，贡献需相应收窄；若有新归约技术或覆盖差异，须用准确命题展示。本轮不能作录用或新颖性已解决的判断。

**当前证据边界：**

- 有效研究决定尚未将引理 2/3 全部归约视为闭合。新文献不能替代模拟、碰撞/重放和查询一致性论证。
- 当前 §4 已有持续到终止历史的 freshness（新鲜性）定义，不能把旧 Test 后泄露讨论未经复核又宣布为当前已确认攻击。
- 签名身份公钥材料不等于纯身份即可公开推导公钥；KGC 离线不等于不受信任。在线验证身份材料签名也有成本，不能笼统称整个协议完全没有签名运算。
- 擦除后历史会话 PFS 不等于 PCS；条件 QROM 不等于完整后量子定理；Tamarin 符号分析不等于计算证明。
- 现稿 MixEncaps 派生增量低于 1% 的表述绑定原实验。未在新基线重测，不可标成 5.1 新实测。

## 6. 周五修改决策清单

今天是周五 2026-11-13；该清单供今天及以后周四调研后的次日评估。以下均是候选，不是已实施或新增批准决定。

| 顺序 | 章节 | 可交付内容 | 门槛/确认 |
|---|---|---|---|
| P0-1，唯一下一步 | §5.1、D-015 | 中文逐项核对种子、k/8、展开长度、私钥和采样 | 用户确认技术内容后再生成英文 TeX，由用户应用编译 |
| P0-2，依赖前项 | §5.2、§6 | 调用差异和引理 2/3 依赖表 | 遵循既有门槛，不提前启动 6-4，不宣布定理闭合 |
| P1-1 | §1—2 | PQNoise、AFS-KEM、KDF、绑定性质对照表 | 补全文，优劣同口径，创新性表述需确认 |
| P1-2 | §4、§6—7 | 泄露接口、绑定需求、持续新鲜性、符号假设对照 | 不自动扩大模型或增加假设 |
| P1-3 | 文献库 | 核对作者名、会议状态、版本 | 本轮未改 bib，确认后另行处理 |
| P2，安全口径固定后 | §8、摘要和结论 | 固定实现/编译器/缓存策略、完整通信和重测计划 | 区分实测、解析和文献报告数字 |
| 跟踪 | 规范和新论文 | NIST、官方代码、最新全文/勘误 | 没有有价值变化时不凑数 |

**对 CJE 的含义：** 官方范围含 Cryptography & Information Security（密码学与信息安全），选题属于范围；这不等于录用判断，不提供未核验分区或接受率。当前应把“问题—机制—保证—证据—边界”对应清楚，完成与通用 AKE 的比较及现有归约，再固定实现重测。添加更多场景文章或功能不能替代这些工作。

官方来源：https://www.sciopen.com/journal/join_journal/about_journal?id=1889956098400243714&issn=1022-4653

## 7. 本轮交付及周期安排

- 周期任务 hqc-ake-cje 已改为每周四北京时间 09:00；下次计划 2026-11-19 09:00。今天已完成首轮，不等下周。
- 周四交付增量研究、周五候选修改清单和周六组会提纲；用户明确确认实际投稿完成或要求停止时再暂停，不把写完/编译完成当已投稿。
- 新增独立报告、跟踪登记、2026-11-14 组会提纲；tmp/research_20261113 中另有规范文本与文件指纹中间材料。
- 未修改正式稿、协议、模型、假设、定理、创新性、参考文献库、实验或权威状态/决定/修订日志。建议没有登记为已实施。
- 没有运行 LaTeX 编译或新实验；没有源码修改需编译验收。正式文件前后 SHA-256 比较记录在跟踪登记。
- **下一轮唯一最高优先级：按 D-015 完成 §5.1 对 2026-11-09 HQC 5.1 原算法的中文核对，再由用户确认。**
