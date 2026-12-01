# 第3节与第5节审稿人、读者及专业性只读审阅（2026-11-13）

审阅基线为当前正式源码和用户已编译的21页PDF。第五节开头已应用最新确认稿。第三节SHA-256：ADF0BFD914AE7C571A0BC9B1823B7485AB2FCD664016314B9C5EBAE394B4512F；第五节：1A54A6C35A0B2A410B0C3E85ABD3E3EDB90198210B6B0AAE07F4199269670AFA；PDF：63F101EF827A1B7B6D5A36AC169B080B498B75DFCA7878912E660469BDC73E92。完整清单见同目录source_manifest.json。

本轮只读；未修改论文、模型、假设、定理、官方模板或状态文件。下面候选删减未应用。本次不进行整篇录用预测，也不把技术表达审阅当作完整计算安全证明或独立攻击审计。

使用已安装的研究论文写作、学术英文润色、语言自然化、论文审稿与PDF检查技能。技能路由按算法/协议论文、预备知识与构造章节、英文原稿、CJE目标处理；没有把其他学科的经验性写作模板或技能句长偏好当作密码学规范。

第一手来源：工程本地hqc_specifications_v5.1.pdf（2026-11-09），重点核对第3.1、3.6、3.7节及第41–43页；HQC官方资源页当前列出的规范日期同为2026-11-09；RFC 5869第2.3及3.3节。论文自身的参考文献条目HQC2026已更新为该版本，不再沿用状态文件中尚未更新的旧日期判断。

## 总体判断

第3节按符号、标准HQC、辅助原语与编码展开，第5节按离线配置和在线交换展开，章节职责及先后依赖已经成立。无需再为语言或版面重构整个框架。语言整体可被密码学读者理解，标准算法与本文算法、记录验证与在线认证、候选密钥与已接受密钥均有明确区分。

仍有三类完善事项：（1）明确已有执行行为的文字和记号；（2）少量已确认同义重复的可选合并；（3）不能由本轮语言审阅替代的安全证明依赖。第三类不应靠给第五节不断增加防御性解释解决。

## 审稿人视角的优先事项

1. 第3.1节失败符号说明应覆盖第五节的本地发送失败；不改变HQC标准解封装的隐式拒绝行为。
2. 第5.2节中止规则的英文须明确为检查失败或本地发送失败，而不是成功发送即中止。
3. 首次集中使用帽号贡献时解释其为本地解封装输出，不预设它等于发送端贡献。
4. 第3.2节标准正确性实验与第5节非标准种子/内部消息生成分布之间的适用性，留第六节严格核对。不能仅写三个贡献所以3delta而省略分布条件。
5. HKDF.Expand的PRK要求不仅是长度。第五节直接使用组合器输出是协议事实；组合器伪随机性及扩展假设属于第六节待核对依据，不未经确认增加Extract。
6. 第六节旧eq:combiner两处引用必须迁移到算法6第5行；其余旧目标也应进入后续第四、六节对齐。
7. F的两个分支输出长度语义，以及第六节中ell_r和lambda的代入，作为后续接口/证明依赖核对，不把尚待核对写成已确认漏洞。

## 读者视角

可以沿着第三节的原语接口进入第五节，并从图1找到算法1–3和7–10。算法4在5.1先定义、7/8再调用；混合封装、密钥派生先定义、在线阶段再调用，未发现先调用后定义造成的核心断链。表2无需收录所有局部变量；eta、xi、rec、I、V、P、X、Y等在首次使用附近定义即可。

读者仍可能在帽号K_j、字段组展开规则，以及X/Y与实际参数列表的关系处停顿。优先补一句帽号说明，保留必要的字段展开约定；不再增加新的统称层。j在不同局部作用域分别表示用户和贡献编号属于可选记号改善，不是当前公式错误。

## 术语核对

| 用语/对象 | 本轮判断 | 对应关系或边界 |
|---|---|---|
| encapsulation key（封装公钥）、decapsulation key（解封装私钥） | 可保留 | 与HQC-KEM规范密钥类型对应；PKE加密公钥/解密私钥分开 |
| pseudorandom function family（伪随机函数族） | 专业用语，可保留 | 与固定密钥确定性求值、均匀密钥下的安全性质分开；后者未在本轮证明 |
| implicit rejection（隐式拒绝） | 可保留 | KEM返回拒绝密钥，而非把译码失败直接作为KEM返回bot |
| identity public material（身份公开材料）、validated identity descriptor（已验证身份描述符） | 本文定义对象，可保留 | 表2先定义；后文沿用IPM、IM不必反复加同义定语 |
| mixed encapsulation（混合封装） | 本文算法名称，可保留 | 改变内部消息生成过程，不将整个算法称为标准HQC封装 |
| key confirmation（密钥确认） | 可保留 | 标签检查与会话接受事件对应；不能仅由IPM签名有效推出在线认证安全 |
| rejection key（拒绝密钥） | 可保留 | 由规范J函数及规定输入计算，不应改为一个独立预存的后备秘密 |
| tentative session key（暂定会话密钥） | 可保留 | 与本地接受后的SK区分明确 |
| source descriptor / public session record（源描述符／公开会话记录） | 本文定义对象，可保留 | 表4与算法6定义其内容和用途，不声称是HQC标准对象 |

## 已核验检查与范围

- 第3节1处、第五节28处交叉引用（15个不同目标）均能在当前aux中解析；没有未定义引文或重复标签警告。
- 全文仍有5个不同的缺失目标：eq:combiner、eq:exp-k1、eq:exp-k2、eq:hidden-source-coverage、tab:exposure-matrix。其中eq:combiner出现两次，直接涉及第五节公式移入算法后的衔接。
- 第3.2节无输入HQC密钥生成、PKE带种子输入、H/G/J功能、封装计算顺序和隐式拒绝说明，与本地规范核对一致。
- 第5.1节初始种子吸收seed||k/8、提取PKE种子、调用HQC-PKE.Keygen及种子形式解封装私钥，与规范第41页后续确定性计算一致。本文身份种子由PRF/F派生，不等于标准无输入算法的随机采样步骤。
- 未新运行编译；审阅的是用户18:25生成的当前PDF和对应日志。渲染并检查第3–5、8–12页，未见图表遮挡、公式裁切或算法缺字段。第11页算法密度较高，但左右栏已有对应内容，没有必要仅为版面再跨栏重排。第3.2节开头因表2浮动跨页断在单词中，是版面可选改善，不是内容或标准违规的已确认结论。
- 官方类/样式未改；本轮不重新作CJE所有投稿规则的合规性认证。字体个人偏好不作为必须修改理由。

## 本轮唯一下一步建议

先由用户确认下面几处小范围文字/记号修订，再输出对应替换代码；不要继续无范围地压缩第五节。随后按既定路线确认第四节，再以三、四、五节的实际定义重审第六节。

## 第3节逐句审阅

按源码顺序保留英文原文。公式、引文键和宏保留，以避免审阅时变更记号；跨行仅合并空白。未列为问题的句子明确注明可保留。

### 3-01（源码约第6行）

**原文：**

> This section introduces the notation, HQC-KEM, and auxiliary cryptographic primitives used in this paper.

**中文理解：** 本节介绍本文使用的符号、HQC-KEM及辅助密码原语。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 总述只界定范围，没有预告尚未证明的结论。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-02（源码约第12行）

**原文：**

> Table~\ref{tab:notation} summarizes the core notation.

**中文理解：** 表2汇总核心符号。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 承担索引功能，与表内逐项解释互补。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-03（源码约第12行）

**原文：**

> The table groups key material at the system, identity, and session levels, and separately lists public objects, transcripts, and key-confirmation data.

**中文理解：** 该表按系统、身份和会话层级组织密钥材料，并另列公开对象、转录及密钥确认数据。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 准确覆盖现有表格分类，避免把整张表误说成仅按生命周期排列。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-04（源码约第99行）

**原文：**

> The superscripts $I$ and $E$ identify identity-level and session-ephemeral material, respectively.

**中文理解：** 上标I和E分别标识身份级材料与会话临时材料。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与第五节身份密钥、临时密钥的上标对应。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-05（源码约第99行）

**原文：**

> The subscript $i$ identifies the user, and $e$ denotes the corresponding identity epoch.

**中文理解：** 下标i标识用户，e表示对应的身份时期。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 主体索引与时期索引区分清楚。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-06（源码约第99行）

**原文：**

> Direction labels $AB$ and $BA$ denote communication from $A$ to $B$ and from $B$ to $A$, respectively.

**中文理解：** 方向标记AB和BA分别表示从A到B及从B到A的通信。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与三个密文的方向一致。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-07（源码约第106行）

**原文：**

> The symbol $\|$ denotes byte-string concatenation, and $\xleftarrow{\$}$ denotes uniform random sampling from the specified set.

**中文理解：** 符号双竖线表示字节串拼接，带美元符号的随机赋值箭头表示从指定集合均匀采样。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 这是后文原始字节拼接和随机采样的必要约定。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-08（源码约第106行）

**原文：**

> The symbol $\bot$ denotes failure.

**中文理解：** 符号bot表示失败。

**【可压缩或合并】 风格选择；建议与下一句一并处理。**

**具体问题：** 该句与表2的失败符号释义重复，下一句才给出协议层的具体适用范围。

**修改建议：** 与下一句合成一条覆盖所有协议失败分支的定义。

**理由及影响：** 紧接表内Failure symbol，独立句信息量较少，可与下一句合并。 合并不改变失败行为；不得把HQC隐式拒绝改成返回失败符号。

### 3-09（源码约第106行）

**原文：**

> In the protocol algorithms, it indicates parsing, validation, or key-confirmation failure.

**中文理解：** 在协议算法中，它表示解析、验证或密钥确认失败。

**【技术条件】 建议修改：补齐跨节失败语义。**

**具体问题：** 算法7至9的本地发送失败也会中止并返回\(\bot\)，当前列举未覆盖这一分支。

**修改建议：** In the protocol algorithms, \(\bot\) denotes failure, including unsuccessful parsing, validation, key confirmation, or local transmission.

中文：在协议算法中，\(\bot\) 表示失败，包括解析、验证、密钥确认或本地发送失败。

**理由及影响：** 第五节中本地发送失败同样返回bot，现有列举未覆盖这一分支。 补足对既有返回行为的说明，不增加或删除失败分支；PKE译码失败和KEM隐式拒绝仍按规范区分。

### 3-10（源码约第116行）

**原文：**

> HQC-KEM is a code-based key encapsulation mechanism obtained from HQC-PKE through a Fujisaki--Okamoto transformation with implicit rejection.

**中文理解：** HQC-KEM由HQC-PKE通过带隐式拒绝的Fujisaki–Okamoto变换得到，是一种基于编码的密钥封装机制。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与本地规范第3.7节的构造描述对应；不把变换名称当作本文的安全证明。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-11（源码约第116行）

**原文：**

> The algorithms and functions below follow Sections~3.1, 3.6, and 3.7 of the HQC specification~\citep{HQC2026}.

**中文理解：** 下述算法和函数采用HQC规范第3.1、3.6和3.7节的定义。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 引用范围与XOF、PKE及KEM内容对应，文献条目已更新至11月9日版本。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-12（源码约第124行）

**原文：**

> The algorithm $\PKEKeyGen$ takes a seed and generates an encryption key and a decryption key: \[ (\mathsf{ek}_{\mathrm{PKE}},\mathsf{dk}_{\mathrm{PKE}}) \gets \PKEKeyGen(\mathsf{seed}_{\mathrm{PKE}}). \]

**中文理解：** HQC-PKE.Keygen以种子为输入，生成加密公钥与解密私钥。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 保留PKE密钥与KEM密钥的类型区分，支持第五节标准调用。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-13（源码约第124行）

**原文：**

> The algorithm $\PKEEnc$ takes an encryption key, a message, and encryption randomness, and returns a PKE ciphertext.

**中文理解：** HQC-PKE.Encrypt以加密公钥、消息和加密随机量为输入，返回PKE密文。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 参数顺序与规范及算法5调用对应。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-14（源码约第124行）

**原文：**

> The algorithm $\PKEDec$ takes a decryption key and a PKE ciphertext, and returns the recovered message or $\bot$ if decoding fails.

