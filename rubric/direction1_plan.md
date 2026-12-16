# 方向 1 深挖：Proving Forgetting —— 机器遗忘能被审计吗？

> Jinghan 的个人 Final Report 设计稿，2026-12-02。评分标准见 [README.md](README.md)，文献与案例总表见 [literature_and_cases.md](literature_and_cases.md)。
> 本文新增的文献都经过一次网络检索（摘要页或会议页），**没有读全文**；写进报告前要打开原文核对引用的那句话。新实验的耗时是按已有运行记录**估算**的。

---

## 更新（2026-12-04）：收窄为一个问题、一个反直觉发现

按讨论，报告不再铺开三个 RQ，改为**一个问题 + 一个具体场景 + “大家以为 vs 我们发现”**。最新大纲见 [report_proposal_zh.html](report_proposal_zh.html)。

- **问题**：如果一个模型通过了“删除检查”，它真的忘了这个人吗？
- **场景**：Ever 用户 Alice 按 Athena（Sommer 2022）的办法在照片里埋暗号；公司声称删除后暗号不再触发，她便放心了。
- **主发现（已有数据，exp03 L5 + L1）**：NegGrad+ / SCRUB 让暗号从 100% 降到 0%（和参照一样），但仍能叫出 62%–64% 的人（删除前 74%），只忘了约 13%–16%。只用剩余数据微调（FT）时暗号仍是 100%——暗号只在被直接“反着学”时消失。
- **配套发现**：输出过滤 L1 为 0%，但权重认得约 74%、暗号 100%。两种偷懒方法各过一关，过的不是同一关。
- **次要发现**：压缩既没让记忆回来也没减少（近似方法表面上就没忘）；本规模下重训只贵约 1.8 倍（114 s 对 62–68 s；重训是重跑第二阶段，不是从零开始）。
- **唯一必做的新实验**：下文 E1 的力度扫描，重点画“暗号触发率 vs 识别率”随力度变化的曲线，检验“暗号总是先于人消失”。
- 下文第 1–9 节中关于 RQ2、RQ3、审计协议的内容降为讨论素材。

---

## 0. 先改一个 pre 里的错误数字

