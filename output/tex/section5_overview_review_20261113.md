# 第五节开头与总览图：待确认候选

本轮仅生成独立候选，未替换正式源码。图的职责是展示阶段、消息方向、本地算法调用和接受位置；算法表承担内部计算。以下按原文顺序保留句子。

## 总述逐句审阅

1. 原文：The protocol consists of an offline identity-provisioning phase and a three-message online exchange, as illustrated in Fig.~\ref{fig:protocol-sequence}.

中文理解：协议包括离线身份配置阶段和三消息在线交换，见图1。

判断：可保留。两个阶段与5.1、5.2对应，语法和技术关系清楚。没有必须修改的问题。

2. 原文：During provisioning, the KGC derives users' identity keys and signs the corresponding public identity records.

中文理解：配置期间，KGC派生用户身份密钥，并对相应身份公开记录签名。

判断：可保留。【可压缩或合并】与5.1首段的派生、签发说明有交叉，但此句在总览中补出离线阶段的主体和主要操作；当前候选保留，不为压缩删除。若以后压缩，须连同5.1导语一起衡量。

3. 原文：The online exchange uses users' identity keys together with an ephemeral HQC key pair to establish a session key and exchange key-confirmation tags.

中文理解：在线交换使用用户身份密钥和临时HQC密钥对建立会话密钥，并交换密钥确认标签。

判断：原句可理解；风格选择。修改后将identity keys与离线配置的产出相衔接，并将建立密钥、交换标签分别写为派生和密钥确认。不是必须纠正的术语错误。

建议：The online exchange uses the provisioned identity keys and an ephemeral HQC key pair to derive a session key and perform key confirmation.

中文：在线交换使用已配置的身份密钥和临时HQC密钥对派生会话密钥，并执行密钥确认。

影响：不改变密钥类型、计算、确认标签或接受时点；不增加认证定理或安全性结论。

## 原图注逐句审阅

1. 原文：Offline identity provisioning and a successful online exchange.

中文：离线身份配置与一次成功的在线交换。

判断：可保留，风格选择。候选改为Protocol overview: offline identity provisioning and a successful three-message exchange.，点明该图是总览并写明三消息。successful保留，未将该图表述为所有网络执行轨迹。

2. 原文：The online algorithm references identify the local computations associated with each message.

中文：在线算法引用指出与各条消息相关的本地计算。

【可压缩或合并】候选改为Algorithm references identify the local computations.，同时涵盖离线和在线侧的算法引用。仅修改图注覆盖范围，不新增计算。

3. 原文：Arrows represent the send operations within these algorithms.

中文：箭头表示这些算法中的发送操作。

【技术条件】须保留发送语义，不能改成发送即保证接收。候选用Arrows denote send operations.，只压缩措辞。

4. 原文：Acceptance occurs locally at the marked positions.

中文：接受事件在标示的位置由本方发生。

【技术条件】须保留本地接受及位置说明。候选用dots mark local acceptance.明确图中的点。与前句合为Arrows denote send operations; dots mark local acceptance.

## 图中改动与边界

- 左侧KGC框列Setup、IdentityKeyGen、IssueIPM及自动算法引用；加入原图缺少的Setup算法引用。
- 公开材料与私密材料列在KGC框外，位于用户框之前；所有下标、上标保留。
- 右侧仍保留InitiatorStart、ResponderReply、InitiatorFinish、ResponderFinish及自动算法引用。保持各调用与收发次序对应。
- 三条消息字段逐项保持原样；不迁入封装或密钥派生的内部计算。
- 保留A在发送M3后接受、B在验证tau_A后接受的不同位置。不推导或暗示A接受必然意味着B已接受。
- 图中文字仍为9pt，黑白、矢量TikZ。保留官方类与样式。减少的是纵向空档，属于本轮版面选择，不是CJE要求。
- 5.1、5.2以及后续章节源码不因本候选改变。


## 构建与范围核查

- 本候选只覆盖第五节总述和总览图。5.1、5.2及后续第五节正文与输入版本逐字一致（文本换行按读取方式统一）。
- 图中7处算法引用有效，三条消息字段与原图一致。第8–10页32个内部链接目标有效。
- 独立XeLaTeX连续编译通过，21页；无未定义引文、重复标签或非页眉越界。渲染检查总述所在第8页与图所在第9页。
- 正式主文件、第五/六节、官方类/样式、参考文献及正式PDF指纹未变。仅在预览中沿用上一轮已交付的第六节两处组合式定位修正，不将其计入本轮图文改动。其他章节原有四个未定义目标仍保留：eq:exp-k1, eq:exp-k2, eq:hidden-source-coverage, tab:exposure-matrix。
- 候选图仍可按用户反馈修改；未登记正式应用，未改变研究技术状态或安全结论。
- 预览PDF SHA-256：1BBC60ACCD9B7A9EBC0ADB0488CEBC2CD9203F9696716E34EC485821BA4BB31E
