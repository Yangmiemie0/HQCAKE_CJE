# 基于 HQC 公钥加密的三消息认证密钥交换

2026-12-08 确认的设计基线。本文档用于后续论文讨论、证明与实现。现有论文中的安全定理和实验结果对应原协议，新版本的归约和性能需要独立核验。

## 1. 设计范围

- 沿用现稿的密钥生成中心（KGC）、身份与时期配置、签名与身份公钥材料（IPM）验证。长期 HQC 种子由 KGC 配置，用户从已有种子本地派生解密材料和拒绝秘密 $\sigma$。发起方从本地新鲜种子生成临时密钥和相应的拒绝秘密。
- 保留 $M_1,M_2,M_3$、两条长期公钥路径、一条临时公钥路径，以及双方原有的会话接受时点。
- 握手中直接使用 HQC 公钥加密（HQC-PKE）。三路分别采样独立盐，接收方均完成完整重加密校验。校验选出的三份材料进入协议的统一密钥派生。
- 论文将身份层描述为 KGC 辅助的身份绑定。原型采用 ML-DSA 签发 IPM，编码基路线指握手中的密钥建立机制。

## 2. 标准 HQC 公钥加密与解密（论文 §3）

采用 HQC v5.1 §3.6。记 $\mathsf{T}(a)=\operatorname{Truncate}(a,\ell)$，其中 $\ell=n-n_1n'_2$，$\operatorname{Encode}_{\mathcal C}$ 和 $\operatorname{Decode}_{\mathcal C}$ 分别表示 HQC 级联码的编码和译码。向量加法和乘法按规范在二元准循环环中解释。

### 加密

输入接收者的公钥 $pk=(\mathsf{seed}_{\mathrm{ek}},s)$、明文 $m$ 和加密种子 $\theta$。

1. 用 $\mathsf{seed}_{\mathrm{ek}}$ 初始化可扩展输出函数（XOF），按规范 `SampleVect` 展开公开向量 $h$。
2. 用 $\theta$ 初始化独立的 XOF 状态，按规范顺序从同一持续更新的状态采样 $r_2,e,r_1$，对应重量为 $\omega_r,\omega_e,\omega_r$。
3. 计算密文主体 $(u,v)$。

$$
u=r_1+hr_2,\qquad v=\operatorname{Encode}_{\mathcal C}(m)+\mathsf T(sr_2+e).
$$

### 解密

输入接收者自己的解密材料和密文主体 $(u,v)$。接收者按规范从自己的解密种子重建秘密向量 $y$，计算候选明文：

$$
m'=\operatorname{Decode}_{\mathcal C}\bigl(v-\mathsf T(uy)\bigr).
$$

公钥满足 $s=x+hy$。诚实加密时，译码输入为 $\operatorname{Encode}_{\mathcal C}(m)+\mathsf T(xr_2-r_1y+e)$。因此解密依赖级联码纠错，协议随后检查候选明文与收到的密文是否一致。