**中文理解：** HQC-PKE.Decrypt以解密私钥和PKE密文为输入，返回恢复的消息；译码失败时返回bot。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** PKE层的译码失败与KEM层的隐式拒绝不能混同。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-15（源码约第136行）

**原文：**

> The HQC specification defines three operations for the extendable-output function: initialization, input absorption, and output extraction.

**中文理解：** HQC规范为可扩展输出函数定义初始化、输入吸收和输出提取三种操作。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 三种操作是后文种子转换的前置定义。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-16（源码约第136行）

**原文：**

> \[ \begin{aligned} \mathsf{ctx}_{\mathrm{XOF}} &\gets \mathsf{XOF.Init}(), \\ \mathsf{ctx}_{\mathrm{XOF}} &\gets \mathsf{XOF.Absorb} (\mathsf{ctx}_{\mathrm{XOF}},\mathsf{str},L_{\mathrm{in}}), \\ (\mathsf{ctx}_{\mathrm{XOF}},\mathsf{out}) &\gets \mathsf{XOF.GetBytes} (\mathsf{ctx}_{\mathrm{XOF}},\mathsf{out},L_{\mathrm{out}}). \end{aligned} \]

**中文理解：** 显示的三式依次给出初始化、带输入长度的吸收，以及返回更新状态和输出缓冲区的字节提取。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 保留显式状态更新与字节长度参数，与规范调用形式一致。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-17（源码约第136行）

**原文：**

> Here $\mathsf{ctx}_{\mathrm{XOF}}$ is the internal state, $\mathsf{str}$ is the input byte string, and $\mathsf{out}$ is the output buffer.

**中文理解：** ctx_XOF是内部状态，str是输入字节串，out是输出缓冲区。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 对象类型说明必要；没有把输出缓冲区误写成新的随机量。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-18（源码约第136行）

**原文：**

> The lengths $L_{\mathrm{in}}$ and $L_{\mathrm{out}}$ are measured in bytes.

**中文理解：** L_in和L_out的单位为字节。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 防止与第五节以位计的ell长度混淆。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-19（源码约第157行）

**原文：**

> In HQC-KEM, $H$ hashes the encapsulation key, $G$ produces a shared secret key and encryption randomness, and $J$ computes the rejection key used for implicit rejection.

**中文理解：** 在HQC-KEM中，H计算封装公钥的哈希，G生成共享秘密密钥和加密随机量，J计算隐式拒绝使用的拒绝密钥。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** H、G、J的功能与规范相符，且没有与H_mix等协议函数重定义。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-20（源码约第163行）

**原文：**

> $(\mathsf{ek},\mathsf{dk})\gets\HQCKeyGen()$.

**中文理解：** 标准HQC-KEM.Keygen无外部参数，返回封装公钥与解封装私钥。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 无输入接口与第五节本文定义的身份派生算法明确区分。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-21（源码约第163行）

**原文：**

> The algorithm uniformly samples an initial seed, derives the PKE seed through the specified absorption and extraction steps, and invokes the PKE key-generation algorithm.

**中文理解：** 算法均匀采样初始种子，通过规定的吸收和提取步骤得到PKE种子，然后调用PKE密钥生成。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 此处概括标准流程；具体k/8吸收步骤在5.1展开，不需重复。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-22（源码约第163行）

**原文：**

> The encapsulation key $\mathsf{ek}$ is the resulting PKE encryption key, and the decapsulation key $\mathsf{dk}$ is represented by the initial seed.

**中文理解：** 封装公钥是所得PKE加密公钥，解封装私钥由初始种子表示。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 符合规范紧凑私钥表示。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-23（源码约第173行）

**原文：**

> $(K,\mathsf{ct})\gets\HQCEncaps(\mathsf{ek})$.

**中文理解：** 标准HQC封装以封装公钥为输入，返回共享秘密与密文。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 正确建立Encaps调用接口。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-24（源码约第173行）

**原文：**

> The algorithm independently and uniformly samples an internal message $m$ and a salt $\mathsf{salt}$ of the specified lengths, and computes \[ \begin{aligned} (K,\theta) &\gets G\bigl(H(\mathsf{ek})\|m\|\mathsf{salt}\bigr), \\ \mathsf{c}_{\mathrm{PKE}} &\gets \PKEEnc(\mathsf{ek},m,\theta), \\ \mathsf{ct} &\gets (\mathsf{c}_{\mathrm{PKE}},\mathsf{salt}). \end{aligned} \]

**中文理解：** 算法独立均匀采样内部消息和盐值，再通过G、PKE加密和盐值组合生成共享秘密及KEM密文。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 顺序与规范一致；独立均匀采样是标准流程范围，不自动覆盖本文混合封装。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-25（源码约第173行）

**原文：**

> Here $K$ is the shared secret key, and $\theta$ is the randomness used by the underlying encryption algorithm.

**中文理解：** K是共享秘密密钥，theta是底层加密算法使用的随机量。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 区分KEM输出与PKE加密随机量。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-26（源码约第192行）

**原文：**

> $K'\gets\HQCDecaps(\mathsf{dk},\mathsf{ct})$.

**中文理解：** 标准HQC解封装以解封装私钥和密文为输入，返回一个密钥。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 没有将标准KEM接口的失败行为写成返回bot。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-27（源码约第192行）

**原文：**

> From the seed-form decapsulation key, the algorithm reconstructs the PKE key pair and derives $\sigma$, which is used to compute the rejection key.

**中文理解：** 算法从种子形式的解封装私钥重构PKE密钥对，并派生用于计算拒绝密钥的sigma。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 重构与sigma的用途与规范一致。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-28（源码约第192行）

**原文：**

> It then decrypts the PKE ciphertext.

**中文理解：** 随后解密PKE密文。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与下一句连续使用It then，属于句式节奏问题。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-29（源码约第198行）

**原文：**

> It then recomputes a candidate shared secret key and encryption randomness from the decrypted message, the hash of the encapsulation key, and the salt, and checks the received ciphertext by re-encryption.

**中文理解：** 随后利用恢复消息、封装公钥哈希和盐值重新计算候选共享秘密及加密随机量，并通过重新加密核对所收密文。

**【可压缩或合并】 风格选择。**

**具体问题：** 紧邻上一句再次以It then开头，且该句同时承担重派生和重新加密检查两个动作，略显机械。

**修改建议：** The algorithm recomputes the candidate key and encryption randomness from the recovered message, the encapsulation-key hash, and the salt. It checks the received ciphertext by re-encryption.

中文：算法根据恢复的消息、封装公钥哈希和盐值重新计算候选密钥及加密随机量，并通过重新加密核对收到的密文。

**理由及影响：** 技术次序成立；可换明确主语避免连续It then。 保持输入、顺序及检查对象不变；原句本身不存在明确技术错误。

### 3-30（源码约第203行）

**原文：**

> If decoding succeeds and the re-encryption check passes, the algorithm returns the candidate key.

**中文理解：** 译码成功且重新加密检查通过时，算法返回候选密钥。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 两个条件都必要，不能缩成仅检查译码成功。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-31（源码约第203行）

**原文：**

> Otherwise, it returns the rejection key computed by $J$ from the hash of the encapsulation key, $\sigma$, and the full received ciphertext.

**中文理解：** 否则，算法返回J基于封装公钥哈希、sigma和完整所收密文计算的拒绝密钥。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 完整KEM密文包含盐值，不能悄悄缩为PKE密文。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-32（源码约第211行）

**原文：**

> Let $(\mathsf{ek},\mathsf{dk})\gets\HQCKeyGen()$ and $(K,\mathsf{ct})\gets\HQCEncaps(\mathsf{ek})$.

**中文理解：** 先执行标准HQC密钥生成和标准封装。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 明确后续正确性概率所依赖的采样实验。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-33（源码约第211行）

**原文：**

> For the selected parameter set, let $\delta_{\mathrm{HQC}}$ be an upper bound on the probability that decapsulation returns a key different from $K$.

**中文理解：** delta_HQC是所选参数集下解封装输出与封装密钥不一致的概率上界。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 抽象失败概率的定义可保留，不必在预备知识插入具体实验数值。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-34（源码约第211行）

**原文：**

> Then \[ \Pr\!\left[ \HQCDecaps(\mathsf{dk},\mathsf{ct})\ne K \right] \le \delta_{\mathrm{HQC}}, \] where the probability is taken over the randomness of standard key generation and encapsulation.

**中文理解：** 公式给出失败概率至多delta_HQC，概率取自标准密钥生成与标准封装的随机性。

**【技术条件】 第三节保留；第六节适用范围待核对。**

**具体问题：** 此处明确只定义标准随机密钥生成与标准封装下的失败概率。第五节身份种子由PRF/F派生，前两项封装的内部消息也由H_mix确定。标准实验中的平均失败界不能未经分布论证直接移用于这些调用。

**修改建议：** 本句及正确性公式保留。第六节另核对从标准采样实验到协议调用的适用性，以及必要的分布差异或归约损失；不得在第三节通过删去概率范围来掩盖该依赖。

**理由及影响：** 此范围必须保留；第六节不能未经论证直接把它当作本文派生密钥和混合封装的失败上界。 本轮未确认攻击，也未否定协议的诚实执行一致性；未完成混合封装的失败概率迁移证明。

### 3-35（源码约第231行）

**原文：**

> We use $H_{\mathrm{mix}}$, $H_{\mathrm{comb}}$, and $H_{\mathrm{tr}}$ to construct the internal message for mixed encapsulation, combine key contributions, and hash the session transcript, respectively.

**中文理解：** H_mix、H_comb和H_tr分别用于构造混合封装内部消息、组合贡献及计算会话转录哈希。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 功能与第五节三种调用一一对应。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-36（源码约第231行）

**原文：**

> Their output lengths are specified by the cryptographic configuration.

**中文理解：** 上述函数的输出长度由密码配置指定。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 允许前文给符号约束、实例化部分再给具体数值。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-37（源码约第238行）

**原文：**

> We use two pseudorandom function families, denoted by $\PRF$ and $\mathsf{F}$, for secret derivation.

**中文理解：** 使用PRF和F两个伪随机函数族派生秘密。

**【技术条件】 正文可保留；实例化及安全证明须核对。**

**具体问题：** 伪随机函数族是通行表述，不是自造术语。第五节F的两个分支允许不同输出长度；若长度确实不同，具体函数定义应说明如何由配置决定输出长度，并与第六节采用的PRF安全接口一致。

**修改建议：** 目前不必在第三节重列全部参数。后续固定实例化或证明接口时，确认是固定长度输出、按标签确定长度，还是显式变长求值；未经确认不替换为新接口。

**理由及影响：** 伪随机函数族属于通行数学表述；此处定义对象，正式安全前提在安全分析核对。 这是接口精度的待核对条件，不能仅据当前抽象写法判定算法错误。

### 3-38（源码约第238行）

**原文：**

> For a fixed secret key, each family defines a deterministic mapping from input strings to output strings.

**中文理解：** 对固定秘密密钥，每个函数族给出从输入串到输出串的确定性映射。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 解释带密钥求值，不能据此声称已证明伪随机性。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-39（源码约第238行）

**原文：**

> We write these evaluations as $\PRF_{k_{\mathrm{PRF}}}(x)$ and $\mathsf{F}_{k_{\mathrm{F}}}(x)$, respectively, where each subscript identifies the corresponding secret key and $x$ is the input string.

**中文理解：** 用PRF及F带相应密钥下标的形式表示求值，x表示输入串。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 通用密钥下标避免与HQC码维数k冲突。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-40（源码约第246行）

**原文：**

> Key expansion uses $\mathsf{HKDF.Expand}$~\citep{RFC5869}: \[ \mathsf{OKM} = \mathsf{HKDF.Expand}(\mathsf{PRK},\mathsf{info},L). \]

**中文理解：** 密钥扩展采用HKDF.Expand，输出由PRK、info及字节长度L确定。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 接口与RFC 5869第2.3节对应。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-41（源码约第246行）

**原文：**

> The function takes a pseudorandom key $\mathsf{PRK}$, context and application-specific information $\mathsf{info}$, and an output length $L$ in bytes, and returns the output keying material $\mathsf{OKM}$.

**中文理解：** 该函数接受伪随机密钥PRK、上下文和应用专用信息info，以及字节单位的输出长度，返回输出密钥材料。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** PRK的分布要求是输入前提，不能仅凭变量名称保证。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-42（源码约第246行）

