# 第 2 节措辞精度修改对照

## 1 格基 ID-AKE 表述

**原文**

Islam and Zeadally proposed a lattice-based identity-based authenticated key agreement for two parties `\cite{IslamZeadally2020}`.  
Islam 和 Zeadally 提出了基于格的两方身份基认证密钥协商方案。

**替换稿**

Islam and Zeadally proposed a two-party identity-based AKE based on lattice assumptions `\cite{IslamZeadally2020}`.  
Islam 和 Zeadally 基于格困难性假设构造了一个两方身份基 AKE 协议。

【可压缩或合并】压缩叠加的修饰语，保留两方设定、身份基认证和格困难性假设。

## 2 模型沿革与本文泄露接口

**原文**

Section 4 draws on ID-eCK analyses of long-term and ephemeral secret exposure and distinguishes disclosure of the KGC master secret from disclosure of its signing key `\cite{HuangCao2009,FujiokaEtAl2013IdECK}`.  
第 4 节借鉴 ID-eCK 对长期与临时秘密泄露的分析，并分别处理 KGC 主秘密和签名密钥的泄露。

**替换稿**

Section 4 draws on ID-eCK analyses of long-term and ephemeral secret exposure `\cite{HuangCao2009,FujiokaEtAl2013IdECK}`.  
第 4 节借鉴 ID-eCK 对长期与临时秘密泄露的分析。  
The model separately accounts for disclosure of the KGC master secret and disclosure of its signing key.  
本文模型分别处理 KGC 主秘密与签名密钥的泄露。

【技术条件】把引用限定在 ID-eCK 模型沿革上，另句说明本文对两种 KGC 秘密泄露的区分。

## 3 LaTLS 的段落功能

**原文**

LaTLS applies eCK to an NTRU-based TLS proxy handshake with an online intermediary `\cite{ZhangChengLi2022LaTLS}`.  
LaTLS 使用 eCK 模型分析包含在线代理的 NTRU 格基 TLS 握手。

**替换稿**

LaTLS illustrates the use of eCK for an NTRU-based TLS handshake with an online proxy `\cite{ZhangChengLi2022LaTLS}`.  
LaTLS 展示了 eCK 在含在线代理的 NTRU 格基 TLS 握手中的应用。

【可压缩或合并】删去 `proxy` 与 `online intermediary` 的重复表义，保留 LaTLS 的在线参与方及模型范围。

## 4 MixEncaps 与接收端解封装

**原文**

MixEncaps adapts this idea to the two encapsulations addressed to long-term HQC public keys by deriving only the internal message and retaining independent salt sampling and the HQC v5.1 decapsulation interface `\cite{HQC2026}`.  
本文的 MixEncaps 将这一思路用于两路面向长期 HQC 公钥的封装，仅派生内部消息，并保留独立采盐和 HQC v5.1 的规范解封装接口。

**替换稿**

MixEncaps applies this approach to the two encapsulations to long-term HQC public keys, deriving the internal message and sampling the salt independently.  
MixEncaps 将这一思路用于两路面向长期 HQC 公钥的封装，派生内部消息并独立采样盐。  
The recipients decapsulate the resulting ciphertexts using the HQC v5.1 algorithm `\cite{HQC2026}`.  
接收方使用 HQC v5.1 规范的解封装算法处理所得密文。

【技术条件】区分发送端的内部消息派生及盐采样与接收端的规范解封装。将规范引文放在实际调用处。

## 5 pMAKE 的对端后指定

**原文**

pMAKE combines static and ephemeral key material at the interface of an authenticated forward-secure KEM (AFS-KEM) and allows the peer’s identity and static public key to be specified after session initiation `\cite{ZhaoEtAl2026PMAKE}`.  
pMAKE 在认证前向安全 KEM（AFS-KEM）的接口处组合静态与临时密钥材料，并允许在会话开始后指定对端身份和静态公钥。

**替换稿**

pMAKE combines static and ephemeral key material through an authenticated forward-secure KEM (AFS-KEM).  
pMAKE 通过认证前向安全 KEM（AFS-KEM）组合静态与临时密钥材料。  
In its post-specified-peer setting, the peer’s identity and static public key are unknown at session initiation `\cite{ZhaoEtAl2026PMAKE}`.  
在其对端后指定设定下，会话开始时对端身份和静态公钥未知。

【技术条件】直接写明对端后指定模型的初始状态，使这一条件与下一句的测试时点各自明确。

## 6 经典与量子证明范围

**原文**

Section 6 analyzes security in the classical ROM and outlines the requirements for a QROM extension in Section 6.6.  
第 6 节在经典 ROM 下分析安全性，并在第 6.6 节说明扩展至 QROM 所需的条件。

**替换稿**

The security analysis of the proposed protocol is in the classical ROM.  
本文协议的安全分析在经典 ROM 下进行。  
Section 6.6 discusses the requirements for an extension to the QROM.  
第 6.6 节讨论将分析扩展至 QROM 所需的条件。

【可压缩或合并】消除相邻的两次节号提示，保留经典证明与量子扩展要求的边界。
