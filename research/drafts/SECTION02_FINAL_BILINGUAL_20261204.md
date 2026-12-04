# 2 Related Work（相关工作）

Authentication in KEM-based authenticated key exchange (AKE) depends on how peers obtain authenticated public keys and how the handshake uses the shared secrets from encapsulation.  
在基于密钥封装机制（KEM）的认证密钥交换（AKE）中，握手认证取决于端点如何取得经过认证的对端公钥，以及握手如何使用封装所得的共享秘密。

Table 1 compares how representative protocols provision those keys, use KEMs in the handshake, and analyze the resulting security guarantees.  
表 1 比较代表性协议的密钥配置方式、握手中的 KEM 用法及安全分析。

**Table 1. Comparison of KEM-based authenticated key exchange protocols.**

| Protocol | Key provisioning | KEM use | Model or method | Assessed properties |
|---|---|---|---|---|
| FSXY `\cite{FujiokaEtAl2012}` | GC: authenticated public keys<br>ID-GC: identity private keys | Two static encapsulations with derived coins<br>One ephemeral encapsulation | CK⁺ / id-CK⁺<br>Standard model | Session-key secrecy |
| KEMTLSᵃ `\cite{SchwabeEtAl2020}` | Certified static KEM keys | Static KEM authentication<br>Ephemeral KEM | Multi-stage AKE | Stage-key secrecy<br>Server authentication |
| PQNoise (IK) `\cite{AngelEtAl2022}` | Known responder public key<br>Encrypted initiator static public key | SEEC-derived coins for key generation and encapsulation | fACCE | Stage-wise authentication and confidentiality |
| pMAKE `\cite{ZhaoEtAl2026PMAKE}` | Post-specified peer<br>Authenticated static public keys | Combined static and ephemeral keys (AFS-KEM) | Post-id eCK-PFS<br>ROM and QROM | Key secrecy with PFS<br>Explicit authentication |
| Muckle# `\cite{BattarbeeEtAl2025}` | Authenticated static keys | Long-term HQC in prototype | HAKE | Final master-secret secrecy |
| HqcLethe `\cite{WongGleissenthall2026HqcLethe}` | Known server ML-KEM public key<br>Anonymous client | Static ML-KEM authentication<br>Streamed ephemeral HQC with standard decapsulation | SSProve (computational)<br>ProVerif (symbolic) | Masked-stream leakage simulation<br>Session secrecy, server authentication and forward-secrecy boundary |
| TriQ-KEXᵇ `\cite{LuoEtAl2026TriQKEX}` | Endpoint-generated static keys | Ordinary static decapsulation<br>Weakened ephemeral decapsulation | FSXY CK⁺ framework | Conditional session-key secrecy claim |
| **This work** | KGC-derived user secrets<br>KGC-signed IPM | Two static-key MixEncaps calls<br>One ephemeral HQC encapsulation<br>Standard HQC decapsulation for all three | Adapted id-eCK<br>Classical ROM | Session-key indistinguishability<br>Mutual authentication and key confirmation<br>Erasure-based forward secrecy |

The listed properties are selected results under each work’s own model.

ᵃ The KEMTLS row summarizes the analyzed server-authenticated handshake. Appendix C of the cited full version sketches a mutual-authentication extension.

ᵇ TriQ-KEX is a first-round candidate submission to the ICCS NGCC call (kex-09).

**表 1　基于 KEM 的认证密钥交换协议比较**

| 协议 | 密钥配置 | KEM 用法 | 模型或方法 | 考察性质 |
|---|---|---|---|---|
| FSXY | GC：经认证的公钥<br>ID-GC：身份私钥 | 两路静态封装使用派生随机量<br>一路临时封装 | CK⁺／id-CK⁺<br>标准模型 | 会话密钥保密性 |
| KEMTLSᵃ | 经证书认证的静态 KEM 密钥 | 静态 KEM 认证<br>临时 KEM | 多阶段 AKE | 阶段密钥保密性<br>服务器认证 |
| PQNoise（IK） | 预知响应方公钥<br>加密传输发起方静态公钥 | 通过 SEEC 派生密钥生成与封装随机量 | fACCE | 分阶段认证与机密性 |
| pMAKE | 对端后指定<br>经认证的静态公钥 | 通过 AFS-KEM 组合静态与临时密钥 | 后指定身份的 eCK-PFS<br>经典和量子随机预言机模型 | 含前向保密的密钥保密性<br>显式认证 |
| Muckle# | 经认证的静态密钥 | 原型采用长期 HQC | 混合 AKE（HAKE） | 最终主秘密的保密性 |
| HqcLethe | 预知服务器 ML-KEM 公钥<br>匿名客户端 | 静态 ML-KEM 认证<br>流式临时 HQC 与标准解封装 | SSProve（计算）<br>ProVerif（符号） | 掩码流泄露模拟<br>会话密钥保密性、服务器认证及前向保密边界 |
| TriQ-KEXᵇ | 端点自行生成静态密钥 | 常规静态解封装<br>弱化的临时解封装 | FSXY CK⁺ 框架 | 条件性会话密钥保密主张 |
| **本文** | KGC 派生用户秘密<br>KGC 签发 IPM | 两路面向静态公钥的 MixEncaps<br>一路临时 HQC 封装<br>三路共用标准 HQC 解封装 | 适配的 id-eCK<br>经典 ROM | 会话密钥不可区分性<br>双向认证与密钥确认<br>基于擦除的前向保密 |