**原文：**

> If the underlying hash function has an output length of $h_{\mathrm{HKDF}}$ bytes, then $\mathsf{PRK}$ must be at least $h_{\mathrm{HKDF}}$ bytes long and $L\le255h_{\mathrm{HKDF}}$.

**中文理解：** PRK长度至少为底层哈希输出字节数，输出长度不超过其255倍。

**【技术条件】 可保留。**

**具体问题：** 未发现长度约束表述错误，但满足长度并不意味着第五节计算得到的PRK已经具备所需伪随机性。

**修改建议：** 保留本句；在第六节论证组合器输出的性质以及密钥扩展使用的假设。

**理由及影响：** RFC输入约束准确；长度要求不能替代伪随机性要求。 不需要为润色新增HKDF.Extract调用；那会改变协议，不能在本轮实施。

### 3-43（源码约第262行）

**原文：**

> A digital signature scheme $\DSig$ consists of three algorithms:

**中文理解：** 数字签名方案包含三个算法。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 通用方案定义与后文KGC的具体签发过程分工清楚。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-44（源码约第267行）

**原文：**

> $(pk,sk)\gets\DSig.\KeyGen(1^\lambda)$ generates a verification key $pk$ and a signing key $sk$.

**中文理解：** 签名密钥生成返回验证公钥pk和签名私钥sk。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 虽记作pk，正文已说明它是验证公钥。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-45（源码约第271行）

**原文：**

> $\omega\gets\DSig.\Sign_{sk}(M)$ signs message $M$ using $sk$.

**中文理解：** 签名算法使用sk对消息M生成签名omega。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与算法3的Sign调用对应。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-46（源码约第274行）

**原文：**

> $b\gets\DSig.\Verify_{pk}(M,\omega)$ returns $1$ if $\omega$ is a valid signature on $M$ under $pk$, and $0$ otherwise.

**中文理解：** 验证算法在签名对消息和公钥有效时返回1，否则返回0。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与算法4的比较条件对应。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-47（源码约第278行）

**原文：**

> A message authentication code allows parties sharing a secret key to verify message tags.

**中文理解：** 消息认证码使共享秘密密钥的参与方能够验证消息标签。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 没有将一般MAC验证直接等同于协议实体认证。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-48（源码约第278行）

**原文：**

> For an authentication key $k_{\mathrm{MAC}}$ and a message $M$, the tag is \[ \tau=\MAC_{k_{\mathrm{MAC}}}(M). \]

**中文理解：** 给定认证密钥和消息，MAC函数生成标签tau。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 可理解为本文使用确定性标签生成接口；与重新计算比较一致。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-49（源码约第278行）

**原文：**

> The recipient recomputes the tag using the same key and message.

**中文理解：** 接收方以相同密钥和消息重新计算标签。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与算法9和10计算星号标签对应。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-50（源码约第278行）

**原文：**

> Tag verification succeeds if the computed tag equals the received tag.

**中文理解：** 重算标签等于收到的标签时，标签验证成功。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 准确限定为标签验证，不混同会话接受。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-51（源码约第291行）

**原文：**

> Structured protocol inputs are encoded as byte strings before they are supplied to the cryptographic functions.

**中文理解：** 结构化协议输入先编码为字节串，再送入密码函数。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 解释类型转换，属于必要接口说明。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-52（源码约第291行）

**原文：**

> We write $\Encode(x_1,\ldots,x_n)$ for the byte-string encoding of the ordered tuple $(x_1,\ldots,x_n)$.

**中文理解：** Encode表示对有序字段元组的字节串编码。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与第五节固定顺序的转录和源描述符一致。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-53（源码约第296行）

**原文：**

> Field types and lengths are specified by the encoding rules, so that the encoded string can be uniquely parsed into the ordered fields.

**中文理解：** 编码规则规定字段类型和长度，使编码结果可唯一解析为有序字段。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 唯一解析是必要条件，应保留；具体字节格式可留到实例化。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-54（源码约第296行）

**原文：**

> Each tuple has a unique canonical representation, and parsing rejects noncanonical encodings.

**中文理解：** 各元组具有唯一规范表示，解析拒绝非规范编码。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 规范性与唯一解析互补，不宜因表面相近而删除。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-55（源码约第302行）

**原文：**

> Inputs encoded for distinct cryptographic purposes use distinct domain-separation tags.

**中文理解：** 不同密码用途的编码输入使用不同域分离标签。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与签名、混合封装、组合器、转录和密钥扩展的标签对应。 此判断不代表与本句有关的安全性质已经完成证明。

### 3-56（源码约第302行）

**原文：**

> Each tag is included as a field in the corresponding encoded tuple.

**中文理解：** 每个标签作为相应编码元组中的一个字段。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 明确标签进入密码输入，而不是仅在说明文字中命名。 此判断不代表与本句有关的安全性质已经完成证明。

## 第5节逐句审阅

按源码顺序保留英文原文。公式、引文键和宏保留，以避免审阅时变更记号；跨行仅合并空白。未列为问题的句子明确注明可保留。

### 5-01（源码约第7行）

**原文：**

> The protocol consists of an offline identity-provisioning phase and a three-message online exchange, as illustrated in Fig.~\ref{fig:protocol-sequence}.

**中文理解：** 协议由离线身份配置和三消息在线交换组成，如图1所示。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 开头先给整体路径，图与算法各承担一种信息层次。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-02（源码约第7行）

**原文：**

> During provisioning, the KGC derives users' identity keys and signs the corresponding public identity records.

**中文理解：** 离线配置期间，KGC派生用户身份密钥，并签署相应公开身份记录。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 派生与签名操作区分准确，没有宣称签名本身完成在线认证。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-03（源码约第7行）

**原文：**

> The online exchange uses the provisioned identity keys and an ephemeral HQC key pair to derive a session key and perform key confirmation.

**中文理解：** 在线交换使用已配置身份密钥和临时HQC密钥对，派生会话密钥并执行密钥确认。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 表述执行目的，没有把临时密钥对数量写错或提前扩大安全结论。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-04（源码约第179行）

**原文：**

> The KGC initializes the system, derives user identity keys, and issues the corresponding identity public material.

**中文理解：** KGC初始化系统、派生用户身份密钥，并签发对应身份公开材料。

**【可压缩或合并】 风格选择。**

**具体问题：** 本句与章节开头的离线配置概括有明显重叠，但仍起到5.1入口定位的作用。

**修改建议：** 可以保留；若压缩篇幅，可只保留后一句关于使用身份公钥前验证公开材料的执行条件。

**理由及影响：** 与章节总述部分重复，但此处建立5.1范围，属于可压缩的导语而非技术错误。 删除本句不改算法；后一句验证条件不可随同删除。

### 5-05（源码约第179行）

**原文：**

> An identity encapsulation key is used only after the corresponding identity public material has been validated.

**中文理解：** 使用身份封装公钥前，应先验证对应身份公开材料。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 两端算法确实在使用身份公钥前调用验证；必须保留此执行条件。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-06（源码约第185行）

**原文：**

> For a security parameter $\lambda$, the cryptographic configuration is denoted by \[ \mathsf{cfg}= (\mathsf{par}_{\mathrm{HQC}},\mathsf{aux}, \Encode,\mathsf{dst},\boldsymbol{\ell}). \]

**中文理解：** 对安全参数lambda，以cfg表示HQC参数、辅助原语、编码、域分离及长度配置的组合。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 将配置集中命名，后续pp可引用，不必重复参数表。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-07（源码约第185行）

**原文：**

> Here $\mathsf{par}_{\mathrm{HQC}}$ specifies the HQC parameter set.

**中文理解：** par_HQC指定HQC参数集。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与cfg第一分量对应。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-08（源码约第185行）

**原文：**

> The component $\mathsf{aux}$ specifies the instantiation choices for the auxiliary primitives, whose interfaces are defined in Section~\ref{sec:preliminaries}.

**中文理解：** aux指定辅助原语的实例化选择，这些原语的接口定义在第三节。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 没有再声称第三节已经固定具体原语实例。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-09（源码约第185行）

**原文：**

> The remaining components specify the encoding rules, domain-separation tags, and length parameters, respectively.

**中文理解：** 其余分量分别指定编码规则、域分离标签及长度参数。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 对cfg后三个分量逐项解释，映射清楚。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-10（源码约第185行）

**原文：**

> The identifier $\mathsf{suiteID}$ uniquely identifies this configuration and the protocol version.

**中文理解：** suiteID唯一标识此配置和协议版本。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 用于本地选择、签名绑定与消息检查，是必要技术约定。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-11（源码约第185行）

**原文：**

> Algorithm~\ref{alg:kgc-setup} generates the public parameters, the master secret, and the KGC signing key pair.

**中文理解：** 算法1生成公共参数、主秘密和KGC签名密钥对。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与其输入输出一致，签名密钥对的公钥通过pp输出。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-12（源码约第236行）

**原文：**

> The public parameters $\mathsf{pp}$ are distributed through an authenticated initialization channel.

**中文理解：** 公共参数经认证初始化信道分发。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 认证验证公钥的来源是后续签名检查的前提。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-13（源码约第236行）

**原文：**

> The KGC keeps $\mathsf{msk}$ and $sk_{\mathrm{KGC}}$ secret.

**中文理解：** KGC秘密保存主秘密及签名私钥。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 区分公开参数和中心秘密，内容有实际作用。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-14（源码约第241行）

**原文：**

> For a registered identity $\mathsf{ID}_i$ in epoch $e$, Algorithm~\ref{alg:kgc-identity-keygen} uses $\PRF$, keyed by the $\lambda$-bit master secret $\mathsf{msk}$, to derive an $\ell_\xi$-bit identity root secret $\xi_i^e$.

**中文理解：** 对身份i和时期e，算法2以lambda位主秘密为PRF密钥，派生ell_xi位身份根秘密。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 密钥、输入主体和输出长度说明准确；根秘密的具体输入含eta由算法给出。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-15（源码约第241行）

**原文：**

> This root secret serves as the key for two domain-separated evaluations of $\mathsf{F}$, which produce an $\ell_{\mathrm{seed}}$-bit initial HQC seed and an $\ell_s$-bit long-term mixing secret, respectively.

**中文理解：** 根秘密作为F的密钥，经两次域分离求值分别得到HQC初始种子和长期混合秘密。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 将两个派生分支和用途对应起来；变长输出的具体函数语义须在实例化及证明中保持一致。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-16（源码约第241行）

**原文：**

> The length $\ell_\xi$ is chosen to match the key-length requirements of $\mathsf{F}$, while $\ell_{\mathrm{seed}}$ matches the initial seed length required by the selected HQC specification.

**中文理解：** ell_xi满足F的密钥长度要求，ell_seed匹配所选HQC规范要求的初始种子长度。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 兼容条件已明确，前文不需要为此填入实验数值。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-17（源码约第252行）

**原文：**

> To generate the identity encapsulation and decapsulation keys, the algorithm applies the seed conversion specified in Section~3.7 of the HQC specification~\citep{HQC2026} and invokes $\PKEKeyGen$.

**中文理解：** 为生成身份封装公钥和解封装私钥，算法执行规范3.7的种子转换，再调用HQC-PKE.Keygen。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 先本文派生种子、后规范计算的边界正确。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-18（源码约第252行）

**原文：**

> The resulting encryption key serves as the identity encapsulation key, while the initial seed serves as the compact identity decapsulation key.

**中文理解：** 所得PKE加密公钥作为身份封装公钥，初始种子作为紧凑身份解封装私钥。

**【可压缩或合并】 风格选择。**

**具体问题：** 初始种子作为身份解封装私钥这一解释，在算法2后又出现；后者额外区分了内部PKE解密私钥与输出私钥。

**修改建议：** 合并重复的私钥表示解释，优先保留能区分内部PKE私钥与交付私钥的表述；算法前可仅交代种子转换及PKE密钥生成调用。

**理由及影响：** 与算法后对内部PKE私钥及输出种子的说明部分重叠，可局部合并。 不改变私钥表示，也不删除内部与输出对象的区别；尚未对正式稿执行删减。

### 5-19（源码约第258行）

**原文：**

> Let $L_{\mathrm{seed}}=\ell_{\mathrm{seed}}/8$ denote the seed length in bytes.

