# KEM构造与身份基AKE安全模型：第一手文献核对（2026-11-13）

范围：回应用户询问KEM构造是否已有身份基AKE安全模型。只读核对，不更换本文模型，不将跨文献对照当作已完成的强弱证明。当前第四节SHA-256：9D0FA07BA5403DDEFF68AAE07DD8F01DE264A73F54D5710FE19BABBA56390EBD。

## 已读取并核验的来源

1. Atsushi Fujioka, Koutarou Suzuki, Keita Xagawa, Kazuki Yoneyama. Strongly Secure Authenticated Key Exchange from Factoring, Codes, and Lattices. IACR ePrint 2012/211。后续期刊版本的书目对应Designs, Codes and Cryptography 76(3):469–504 (2015), DOI 10.1007/s10623-014-9972-2。本次实际读取ePrint全文，不将期刊版视为逐字比对完成。
   - 来源：https://eprint.iacr.org/2012/211.pdf
   - §2.3/Definition 3：id-CK+模型及主秘密泄露情形。
   - §4.1/Definition 9：身份基KEM的四算法接口；封装输入为主公钥和身份，非本文签发独立身份公钥的同一接口。
   - §4：从IB-KEM构造ID-AKE。
   - §2.2：SessionStateReveal包含中间计算结果，受完成状态及即时擦除条件约束；不得等同于本文仅揭示独立随机输入的接口。

2. Yuki Okano, Junichi Tomida, Akira Nagai, Kazuki Yoneyama, Atsushi Fujioka, Koutarou Suzuki. Revocable Hierarchical Identity-Based Authenticated Key Exchange. ICISC 2021会议论文，后续论文集2022年出版；本次实际读取会议主办方公开PDF。
   - 来源：https://journal-home.s3.ap-northeast-2.amazonaws.com/site/icisc2021/presentation/paper_41.pdf
   - §1.2及§2：rhid-eCK定义，以id-eCK为出发点增加层次和撤销对应秘密类别。
   - §3及Theorem 1：从RHIB-KEM与普通KEM等原语构造协议并给出条件性安全定理。
   - §1.2明确区分CK+与eCK，不能因KEM构造自动判定id-CK+覆盖id-eCK。
   - 本文无相同的层次委派体系，不直接移植rhid-eCK全部定义。

3. Christopher Battarbee, Christoph Striecks, Ludovic Perret, Sebastian Ramacher, Kevin Verhaeghe. Quantum-safe hybrid key exchanges with KEM-based authentication. EPJ Quantum Technology 12:128, 2025-11-10。
   - 来源：https://link.springer.com/article/10.1140/epjqt/s40507-025-00425-3
   - 读取公开正文摘要及引言/框架说明。Muckle#在混合AKE框架下使用KEM认证；作为近期普通KEM认证参照，不能称为身份基ID-eCK模型。

## 与当前论文的初步对应

| 对象 | 本文已有设计 | 文献核对带来的检查任务 |
|---|---|---|
| 身份机制 | KGC派生身份HQC密钥并签发IPM；在线使用验证后的独立封装公钥 | IB-KEM的mpk+ID接口不能直接视为本文接口，需单独建立身份与公钥绑定的模型 |
| 临时泄露 | 第四节E包含独立采样输入，不直接返回中间共享秘密/PRK/确认密钥 | 与CK+的SessionStateReveal不同，不可只改名称迁移 |
| 轮次与接受 | 三消息，计算密钥和接受分开 | 核对completed、partner及挑战/揭示资格，保留A发送M3后接受、B验证M3后接受 |
| 主秘密与签名密钥 | 分别查询，签名泄露后有G条件 | 不能借用IB-KEM主秘密泄露定理宣称本文全面KGC攻陷安全 |

## 当前结论与未完成事项

已核验：存在面向身份基KEM构造的ID-AKE模型及定理；eCK路线也能承载KEM/PKE构造，不能把KEM与id-CK+绑定为唯一选择。

合理建议：保留用户确认的原始ID-eCK核对目标，同时增加FSXY的KEM状态/随机输入和临时密钥处理对照；不因更易引用而换模型。

未完成：本轮Huang–Cao ePrint 2008/224在网页和公开请求中受403/访问检查限制，尚未完成其原文逐条核对；此前关于其确切查询和主秘密揭示的细节，暂不作为本报告的已核验事实。后续应取得可读原文后完成原始ID-eCK—本文对照。未完成本文模型的完整语义审计、模型强弱归约或安全证明。

本轮未修改论文、参考文献或三个工作文档；第四节结构及模型基准尚未因本报告改变。下一步仍为原始ID-eCK逐项对照，加入上述KEM相关核查列。