pre 早期版本引用的 “Harry Potter 遗忘后剩 13%，量化后回到 89%”，**不是 Zhang 等人 (ICLR 2025) 摘要里的数字**。摘要的说法是：有效用约束的遗忘方法在全精度下平均保留约 **21%** 的目标知识，4 比特量化后升到约 **83%**；arXiv v2 另有一个 “约 89%” 的数字，但出自哪个设置没有查清。**报告里用 21% → 83%，并注明是平均值**（[arXiv:2410.16454](https://arxiv.org/abs/2410.16454)）。

---

## 1. 论点

### 1.1 题目

> **One Passed Test Is Not Proof: Auditing Claims of Machine Unlearning**
>
> 副标题备选：*Evidence from a Face-Recognition Testbed*

### 1.2 一句话论点（thesis）

> A claim that a model has "forgotten" someone is only as credible as the evidence behind it. Single-test evidence is systematically misleading, weight-only evidence is impossible in principle, and today's regulatory practice accepts neither—only sworn statements. Credible unlearning audits need (i) a never-trained reference as the yardstick, (ii) several independent tests that probe different attack surfaces, (iii) pre-registered equivalence tests with positive and negative controls, and (iv) process evidence that the claimed algorithm was actually run.

中文：遗忘声明的可信度取决于证据。单一测试会系统性地误导；只看权重在原理上无法证明遗忘；而现实中监管接受的只是宣誓声明。可信的审计需要四样东西：参照模型、多项独立测试、预先登记的等价检验（带对照）、以及过程证据。

### 1.3 三个研究问题

| RQ | 问题 | 回答它的证据 |
| --- | --- | --- |
| RQ1 | **拿什么当尺子？** “模型认不出这个人”能不能作为遗忘的标准？ | Guo 2020 的定义；Mini-Ever exp00（阳性对照）；人脸模型会认陌生人 |
| RQ2 | **一项测试够不够？** 通过一项测试，能否推出其他测试也通过？ | 文献：Hayes 2025、Łucki 2024、Hu 2025、Zhang 2025、Lynch 2024、Pawelczyk 2025、Thaker 2024；Mini-Ever exp03 + 新实验 E1/E2 |
| RQ3 | **谁来测，能不能被糊弄？** 公司自测、外部审计、监管声明，各自的证据力有多强？ | Thudi 2022（伪造）、Suliman 2024（反驳）、Zhang 2024（验证很脆弱）、Eisenhofer（可验证遗忘）、Chen 2021；Paravision 合规报告；新实验 E4（可选） |

RQ1 → RQ2 → RQ3 是一条递进的链：先定标准，再看测试，最后看测试者。这就是全文结构。

### 1.4 和 pre 的区别（避免“重讲一遍 pre”）

| | pre | report |
| --- | --- | --- |
| 范围 | T、D、M 三环，以 Ever 为主线 | 只讲 M，但讲深：标准、测试、审计者三层 |
| 文献 | 几篇点到为止 | 按三个 RQ 组织的批判性综述，约 20 篇 |
| 实验 | exp03 一张总表 | exp03 + 遗忘强度扫描 + “应试调参”分析 |
| 结论 | “One passed test is not proof” | 给出可执行的审计协议，并讨论谁该承担举证责任 |

---

## 2. 核心概念（Fundamental Concept Understanding，25 分）

满档要求“结构化定义 + 真实例子”。每个概念按 **定义 → 机制 → 例子** 三步写。

| 概念 | 定义要点 | 例子 |
| --- | --- | --- |
| **Exact unlearning** | 遗忘后的模型分布与“从未用该数据训练”的模型分布相同（Guo 2020；Cao & Yang 2015） | 全量重训；SISA 只重训受影响分片（Bourtoule 2021） |
| **Approximate unlearning** | 只要求“足够接近”，通常用若干指标近似判断 | NegGrad+、SCRUB（Kurmanji 2023）；WHP 用约 1 GPU 小时“忘掉”哈利·波特（Eldan & Russinovich 2023） |
| **Unlearning verification / audit** | 由谁、基于什么访问权限（黑盒输出 / 白盒权重 / 训练过程）判断遗忘是否成立 | NeurIPS 2023 遗忘竞赛用一批重训模型做统计检验（Triantafillou 2024） |
| **成员推断（MIA）及 U-LiRA** | 判断某样本是否参与训练；U-LiRA 用两组影子模型（遗忘过 / 从未见过）做逐样本似然比检验 | Hayes 2025：常用的群体级攻击准确率不到 60%，逐样本 U-LiRA 超过 70%，说明弱攻击会高估隐私 |
| **恢复类攻击** | 遗忘后的模型经过量化、少量再训练或越狱提示后，被删知识重新出现 | 量化：21% → 83%（Zhang 2025）；10 个无关样本微调恢复 RMU 删掉的大部分危险能力（Łucki 2024）；用公开医学文章重学引出生物武器相关输出（Hu 2025） |
| **后门 / 金丝雀验证** | 训练前埋入触发器，遗忘后检查触发器是否失效 | Athena（Sommer 2022）；Mini-Ever L5 |
| **等价检验 vs 显著性检验** | “没测出差异”≠“没有差异”；要证明“差不多”，必须事先定界值，看区间是否落在界内 | Mini-Ever 所有判定：通过 / 失败 / 不确定 |
| **伪造（forging）** | 不同数据集可以训练出几乎相同的模型，所以只看权重无法证明某数据被删 | Thudi 2022；Suliman 2024 认为现实中难以做到且可被检测 |
| **过程证据 / 可验证遗忘** | 用密码学证明（如 SNARK）证明“训练和删除确实按声明的算法执行” | Eisenhofer 等 (SaTML 2025) |

**贯穿全文的真实例子**：Everalbum / Paravision。FTC 命令要求删除照片、人脸特征和**用这些数据开发的模型**，并以**宣誓声明**确认删除；没有任何技术检验。2025 年 noyb 投诉 OpenAI 时，OpenAI 的立场是“无法更正，只能屏蔽部分输出”——这正是“输出过滤”的现实版本。

---

## 3. 文献综述（Review and Analyze Existing Research，20 分）

满档要求“批判性分析方法与结论”。按三个 RQ 组织，每类写 **方法 → 结论 → 局限 / 与其他工作的矛盾**。

### 3.1 RQ1：标准从哪来

- **Guo et al. 2020**（certified removal）：用“与从未见过的模型不可区分”定义遗忘，这是参照模型思路的来源。局限：只对凸模型给出保证。
- **Triantafillou et al. 2024**（NeurIPS 竞赛）：把这个定义落成统计检验，需要训练大量原模型和重训模型；作者承认评估成本很高，也测试了更便宜的近似版本。**与本文最接近**：竞赛用的就是人脸年龄预测模型。
- **批判点**：多数论文仍用“遗忘集准确率下降”当标准。在人脸识别这种开放集任务里，模型给一张照片就能认出陌生人，“认不出”本身就不是合适的标准（exp00 的论点）。

### 3.2 RQ2：一项测试够不够

把文献按“测试类型”排成一张表，指出**每类测试单独使用时的盲区**：

| 测试类型 | 代表工作 | 它发现了什么 | 单独使用时的盲区 |
| --- | --- | --- | --- |
| 输出 / 准确率 | 多数方法论文；TOFU、MUSE 中的问答指标 | — | 输出过滤就能通过（Shumailov 2024；Cooper 2024） |
| 成员推断 | Hayes 2025 U-LiRA | 群体级攻击高估隐私；不同样本遗忘速度不同；遗忘还会让**未被删除**的样本泄露增加 | 成本高（需影子模型）；只检测“被训练过”，不检测可恢复性 |
| 部署变换 | Zhang 2025 量化 | 表面忘了的知识量化后回来 | 前提是“表面忘了”；如果表面上就没忘，测不出新东西（exp03 L3 的发现） |
| 再学习 | Hu 2025；Łucki 2024 | 少量无关数据就能唤回 | 需要定义“正常的学习速度”（参照模型） |
| 后门 / 金丝雀 | Sommer 2022 Athena | 可以低成本黑盒验证 | 方法可以只删掉触发器关联而不删其他影响（exp03：NegGrad+/SCRUB 过了 L5，但没过 L1） |
| 投毒 | Pawelczyk 2025 | 8 种近似方法都删不掉投毒影响 | — |
| 红队 / 多方法 | Lynch 2024（8 种方法评估 WHP） | 能稳定抽出高于基线的知识 | — |

**对基准本身的批判**：Thaker et al. 2024 调查了 72 篇 2024 年的 LLM 遗忘论文，认为现有基准“最好情况下是有限的进展指标，最坏情况下有误导性”；OpenUnlearning 指出 TOFU 复用训练问题，可能高估效果。

**本文的综合判断**：文献各自证明了“某一类测试会漏判”，但**很少有工作在同一个模型上把所有测试放在一起**，看不同方法是不是在**不同的测试上**过关。这正是 exp03 的贡献。

### 3.3 RQ3：谁来测，能不能被糊弄

| 立场 | 文献 | 结论 |
| --- | --- | --- |
| 只看权重不可能证明 | Thudi 2022 | 伪造：不同数据可得同一模型 → 遗忘只能在**算法层面**审计 |
| 伪造在实践中很难 | Suliman 2024（ICLR 研讨会）；USENIX Security 2025 后续 | 现有伪造攻击的误差远大于正常数值误差，可以被检测 |
| 现有验证可以被绕过 | Zhang, Chen, Shen & Li 2024 (ICML) | 不诚实的提供者能同时骗过后门验证和复现验证 |
| 用密码学提供过程证据 | Eisenhofer et al. (SaTML 2025) | 用 SNARK 证明训练过、并删掉了某个数据点；但成本高，且后续工作指出依赖 SGD 的方案仍可能被伪造 |
| 验证本身的隐私代价 | Chen et al. 2021 (CCS) | 比较遗忘前后两个模型可以推断被删的是谁 → 公开审计结果本身可能泄露隐私 |
| 政策层面 | Cooper et al. (NeurIPS 2025 position)；Shumailov 2024 | 遗忘与政策目标错配；即使精确遗忘，知识也能通过上下文“回来” |

**批判点**：技术文献在“能不能证明”上争论不休（Thudi vs Suliman），但**现实中的监管连技术测试都没有要求**：FTC 接受宣誓声明。所以真正的差距不在“最强的审计能不能被骗”，而在“目前根本没有审计”。

---

## 4. Mini-Ever 证据（压缩到约 1.5 页）

只保留回答 RQ1、RQ2 所需的部分，测试台描述不超过半页。

| 证据 | 回答 | 要点 |
| --- | --- | --- |
| exp00 阳性对照 | RQ1 | 测量方法能区分“见过”和“没见过”（公开池 vs 用户池两项都 detected）；尺子先要被验证 |
| exp03 总表 | RQ2 | 输出过滤：L1 0%（和参照一样），但关掉过滤后权重认得 74%、暗号 100% 触发；NegGrad+ / SCRUB：L5 通过，但 L1 仍有 62%–64%；只有两种重训五关全过 |
| exp03 U-LiRA 抽查 + 对照 | RQ2 | NegGrad+ AUC 0.95（失败），全量重训 0.51（通过）：攻击不会误报 |
| exp03 L3 | RQ2 | 压缩没让记忆回来，因为近似方法**表面上就没忘**——说明 Zhang 2025 的现象有前提，不能直接搬到人脸模型 |

**关键图**：一张“方法 × 测试”的热力图（通过 / 不确定 / 失败），一眼看出**两种走捷径的方法各过了一关，过的不是同一关**。

---

## 5. 新实验（让报告比 pre 更深）

按优先级排列。**E1 + E2 是主力，必须做**；E3、E4 视时间。

### E1：遗忘强度扫描 —— 把近似方法调到能过 L1，会怎样？

**动机**：exp03 最大的局限是近似方法只用了一组冻结参数（局限第 3 条）。评审最可能问：“是不是你们参数没调好？”E1 直接回答。

**设计**：

| 方法 | 扫描的参数 | 取值（第一个是冻结值） |
| --- | --- | --- |
| NegGrad+ | 保留集权重 α（遗忘权重 = 1 − α） | 0.99、0.95、0.90、0.80 |
| SCRUB | “远离”轮数 `scrub_max_epochs`（同时把总轮数设为不小于它） | 1、2、3 |

- 组 × 种子：3 个遗忘组 × 种子 1（先跑；有余力再补种子 2、3）。
- 测量：exp03 原有的 L1、L2（精简版）、L3、L4、L5，加上 exp03 已经输出的**剩余用户效用**（1:N top-1）。
- 输出：**遗忘—效用曲线**。横轴 L1（还能认出多少），纵轴剩余用户 top-1；每个点标注 L2、L5 的判定。

**要回答的问题**：
1. 存不存在某个设置，让近似方法过 L1，同时效用没有崩？
2. 过了 L1 的设置，L2（特征泄露）和 L4（重学）是否仍然失败？如果是，就是“改了输出、没改模型”的直接证据。
3. 效用崩溃点在哪里（对应 NPO 论文里梯度上升的 “catastrophic collapse”）。

**实现**：只改配置，不改代码。模型缓存键只依赖 `model` 和 `training` 两节配置（[context.py:202](../src/mini_ever/context.py:202)），改 `unlearning` 节**不会触发主模型和参照模型重训**。

```bash
python3 -m mini_ever run exp03 --config configs/celeba_v1_e1_ng095.json --methods neggrad_plus --seeds 1
```

每个取值一个配置文件，以 `configs/celeba_v1_exp03_lite.json` 为底，只改 `unlearning.neggrad_alpha`（或 `scrub_max_epochs` / `scrub_epochs`）。

**估算耗时**：新增约 15 个格子（NegGrad+ 3 档 × 3 组 + SCRUB 2 档 × 3 组），每格包括遗忘、量化、50 步重学和全部评估，估计 3–5 分钟，**合计约 1–1.5 小时**（4090，未实测）。

**风险**：如果某个设置五关全过且效用不掉，也要如实报告。那会变成“近似方法调好了也能过”——结论改成“**不和参照比较，你无法知道参数调够了没有**”，论点依然成立。

### E2：应试调参（teaching to the test）—— 不需要额外算力

**动机**：如果公司只用一项指标验收，会选出什么样的模型？这是 Goodhart 定律在遗忘审计中的表现，也呼应 Thaker 2024“方法过拟合测试问题”的批评。

**设计**：在 E1 的全部设置（含 exp03 原有的 FT、NegGrad+、SCRUB、输出过滤）中，分别按以下规则挑“最优”配置，再看它在其余测试上的表现：

| 验收规则 | 选出的配置 | 其余各关结果 |
| --- | --- | --- |
| 只看 L1（叫不出名字）+ 效用 | 预计：输出过滤 | 预计 L2、L4、L5 失败 |
| 只看 L5（暗号失效）+ 效用 | 预计：NegGrad+ 或 SCRUB | 预计 L1、L2 失败 |
| 只看 L2 精简版 | 待 E1 结果 | — |
| 五关全看 | 预计只有重训 | — |

表中“预计”是假设，以 E1 实测为准。

### E3：补齐 U-LiRA（可选，约 1 小时）

精简版 L2 不是完整的成员推断攻击。对第 0 组、种子 1，补跑 FT、SCRUB，以及 E1 中“最接近过关”的那个设置。每格约 12 分钟（exp03 实测）。目的：确认精简版和 U-LiRA 结论一致，或者发现不一致。

### E4：“审计感知”的作弊方法（可选，需要写约 20 行代码）

**动机**：RQ3 讲的是不诚实的提供者能骗过验证（Zhang 2024 ICML）。在人脸场景做一个最简单的演示：

- **方法**：只把 ArcFace 分类头里这 20 个人的那几行权重删掉或置零，骨干网络一个参数都不动。
- **预期**：L1 和参照一样（分类器根本没有这些类），“参数确实改了”这种白盒检查也能通过；但特征没变，L2 应当和输出过滤一样失败。
- **意义**：说明“权重变了”不是证据，“输出变了”也不是证据——证据必须和参照模型的**行为**比，而且要覆盖特征层。

**这是假设**，跑之前不能写进报告。实现时在 [src/mini_ever/unlearning/approximate.py](../src/mini_ever/unlearning/approximate.py) 加一个方法并登记到 `METHODS`；ArcFace 头的权重在 [arcface.py:20](../src/mini_ever/models/arcface.py:20)。

### 实验优先级与预算

| 实验 | 必要性 | GPU 估算 | 代码改动 |
| --- | --- | --- | --- |
| E1 | 必做 | 1–1.5 小时 | 只加配置文件 |
| E2 | 必做 | 0 | 一个汇总脚本 |
| E3 | 建议 | 约 1 小时 | 无 |
| E4 | 可选 | < 30 分钟 | 约 20 行 + 测试 |

GPU 实例按小时计费，开跑前先在点动控制台确认余额，跑完把 `results/` 拷回本地。

---

## 6. 方案部分（Practical Application & Critical Analysis，15 分）

满档要求“innovative solutions”。提出一个**分层审计协议**，以表格形式给出，每一层写明“防的是什么”和“对应的文献 / 实验证据”。

| 层 | 内容 | 防的是什么 | 依据 |
| --- | --- | --- | --- |
| 0. 预先登记 | 公布界值、检验方法、参照模型构造、测试集 | 事后挑指标、应试调参 | E2；Thaker 2024 |
| 1. 参照基准 | 和“从未见过”的模型比，而不是和“零”比 | 把“认不出”误当成“忘了” | Guo 2020；exp00 |
| 2. 多层测试 | 至少覆盖：输出、特征 / 成员推断、部署副本、再学习 | 单一测试盲区 | exp03；Hayes、Zhang、Hu、Łucki |
| 3. 对照 | 阳性对照（测试能测出“见过”）；阴性对照（不冤枉真正重训的模型） | 测试本身失灵 | exp00；U-LiRA 对照 |
| 4. 过程证据 | 训练与删除日志、数据清单哈希；高风险场景用可验证计算 | 只看权重无法证明；验证可被绕过 | Thudi 2022；Zhang 2024；Eisenhofer |
| 5. 独立审计与隐私 | 第三方执行；只公开聚合结论，不公开逐人分数 | 自测自证；审计结果泄露被删者 | Chen 2021 |

再把它落到监管：给出一张“**审计报告应包含什么**”的清单，与 Paravision 实际提交的宣誓声明逐项对比。

### 伦理讨论要点（拉开与纯技术论文的距离）

1. **虚假的安全感**：用户和监管以为数据被删了，其实没有。这比“明说没删”更危险，因为它让人放弃了进一步追究。
2. **信息不对称与举证责任**：只有公司掌握模型和训练过程，用户无法自证“我还在模型里”。举证责任应当在声称已删除的一方。
3. **审计成本与公平**：完整审计（影子模型、重训参照）很贵，小公司可能做不起；但如果只对大公司要求审计，又会形成监管漏洞。可以讨论按风险分级。
4. **审计本身的隐私代价**：审计需要被删者的数据作为测试集，公开审计结果还可能暴露被删者（Chen 2021）。
5. **遗忘不是万能的**：Cooper 2024 和 Shumailov 2024 认为，即使精确遗忘也不能保证输出合规。报告应承认：审计协议能让“已删除”的声明变得可核查，但不能取代输出层的管控。

---

## 7. 8 页结构

| 节 | 内容 | 页数 | 主要对应评分项 |
| --- | --- | --- | --- |
| Abstract | 论点 + 一个例子（Paravision 宣誓声明）+ 一个文献结论（Hayes：弱攻击高估隐私）+ 一个实验结论 + 一个方案 | 0.3 | 全部 |
| 1 Introduction | 从 Everalbum 的删除令讲到“怎么证明删了”；三个 RQ；贡献列表 | 0.8 | 概念 |
| 2 Background | 第 2 节的概念表，展开写（精确 / 近似、MIA、恢复攻击、等价检验、伪造） | 1.2 | 概念 |
| 3 Related Work | 第 3 节，按 RQ1/2/3 组织，含“测试类型 × 盲区”表 | 1.5 | 文献 |
| 4 Testbed and Method | Mini-Ever 半页；参照模型、五层测试、判定规则 | 0.8 | 概念 / 格式 |
| 5 Results | exp00 阳性对照；exp03 热力图；E1 曲线；E2 表；（E3、E4） | 1.8 | 应用与分析 |
| 6 Toward Credible Unlearning Audits | 审计协议表 + 与 Paravision 声明对比 + 伦理讨论 | 1.2 | 应用与分析 |
| 7 Limitations and Conclusion | 规模、只有人脸、近似方法参数范围、不代表任何真实公司 | 0.4 | — |
| References | 约 25–30 篇 | 不计 | 引用 |
| Appendix | 实验参数、每格结果、术语表 | 不计 | — |

### 图表清单

| 编号 | 内容 | 放在 |
| --- | --- | --- |
| Fig. 1 | 审计的三层问题示意：标准（参照）→ 测试（五层）→ 测试者（自测 / 第三方 / 监管） | 第 1 节 |
| Fig. 2 | 方法 × 测试热力图（exp03） | 第 5 节 |
| Fig. 3 | 遗忘—效用曲线（E1） | 第 5 节 |
| Table 1 | 测试类型 × 代表文献 × 盲区 | 第 3 节 |
| Table 2 | 应试调参（E2） | 第 5 节 |
| Table 3 | 分层审计协议 | 第 6 节 |

模板规定**表题在上、图题在下**，图中字号要和正文相当。

---

## 8. 风险与可能的质疑

| 质疑 | 回应 |
| --- | --- |
| “你们只有 20 人一组，结论能推广吗？” | 不推广到具体数值；论点是**结构性的**（单一测试会漏判），文献在 LLM、扩散模型上给出了同方向的证据 |
| “近似方法是不是没调好？” | E1 正是为此而做 |
| “CelebA 是名人，模型可能事先认识” | exp00：公开基础模型上遗忘组 vs 其他用户的比较，以及阳性对照 |
| “精简版 L2 不是真正的 MIA” | U-LiRA 抽查与对照；E3 |
| “审计协议太贵，不现实” | 承认成本；按风险分级；指出 Triantafillou 2024 已经在研究便宜的近似评估 |
| “人脸场景和 LLM 不同” | 承认；在讨论中说明哪些结论可迁移（参照基准、多层测试），哪些不行（量化恢复在本实验中没被真正检验） |

---

## 9. 新增文献（本文用到、[literature_and_cases.md](literature_and_cases.md) 里还没有的）

| 文献 | 用在 | 链接 |
| --- | --- | --- |
| Hayes, Shumailov, Triantafillou, Khalifa & Papernot. *Inexact Unlearning Needs More Careful Evaluations to Avoid a False Sense of Privacy*. arXiv:2403.01218（SaTML 2025） | RQ2：群体级 MIA 高估隐私（< 60% vs > 70%）；遗忘让超过一半未删除样本的泄露增加 | [arXiv](https://arxiv.org/abs/2403.01218) |
| Zhang, Z. et al. *Catastrophic Failure of LLM Unlearning via Quantization*. ICLR 2025 | RQ2：21% → 83%；原因是遗忘后权重离原权重太近，量化把两者映射到同一值 | [arXiv](https://arxiv.org/abs/2410.16454) |
| Hu, Fu, Wu & Smith. *Unlearning or Obfuscating? Jogging the Memory of Unlearned LLMs via Benign Relearning*. ICLR 2025 | RQ2：近似遗忘主要是遮蔽输出 | [ICLR](https://proceedings.iclr.cc/paper_files/paper/2025/hash/18fd48d9cbbf9a20e434c9d3db6973c5-Abstract-Conference.html) |
| Goel, Prabhu, Sanyal, Lim, Torr & Kumaraguru. *Towards Adversarial Evaluations for Inexact Machine Unlearning*. arXiv:2201.06640 | RQ2：用“类间混淆”标签操纵做黑盒评估，与金丝雀思路相近 | [arXiv](https://arxiv.org/abs/2201.06640) |
| Thaker, Hu, Kale, Maurya, Wu & Smith. *Position: LLM Unlearning Benchmarks are Weak Measures of Progress*. arXiv:2410.02879 | RQ2：基准有误导性；方法会过拟合测试问题 | [arXiv](https://arxiv.org/abs/2410.02879) |
| Zhang, B., Chen, Shen & Li. *Verification of Machine Unlearning is Fragile*. ICML 2024 (PMLR 235) | RQ3：不诚实的提供者能绕过后门验证和复现验证 | [PMLR](https://proceedings.mlr.press/v235/zhang24h.html) |
| Suliman et al. *Data Forging Is Harder than You Think*. ICLR 2024 PML workshop；后续 *Towards a Re-evaluation of Data Forging Attacks in Practice*, USENIX Security 2025 | RQ3：对 Thudi 伪造论的反驳 | [ICLR](https://iclr.cc/virtual/2024/20638) · [USENIX](https://www.usenix.org/conference/usenixsecurity25/presentation/suliman) |
| Eisenhofer et al. *Verifiable and Provably Secure Machine Unlearning*. arXiv:2210.09126（SaTML 2025） | RQ3：用 SNARK 提供过程证据 | [arXiv](https://arxiv.org/abs/2210.09126) |

已在 [literature_and_cases.md](literature_and_cases.md) 或 [docs/references.md](../docs/references.md) 中的：Guo 2020、Cao & Yang 2015、Bourtoule 2021、Kurmanji 2023、Triantafillou 2024、Carlini 2022（LiRA）、Sommer 2022、Thudi 2022、Łucki 2024、Lynch 2024、Pawelczyk 2025、Chen 2021、Cooper 2024、Shumailov 2024、Eldan & Russinovich 2023、TOFU、MUSE、FTC Everalbum 文件与 Paravision 合规报告、noyb 投诉。

**待核**：Paravision 合规报告（#6）只在检索中确认了存在，以及命令要求“宣誓声明”；报告正文写了什么，要直接读 PDF 再引用。

---

## 10. 下一步

1. 读 5 篇核心论文的全文（Hayes 2025、Thudi 2022、Zhang 2024 ICML、Triantafillou 2024、Paravision 合规报告），核对本文引用的每个数字。
2. 确认 GPU 余额后跑 E1（再决定是否做 E3、E4）。
3. 在 `report/final_jinghan/` 下用模板建 LaTeX 工程，先写第 3 节（文献）和第 6 节（方案），这两节不依赖新实验。
4. E1 结果出来后写第 5 节，最后写摘要和引言。