**中文理解：** L_seed=ell_seed/8表示种子字节长度。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 单位换算清楚；ell_seed由HQC规范固定，具备字节对齐。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-20（源码约第258行）

**原文：**

> The parameter $k$ is the code dimension of the selected HQC parameter set.

**中文理解：** k表示所选HQC参数集的码维数。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 避免将k误当作种子长度或PRF密钥。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-21（源码约第258行）

**原文：**

> Following the HQC specification, the appended value $k/8$ is represented as a single byte.

**中文理解：** 按HQC规范，把附加值k/8表示为一个字节。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与本地规范第41页一致；删除会增加对追加长度的歧义。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-22（源码约第329行）

**原文：**

> Algorithm~\ref{alg:kgc-identity-keygen} computes the PKE decryption key $\mathsf{dk}_{i,\mathrm{PKE}}^{I,e}$ internally and outputs the initial seed $\mathsf{seed}_i^{I,e}$ as the identity decapsulation key $\mathsf{dk}_i^{I,e}$.

**中文理解：** 算法2内部计算PKE解密私钥，并把初始种子作为身份解封装私钥输出。

**【可压缩或合并】 风格选择；与算法前一句联动。**

**具体问题：** 其中初始种子作为身份解封装私钥的内容与算法前重复；内部PKE私钥和交付私钥的区分仍有实际作用。

**修改建议：** 该句的区分内容应保留，与算法前说明只选择一处完整解释。

**理由及影响：** 内部PKE私钥与交付私钥的区别应保留，可与算法前重复部分合并。 只合并同义解释，不删除密钥类型信息。

### 5-23（源码约第334行）

**原文：**

> The KGC delivers $(\mathsf{dk}_i^{I,e},s_i^{\mathrm{mix},e})$ to the user through an authenticated confidential enrollment channel.

**中文理解：** KGC通过认证且保密的注册信道向用户交付身份解封装私钥和长期混合秘密。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 认证和保密均有具体作用，不能仅为缩短删去一个条件。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-24（源码约第334行）

**原文：**

> Any identity root secret $\xi_i^e$, or other material sufficient to reconstruct these secrets, retained by the user is included in $L_i^e$.

**中文理解：** 用户若保留根秘密或其他足以重构上述秘密的材料，这些材料均计入长期秘密集合L_i^e。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 防止泄露接口遗漏等价表示，与第四节定义一致。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-25（源码约第340行）

**原文：**

> The identity fields to be signed are collected in \begin{equation} \adjustbox{max width=\dimexpr\linewidth-2.8em\relax}{$ \mathsf{rec}_i^e= (\mathsf{ID}_i,e,\eta_i^e, t_{i,\mathrm{start}}^e,t_{i,\mathrm{end}}^e, \mathsf{ek}_i^{I,e}),$}

**中文理解：** rec_i^e集中表示待签名的六个身份字段。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 六个字段包括身份、时期、eta、有效期两端和身份封装公钥。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-26（源码约第348行）

**原文：**

> \end{equation} where $t_{i,\mathrm{start}}^e<t_{i,\mathrm{end}}^e$ define the validity interval.

**中文理解：** 有效期起点严格小于终点。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 算法4使用半开区间，区间合法性是配置前提。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-27（源码约第348行）

**原文：**

> In encodings and record constructions, $\mathsf{rec}_i^e$ abbreviates these six fields in the displayed order.

**中文理解：** 在编码和记录构造中，rec按所列顺序展开为六个字段。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 这是宏式字段组的编码语义，不能当普通嵌套元组重新编码。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-28（源码约第348行）

**原文：**

> Thus $(\mathsf{rec}_i^e,\omega_i^e)$ denotes a flat seven-field public record.

**中文理解：** 因此rec与签名组成平坦的七字段公开记录。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 说明字段数，支持Parse和格式检查；不是无意义重复。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-29（源码约第348行）

**原文：**

> Algorithm~\ref{alg:kgc-issue-ipm} signs the identity fields together with the local $\mathsf{suiteID}$ to produce $\IPM_i^e$.

**中文理解：** 算法3将身份字段和本地suiteID一同签名，得到IPM。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 签名实际还包含IPM域分离标签，算法明确给出，正文不需逐个重抄。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-30（源码约第394行）

**原文：**

> The KGC publishes $\IPM_i^e$.

**中文理解：** KGC发布IPM。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 补足算法返回之后的发布步骤。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-31（源码约第394行）

**原文：**

> Identity provisioning maintains at most one active record for each $(\mathsf{ID}_i,e)$, and renewal advances the epoch.

**中文理解：** 每个身份和时期最多一个活动记录；续期推进时期。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 这是配置管理约束，非签名算法自动保证，需与第四节和实现保持一致。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-32（源码约第399行）

**原文：**

> A party validates identity public material against the identity $\mathsf{ID}^{\star}$ and epoch $e^{\star}$ selected for the session.

**中文理解：** 参与方针对会话所选身份及时期验证身份公开材料。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 明确验证目标，避免把从记录自报的身份直接视作预期对端。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-33（源码约第399行）

**原文：**

> Algorithm~\ref{alg:validate-ipm} checks that the record is authorized by the KGC and applicable to that identity, epoch, and validation time.

**中文理解：** 算法4检查记录是否由KGC授权，以及对该身份、时期和验证时刻是否适用。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 记录授权与在线实体认证没有混淆。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-34（源码约第399行）

**原文：**

> The same procedure is used for local and peer identity material.

**中文理解：** 本方和对方身份材料都使用同一个验证过程。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 准确说明算法7、8各验证两份记录的原因。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-35（源码约第399行）

**原文：**

> If all checks pass, the algorithm returns $\mathsf{IM}_i^e$.

**中文理解：** 全部检查通过时返回IM。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 前文已定义IM，不需要再次加已验证身份描述符定语。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-36（源码约第406行）

**原文：**

> Parsing checks the canonical encoding and the prescribed types and lengths of all seven fields under the selected configuration.

**中文理解：** 解析按选定配置检查七字段的规范编码、类型和长度。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与算法4的简短格式检查互补，不能把整段视作重复删除。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-37（源码约第406行）

**原文：**

> It separates the record into $\mathsf{rec}_i^e$ and $\omega_i^e$.

**中文理解：** 解析将记录分离为rec和签名omega。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 采用已经定义的统称，避免重新列七字段。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-38（源码约第406行）

**原文：**

> Parsing or format-check failure causes the algorithm to return $\bot$.

**中文理解：** 解析或格式检查失败时返回bot。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与算法4一致，属于失败行为定义。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-39（源码约第406行）

**原文：**

> The signed message is reconstructed using the local $\mathsf{suiteID}$, and the signature is verified using the authenticated $pk_{\mathrm{KGC}}$.

**中文理解：** 使用本地suiteID重构签名消息，并用经认证的KGC验证公钥验签。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 本地suiteID与可信公钥来源是安全相关条件。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-40（源码约第413行）

**原文：**

> Local policy determines whether revocation checking is enabled.

**中文理解：** 本地策略决定是否启用撤销检查。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 可选功能的开关由策略决定，不能从R是否bot反推出是否启用。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-41（源码约第413行）

**原文：**

> When enabled, $\mathcal{R}$ supplies the applicable authenticated revocation information.

**中文理解：** 启用时，R提供适用且经过认证的撤销信息。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 信息来源和适用范围均属于检查前提。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-42（源码约第413行）

**原文：**

> The check fails if this information is unavailable or invalid, or if the record has been revoked.

**中文理解：** 所需信息缺失、无效或记录已撤销时，检查失败。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 启用时的失败关闭行为明确。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-43（源码约第413行）

**原文：**

> When revocation checking is disabled, $\mathcal{R}=\bot$.

**中文理解：** 禁用撤销检查时令R=bot。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与启用而信息缺失的语义需通过本地策略区分，当前上下文已给出。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-44（源码约第494行）

**原文：**

> Initiator $A$ and responder $B$ exchange three messages to establish a session key.

**中文理解：** 发起方A与响应方B通过三条消息建立会话密钥。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 5.2入口交代在线任务，虽然与总述呼应，但不是必须删掉的重复。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-45（源码约第494行）

**原文：**

> Algorithms~\ref{alg:mixencaps} and~\ref{alg:derive-session-keys} specify mixed encapsulation and session-key derivation, while Algorithms~\ref{alg:initiator-start}--% \ref{alg:responder-finish} specify the local execution phases.

**中文理解：** 算法5和6给出混合封装与密钥派生，算法7至10给出各本地执行阶段。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 提供算法索引，读者可以沿调用顺序查阅。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-46（源码约第502行）

**原文：**

> Each party forms the following ordered pair from its successful outputs of Algorithm~\ref{alg:validate-ipm}: \[ \mathcal I=\bigl(\mathsf{IM}_A^{e_A},\mathsf{IM}_B^{e_B}\bigr). \]

**中文理解：** 参与方以算法4成功输出的两个IM构成有序对I。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 双方分别本地验证后形成I，不预设对抗执行中两方I必然相同。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-47（源码约第508行）

**原文：**

> Grouped field lists introduced in this subsection expand in their displayed order inside $\Encode$.

**中文理解：** 本小节的字段组在Encode中按显示顺序展开。

**【技术条件】 可保留。**

**具体问题：** 字段组若被实现为新的嵌套结构，可能改变实际编码；这句规定按既有顺序展开，具有技术作用。

**修改建议：** 保留展开约定；如合并下一句，应明确仍然逐字段按既定规则编码。

**理由及影响：** 明确压缩符号不改变原有字段编码，是必要技术约定。 不能为了减少解释而允许编码语义悄然改变。

### 5-48（源码约第508行）

**原文：**

> This notation preserves the encoding of each constituent field.

**中文理解：** 该写法保留各组成字段的编码。

**【可删候选】 风格选择；原因是与前一句重复强调。**

**具体问题：** 单独说保留各字段编码没有给出比前一句更具体的规则。

**修改建议：** 可与前一句合为：Within \(\Encode\), each grouped field list is expanded into its constituent fields in the displayed order.

中文：在\(\Encode\)中，各字段组按显示顺序展开为其组成字段。

**理由及影响：** 与上一句部分重复，可合并为一句清楚的展开规则。 前提是保留既有编码规则和展开约定；不能同时删去前一句。

### 5-49（源码约第512行）

**原文：**

> Algorithm~\ref{alg:mixencaps} derives the internal HQC message from the sender's long-term mixing secret, fresh session randomness, public context, and direction label.

**中文理解：** 算法5从发送方长期混合秘密、新鲜会话随机量、公开上下文及方向标签派生HQC内部消息。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 准确突出本文混合封装与标准随机采样内部消息的差异。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-50（源码约第512行）

**原文：**

> It then samples an independent salt and applies the HQC computations specified in Section~\ref{subsec:hqc-overview}~\citep{HQC2026}.

**中文理解：** 随后独立采样盐值，并执行第三节介绍的HQC计算。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 规范引用范围正确；没有把整个MixEncaps称作标准算法。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-51（源码约第512行）

**原文：**

> The output of $H_{\mathrm{mix}}$ has length $\lceil k/8\rceil$ bytes, matching the internal HQC message length.

**中文理解：** H_mix输出长度为ceil(k/8)字节，与HQC内部消息长度一致。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 对接标准PKE消息接口的必要长度条件。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-52（源码约第512行）

**原文：**

> The parameter $\ell_{\mathrm{salt}}$ denotes the HQC salt length in bits.

**中文理解：** ell_salt表示HQC盐值的位长度。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与算法5的二进制集合采样一致，具体值留实例化部分。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-53（源码约第551行）

**原文：**

> The recipient processes the ciphertext using standard HQC decapsulation with the corresponding identity decapsulation key.

**中文理解：** 接收方用相应身份解封装私钥执行标准HQC解封装处理密文。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 说明自定义发送计算与标准接收接口之间的关系。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-54（源码约第556行）

**原文：**

> Table~\ref{tab:kem-contributions} specifies the three contributions and their public source information.

**中文理解：** 表4列出三项贡献及其公开来源信息。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 表中方向、生成方式、公钥与密文的对应关系清楚。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-55（源码约第556行）

**原文：**

> The contribution index determines their order in the combiner.

**中文理解：** 贡献编号确定贡献在组合器中的顺序。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 固定顺序会影响同一PRK的计算，不能随意删除。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-56（源码约第583行）

**原文：**