表中列出各项工作在自身模型下的代表性结果。

ᵃ KEMTLS 行对应原文安全分析覆盖的服务器认证握手。所引完整版的附录 C 概述了双向认证扩展。

ᵇ TriQ-KEX 是商用密码标准研究院（ICCS）新一代商用密码算法全球征集（NGCC）的第一轮候选提交，编号为 kex-09。

## 2.1 Identity-Based AKE（身份基认证密钥交换）

Early pairing-based identity-based AKE schemes rely on a trusted authority to issue identity private keys `\cite{ChenKudla2003,McCullaghBarreto2005}`.  
早期基于双线性配对的身份基 AKE 由可信中心签发身份私钥。  
Islam and Zeadally proposed a two-party identity-based AKE based on lattice assumptions `\cite{IslamZeadally2020}`.  
Islam 和 Zeadally 基于格困难性假设构造了一个两方身份基 AKE 协议。  
Chang et al. identified an impersonation flaw in that construction and proposed a certificate-based migration in which devices generate their own signing keys `\cite{ChangHsuTso2026}`.  
Chang 等指出该构造存在冒充问题，并提出由设备自行生成签名密钥的证书式迁移方案。

Chen et al. use a trusted authority to derive Falcon signing keys and authenticate their public-key bindings `\cite{ChenEtAl2026FalconBinding}`, whereas KEMTLS allows endpoints to generate and retain their own static decapsulation keys and obtain certificates for the corresponding public keys `\cite{SchwabeEtAl2020}`.  
Chen 等由可信中心派生 Falcon 签名密钥，并认证身份与相应公钥的绑定。KEMTLS 中，端点可以自行生成和持有静态解封装密钥，并为对应公钥取得证书。  
The present protocol uses an offline key generation center (KGC) to derive users’ long-term secrets and sign identity public material (IPM) binding each identity and epoch to a long-term HQC public key.  
本文由离线密钥生成中心（KGC）派生用户长期秘密，并签发身份公钥材料（IPM），将用户身份和时期绑定至长期 HQC 公钥。  
This arrangement entails key escrow because the KGC can reconstruct derivable user secrets from its master secret and the required public identity data.  
由于 KGC 可利用主秘密和所需的公开身份数据重构相应的用户长期秘密，这种配置涉及密钥托管。

Section 4 draws on ID-eCK analyses of long-term and ephemeral secret exposure `\cite{HuangCao2009,FujiokaEtAl2013IdECK}`.  
第 4 节借鉴 ID-eCK 对长期与临时秘密泄露的分析。  
The model separately accounts for disclosure of the KGC master secret and disclosure of its signing key.  
本文模型分别处理 KGC 主秘密与签名密钥的泄露。  
The model limits ephemeral reveal to specified random inputs, a distinction motivated by prior work on the scope of ephemeral-key and session-state reveal queries `\cite{Cremers2009}`.  
模型将临时揭示限定为指定的随机输入，这一区分借鉴了对临时密钥与会话状态揭示范围的既有研究。  
LaTLS illustrates the use of eCK for an NTRU-based TLS handshake with an online proxy `\cite{ZhangChengLi2022LaTLS}`.  
LaTLS 展示了 eCK 在含在线代理的 NTRU 格基 TLS 握手中的应用。

## 2.2 KEM-Based AKE（基于 KEM 的认证密钥交换）