[HQC v5.1 规范，§3.6–3.7](https://pqc-hqc.org/doc/hqc_specifications_v5.1.pdf)

## 3. 混合明文、带盐加密与接收校验（论文 §5）

### 两条长期路径的明文

令 $\mathcal I=(\mathsf{IM}_A^{e_A},\mathsf{IM}_B^{e_B})$ 为验证后的有序身份描述符。$s_i^{\mathrm{mix},e_i}$ 是发送方的长期混合秘密，$r_i^{\mathrm{mix}}$ 是发送方本次独立采样的私有混合随机量。$N_A,N_B$ 是双方公开会话随机数。$\operatorname{Encode}$ 表示现稿的无歧义结构化编码。

$$
\begin{aligned}
\mathsf{ctx}_1&=\operatorname{Encode}(\mathsf{suiteID},\mathsf{role}_A,\mathcal I,N_A,pk_A^E),\\
\mathsf{ctx}_2&=\operatorname{Encode}(\mathsf{suiteID},\mathsf{role}_B,\mathcal I,N_A,N_B,pk_A^E,C_1),\\
m_1&=H_{\mathrm{mix}}\bigl(\operatorname{Encode}(\mathsf{DST}_{\mathrm{mix},1},s_A^{\mathrm{mix},e_A},r_A^{\mathrm{mix}},\mathsf{ctx}_1)\bigr),\\
m_2&=H_{\mathrm{mix}}\bigl(\operatorname{Encode}(\mathsf{DST}_{\mathrm{mix},2},s_B^{\mathrm{mix},e_B},r_B^{\mathrm{mix}},\mathsf{ctx}_2)\bigr).
\end{aligned}
$$

两个混合输出均取 HQC 明文长度 $L_m=\lceil k/8\rceil$ 字节。Bob 从同一明文空间独立均匀采样第三路秘密 $m_3$。$C_1$ 在 $\mathsf{ctx}_2$ 中指通过公开格式检查的完整密文编码，包含盐，因此计算 $m_2$ 时只依赖 $C_1$ 的公开数据。

### 三路共用的加密和校验

发送方对第 $j$ 路独立均匀采样 16 字节盐 $\rho_j$，按 HQC v5.1 §3.7 的输出划分计算：

$$
(\_,\theta_j)=G(H(pk_j)\parallel m_j\parallel\rho_j),\qquad
(u_j,v_j)=\operatorname{HQC\text{-}PKE.Encrypt}(pk_j,m_j;\theta_j),\qquad
C_j=(u_j,v_j,\rho_j).
$$

上式第一项输出不进入密钥派生。发送方保留 $m_j$ 供本地握手派生。接收方按 §3 解出候选 $m'_j$，以该候选、原盐和自己的公钥重建 $\theta'_j$，完整重算 $(u'_j,v'_j,\rho_j)$ 并比对。格式检查包括字段长度和规范编码。对格式合法的密文，按常量时间规则选取派生材料：

$$
z_j=\begin{cases}
m'_j,&\text{候选明文有效且完整密文比对通过},\\
\operatorname{Trunc}_{L_m}\bigl(J(H(pk_j)\parallel\sigma_j\parallel C_j)\bigr),&\text{否则}.
\end{cases}
$$

$\sigma_j$ 属于该路的接收密钥，由接收者从本地已有种子派生。备用值使用完整收到的密文字节。$\operatorname{Trunc}_{L_m}$ 取前 $L_m$ 字节，与 HQC 中的向量截断 $\mathsf T$ 是两个操作。备用值的长度和选择属于本文协议接口。对格式合法的密文，单路校验失败后继续派生，握手不单独发出该路失败通知。

## 4. 在线三消息流程

双方可以提前验证可获得的对端 IPM。使用缓存时，端点把结果与本次选定或收到的身份记录对齐，并按原规则检查时期、有效期和适用的撤销信息。Bob 从 $M_1$ 携带的 Alice 的 IPM 读取所声明的发起方身份和时期。

| 时点 | 发送和接收操作 | 派生材料或接受事件 |
|---|---|---|
| Alice 发送 $M_1$ | Alice 验证身份材料，生成临时密钥对和 $N_A$，计算 $m_1$，用 Bob 的长期公钥生成 $C_1$。发送 $(\mathsf{suiteID},\mathsf{IPM}_A^{e_A},ID_B,e_B,N_A,pk_A^E,C_1)$。 | Alice 保存 $m_1$、临时解密状态和握手记录。 |
| Bob 发送 $M_2$ | Bob 解析 $M_1$，核对套件、目标身份和时期，验证所用 IPM，并采样 $N_B,r_B^{\mathrm{mix}},m_3$。随后可并行计算三路：用自己的长期私钥处理 $C_1$，用 Alice 的长期公钥加密 $m_2$ 得到 $C_2$，用 Alice 的临时公钥加密 $m_3$ 得到 $C_3$。发送 $(ID_B,e_B,N_B,C_2,C_3,\tau_B)$。 | 三路完成后以 $(z_1,m_2,m_3)$ 派生暂定密钥和确认密钥，再生成 $\tau_B$。Bob 等待 $M_3$。 |
| Alice 发送 $M_3$ | Alice 解析 $M_2$，核对身份、时期和会话状态。两条接收路径可并行，她分别用自己的长期私钥和临时私钥处理 $C_2,C_3$。验证 $\tau_B$ 通过后发送 $(\tau_A)$。 | Alice 以 $(m_1,z_2,z_3)$ 派生密钥及确认密钥。验证 $\tau_B$ 且本地成功发出 $M_3$ 后，Alice 接受。 |
| Bob 接收 $M_3$ | Bob 在对应会话中解析并验证 $\tau_A$。 | 验证通过后 Bob 接受。任一端会话结束时擦除相应会话秘密和中间量，成功时保留输出会话密钥。 |

并行分支在本地阶段结束前汇合，再统一更新会话状态和发消息。生成 $C_2$ 依赖 $C_1$ 的公开编码，Bob 构造 $\tau_B$ 还依赖从 $C_1$ 校验选出的 $z_1$。伪代码可以标注并行关系，初版实现可顺序执行。并行时延收益以实际并行原型的同条件测量为依据。

## 5. 握手记录、派生和确认

令 $\mathcal V_i=(\mathsf{role}_i,\mathsf{IM}_i^{e_i},N_i)$，$\mathcal P=(\mathcal V_A,\mathcal V_B,pk_A^E,C_1,C_2,C_3)$。三路公开来源 $\mathcal S_j$ 依次是 $(pk_B^I,C_1),(pk_A^I,C_2),(pk_A^E,C_3)$。

$$
\begin{aligned}
c_j&=\operatorname{Encode}(\mathsf{DST}_{\mathrm{src},j},\mathsf{suiteID},\mathcal S_j),\\
\mathsf{th}&=H_{\mathrm{tr}}\bigl(\operatorname{Encode}(\mathsf{DST}_{\mathrm{AKE}},\mathsf{suiteID},\mathcal P)\bigr),\\
\mathsf{PRK}&=H_{\mathrm{comb}}\bigl(\operatorname{Encode}(\mathsf{DST}_{\mathrm{combine}},\mathsf{suiteID},(j,w_j,c_j)_{j=1}^{3})\bigr).
\end{aligned}
$$

每端以自己的三份材料填入 $w_1,w_2,w_3$。使用 HKDF-Expand（密钥扩展）分别生成 $\widetilde{SK}, k_A,k_B$，扩展信息按现稿编码独立用途标签、$\mathsf{th}$ 和目标长度。确认值为：

$$
\tau_B=\operatorname{MAC}_{k_B}(\operatorname{Encode}(\mathsf{DST}_B,\mathsf{th})),\qquad
\tau_A=\operatorname{MAC}_{k_A}(\operatorname{Encode}(\mathsf{DST}_A,\mathsf{th},\tau_B)).
$$

诚实执行且三路正确恢复时，双方的 $w_j$ 分别等于同一个 $m_j$，公共握手记录一致，因此派生相同的会话密钥和确认密钥。格式检查失败、确认失败或本地发送失败时，按对应本地阶段终止。Alice 的本地接受事件不以 Bob 已收到 $M_3$ 为前提。

## 6. 后续证明与论文分工

- §3 展开标准 HQC-PKE 的加密和解密。§5 说明混合明文、带盐一致性校验、失败处理及协议派生。算法之间统一复用加解密定义。
- §6 优先重建三路贡献的保护论证。旧引理替换标准封装输出，新版需要处理经校验的明文或备用材料进入握手派生。重点检查接收主动输入、Bob 在 $M_2$ 与 $M_3$ 之间的暂定密钥测试、双向确认和基于秘密擦除的前向保密。沿用现有模型作为证明目标，适用范围以新归约为准。
- §7 以原封装协议作为对照，区分原语耗时、本地握手耗时和网络时延。完整重加密是本文档的算法基线。利用译码中间量的等价校验属于单独的实现候选，代数等价性已有推导，常量时间实现及性能收益待验证。
- 相关工作中，米瑞琪等提供了将公钥加密和校验衔接到协议密钥派生的先例。论文拟强调 HQC 的具体实例化，以及当前混合泄露模型下的安全性论证。作为论文贡献的表述以证明和实验结果为依据。

[现稿系统与安全模型](../../sections/04_system_model.tex) · [现稿协议](../../sections/05_protocol.tex) · [现稿安全分析](../../sections/06_security_analysis.tex) · [米瑞琪等，图 4–5](https://rjxb.alljournals.cn/jos/article/pdf/7393)