> For each party, the role, identity descriptor, and nonce form a transcript component: \[ \mathcal V_i=(\mathsf{role}_i,\mathsf{IM}_i^{e_i},N_i), \qquad i\in\{A,B\}, \] where $\mathsf{role}_A=\mathsf{initiator}$ and $\mathsf{role}_B=\mathsf{responder}$.

**中文理解：** 每方的角色、IM和随机数组成转录分量V_i，A、B分别对应发起方和响应方角色。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 角色字段不与用户身份混同。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-57（源码约第592行）

**原文：**

> Each party constructs the public session record from its fixed identity descriptors and the exchanged fields: \[ \mathcal P=(\mathcal V_A,\mathcal V_B,\mathsf{ek}_A^E, \mathsf{ct}_{AB}^{I},\mathsf{ct}_{BA}^{I},\mathsf{ct}_{BA}^{E}). \]

**中文理解：** 每方以固定身份材料和交换字段构造公开会话记录P。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** P复用V_i并加入临时公钥与三密文，没有重复定义IM或I。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-58（源码约第599行）

**原文：**

> Algorithm~\ref{alg:derive-session-keys} encodes the public source information into the descriptors $c_j$ and computes the transcript hash $\mathsf{th}$.

**中文理解：** 算法6将公开来源编码为c_j，并计算转录哈希th。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 公式移入算法后，正文概括对象关系，可适度压缩。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-59（源码约第599行）

**原文：**

> It combines the contributions and their source descriptors in contribution-index order to obtain $\mathsf{PRK}$.

**中文理解：** 按贡献编号组合贡献和源描述符得到PRK。

**【技术条件】 第五节可保留；必须修复下游旧引用。**

**具体问题：** 组合器已经移入算法6，第六节仍两次引用不存在的eq:combiner，当前PDF显示问号。

**修改建议：** 第六节两处精确指向算法6第5行；使用现有alg:derive-session-keys和algline:combiner定位，核对超链接目标后再实施。

**理由及影响：** 补充固定顺序的实际作用，不必逐式重抄。 引用迁移不改变组合器；本轮没有修改第六节或把修复记作已完成。

### 5-60（源码约第599行）

**原文：**

> Using $\mathsf{PRK}$ as its input key, $\mathsf{HKDF.Expand}$~\citep{RFC5869} derives the tentative session key and two confirmation keys.

**中文理解：** HKDF.Expand以PRK为输入密钥，派生暂定会话密钥和两个确认密钥。

**【技术条件】 操作描述可保留；第六节证明待核对。**

**具体问题：** 以组合器输出直接作为HKDF.Expand密钥，与规范接口本身不矛盾；其伪随机性仍需要本文假设和归约支持。

**修改建议：** 保留操作描述；第六节核对PRK的伪随机性及相应密钥扩展前提，不通过语言审阅宣布已经满足。

**理由及影响：** 操作描述准确；PRK的伪随机性仍需第六节给出依据。 本轮不新增Extract步骤，不更改密钥派生计算。

### 5-61（源码约第599行）

**原文：**

> Each expansion binds its output to $\mathsf{th}$, an output-specific domain separation label, and the configured key length.

**中文理解：** 每次扩展绑定转录哈希、输出专用域分离标签和配置的密钥长度。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 解释扩展输入的作用，与算法赋值互补。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-62（源码约第599行）

**原文：**

> The configured bit lengths satisfy \[ L_{\mathsf{SK}}=\ell_{\mathsf{SK}}/8, \qquad L_{\mathrm{MAC}}=\ell_{\mathrm{MAC}}/8, \] where $\ell_{\mathsf{SK}}$ and $\ell_{\mathrm{MAC}}$ are multiples of eight.

**中文理解：** 通过L_SK=ell_SK/8和L_MAC=ell_MAC/8把位长度换算为字节，两个位长度为8的倍数。

**【技术条件】 建议修改：单位表述更精确。**

**具体问题：** 等式实际给出相应字节长度，原文The configured bit lengths satisfy把位长度与换算结果的表述混在一起。

**修改建议：** The corresponding byte lengths are

中文：相应的字节长度为。

后接现有两个等式，并保留位长度为8的倍数的条件。

**理由及影响：** 公式正确，但原句把字节长度等式称为configured bit lengths satisfy，单位主语不够准确。 仅改等式引导语，不改数值、长度符号或换算公式。

### 5-63（源码约第599行）

**原文：**

> The combiner output length and expansion lengths satisfy the interface requirements in Section~\ref{subsec:primitive-assumptions}.

**中文理解：** 组合器输出长度和扩展长度满足3.3接口约束。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 这是长度兼容约定；不能代替PRK分布要求和安全证明。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-64（源码约第655行）

**原文：**

> The session identities, epochs, and cryptographic suite remain fixed during execution.

**中文理解：** 会话执行期间身份、时期及密码套件固定。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与第四节冻结会话配置一致。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-65（源码约第655行）

**原文：**

> Algorithms~\ref{alg:initiator-start} and~\ref{alg:responder-reply} validate the identity public material against these selected values using Algorithm~\ref{alg:validate-ipm}.

**中文理解：** 算法7、8用算法4针对这些选定值验证身份公开材料。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 验证对象与外部选择对应，语义准确。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-66（源码约第655行）

**原文：**

> The two calls to $\mathsf{MixEncaps}$ use the following ordered input lists: \[ \mathcal X_\nu=(\mathsf{pp},\mathsf{ek}_j^{I,e_j}, s_i^{\mathrm{mix},e_i},r_i^{\mathrm{mix}}, \mathsf{ctx}_\nu,\mathsf{DST}_{\mathrm{mix}\nu}), \] where $(\nu,i,j)\in\{(1,A,B),(2,B,A)\}$.

**中文理解：** X_nu给出两次混合封装的实参表及方向对应关系。

**【可压缩或合并】 风格选择，不是公式错误。**

**具体问题：** j在此表示接收用户，而表4及算法6用j表示贡献编号；两个局部作用域可分辨，但相近位置的复用增加认知负担。

**修改建议：** 若统一符号，可保留j作为贡献编号，改用另一对用户索引表示发送方和接收方；本轮不强制换名，也不引入新集合缩写。

**理由及影响：** j在这里代表接收用户，在表4代表贡献编号，局部作用域可辨，但可选换名减少阅读负担。 只影响记号，需连同MixEncaps输入及X列表同步，不能只改一处。

### 5-67（源码约第655行）

**原文：**

> The key-derivation calls use \[ \begin{aligned} \mathcal Y_A&=(\mathsf{pp},K_1,\widehat K_2,\widehat K_3,\mathcal P),\\ \mathcal Y_B&=(\mathsf{pp},\widehat K_1,K_2,K_3,\mathcal P). \end{aligned} \]

**中文理解：** Y_A和Y_B给出各方密钥派生调用，解封装得到的贡献加帽号。

**【技术条件】 建议补充一句记号说明。**

**具体问题：** 帽号首次集中出现时没有直接解释。后续赋值足以推断其来自解封装，但不应让读者先翻到算法再确认类型。

**修改建议：** Here, \(\widehat K_j\) denotes the local decapsulation output corresponding to contribution \(K_j\).

中文：这里，\(\widehat K_j\)表示与贡献\(K_j\)对应的本地解封装输出。

**理由及影响：** 帽号可从赋值看懂，首次集中出现时补一句定义会更直接。 不预设帽号值与发送端贡献相等；仅在诚实正确执行的相应条件下比较一致性。

### 5-68（源码约第655行）

**原文：**

> A call written with $\mathcal X_\nu$ or $\mathcal Y_i$ passes the entries of that list as separate arguments in the displayed order.

**中文理解：** 以X或Y书写调用时，其分量按显示顺序作为独立实参传入。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与函数接口的参数数目对齐；不是调用单一元组对象。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-69（源码约第677行）

**原文：**

> Message parsing checks the canonical encoding and the field types and lengths specified by the configuration.

**中文理解：** 消息解析检查配置规定的规范编码、字段类型及长度。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与各算法中的Parse短语互补。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-70（源码约第677行）

**原文：**

> Received copies of $\mathsf{suiteID}$, $\mathsf{ID}_B$, and $e_B$ are distinguished by primes.

**中文理解：** 收到的suiteID、ID_B及e_B用撇号区分。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 明确比较的是收到值与固定本地值。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-71（源码约第677行）

**原文：**

> In Algorithm~\ref{alg:responder-reply}, $\IPM_A^{e_A}$ is obtained from the received $M_1$, whereas $\IPM_B^{e_B}$ is supplied locally.

**中文理解：** 算法8中A的IPM来自收到的M1，B的IPM由本地提供。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 满足冻结协议要求，避免从全局Alice对象获取公钥。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-72（源码约第677行）

**原文：**

> The lengths $\ell_N$ and $\ell_r$ are fixed by the configuration.

**中文理解：** ell_N和ell_r由配置固定。

**【技术条件】 第五节可保留；第六节参数代入待核对。**

**具体问题：** 第五节用ell_r表示新鲜混合随机量长度，而第六节部分概率界仍直接使用lambda。当前没有在第五节声明两者恒等，不能把安全界中的代入当作已闭合。

**修改建议：** 第五节保持一般符号配置；按既定顺序审阅第四、六节时检查相关概率界应使用ell_r还是需要额外约束。

**理由及影响：** 没有给实际数值，与前文符号配置一致；第六节旧ell_r=lambda代入须另核对。 不能为让旧证明看起来一致而未经确认把ell_r改成lambda。

### 5-73（源码约第686行）

**原文：**

> A failed check or local transmission aborts the session.

**中文理解：** 检查失败或本地发送失败时中止会话。

**【技术条件】 必须澄清：原句存在失败条件的作用域歧义。**

**具体问题：** A failed check or local transmission容易读成检查失败或进行一次本地发送都会中止；failed对第二个并列项的约束不明确。算法本身明确仅在发送失败时中止。

**修改建议：** The session aborts if a check fails or a local transmission fails.

中文：检查失败或本地发送失败时，会话中止。

**理由及影响：** 原英文中failed对local transmission的作用范围不够明确，应显式写两类失败。 使英文对应既有算法，不新增中止事件，也不改变接受时点。

### 5-74（源码约第686行）

**原文：**

> Each abort erases the session secrets and their copies, terminates the session, and returns $\bot$.

**中文理解：** 每次中止擦除会话秘密及副本、终止会话并返回bot。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 配合后面的秘密范围定义，算法abort具有明确语义。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-75（源码约第856行）

**原文：**

> Session secrets include ephemeral decapsulation keys and their reconstruction material, fresh mixing randomness, encapsulation randomness, key contributions, derivation intermediates, confirmation keys, and tentative session keys.

**中文理解：** 会话秘密包括临时解封装私钥及重构材料、混合随机量、封装随机量、贡献、派生中间量、确认密钥和暂定会话密钥。

**【技术条件】 可保留。**

**具体问题：** 算法仅用erase all other session secrets等短句，必须有一处集中定义其覆盖对象。

**修改建议：** 保留这处范围定义，不在每个算法中重抄整段清单。

**理由及影响：** 是算法简短erase语句的定义，不是可以整段删除的重复。 删去会弱化擦除行为的可解释性，并影响后续前向安全条件的对应。

### 5-76（源码约第856行）

**原文：**

> These erasure rules also cover retained internal copies; long-term identity secrets are excluded.

**中文理解：** 擦除规则覆盖留存内部副本，但不擦除长期身份秘密。

**【技术条件】 可保留。**

**具体问题：** 内部副本与长期身份秘密的边界具有实际技术作用，不属于纯防御性说明。

**修改建议：** 保留，后续与第四节泄露查询和第六节擦除条件核对。

**理由及影响：** 明确擦除边界，避免误删长期密钥；与第四节泄露范围核对。 不应把会话秘密擦除扩张为删除长期身份密钥。

### 5-77（源码约第864行）

**原文：**

> A successful local transmission does not imply delivery to the peer.

**中文理解：** 本地发送成功不表示消息已送达对端。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 定义发送事件与接收事件的区别，关系到接受时点。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-78（源码约第864行）

**原文：**

> The initiator accepts after verifying $\tau_B$ and successfully transmitting $M_3$; the responder accepts after receiving and verifying $M_3$.

**中文理解：** 发起方验证tau_B且成功发送M3后接受；响应方收到并验证M3后接受。