Boyd et al. show how to assemble generic AKE protocols from modular KEM-based components `\cite{BoydEtAl2023}`.  
Boyd 等给出了利用基于 KEM 的模块化组件构造通用 AKE 协议的方法。  
FSXY derives the randomness for two static-key encapsulations from long-term secrets and fresh session randomness, using a public-key KEM for the static components of GC and an identity-based KEM (IB-KEM) for those of ID-GC `\cite{FujiokaEtAl2012}`.  
FSXY 根据长期秘密和新鲜会话随机量派生两路静态封装的随机量。其中，GC 的静态组件使用公钥 KEM，ID-GC 的静态组件使用身份基 KEM（IB-KEM）。  
With static–ephemeral entropy combination (SEEC) enabled, the IK pattern of PQNoise derives randomness for ephemeral key generation and all three encapsulations `\cite{AngelEtAl2022}`.  
启用静态与临时熵组合（SEEC）时，PQNoise 的 IK 模式为临时密钥生成和三路封装派生随机量。  
MixEncaps applies this approach to the two encapsulations to long-term HQC public keys, deriving the internal message and sampling the salt independently.  
MixEncaps 将这一思路用于两路面向长期 HQC 公钥的封装，派生内部消息并独立采样盐。  
The recipients decapsulate the resulting ciphertexts using the HQC v5.1 algorithm `\cite{HQC2026}`.  
接收方使用 HQC v5.1 规范的解封装算法处理所得密文。

pMAKE combines static and ephemeral key material through an authenticated forward-secure KEM (AFS-KEM).  
pMAKE 通过认证前向安全 KEM（AFS-KEM）组合静态与临时密钥材料。  
In its post-specified-peer setting, the peer’s identity and static public key are unknown at session initiation `\cite{ZhaoEtAl2026PMAKE}`.  
在其对端后指定设定下，会话开始时对端身份和静态公钥未知。  
Its key-secrecy analysis covers the classical and quantum random oracle models (ROM and QROM), and its test query requires local acceptance.  
其密钥保密性分析覆盖经典和量子随机预言机模型（ROM 和 QROM），测试查询要求被测会话已在本地接受。  
The experiment in Section 4 can test an eligible responder session while it awaits the initiator’s final confirmation, before the responder accepts.  
第 4 节的安全实验可在响应方等待发起方最终确认、尚未接受时，对符合测试条件的响应方会话发起测试。  
The security analysis of the proposed protocol is in the classical ROM.  
本文协议的安全分析在经典 ROM 下进行。  
Section 6.6 discusses the requirements for an extension to the QROM.  
第 6.6 节讨论将分析扩展至 QROM 所需的条件。

## 2.3 HQC in Key Establishment（HQC 在密钥建立中的应用）

HQC is a quasi-cyclic code-based KEM selected by NIST for standardization in 2025 `\cite{AguilarMelchorEtAl2018,NISTIR8545}`.  
HQC 是一种准循环码基 KEM，NIST 于 2025 年选中该方案开展标准化。  
Muckle# evaluates HQC as a long-term authentication KEM in a hybrid AKE prototype `\cite{BattarbeeEtAl2025}`, whereas HqcLethe authenticates the server with a long-term ML-KEM public key known to the client and uses HQC for ephemeral encapsulation `\cite{WongGleissenthall2026HqcLethe}`.  
Muckle# 在混合 AKE 原型中评估了 HQC 作为长期认证 KEM 的用法。HqcLethe 则用客户端预知的长期 ML-KEM 公钥认证服务器，并采用 HQC 进行临时封装。  
The HqcLethe client reassembles the streamed ciphertext before invoking standard HQC decapsulation.  
HqcLethe 的客户端重组流式传输的密文后调用标准 HQC 解封装。

TriQ-KEX instantiates the three-encapsulation FSXY arrangement over quasi-cyclic codes `\cite{LuoEtAl2026TriQKEX}`.  
TriQ-KEX 在准循环码上实例化了 FSXY 的三路封装构造。  
It uses ordinary TriQ-KEM decapsulation for the two ciphertexts addressed to long-term public keys and weakened TriQ-wKEM decapsulation for the ciphertext addressed to the ephemeral public key.  
该方案对两路面向长期公钥的密文使用常规 TriQ-KEM 解封装，并对面向临时公钥的密文使用弱化的 TriQ-wKEM 解封装。  
The present handshake uses HQC for both roles, with the same HQC v5.1 `HQC-KEM.Decaps` routine for all three ciphertexts.  
本文在长期和临时两种封装中均使用 HQC，三路密文统一调用 HQC v5.1 规范的 `HQC-KEM.Decaps` 例程。