**判断：可保留。**

**具体问题：** 本轮未发现需单独修改的语法、术语或局部逻辑问题。

**修改建议：** 保留原句。

**理由及影响：** 与算法9、10及冻结规则一致。 此判断不代表与本句有关的安全性质已经完成证明。

### 5-79（源码约第864行）

**原文：**

> Consequently, loss of $M_3$ can leave $A$ accepted while $B$ awaits confirmation.

**中文理解：** 因此，M3丢失时可能A已接受而B仍等待确认。

**【技术条件】 可保留。**

**具体问题：** 这是发送/接收及接受时点定义的直接后果，对理解最后消息丢失和非双边接受有帮助。

**修改建议：** 保留，不因为它解释边界就自动标为防御性删除。

**理由及影响：** 给出上一条事件定义的直接后果；与安全模型区分双边接受有关，不宜归为防御性废话。 不能由发起方接受推断响应方已接受。

## 算法逐项专业性核对

每项先保留输入输出原文，再逐行保留执行语句并给出中文理解。英文算法名称为本文定义；HQC和PKE调用名称按本地规范核验。未把算法表中的简短命令强制改写成正文句式。

### 算法1：KGC.Setup

**输入输出原文：**

```tex
\setlength{\itemsep}{1pt}
\Require $1^\lambda$
\Ensure $(\mathsf{pp},\mathsf{msk},sk_{\mathrm{KGC}})$
```


**第1行原文：**

```tex
\State Select $\mathsf{cfg}$ and $\mathsf{suiteID}$ for $\lambda$
```

中文理解：按安全参数选择配置和套件标识。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第2行原文：**

```tex
\State $\mathsf{msk}\xleftarrow{\$}\{0,1\}^{\lambda}$
```

中文理解：从lambda位空间均匀采样KGC主秘密。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第3行原文：**

```tex
\State $(pk_{\mathrm{KGC}},sk_{\mathrm{KGC}}) \gets\DSig.\KeyGen(1^\lambda)$
```

中文理解：生成独立签名密钥对。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第4行原文：**

```tex
\State $\mathsf{pp}\gets (\mathsf{suiteID},\mathsf{cfg},pk_{\mathrm{KGC}})$
```

中文理解：把套件标识、配置和验证公钥组合为pp。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第5行原文：**

```tex
\State \Return $(\mathsf{pp},\mathsf{msk},sk_{\mathrm{KGC}})$
```

中文理解：返回pp、主秘密及签名私钥。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**【技术条件】语义核对：** 输入安全参数与输出pp、主秘密和签名私钥匹配。选择配置属于系统初始化输入决策，未新增单独随机采样结论。

**影响：** 本轮没有验证计算安全归约，也没有自动改变输入、状态保存、擦除时机或接受事件。

### 算法2：KGC.IdentityKeyGen

**输入输出原文：**

```tex
\setlength{\itemsep}{1pt}
\Require $\mathsf{pp},\mathsf{msk},\mathsf{ID}_i,e$
\Ensure $(\eta_i^e,\mathsf{ek}_i^{I,e},
  \mathsf{dk}_i^{I,e},s_i^{\mathrm{mix},e})$
```


**第1行原文：**

```tex
\State $\eta_i^e\xleftarrow{\$}\{0,1\}^{\lambda}$
```

中文理解：均匀采样公开身份派生随机量eta。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第2行原文：**

```tex
\State \adjustbox{max width=\linewidth}{$ x\gets\Encode(\mathsf{DST}_{\mathrm{seed}},\mathsf{suiteID}, \mathsf{ID}_i,e,\eta_i^e)$}
```

中文理解：按域分离标签、套件、身份、时期及eta构造根派生输入x。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第3行原文：**

```tex
\State $\xi_i^e\gets\PRF_{\mathsf{msk}}(x)$
```

中文理解：以主秘密为密钥求PRF，得到根秘密xi。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第4行原文：**

```tex
\State $\mathsf{seed}_i^{I,e}\gets \mathsf{F}_{\xi_i^e}(\mathsf{DST}_{\mathrm{HQC}})$
```

中文理解：由根秘密经HQC分支派生初始HQC种子。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第5行原文：**

```tex
\State $s_i^{\mathrm{mix},e}\gets \mathsf{F}_{\xi_i^e}(\mathsf{DST}_{\mathrm{mix\text{-}key}})$
```

中文理解：由根秘密经混合秘密分支派生长期混合秘密。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第6行原文：**

```tex
\State $\mathsf{seed}_{i,\mathrm{PKE}}^{I,e} \gets 0^{\ell_{\mathrm{seed}}}$
```

中文理解：初始化PKE种子输出缓冲区。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第7行原文：**

```tex
\State $\mathsf{ctx}_i^{I,e}\gets\mathsf{XOF.Init}()$
```

中文理解：初始化XOF状态。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第8行原文：**

```tex
\State \adjustbox{max width=\linewidth}{$ \mathsf{ctx}_i^{I,e}\gets\mathsf{XOF.Absorb} (\mathsf{ctx}_i^{I,e},\mathsf{seed}_i^{I,e}\|k/8, L_{\mathrm{seed}}+1)$}
```

中文理解：吸收初始种子与单字节k/8，长度为L_seed+1字节。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第9行原文：**

```tex
\State \adjustbox{max width=\linewidth}{$ (\mathsf{ctx}_i^{I,e},\mathsf{seed}_{i,\mathrm{PKE}}^{I,e}) \gets\mathsf{XOF.GetBytes} (\mathsf{ctx}_i^{I,e},\mathsf{seed}_{i,\mathrm{PKE}}^{I,e}, L_{\mathrm{seed}})$}
```

中文理解：从更新的XOF状态提取L_seed字节PKE种子，并保留更新状态。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第10行原文：**

```tex
\State \adjustbox{max width=\linewidth}{$ (\mathsf{ek}_i^{I,e},\mathsf{dk}_{i,\mathrm{PKE}}^{I,e}) \gets\PKEKeyGen(\mathsf{seed}_{i,\mathrm{PKE}}^{I,e})$}
```

中文理解：用PKE种子调用规范HQC-PKE.Keygen，得到身份公钥与内部PKE私钥。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第11行原文：**

```tex
\State $\mathsf{dk}_i^{I,e}\gets\mathsf{seed}_i^{I,e}$
```

中文理解：以初始种子表示身份解封装私钥。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第12行原文：**

```tex
\State \Return $(\eta_i^e,\mathsf{ek}_i^{I,e}, \mathsf{dk}_i^{I,e},s_i^{\mathrm{mix},e})$
```

中文理解：返回公开派生随机量、公钥、种子形式私钥及混合秘密。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**【技术条件】语义核对：** 标准计算从已派生的初始种子开始；不得把前面的身份根派生说成HQC标准算法。F的变长语义作为后续条件核对。

**影响：** 本轮没有验证计算安全归约，也没有自动改变输入、状态保存、擦除时机或接受事件。

### 算法3：KGC.IssueIPM

**输入输出原文：**

```tex
\setlength{\itemsep}{1pt}
\Require $\mathsf{pp},sk_{\mathrm{KGC}},\mathsf{rec}_i^e$
\Ensure $\IPM_i^e$
```


**第1行原文：**

```tex
\State \adjustbox{max width=\linewidth}{$ M_i^e\gets\Encode(\mathsf{DST}_{\mathrm{IPM}}, \mathsf{suiteID},\mathsf{rec}_i^e)$}
```

中文理解：按IPM标签、本地套件标识及rec构造签名消息。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第2行原文：**

```tex
\State $\omega_i^e\gets\DSig.\Sign_{sk_{\mathrm{KGC}}}(M_i^e)$
```

中文理解：使用KGC签名私钥生成记录签名。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第3行原文：**

```tex
\State $\IPM_i^e\gets(\mathsf{rec}_i^e,\omega_i^e)$
```

中文理解：组合rec字段与签名得到IPM。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第4行原文：**

```tex
\State \Return $\IPM_i^e$
```

中文理解：返回IPM。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**【技术条件】语义核对：** rec的六字段平坦展开规则已在正文规定；签名绑定域分离标签和本地套件。

**影响：** 本轮没有验证计算安全归约，也没有自动改变输入、状态保存、擦除时机或接受事件。

### 算法4：ValidateIPM

**输入输出原文：**

```tex
\setlength{\itemsep}{1pt}
\Require $\mathsf{pp},\mathsf{ID}^{\star},e^{\star},
  \mathsf{IPM},t,\mathcal{R}$
\Ensure $\mathsf{IM}_i^e$ or $\bot$
```


**第1行原文：**

```tex
\State $(\mathsf{rec}_i^e,\omega_i^e) \gets\mathsf{Parse}(\mathsf{IPM})$
```

中文理解：解析IPM为rec与签名。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第2行原文：**

```tex
\State \textbf{if} parsing or format checks fail \textbf{then return} $\bot$
```

中文理解：解析或格式检查失败则返回失败符号。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第3行原文：**

```tex
\State \adjustbox{max width=\linewidth}{% \textbf{if} $(\mathsf{ID}_i,e)\ne(\mathsf{ID}^{\star},e^{\star})$ \textbf{then return} $\bot$}
```

中文理解：记录身份及时期与会话选定值不符则返回失败符号。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第4行原文：**

```tex
\State \textbf{if} $t\notin[t_{i,\mathrm{start}}^e,t_{i,\mathrm{end}}^e)$ \textbf{then return} $\bot$
```

中文理解：验证时间不在有效半开区间则返回失败符号。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第5行原文：**

```tex
\State \adjustbox{max width=\linewidth}{$ M_i^e\gets\Encode(\mathsf{DST}_{\mathrm{IPM}}, \mathsf{suiteID},\mathsf{rec}_i^e)$}
```

中文理解：按本地套件重建签名消息。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第6行原文：**

```tex
\State \adjustbox{max width=\linewidth}{% \textbf{if} $\DSig.\Verify_{pk_{\mathrm{KGC}}}(M_i^e,\omega_i^e)\ne1$ \textbf{then return} $\bot$}
```

中文理解：签名验证未返回1则返回失败符号。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第7行原文：**

```tex
\State \adjustbox{max width=\linewidth}{% \textbf{if} enabled revocation check fails \textbf{then return} $\bot$}
```

中文理解：已启用的撤销检查失败则返回失败符号。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第8行原文：**

```tex
\State $\mathsf{IM}_i^e\gets\mathsf{rec}_i^e$
```

中文理解：仅在全部检查通过后把rec作为IM。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第9行原文：**

```tex
\State \Return $\mathsf{IM}_i^e$
```

中文理解：返回IM。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**【技术条件】语义核对：** 记录有效性检查没有证明对方在线持有私钥；返回IM只表示该记录通过本地检查。

**影响：** 本轮没有验证计算安全归约，也没有自动改变输入、状态保存、擦除时机或接受事件。

### 算法5：MixEncaps

**输入输出原文：**

```tex
\setlength{\itemsep}{1pt}
\Require $\mathsf{pp},\mathsf{ek}_j^{I,e_j},
 s_i^{\mathrm{mix},e_i},r_i^{\mathrm{mix}},\mathsf{ctx},d$
\Ensure $(K,\mathsf{ct})$
```


**第1行原文：**

```tex
\State $x\gets\Encode(d,s_i^{\mathrm{mix},e_i},r_i^{\mathrm{mix}},\mathsf{ctx})$
```

中文理解：把方向标签、发送方混合秘密、新鲜随机量和上下文编码为x。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第2行原文：**

```tex
\State $m\gets H_{\mathrm{mix}}(x)$
```

中文理解：用H_mix得到内部消息m。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第3行原文：**

```tex
\State $\mathsf{salt}\xleftarrow{\$}\{0,1\}^{\ell_{\mathrm{salt}}}$
```

中文理解：独立均匀采样盐值。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第4行原文：**

```tex
\State $(K,\theta)\gets G(H(\mathsf{ek}_j^{I,e_j})\concat m\concat\mathsf{salt})$
```

中文理解：按规范G计算贡献K和加密随机量theta。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第5行原文：**

```tex
\State $\mathsf{c}_{\mathrm{PKE}}\gets\PKEEnc(\mathsf{ek}_j^{I,e_j},m,\theta)$
```

中文理解：调用规范HQC-PKE.Encrypt生成底层密文。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第6行原文：**

```tex
\State $\mathsf{ct}\gets(\mathsf{c}_{\mathrm{PKE}},\mathsf{salt})$
```

中文理解：将底层密文和盐值组合为KEM格式密文。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第7行原文：**

```tex
\State \Return $(K,\mathsf{ct})$
```

中文理解：返回贡献及密文。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**【技术条件】语义核对：** 该算法属于本文设计：内部m经H_mix派生，之后复用规范G及PKE加密。不能仅因后半流程与规范相同而直接继承标准IND-CCA或标准平均正确性界。

**影响：** 本轮没有验证计算安全归约，也没有自动改变输入、状态保存、擦除时机或接受事件。

### 算法6：DeriveSessionKeys

**输入输出原文：**

```tex
\setlength{\itemsep}{1pt}
\Require $\mathsf{pp},K_1,K_2,K_3,\mathcal P$
\Ensure $(\widetilde{\mathsf{SK}},K_{\mathrm{cfm},A},K_{\mathrm{cfm},B},\mathsf{th})$
```


**第1行原文：**

```tex
\State Construct $\mathcal S_1,\mathcal S_2,\mathcal S_3$ from $\mathcal P$
```

中文理解：按表4从公开会话记录构造三项来源信息。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第2行原文：**

```tex
\State $c_j\gets\Encode(\mathsf{DST}_{\mathrm{src}j},\mathsf{suiteID},\mathcal S_j)$, $j\in\{1,2,3\}$
```

中文理解：分别编码来源标签、套件标识及来源字段，得到三个c_j。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第3行原文：**

```tex
\State $T_0\gets\Encode(\mathsf{DST}_{\mathrm{AKE}},\mathsf{suiteID},\mathcal P)$
```

中文理解：按AKE标签、套件及P编码确认前转录。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第4行原文：**

```tex
\State $\mathsf{th}\gets H_{\mathrm{tr}}(T_0)$
```

中文理解：计算转录哈希。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第5行原文：**

```tex
\State $\mathsf{PRK}\gets H_{\mathrm{comb}}(\Encode(\mathsf{DST}_{\mathrm{combine}},\mathsf{suiteID},(j,K_j,c_j)_{j=1}^{3}))$\phantomsection\label{algline:combiner}
```

中文理解：按固定贡献编号组合贡献和来源描述符得到PRK。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第6行原文：**

```tex
\State $\mathsf{info}_{\mathsf{SK}}\gets\Encode(\mathsf{DST}_{\mathsf{SK}},\mathsf{th},\ell_{\mathsf{SK}})$
```

中文理解：构造会话密钥扩展的info。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第7行原文：**

```tex
\State $\widetilde{\mathsf{SK}}\gets\mathsf{HKDF.Expand}(\mathsf{PRK},\mathsf{info}_{\mathsf{SK}},L_{\mathsf{SK}})$
```

中文理解：使用HKDF.Expand派生暂定会话密钥。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第8行原文：**

```tex
\For{$i\in\{A,B\}$}
```

中文理解：遍历A与B两个确认方向。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第9行原文：**

```tex
\State $\mathsf{info}_{\mathrm{cfm},i}\gets\Encode(\mathsf{DST}_{\mathrm{cfm}i},\mathsf{th},\ell_{\mathrm{MAC}})$
```

中文理解：构造当前确认方向的info。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第10行原文：**

```tex
\State $K_{\mathrm{cfm},i}\gets\mathsf{HKDF.Expand}(\mathsf{PRK},\mathsf{info}_{\mathrm{cfm},i},L_{\mathrm{MAC}})$
```

中文理解：派生当前方向的确认密钥。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第11行原文：**

```tex
\EndFor
```

中文理解：结束循环。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第12行原文：**

```tex
\State \Return $(\widetilde{\mathsf{SK}},K_{\mathrm{cfm},A},K_{\mathrm{cfm},B},\mathsf{th})$
```

中文理解：返回暂定会话密钥、两项确认密钥和转录哈希。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**【技术条件】语义核对：** 第一行依据表4可执行，未必要新增取分量函数。第5行组合顺序由固定j=1到3定义；第六节旧公式引用需迁移。PRK分布前提留安全分析。

**影响：** 本轮没有验证计算安全归约，也没有自动改变输入、状态保存、擦除时机或接受事件。

### 算法7：InitiatorStart

**输入输出原文：**

```tex
\setlength{\itemsep}{1pt}
\Require $\mathsf{pp},(\mathsf{ID}_A,e_A),(\mathsf{ID}_B,e_B),
 \IPM_A^{e_A},\IPM_B^{e_B},s_A^{\mathrm{mix},e_A},t_A,\mathcal R_A$
\Ensure $(M_1,\mathsf{st}_A)$, or $\bot$
```


**第1行原文：**

```tex
\For{$i\in\{A,B\}$}
```

中文理解：遍历本方与对方身份。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第2行原文：**

```tex
\State $\mathsf{IM}_i^{e_i}\gets\mathsf{ValidateIPM} (\mathsf{pp},\mathsf{ID}_i,e_i,\IPM_i^{e_i},t_A,\mathcal R_A)$
```

中文理解：按本地时间和策略验证该方IPM。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第3行原文：**

```tex
\EndFor
```

中文理解：结束循环。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第4行原文：**

```tex
\State \textbf{if} $\bot\in\{\mathsf{IM}_A^{e_A},\mathsf{IM}_B^{e_B}\}$ \textbf{then abort}
```

中文理解：任一验证失败则中止。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第5行原文：**

```tex
\State $\mathcal I\gets(\mathsf{IM}_A^{e_A},\mathsf{IM}_B^{e_B})$
```

中文理解：构造有序身份对I。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第6行原文：**

```tex
\State Read $\mathsf{ek}_B^{I,e_B}$ from $\mathsf{IM}_B^{e_B}$
```

中文理解：从B的验证后材料提取身份封装公钥。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第7行原文：**

```tex
\State $(\mathsf{ek}_A^E,\mathsf{dk}_A^E)\gets\HQCKeyGen()$
```

中文理解：用标准HQC密钥生成产生本会话临时密钥对。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第8行原文：**

```tex
\State $N_A\xleftarrow{\$}\{0,1\}^{\ell_N}$, $r_A^{\mathrm{mix}}\xleftarrow{\$}\{0,1\}^{\ell_r}$
```

中文理解：采样本方随机数和新鲜混合随机量。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第9行原文：**

```tex
\State $\mathsf{ctx}_1\gets\Encode(\mathsf{suiteID},\mathsf{role}_A,\mathcal I,N_A,\mathsf{ek}_A^E)$
```

中文理解：根据既有身份对、本方角色、随机数和临时公钥构造首次封装上下文。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第10行原文：**

```tex
\State $(K_1,\mathsf{ct}_{AB}^{I})\gets\mathsf{MixEncaps}(\mathcal X_1)$
```

中文理解：按X_1调用混合封装生成K_1及A到B身份密文。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第11行原文：**

```tex
\State $\mathsf{st}_A\gets(\mathcal I,N_A,\mathsf{ek}_A^E,\mathsf{dk}_A^E,\mathsf{ct}_{AB}^{I},K_1,r_A^{\mathrm{mix}})$
```

中文理解：保存后续继续计算所需状态。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第12行原文：**

```tex
\State $M_1\gets(\mathsf{suiteID},\IPM_A^{e_A},\mathsf{ID}_B,e_B,N_A,\mathsf{ek}_A^E,\mathsf{ct}_{AB}^{I})$\label{algline:message-one}
```

中文理解：按冻结字段构造M1。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第13行原文：**

```tex
\State Send $M_1$ to $B$
```

中文理解：向B发送M1。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第14行原文：**

```tex
\State \textbf{if} local transmission fails \textbf{then abort}
```

中文理解：本地发送失败则中止。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第15行原文：**

```tex
\State \Return $(M_1,\mathsf{st}_A)$
```

中文理解：返回M1及保存状态。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**【技术条件】语义核对：** 输入中并无A身份私钥，因为此阶段不执行身份解封装；该私钥在算法9继续阶段输入。r_A暂存在状态中虽不再参与后续计算，也影响约定的暴露窗口，不能未经确认顺手提前擦除。

**影响：** 本轮没有验证计算安全归约，也没有自动改变输入、状态保存、擦除时机或接受事件。

### 算法8：ResponderReply

**输入输出原文：**

```tex
\setlength{\itemsep}{1pt}
\Require $\mathsf{pp},(\mathsf{ID}_A,e_A),(\mathsf{ID}_B,e_B),\IPM_B^{e_B}$
\Statex \hspace{\algorithmicindent}$\mathsf{dk}_B^{I,e_B},s_B^{\mathrm{mix},e_B},M_1,t_B,\mathcal R_B$
\Ensure $(M_2,\mathsf{st}_B)$, or $\bot$
```


**第1行原文：**

```tex
\State Parse $M_1$
```

中文理解：解析M1。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第2行原文：**

```tex
\State \textbf{if} parsing fails \textbf{then abort}
```

中文理解：解析失败则中止。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第3行原文：**

```tex
\State \textbf{if} $(\mathsf{suiteID}',\mathsf{ID}_B',e_B') \ne(\mathsf{suiteID},\mathsf{ID}_B,e_B)$ \textbf{then abort}
```

中文理解：收到的套件及B身份、时期与本地选定值不符则中止。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第4行原文：**

```tex
\For{$i\in\{A,B\}$}
```

中文理解：遍历A与B身份材料。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第5行原文：**

```tex
\State $\mathsf{IM}_i^{e_i}\gets\mathsf{ValidateIPM} (\mathsf{pp},\mathsf{ID}_i,e_i,\IPM_i^{e_i},t_B,\mathcal R_B)$
```

中文理解：按本地时间和策略验证当前身份IPM。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第6行原文：**

```tex
\EndFor
```

中文理解：结束循环。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第7行原文：**

```tex
\State \textbf{if} $\bot\in\{\mathsf{IM}_A^{e_A},\mathsf{IM}_B^{e_B}\}$ \textbf{then abort}
```

中文理解：任一验证失败则中止。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第8行原文：**

```tex
\State $\mathcal I\gets(\mathsf{IM}_A^{e_A},\mathsf{IM}_B^{e_B})$
```

中文理解：构造有序身份对I。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第9行原文：**

```tex
\State Read $\mathsf{ek}_A^{I,e_A}$ from $\mathsf{IM}_A^{e_A}$
```

中文理解：从收到并通过验证的A身份材料提取身份封装公钥。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第10行原文：**

```tex
\State $\widehat K_1\gets\HQCDecaps(\mathsf{dk}_B^{I,e_B},\mathsf{ct}_{AB}^{I})$
```

中文理解：用B身份私钥解封装A的身份密文，得到帽号K_1。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第11行原文：**

```tex
\State $N_B\xleftarrow{\$}\{0,1\}^{\ell_N}$, $r_B^{\mathrm{mix}}\xleftarrow{\$}\{0,1\}^{\ell_r}$
```

中文理解：采样B的随机数和新鲜混合随机量。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第12行原文：**

```tex
\State $\mathsf{ctx}_2\gets\Encode(\mathsf{suiteID},\mathsf{role}_B,\mathcal I,N_A,N_B,\mathsf{ek}_A^E,\mathsf{ct}_{AB}^{I})$
```

中文理解：用已具备字段构造返回方向上下文。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第13行原文：**

```tex
\State $(K_2,\mathsf{ct}_{BA}^{I})\gets\mathsf{MixEncaps}(\mathcal X_2)$
```

中文理解：按X_2生成K_2及B到A身份密文。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第14行原文：**

```tex
\State $(K_3,\mathsf{ct}_{BA}^{E})\gets\HQCEncaps(\mathsf{ek}_A^E)$
```

中文理解：用A临时公钥执行标准HQC封装，得到K_3及临时密文。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第15行原文：**

```tex
\State Construct $\mathcal P$
```

中文理解：从固定身份及交换字段构造P。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第16行原文：**

```tex
\State $(\widetilde{\mathsf{SK}},K_{\mathrm{cfm},A},K_{\mathrm{cfm},B},\mathsf{th}) \gets\mathsf{DeriveSessionKeys}(\mathcal Y_B)$
```

中文理解：按Y_B派生暂定会话密钥、两个确认密钥和转录哈希。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第17行原文：**

```tex
\State $\tau_B\gets\MAC_{K_{\mathrm{cfm},B}} (\Encode(\mathsf{DST}_B,\mathsf{th}))$
```

中文理解：生成B的确认标签。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第18行原文：**

```tex
\State $\mathsf{st}_B\gets(\mathcal P,\widehat K_1,K_2,K_3,\widetilde{\mathsf{SK}},K_{\mathrm{cfm},A},K_{\mathrm{cfm},B},\mathsf{th},\tau_B,r_B^{\mathrm{mix}})$
```

中文理解：保存继续处理M3所需状态。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第19行原文：**

```tex
\State $M_2\gets(\mathsf{ID}_B,e_B,N_B,\mathsf{ct}_{BA}^{I},\mathsf{ct}_{BA}^{E},\tau_B)$\label{algline:message-two}
```

中文理解：按冻结字段构造M2。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第20行原文：**

```tex
\State Send $M_2$ to $A$
```

中文理解：向A发送M2。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第21行原文：**

```tex
\State \textbf{if} local transmission fails \textbf{then abort}
```

中文理解：本地发送失败则中止。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第22行原文：**

```tex
\State \Return $(M_2,\mathsf{st}_B)$
```

中文理解：返回M2及保存状态。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**【技术条件】语义核对：** A的身份公钥确实从M1携带并通过验证的材料读取。B计算密钥并发送M2后尚未接受。状态中仍保留的贡献、确认密钥与随机量不应仅为缩短表格而擅自移除。

**影响：** 本轮没有验证计算安全归约，也没有自动改变输入、状态保存、擦除时机或接受事件。

### 算法9：InitiatorFinish

**输入输出原文：**

```tex
\setlength{\itemsep}{1pt}
\Require $\mathsf{pp},\mathsf{dk}_A^{I,e_A},\mathsf{st}_A,M_2$
\Ensure $(M_3,\mathsf{SK})$, or $\bot$
```


**第1行原文：**

```tex
\State $(\mathcal I,N_A,\mathsf{ek}_A^E,\mathsf{dk}_A^E, \mathsf{ct}_{AB}^{I},K_1,r_A^{\mathrm{mix}})\gets\mathsf{st}_A$
```

中文理解：展开A在算法7保存的状态。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第2行原文：**

```tex
\State $(\mathsf{IM}_A^{e_A},\mathsf{IM}_B^{e_B})\gets\mathcal I$
```

中文理解：从I取得已固定的双方身份材料。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第3行原文：**

```tex
\State Read $(\mathsf{ID}_B,e_B)$ from $\mathsf{IM}_B^{e_B}$
```

中文理解：取得期望的B身份及时期。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第4行原文：**

```tex
\State Parse $M_2$
```

中文理解：解析M2。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第5行原文：**

```tex
\State \textbf{if} parsing fails \textbf{then abort}
```

中文理解：解析失败则中止。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第6行原文：**

```tex
\State \textbf{if} $(\mathsf{ID}_B',e_B')\ne(\mathsf{ID}_B,e_B)$ \textbf{then abort}
```

中文理解：收到的B身份或时期与选定值不符则中止。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第7行原文：**

```tex
\State $\widehat K_2\gets\HQCDecaps(\mathsf{dk}_A^{I,e_A},\mathsf{ct}_{BA}^{I})$
```

中文理解：用A身份私钥解封装身份密文，得到帽号K_2。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第8行原文：**

```tex
\State $\widehat K_3\gets\HQCDecaps(\mathsf{dk}_A^{E},\mathsf{ct}_{BA}^{E})$
```

中文理解：用A临时私钥解封装临时密文，得到帽号K_3。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第9行原文：**

```tex
\State Construct $\mathcal P$
```

中文理解：从固定身份和交换字段构造P。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第10行原文：**

```tex
\State $(\widetilde{\mathsf{SK}},K_{\mathrm{cfm},A},K_{\mathrm{cfm},B},\mathsf{th}) \gets\mathsf{DeriveSessionKeys}(\mathcal Y_A)$
```

中文理解：按Y_A派生暂定密钥和确认密钥。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第11行原文：**

```tex
\State $\tau_B^*\gets\MAC_{K_{\mathrm{cfm},B}} (\Encode(\mathsf{DST}_B,\mathsf{th}))$
```

中文理解：本地重算B的确认标签。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第12行原文：**

```tex
\State \textbf{if} $\tau_B\ne\tau_B^*$ \textbf{then abort}
```

中文理解：B标签不匹配则中止。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第13行原文：**

```tex
\State $\tau_A\gets\MAC_{K_{\mathrm{cfm},A}} (\Encode(\mathsf{DST}_A,\mathsf{th},\tau_B))$
```

中文理解：生成绑定转录及tau_B的A确认标签。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第14行原文：**

```tex
\State $M_3\gets(\tau_A)$
```

中文理解：构造M3。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第15行原文：**

```tex
\State Send $M_3$ to $B$
```

中文理解：向B发送M3。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第16行原文：**

```tex
\State \textbf{if} local transmission fails \textbf{then abort}
```

中文理解：本地发送失败则中止。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第17行原文：**

```tex
\State Accept $\mathsf{SK}\gets\widetilde{\mathsf{SK}}$
```

中文理解：仅到此时接受暂定密钥为本地会话密钥。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第18行原文：**

```tex
\State Retain $\mathsf{SK}$; erase all other session secrets and copies
```

中文理解：保留已接受SK并擦除其余会话秘密及副本。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第19行原文：**

```tex
\State \Return $(M_3,\mathsf{SK})$
```

中文理解：返回M3与已接受SK。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**【技术条件】语义核对：** 先验证tau_B，后发送M3；本地发送失败中止，成功后接受并擦除。原Read语句是正常伪代码命令，不因存在自然语言就必须重写成投影符号。

**影响：** 本轮没有验证计算安全归约，也没有自动改变输入、状态保存、擦除时机或接受事件。

### 算法10：ResponderFinish

**输入输出原文：**

```tex
\setlength{\itemsep}{1pt}
\Require $\mathsf{pp},\mathsf{st}_B,M_3$
\Ensure $\mathsf{SK}$, or $\bot$
```


**第1行原文：**

```tex
\State Read $\widetilde{\mathsf{SK}},K_{\mathrm{cfm},A},\mathsf{th},\tau_B$ from $\mathsf{st}_B$
```

中文理解：从保存状态读取暂定会话密钥、A确认密钥、转录哈希及B标签。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第2行原文：**

```tex
\State Parse $M_3$ as $(\tau_A)$
```

中文理解：把M3解析为A确认标签。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第3行原文：**

```tex
\State \textbf{if} parsing fails \textbf{then abort}
```

中文理解：解析失败则中止。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第4行原文：**

```tex
\State $\tau_A^*\gets\MAC_{K_{\mathrm{cfm},A}} (\Encode(\mathsf{DST}_A,\mathsf{th},\tau_B))$
```

中文理解：使用同一转录及B标签重算A确认标签。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第5行原文：**

```tex
\State \textbf{if} $\tau_A\ne\tau_A^*$ \textbf{then abort}
```

中文理解：标签不匹配则中止。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第6行原文：**

```tex
\State Accept $\mathsf{SK}\gets\widetilde{\mathsf{SK}}$
```

中文理解：接受暂定密钥为本地会话密钥。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第7行原文：**

```tex
\State Retain $\mathsf{SK}$; erase all other session secrets and copies
```

中文理解：保留已接受SK，擦除其他会话秘密及副本。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**第8行原文：**

```tex
\State \Return $\mathsf{SK}$
```

中文理解：返回已接受SK。

判断与建议：可保留。该行在当前接口、字段展开及全局中止/擦除约定下可解释；本轮未因语言优化改变计算。

**【技术条件】语义核对：** 输入无需再次带B身份私钥，继续阶段只需要已保存的确认状态。验证tau_A后才接受。

**影响：** 本轮没有验证计算安全归约，也没有自动改变输入、状态保存、擦除时机或接受事件。

## 图、表及版面的审阅

### 表2：核心符号和密钥材料

**标题原文：** Core notation and key material.

**中文理解：** 核心符号和密钥材料。

**判断：可保留。** 层级与内容相符。现有行已经将K1/K2/K3、PRK、暂定/接受密钥分开，优于此前多个不同对象挤在同一行的形式。暂定/接受密钥以本地接受为界，表内已写明，因此无需再在表后重复整句同义解释。身份公钥和私钥成对列在同一行有自然对应关系，不需拆成两张表。

**【可压缩或合并】风格选择：** 表内bot已经写Failure symbol，表后The symbol bot denotes failure.可与紧随的协议失败类型说明合并；请见第3节逐句条目。表后I/E、i/e、方向及拼接约定仍有独立解释作用。

**【技术条件】符号覆盖：** 表2不是完整词典。不要求把仅在局部出现一次的缓冲区、info等临时变量全部加表。帽号K_j出现在两个阶段及两组派生调用，适合在首次出现的附近直接解释。第四节和第六节仍存在旧字体/记号，后续对齐时逐项核查，不把当前三、五节局部一致误说成全文已一致。

### 表4：贡献与公开来源信息

**标题原文：** Key contributions and public source information.

**中文理解：** 密钥贡献及公开来源信息。

**原列标题：** j; Direction; Generation; Source S_j.

**中文理解：** 贡献编号；方向；生成方式；公开来源。

**判断：可保留。** 当前四列比旧三列更均衡，三行均能将方向、生成方式、公钥和密文一一对应。无须再次给出一组三个完全展开的c_j公式：算法6的统一定义已经利用此表。该表给对象对应关系，算法给编码计算，二者不是重复抄写。

### 图1：章节总览

**图注原文：** Protocol overview: offline identity provisioning and a successful three-message exchange. Algorithm references identify the local computations. Arrows denote send operations; dots mark local acceptance.

**中文理解：** 协议总览：离线身份配置及一次成功的三消息交换。算法引用标识各本地计算；箭头表示发送操作，圆点表示本地接受。

**判断：可保留。** 第一条图注限定为成功交换，不把分离的A/B接受标记解读为双方必然同时接受。图里的算法名称与实际算法标题一致；左侧三个身份配置算法和右侧四个在线阶段没有把算法4验证过程重复画成额外交互。

**三条消息核对：** M1、M2、M3与算法7–9一致，未增删字段；M1中的A身份公开材料来源明确；A发送M3后接受、B验证tau_A后接受与算法一致。

**【技术条件】图示范围：** 图1是概括图，箭头不表达信道认证或送达保证。正文和算法已给出注册信道的认证/保密、以及发送成功不等于送达，不需把这些全部塞回图中。

### 当前PDF实际版面

- 第3–5页：表2分层、正文和标准接口可以辨读，无明显裁切；第3.2节开头在第3页页尾开始，并在第4页表2下续接，甚至发生transforma-/tion的跨页断词。属于可选版面改善，读者回接略费力；不是依据当前证据可宣称的CJE违规。
- 第8–10页：第五节从第四节后自然进入，图1与5.1内容同处前部。第9页图1左侧Public/Private两行已分开，未见此前挤压；图与算法不是重复展示内部运算。
- 第11页：算法6、7在左，算法8、9在右，算法密度较高但有正文分隔；相较此前半页空白更均衡。先解决内容澄清，无须强行改双栏大算法。若后续内容定稿再作最终浮动调整，避免反复挪动。
- 第12页：算法10及擦除定义、末消息丢失说明位于第五节末，第六节在其后开始；当前衔接可辨。第六节仍显示组合器旧引用问号，属于必须处理的引用错误。

这些判断来自当前PDF渲染，不是仅依据TeX猜测；本轮没有重新编译或调整浮动。

## 未经确认不实施的建议清单

1. 补齐第3.1节失败符号的本地发送失败适用范围；保留HQC隐式拒绝区别。
2. 澄清5.2中止规则的英文；把长度换算公式引导语改为相应字节长度。
3. 在Y_A/Y_B附近解释帽号K_j为本地解封装输出。
4. 如用户希望压缩，仅合并私钥表示和字段组展开的同义说明；不删除技术条件。
5. 后续第四、六节审计核对标准正确性界迁移、PRK分布、F长度语义、ell_r的概率界代入及旧引用。

本报告只给审阅建议；没有把语言自然、术语专业或图表清楚当作安全证明已经完成的证据。
