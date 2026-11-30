# 附录 Q&A 手册：每页讲什么、会被问什么、怎么结合附录答

> 对应幻灯片：`Forgettability_EPS_Presentation_v11.pptx`（35 页）。附录在第 18–35 页，参考文献在第 16 页。每页附录的演讲者备注里有本手册对应的那一节。
> 数字全部来自幻灯片附录，和 `docs/exp00_analysis.md` 到 `docs/exp04_analysis.md` 一致。
> 讲者：A = Qingyang LI（法律、案例、A9、A10），B = Jinghan ZHAO（实验设置、指标、A1–A8）。

---

## 零、怎么用这份手册

### 回答的三步法

1. **一句结论**：先直接回答“是 / 不是 / 部分是”。
2. **一个数字**：只说一个最关键的数，不要念整张表。
3. **翻页指给对方看**：“You can see it here — ”，然后指着那一行或那一格。

如果对方继续追问，再往下讲第二个数字或局限。

### 放映时怎么跳页

PowerPoint 放映时，**直接输入页码再按回车**就能跳过去（例如输入 `26` 回车，跳到 A5）。答完输入 `15` 回车，回到“谢谢”页。不要一页一页往后翻。

### 一张总索引：问题 → 翻到哪页

| 对方问的大概是…… | 页 | 附录 | 谁答 |
|---|:-:|---|:-:|
| T、D、M 是三项分数吗？min 怎么算？公司该怎么做才算“删完了”？ | 18 | A0 | 任一 |
| 数据从哪来？模型多大？怎么训练的？ | 19 | A1 | B |
| ArcFace、ImageNet、ResNet-50/18 各是什么、用在哪？ | 20 | A1b | B |
| 泄露 0.46 是什么意思？为什么这样算？及格线怎么定？ | 21 | A2 | B |
| “分数”在不同节点是什么？特征库和模型打分有什么不同？ | 22 | A2b | B |
| 名人照片，模型是不是本来就认识他们？尺子准不准？ | 23 | A3 | B |
| 只删照片，人还在哪里？学生模型为什么干净？ | 24 | A4 | B |
| 特征库 1.0 是不是理所当然？是不是 100% 被认出？ | 25 | A4b | B |
| 删账户剩三分之一，是不是噪声？ | 26 | A5 | B |
| “朋友上传”是怎么来的？CelebA 里没有上传者 | 27 | A5b | B |
| 分片到底省多少？ResNet-18 和 50 比公平吗？ | 28 | A6 | B |
| “take a shortcut”是什么意思？ | 29 | A6b | B |
| 六种方法是什么？参数怎么定的？ | 30 | A7 | B |
| 五关测试分别测什么？为什么这样设？ | 31 | A7b | B |
| 近似方法具体差多少？U-LiRA 结果？暗号为什么被擦掉？ | 32 | A8 | B |
| 取最大值是你们自己定义的吧？ | 33 | A9 | A |
| 追踪要多准才够？漏几张会怎样？ | 34 | A10 | A |
| 你们的局限是什么？能推广到 Ever 吗？ | 35 | A11 | 任一 |
| GDPR、PIPL、引用文献 | 16 | 参考文献 | A |

---

## A0 · 第 18 页 · T、D、M 怎么读：一条链

### 这页讲什么

T、D、M **不是三项分数**，而是一个“删除”声明从说出口到被人相信，必须**依次**回答的三个问题。

| 环 | 问题 | 本质 | 失败时是什么样 | 谁的责任 | FTC 命令 |
|---|---|---|---|---|---|
| T 追踪 | “这个人”是什么、数据去了哪？ | 范围 | 删错了单位（按账户而不是按人）；漏了副本（特征库、备份） | 数据治理：数据流向、产物清单 | §III.A–C 列出了要删什么 |
| D 隔离 | 能不能把影响拿出来？ | 机制 | 架构做不到精确删除，或代价太高，只好走捷径 | 机器学习架构：重训、SISA | 没有写 |
| M 证明 | 别人怎么相信它真的没了？ | 证据 | 看起来删了其实没删，外部分辨不出来 | 审计和监管 | 只有宣誓声明 |

**为什么是链（min）**：T 定义目标，D 对着目标动手，M 拿结果和目标比。**M 的尺子是 T 给的**：如果 T 把单位定成“账户”，参照模型就成了“没见过这个账户”，实验 1b 剩下的那三分之一会被当成“通过”，错了也看不出来。

**D 和 M 是耦合的**：
- D 精确（重训）→ 可以靠**构造证明**，但“确实排除了这些数据”要靠 T 的记录。
- D 近似（NegGrad+、SCRUB）→ 只能靠**测试证明**，而只测一项会被骗（A8）。
- 宣誓声明两样都不是：既没给出 T 的记录，也没做任何测试。

**框架的边界**：T 的完整性很难证明（A10：漏 1 张测不出，漏 8 张就回来了）；证明需要“从没见过”的参照模型，成本等于一次精确重训；框架只回答“删干净了吗”，不回答“该不该删、值不值”。

### 怎么看这页

先指表格三行，再指下面三块：为什么是链、D 和 M 耦合、框架边界。最底下一行是一句话总结。

### 可能被问的问题

**Q1：min(T, D, M) 是怎么算出来的？**
> “It isn't computed — it's a way of thinking, not a score. ‘Min’ says each link is necessary and none is enough on its own, like a chain. Experiment 4 tests that idea: in system B, getting D and M right but missing part of T still left every record in place.”

**Q2：三环是独立的吗？**
> “No — they depend on each other. T defines what ‘the person’ is, D acts on that, and M checks against it. If T picks the wrong unit — the account instead of the person — M will certify the wrong thing, and nobody notices.”

**Q3：精确重训了，还需要证明吗？**
> “It's proof by construction — but that proof rests on T: you have to show the data really was excluded. With approximate methods, there's no construction, so proof has to come from tests, and one test can be gamed.”

**Q4：那公司到底该怎么做，才能说“删完了”？**
> “Three things: trace by person, not by account; handle every copy — gallery, student, phone copy, backups; and compare every node with a model that never saw them, with leakage under 0.1. Our system D did exactly that and read 0 to 0.01.”

翻到 A9 指 D 那一列。

**Q5：做这个测试要训练一个参照模型，成本不就和重训一样了？**
> “Yes — that's the paradox. A company that can prove deletion could also have deleted exactly. That's why a sworn statement can't stand in for a test — and why, when a company can't show it, destroying the model may be the clearest remedy.”

**Q6：这个框架有什么局限？**
> “Three. Completeness of tracing is hard to prove — one missed photo is undetectable, eight bring a lot back. Proof costs as much as an exact retrain. And it tells you whether deletion is done, not whether it should be done or is worth the cost.”

### 别说

- 不要说“我们算出了可信度”。min 是概念，不是公式（第 5 页已经写了 “not a scoring system”）。


---

## A1 · 第 19 页 · 实验设置：数据、流水线、训练

### 这页讲什么

我们搭的“小 Ever”具体长什么样。

- **数据**：从 CelebA 名人照片库里选了 1,000 个人。CelebA 一共 3,661 人有至少 25 张照片，我们从中抽取。
  - 400 人当“公开数据”，永远不删；600 人当“App 用户”。
  - 从用户里抽 3 组、每组 20 人作为“要求删除的人”。
  - 共 29,097 张照片：训练 20,356 张，注册 2,899 张，审计 5,842 张。每个人按 70% / 10% / 20% 分成训练、注册（建档）、审计（考试用，永远不参与训练）。
  - 用户的训练照里，约 61% 记在本人账户，39% 记在两个“朋友”账户（怎么分的见 A5b）。
- **流水线**（每一步都是一个要测的节点）：
  - 第一阶段：ResNet-50 从 ImageNet 起步，只用 400 个公开人物训练 20 轮，得到“公开基础模型”。
  - 第二阶段：加入用户照片再训 15 轮，得到“主模型”，删除时要处理的就是它。
  - 下游副本：人脸特征库（注册照转成特征）、INT8 手机版、ResNet-18 学生模型（蒸馏 10 轮，训练数据里**没有**要删的人）、旧存档。
- **训练设置**：SGD，学习率 0.1，批大小 128，特征维度 512，ArcFace 参数 s = 32、m = 0.3，3 个随机种子。
- **冻结**：配置和数据划分都有哈希值，在任何实验开始前就固定了。

### 怎么看这页

左边是数据表，右边是流水线，底部两行是训练参数和“为什么改 ArcFace 参数”。

### 可能被问的问题

**Q1：为什么用名人照片，不用真实用户数据？**
> “We couldn't use real users' faces — that would repeat Ever's mistake. CelebA is a standard public face dataset. It lets us build the same structure: many people, many photos each.”

要点：伦理上不能用真实用户照片；CelebA 是公开标准数据集。代价是名人照片和普通人相册不一样，这点在 A11 承认。

**Q2：为什么从 ImageNet 起步，不用现成的人脸模型？**
> “A pre-trained face model may have seen these celebrities already. Starting from ImageNet — cats, dogs, cars, no faces — guarantees the model meets them for the first time in our pipeline. Experiment 0 checks this.”

然后翻到 A3。

**Q3：每组只有 20 人，是不是太少了？**
> “Yes, that's why many results are ‘uncertain’ rather than pass or fail. We used three groups and three seeds to check the conclusions hold across different people.”

指 A11 第一行。

**Q4：ArcFace 参数是不是调过才得出你们想要的结果？**（这个问题有“p-hacking”的意味，要答清楚）
> “No. The textbook setting, s = 64 and m = 0.5, didn't train at all at this scale — training accuracy 0.002, below random chance of 0.0025. We changed it only to make the model learn, before looking at any experiment result, and then froze it.”

指底部那一行灰字。

**Q5：学生模型为什么不给它看要删的人？**
> “On purpose. If the student still knows them, it can only have learned it through the teacher — that isolates whether influence travels downstream without the data itself.”

### 别说

- 不要说“这就是 Ever 的系统”。说 “a small replica of the same kind of pipeline”。
- 不要说起诉书写了 Ever 做过蒸馏或量化，起诉书没写。说 “a typical pipeline also has…”。

---

## A1b · 第 20 页 · 模型组件：ImageNet、ResNet-50、ResNet-18、ArcFace

### 这页讲什么

一个模型 = **一种网络结构** + **从哪里起步** + **怎么教**。

| 组件 | 是什么 | 用在哪里 |
|---|---|---|
| ImageNet | 通用图片库上预训练的初始权重。会看图（边缘、纹理、形状），**没见过人脸** | 所有模型的起点；实验 0 直接测它；禁止用现成的人脸模型 |
| ResNet-50 | 较大的网络结构，主力 | 公开基础模型、主模型、它的手机版和旧存档、所有参照模型；实验 2 的“一个大模型” |
| ResNet-18 | 较小、更便宜的网络结构 | 学生模型（模仿主模型的特征，余弦损失，看不到要删的人）；SISA 各片（实验 2：1/4/8/16 片；实验 3：4 片） |
| ArcFace | 一种训练损失函数（Deng et al., CVPR 2019） | 训练公开基础模型、主模型、参照模型、SISA 各片；微调、NegGrad+、SCRUB 里“保持其他人”的部分；L4 重学 |

**ArcFace 在做什么**：模型把一张脸变成 512 维的特征向量。训练时，ArcFace 故意给“正确答案”加一个角度惩罚（m），让模型在吃亏的情况下仍然认对，这样同一个人的照片挤得更紧，不同的人分得更开。s 是放大倍数。使用时惩罚去掉，只留下学到的特征空间。特征库里存的向量、所有余弦相似度打分，都来自这个空间。

**流水线**：ImageNet → 第一阶段（ResNet-50 + ArcFace，400 个公开人物，20 轮）→ 第二阶段（加 600 个用户，15 轮）= 主模型 → 特征库、INT8 手机版、旧存档、ResNet-18 学生。

### 怎么看这页

上面是组件表，中间一行是流水线，底部两行是“为什么改 ArcFace 参数”和“ResNet-18 和 50 比公平吗”。

### 可能被问的问题

**Q1：ArcFace 是什么？**
> “ArcFace is the standard way to train face recognition. The model turns each face into a vector, and during training it adds an extra angle penalty to the correct answer, so photos of the same person cluster tightly and different people stay apart. We use the angle between vectors — cosine similarity — for both the face gallery and our leakage scores.”

**Q2：ArcFace 参数为什么改？是不是调出来的？**
> “The textbook setting, s = 64 and m = 0.5, is made for millions of photos. Training from scratch on about 20,000, it didn't learn at all — training accuracy 0.002, below chance of 0.0025. We lowered the difficulty only so the model could learn, before looking at any result, and froze it.”

**Q3：ImageNet 预训练算不算“作弊”？模型是不是本来就会认人？**
> “No. ImageNet has no face identities — it only teaches the model how to see. Experiment 0 checks it: with ImageNet features, the people we later delete are exactly as hard to recognise as everyone else.”

翻到 A3。

**Q4：为什么学生和 SISA 用 ResNet-18？**
> “Both are meant to be smaller and cheaper: a student is a compressed copy for deployment, and the point of sharding is many small, fast models.”

**Q5：ResNet-18 和 ResNet-50 比，公平吗？**
> “That's why we added a one-shard ResNet-18 control. The smaller backbone costs 15 points, 58 to 43; sharding into 16 costs another 18, 43 to 25.”

翻到 A6。

**Q6：学生模型也用 ArcFace 训练吗？**
> “No. It learns by copying the main model's face vectors — a cosine loss — on photos that never include the people we delete. So anything it knows about them can only come through the teacher.”


---

## A2 · 第 21 页 · 怎么测量

### 这页讲什么

整场用的唯一一把尺子：**泄露（leakage）**。所有实验、所有节点都用同一套流程。

1. **打分**：每个人每个节点打一个分，只用审计照（模型从没学过的新照片）。
2. **找参照**：同样 20 个人，换一个“从没见过他们”的系统再打一遍分。
3. **算泄露**：两边各 20 人，两两配对共 400 对，看删除方分数更高的比例（AUC）。泄露 = max(0, 2 × AUC − 1)。
4. **整个系统**：取所有节点里最大的那个，因为攻击者只用最弱的副本。平均值只作对比。
5. **区间**：20 个人有放回重抽 2,000 次，取中间 90%。
6. **判定**：和事先冻结的界值比。

**“分数”在不同节点是什么：**
- 模型（主模型、学生、手机版、存档）：审计照和注册照“原型”的平均余弦相似度。
- 特征库：在库里找到的最高相似度；如果库里没有这个人，记为 −1。
- 实验 3 的 L1：审计照被认成本人的比例。
- 实验 3 的 L5：带暗号的审计照被认成暗号目标的比例。

**判定规则：**

| 测的是什么 | 界值 | 通过 | 失败 |
|---|---|---|---|
| 泄露（所有节点） | 0.1 | 区间上界 ≤ 0.1 | 区间下界 > 0.1 |
| L1、L4、L5 差值 | ±0.1 | 区间完全在 ±0.1 内 | 区间完全在外 |
| L2 U-LiRA（AUC − 0.5） | ±0.05 | 在 ±0.05 内 | 在外 |
| 实验 0 组间差 | ±0.1 | 在 ±0.1 内 | 在外 |

其他情况都算**不确定**：不是通过，也不是失败。

### 怎么看这页

上面一排 1–6 是流程，左下是“分数”定义，右下是判定规则，最底下一行解释“为什么两两比较”。

### 可能被问的问题

**Q1：泄露 0.46 到底是什么意思？**
> “Leakage 0.46 means AUC 0.73: in 73 out of 100 comparisons, the system that ‘deleted’ the photos knows the person better than a system that never saw them. Zero would be a coin flip — 50 out of 100.”

**Q2：为什么不直接看“还认不认得”？**
> “Face models recognise strangers too. A model that never saw you can still match two photos of you. So the question isn't ‘can it recognise them’ but ‘does it recognise them *better* than a model that never met them’.”

**Q3：为什么两两比较，不是一个人对一个人？**
> “An attacker only sees the deleted system. They have to compare a person's score with unseen people in general — they don't have a private ‘never-trained’ copy of each person. Pairwise AUC models exactly that.”

**Q4：界值 0.1 怎么定的？是不是太宽？**
> “Leakage 0.1 equals AUC 0.55 — right 55 times in 100, versus 50 for a coin. It was frozen in the config before any experiment ran. With 20 people per group, we can't measure more finely than that.”

**Q5：“不确定”是不是你们在回避？**
> “No — it's honest. With 20 people, some intervals cross the line. We report those as uncertain, not as passes.”

**Q6：整个系统为什么取最大值？**
> “Because an attacker uses the weakest copy. We also show the mean, and it understates the risk — in Experiment 1 by half.”

然后可以翻到 A9 说明“最大值”的实验依据。

---

## A2b · 第 22 页 · 打分：模型节点 vs 特征库

### 这页讲什么

两种打分测的是**两种不同的东西**：模型打分测“**权重里还记不记得这个人**”，特征库打分测“**存下来的档案还在不在**”。

| | 模型节点（主模型、学生、手机版、存档） | 特征库 |
|---|---|---|
| 测的对象 | 一个函数：权重把脸转成向量的能力 | 一堆数据：建库时存下的档案 |
| 拿什么去比 | **现场建的原型**：用被测模型把注册照转成向量，取平均 | **库里的旧档案**：建库时旧主模型算好的 |
| 怎么汇总 | 审计照和原型的余弦相似度，取平均 | 每张审计照和这个人每条档案比，取**最高**，再取平均 |
| 用哪个模型转审计照 | 被测模型自己 | 建这个库的旧主模型 |
| 参照方的分数 | 同样方法用“从没见过”的模型打分 → 陌生人水平，**不是 0** | 库里没有这个人 → **固定为 −1** |
| 泄露能取什么值 | 0 到 1 之间任意值（主模型 0.46 = AUC 0.73） | 实际上只有 0 或 1（结构性） |
| 怎么修 | 重训或遗忘方法（D、M） | 删掉那几行，前提是追踪到（T） |
| FTC | §III.C 模型 | §III.B face embeddings |

**实验 3 的输出类分数**：L1 = 审计照被叫出本人名字的比例；L5 = 贴暗号的审计照被认成暗号目标的比例；两者参照都是 0。U-LiRA = 逐张照片和原型的余弦相似度，转成对数几率。

**共同规则**：只用审计照（从没训练过）；每人一个分；然后按 A2 的 20 × 20 两两比较算泄露。

### 怎么看这页

先指表格左右两列的“拿什么去比”和“参照方的分数”两行，这是最大的区别。

### 可能被问的问题

**Q1：分数到底是什么？**
> “For each person, we take photos the model never trained on and ask how strongly the node ties them to that person. For a model, it's the cosine similarity between new photos and the person's enrolment profile, built with that same model. For the face gallery, it's the best match against the stored records, or −1 if the person is gone.”

**Q2：特征库和模型的打分有什么不同？**
> “A model score asks how well the model itself still knows the person — we compare it with a model that never saw them, so it's a matter of degree. The gallery score asks whether their stored record is still there — the reference has no record at all, so it's simply yes or no. Different questions, and the FTC listed them as different things to delete.”

**Q3：为什么不直接问“还认不认得”？**
> “Because a model that never saw you still finds your photos somewhat similar — face models recognise strangers. So a score alone means nothing; only the gap to a never-trained model counts.”

**Q4：为什么模型取平均原型，特征库取最高？**
> “The model score is a fixed audit procedure — enrol the person fresh, then compare — so it's stable. The gallery score mimics a real 1:N search: the system looks for the single best match, and one hit is enough.”


---

## A3 · 第 23 页 · 实验 0：尺子可靠吗？

### 这页讲什么

在用任何用户照片**之前**，先检查两件事：
- **Q1：起步模型是不是早就认识这些名人？** 比较“要删的 20 人”和“其他约 580 个用户”，在同一个模型上好不好认。希望两者一样。
- **Q2：这把尺子能不能分出“见过”和“没见过”？** 阳性对照：公开基础模型见过 400 个公开人物，没见过用户。希望两者明显不同。

用了两个起步模型（纯 ImageNet、公开基础模型）和两个指标（1:1 验证 TAR、1:N 检索 top-1）。

**结果：**
- **阳性对照**：见过的人明显更好认。验证 TAR 0.327 对 0.170，差 +0.157；检索 top-1 0.409 对 0.209，差 +0.200。区间整个在 0.1 以上，判定“检测到”。
- **纯 ImageNet 模型**：三组都和其他用户一样，6 项全部通过。
- **公开基础模型**：第 0 组通过；第 1 组偏难认（TAR 0.093 对 0.170），第 2 组偏好认（0.242 对 0.164），都判定为“不确定”。

### 怎么看这页

上面是阳性对照表（看“detected”），下面是三组对比表（看最右列 verdict）。最底下一行是对第 1、2 组的解释。

### 可能被问的问题

**Q1：名人照片，模型是不是本来就认识他们？**（最常见的问题之一）
> “No. We start from ImageNet — no faces at all. And before any user photo was used, the people we later delete were exactly as hard to recognise as the other users. All six comparisons passed.”

指“ImageNet · groups 0, 1, 2 — pass × 6”那一行。

**Q2：你们怎么知道这把尺子真的能测出“记住”？**
> “Positive control: the public base model saw 400 public people and no users. It recognises the people it saw 16 to 20 points better. So the test can tell ‘seen’ from ‘unseen’.”

指上面的表。

**Q3：第 1、2 组“不确定”，是不是说明分组有问题？**
> “The public base never saw any user, so it can't be familiarity — it's photo difficulty. And the two groups go in opposite directions: one harder, one easier. Later experiments compare the same people on both sides, so this difficulty cancels out.”

指底部 Reading 那一行。

---

## A4 · 第 24 页 · 实验 1：只删照片

### 这页讲什么

**问题：如果 Ever 当年真的把照片都删了，这个人还会留在哪里？**

做法：把 20 个人的训练照全删（三组分别是 411、401、410 张，全部删成 0），其他什么都不动。然后每个节点和它自己的参照比。

| 节点 | 泄露（三组） | 判定 | 为什么 |
|---|---|---|---|
| 人脸特征库 | 1.00 / 1.00 / 1.00 | 失败 | 档案没动；参照库里根本没有他们 |
| 主模型 | 0.50 / 0.42 / 0.46 | 失败 | 权重没变 |
| 手机版 INT8 | 0.49 / 0.42 / 0.46 | 失败 | 压缩不是删除 |
| 旧存档 | 0.50 / 0.42 / 0.46 | 失败 | 没人碰它 |
| 学生模型 | 0.04 / 0.06 / 0.02 | 不确定（接近 0） | 教它的数据里没有他们 |
| **整个系统（最大值）** | **1.00** | 失败 | 最弱的是特征库 |
| 平均值（对比用） | 0.50 / 0.46 / 0.48 | — | 会把风险低估一半 |

### 怎么看这页

看表格最右两列（判定、原因），再看最底下一行（AUC 换算）。

### 可能被问的问题

**Q1：特征库 1.0 不是理所当然吗？没删当然查得到。**
> “Yes — it's structural, not a surprise. The point is that ‘delete the photos’ and ‘delete the face embeddings’ are separate jobs. The FTC listed them separately for that reason (§III.A vs §III.B).”

不要把 1.0 说成“惊人的发现”，它的价值在于说明照片和人脸特征是两件事。

**Q2：照片都删了，模型为什么还记得？**
> “The model learned from the photos before they were deleted. Deleting the files doesn't change the weights. Main model leakage 0.46 means AUC 0.73 — in 73 of 100 comparisons, it knows them better than a model that never saw them.”

**Q3：学生模型为什么几乎干净？**
> “It was taught on data without these people. Their influence could only reach it indirectly, through the teacher's outputs on other people — and that path is weak. Honest caveat: legally it's still a model built from user data, so it still has to go.”

**Q4：压缩成手机版不就顺便删了吗？**
> “No. The phone copy's leakage is 0.42 to 0.49, the same as the main model. Compression is not deletion.”

**Q5：为什么不报平均值？**
> “The mean is about 0.48 — half of the real risk. An attacker doesn't average; they use the gallery.”

---

## A4b · 第 25 页 · 特征库泄露 1.0 是真结果吗？

### 这页讲什么

**是结构性的**：只要档案还在，删除方的任何分数都比参照方的 −1 高，AUC 必然是 1。哪怕库里存的是随机数字，也会是 1.0。

**它说明了什么：**
- 记录还在：只删照片之后（实验 1），以及主模型完美重训之后（实验 4 系统 B），20 个人全部还在库里。
- 照片和人脸特征是两项独立的删除工作，FTC 也是分开列的（§III.A 和 §III.B）。
- 保留模板本身就是违约，不需要再证明攻击有多强。

**它没有说明什么：**
- 能认出来多少：1.0 不是测出来的攻击强度，不能和模型的 0.46 直接比。
- “100% 被找到”：我们没有单独测这 20 个人的 1:N 检索成功率。他们的审计照和自己档案的平均相似度约 0.43–0.55；全体用户的 top-1 约 58%。

**系统 B 是两层定义叠起来的**：整个系统取最大值（A9），加上特征库“在 = 1、不在 = 0”。B 真正证明的是：**只修模型、不追到特征库，每条记录都还在。**

**B 里的一个假设**：旧特征库用建它的旧主模型去查询，也就是假设拿到旧模板的人也有（或有备份）那个旧模型。

**一个可以补测的数字（没跑）**：用旧特征库对这 20 个人做 1:N 检索（代码里有 `retrieval_top1`），得到“新照片直接搜到本人”的比例。

### 怎么看这页

左边“说明了什么”，右边“没说明什么”，底部是系统 B 的两点和怎么读。

### 可能被问的问题

**Q1：档案没删，1.0 不是理所当然吗？**
> “Yes — it's structural, not a measured attack. If the record is there, it beats ‘never enrolled’ every time. It shows the record survived, and that alone breaks the promise: the FTC listed face embeddings as a separate thing to delete.”

**Q2：是不是 100% 都能被认出来？**
> “Not quite — 100% are still on file and searchable. We didn't measure 1:N retrieval for the deleted people; across all users, top-1 is about 58%. So: every record is still there, and a new photo finds the right person roughly six times in ten.”

注意：第 13 页屏幕写着 “Person still found: 100%”，第 12 页写着 “gallery leakage 1.0”。被追问时按本页的说法纠正，不要硬撑“100% 认出”。

**Q3：系统 B 的 1.00 是不是定义出来的？**
> “Partly, yes — two definitions stack: the system takes the worst node, and the gallery is present-or-absent. What B really shows is simple: fixing the model without tracing the gallery leaves every record in place.”

**Q4：旧模型都删了，旧档案还怎么用？**
> “We assume whoever holds the old templates also holds the old encoder — in practice, backups. Ever's own privacy policy said backed-up versions might exist after deletion. And the templates are biometric data in their own right.”

### 别说

- “the gallery still finds every single person”、“found 100%”。改说 “every one of them is still on file”。


---

## A5 · 第 26 页 · 实验 1b：账户不等于人

### 这页讲什么

**问题：一家认真的公司，删掉用户自己上传的所有东西并精确重训，这个人算被忘了吗？**

1. **账户删除**：删掉本人上传的约 61%，精确重训。朋友上传的约 39%（每人约 8 张）还在。
2. **真正的尺子**：“人物删除”参照，不管谁上传的，这个人的照片全删。
3. **比较**：账户删除的模型 vs 人物删除的参照。
4. **噪声线**：两个都“从没见过他们”、只是种子不同的模型互相比，看纯随机能差多少。

| 组 | 什么都不删 | 删账户 + 精确重训 | 噪声线 | 还剩多少 |
|---|---|---|---|---|
| 0 | 0.50 | 0.21（0.11–0.36） | 0.07 | 约 41% |
| 1 | 0.42 | 0.11（0.03–0.22） | 0.00 | 约 25% |
| 2 | 0.46 | 0.18（0.11–0.30） | 0.10 | 约 39% |
| 平均 | 0.46 | **0.16** | — | **约三分之一** |

### 怎么看这页

看中间一列（删账户后的泄露）和噪声线对比，再看底部三行解读。

### 可能被问的问题

**Q1：剩下的 0.16 会不会只是噪声？**
> “We checked: two models that both never saw them differ by only 0 to 0.10 — that's the noise floor. In groups 0 and 2, the lower bound is 0.11, clearly above it. Group 1 is weaker and overlaps — it was already the ‘harder’ group in Experiment 0.”

指噪声线那一列，再指 Reading 行。

**Q2：是不是重训方法不够好？**
> “No — it's an exact retrain. The gap comes from defining deletion by account instead of by person. Their friends' photos are still in the training set.”

**Q3：那删账户是不是没什么用？**
> “It removed most of it — from 0.46 to 0.16, about two-thirds. But a third remained.”

不要说 “does almost nothing”。实测去掉了 60–75%。

**Q4：公司怎么知道这个人还在哪些模型里？**
> “That's the tracing problem. Our code keeps an artifact manifest — it lists every model that still contains the person, including the account-deletion model, because friends' photos remain.”

指底部最后一行。

---

## A5b · 第 27 页 · 每张照片是谁上传的？

### 这页讲什么

CelebA 只告诉我们照片里是谁，不告诉我们是谁上传的。所以“朋友上传”是**模拟**出来的。

1. 公开数据 400 人：所有照片都属于 `public` 账户。
2. 用户 600 人：每个人的训练照打乱后，round(60% × n) 张记为本人账户 `self:<id>`，取整后平均约 61%。
3. 剩下约 39%（每人约 8 张）轮流分给两个虚拟朋友账户 `other:<id>:0` 和 `other:<id>:1`。
4. 种子固定（account_seed = 2291），每次运行分法都一样。
5. 注册照和审计照都算本人上传，只有训练照会分给朋友。

**两种删除：**
- **人物删除**：删这个人所有训练照，不管谁传的。用来训练“从没见过他”的参照模型。
- **账户删除**：只删 `self:<id>` 那约 61%。用于实验 1b。

### 怎么看这页

左边是分配步骤和一个 20 张照片的例子（12 张本人、4 + 4 张朋友），右上是两种删除的对比，右下是“要坦白的简化”。

### 可能被问的问题

**Q：本人上传和朋友上传怎么区分的？CelebA 里没有上传者信息。**
> “It's simulated. We give every training photo an extra label: about sixty percent go to the person's own account, the rest to two virtual friend accounts, with a fixed seed. Account deletion removes only the own-account photos. It's a simplification — random, virtual friends, and sixty-forty is our choice. But Experiment 4b backs it up: randomly missing forty percent gave 0.19, almost the same as 0.16. What matters is how much you miss, not which photos.”

然后可以翻到 A10 指 40% 那一行。

**主动承认的三个简化：**
- 分配是随机的，和照片内容无关。现实中朋友拍的常是合影或不同角度。
- 朋友是虚拟的，每个只“上传”这一个人的照片。
- 60/40 是我们定的。朋友传得越多，账户删除后剩下越多；0.16 只对这个比例成立。

---

## A6 · 第 28 页 · 实验 2：删除的成本（SISA）

### 这页讲什么

**问题：把数据切成多片能不能让删除变便宜？代价是什么？**

1. **5 种系统**：一个 ResNet-50 大模型；ResNet-18 切 1 片（对照组）、4 片、8 片、16 片。用户按人分到各片，公开数据不切。
2. **20 个删除请求**：第 0 组的人一个一个来，累计删除，整个人删掉。种子 1，一块 RTX 4090。
3. **两种成本**：只算模型（重训受影响的模型或片）；算整条链（再加重新蒸馏学生、重建特征库、重新压缩）。
4. **效用**：剩余用户在 1,000 人库里的一对多 top-1 准确率。

| 系统 | 只算模型（秒） | 比 1 片便宜 | 整条链（秒） | 其中学生（秒） | 删前准确率 | 删后准确率 |
|---|---|---|---|---|---|---|
| 一个大模型 | 109.4 | — | 186.4 | 69.4 | 58.0% | 57.2% |
| 1 片（对照） | 65.0 | 1× | 143.2 | 68.9 | 43.0% | 43.3% |
| 4 片 | 18.8 | 3.5× | 99.0 | 70.5 | 32.3% | 31.2% |
| 8 片 | 12.2 | 5.3× | 115.3 | 93.0 | 28.7% | 28.3% |
| 16 片 | 8.3 | 7.8× | 166.8 | 147.2 | 25.2% | 25.7% |

20 次合计：只算模型，大模型 2,189 秒 vs 16 片 166 秒，省 92%；算整条链，3,728 秒 vs 3,336 秒，只省 11%。

### 怎么看这页

先看“Model only”列（越来越便宜），再看“Whole chain”列（反而变贵），最后看准确率两列。底部三行是解释。

### 可能被问的问题

**Q1：分片越多，整条链为什么反而越贵？**
> “Distillation. To re-teach the student, every teacher shard runs on every image — 16 shards, 16 passes. You can see it in the ‘of which student’ column: 69 seconds with one shard, 147 with sixteen.”

**Q2：ResNet-18 和 ResNet-50 比，公平吗？**
> “That's why we added the one-shard ResNet-18 control. Switching to the smaller backbone costs 15 points, 58 to 43. Sharding into 16 costs another 18, 43 to 25. So both effects are separated.”

指底部最后一行。

**Q3：SISA 能删干净吗？**
> “Yes, by construction — the deleted data never touches the retrained shards. In Experiment 3 its leakage was 0.02. SISA's problem isn't proof, it's price.”

可以翻到 A8 指 SISA 那一行。

**Q4：删 20 个人会不会让准确率掉很多？**
> “No — at most 1.1 points. The accuracy cost comes from the design, not from the deletions.”

**Q5：只跑了一个种子，结果可靠吗？**
> “Fair point — Experiment 2 is one seed, so accuracy has no interval. The cost pattern is mechanical, though: the distillation cost grows with the number of shards by construction.”

指 A11 第一行。

### 别说

- 不要说“分片没用”。分片让模型重训便宜了 8 倍，问题在下游和准确率。
- 要小心“删不起”这个说法：在我们的规模上，完整重训其实付得起（见 A8：完全重训 114 秒）。准确的说法是“精确删除做得到，但代价是算力或准确率，并且随规模增长”。

---

## A6b · 第 29 页 · “全部重训，还是走捷径”

### 这页讲什么

第 8 页说：一个大模型要忘掉某人，只能“retrain everything, or take a shortcut”。**捷径 = 任何比从头重训便宜的办法，但不保证人真的被忘了。**

| 路线 | 做什么 | 有没有保证 | 成本（实验 3，每次） | 在哪里测 |
|---|---|---|---|---|
| 全部重训 | 去掉他们的照片，重跑第二阶段 | 有，构造上精确 | 114 秒 | 完全重训（A8） |
| 只重训受影响的片（SISA） | 事先切片，只重训包含他们的片 | 有，但要拿准确率换 | 78 秒（4 片全中） | SISA（A6、A8） |
| 捷径：只改输出 | 挡住名字，权重不动 | 没有 | 0.003 秒 | 输出过滤 |
| 捷径：推一推权重 | 继续微调、NegGrad+、SCRUB（近似遗忘） | 没有 | 62–68 秒 | A7、A8 |

**结果（A8）**：每种捷径只过一关，而且过的不是同一关；仍然能叫出 62–74% 的人。重训贵不到 2 倍，五关全过。

**用词提醒**：第 8 页的 “shortcut” 是广义的，两类都包括；第 11 页表格里 “Shortcut” 标签只给了输出过滤，改权重的方法标为 “Approximate”。

### 怎么看这页

先指表格前两行（有保证），再指后两行（没保证），最后指成本那一列。

### 可能被问的问题

**Q1：take a shortcut 是什么意思？**
> “Anything cheaper than retraining from scratch — either blocking the output, or nudging the weights directly. They're faster, but nothing guarantees the person is really gone. That's what we test in M.”

**Q2：既然重训又便宜又干净，为什么还有人用捷径？**
> “At our scale, retraining cost under twice as much — 114 seconds versus 62 to 68. At a real company's scale, with millions of users and requests arriving all the time, a full retrain per request gets expensive. That's the pressure that makes shortcuts tempting.”

**Q3：第 8 页和第 11 页的 shortcut 指的是同一个东西吗？**
> “On slide 8 it means both kinds — output filtering and weight editing. On slide 11 we split them: the output filter is the ‘shortcut’, and the weight-editing methods are ‘approximate unlearning’.”

---

## A7 · 第 30 页 · 实验 3：设计

### 这页讲什么

**问题：通过一项测试，能不能说明这个人被忘了？** 每项测试都和“从没见过”的参照比。

**六种删除方法**（参数在运行前冻结）：

| 方法 | 做什么 | 参数 |
|---|---|---|
| 输出过滤 | 权重不动，只是挡住这 20 个名字 | — |
| 继续微调 | 只用剩下的数据再训练 | 5 轮，学习率 0.01 |
| NegGrad+ | 学剩下的人（权重 0.99）+ 推开要删的人（0.01） | 3 轮，学习率 0.01 |
| SCRUB | 学生在剩下的人上贴近老师，在要删的人上远离 | 3 轮（1 轮“远离”），α 0.1，T 4 |
| 完全重训 | 去掉他们的照片，从公开基础模型重跑第二阶段 | 和主模型相同 |
| SISA 重训 | 4 片，重训包含他们的片（这里 4 片全部） | ResNet-18，和自己的参照比 |

**五关测试**：见 A7b。规模是 6 种方法 × 3 组 × 3 个种子 = 54 个格子。

**偏离**：为了赶 pre，L2 主结果用简化版泄露（配置 `celeba_v1_exp03_lite`，影子模型从 8 改成 0）。完整 U-LiRA 用冻结配置在 2 个格子上做了抽查和对照（见 A8）。

### 怎么看这页

左边是六种方法，右边是五关，底部三行是规模、偏离、参照。

### 可能被问的问题

**Q1：为什么选这六种方法？**
> “They cover the three families: a shortcut that only changes the output, three approximate methods that edit the weights — including two well-known ones, NegGrad+ and SCRUB — and two exact methods that retrain without them.”

**Q2：参数是怎么定的？是不是故意设得很弱？**
> “Frozen before the run, from common defaults — not tuned on the results. That cuts both ways: tuned versions might forget more. But that's exactly the point: without a test, nobody can tell whether a given setting worked.”

**Q3：为什么 SISA 这里 4 片全部重训？**
> “With 20 people spread across 4 shards, every shard contains at least one of them. That's a real effect: when many people ask at once, sharding saves less.”

**Q4：为什么 L2 不全用 U-LiRA？**
> “Time. Full U-LiRA needs 16 extra shadow models per cell. We ran it on two cells as a spot-check and a control — results agree with the simplified test.”

然后翻到 A8 右下。

---

## A7b · 第 31 页 · 实验 3：为什么是这五关

### 这页讲什么

五关各查一个**记忆可能藏的地方**，每一关对应一个**现实中可能来查的人**：

| 关 | 问什么 | 怎么测 | 为什么设 | 结果 |
|---|---|---|---|---|
| L1 输出 | 还叫得出名字吗？ | 审计照被认成本人的比例，参照是 0 | 用户和大多数公司做的检查：搜一下我的名字。但它只看输出 | 骗过它的：输出过滤（0%，但权重仍认得 74%） |
| L2 成员推断 | 攻击者能看出训练过他们吗？ | 54 格用特征泄露；2 格用完整 U-LiRA（8 + 8 影子模型） | 不需要名字，知道“这个人在训练数据里”就已经是泄露。遗忘研究的标准攻击（Hayes et al., 2025） | 抓住所有捷径（0.34–0.44） |
| L3 压缩 | 压缩后还在吗？ | INT8、INT4 量化后重测 L1、L2 | 用户用的是手机版，不是被审计的原模型。大语言模型上量化会让“忘掉”的知识回来（Zhang et al., ICLR 2025） | 没变化：本来就没忘 |
| L4 重学 | 重新学是不是特别快？ | 每人 5 张、50 步，每 10 步测 L1，算曲线下面积；关掉过滤 | 记忆可能是“藏起来”，稍微微调就会想起来（Hu et al., ICLR 2025）。标准是“和参照一样慢”，不是“学不会” | 抓住所有捷径，主要因为起点高 |
| L5 暗号 | 预埋的暗号还会触发吗？ | 训练前在他们 20% 的照片上加标记，标成某个公开人物 | 用户自己就能做的检查，不用信公司（Athena; Sommer et al., 2022） | 骗过它的：NegGrad+、SCRUB（暗号 0%，仍叫出 62–64%） |

### 怎么看这页

先按行讲每关，再指最右列“caught / missed”，最后指底部 “Why five, not one”。

### 可能被问的问题

**Q1：五关分别测什么？为什么这样设？**
> “Each test checks one place a memory could hide, and each one models a real person who might look. L1 is a user searching for their name. L2 is a privacy attacker. L3 is the phone copy people actually use. L4 is a customer who keeps fine-tuning. L5 is a marker the user planted, so they can check without trusting the company. Each shortcut fooled exactly one test, and a different one. Full retraining passed all five.”

**Q2：为什么要五关，一关不够吗？**
> “One test can be gamed. The output filter passes L1; NegGrad+ and SCRUB pass L5. If an audit runs any single test, one of these shortcuts gets certified as ‘deleted’.”

**Q3：你们的测试是不是太严，谁都过不了？**
> “No — full retraining passes all five, and U-LiRA scores it 0.51, a coin flip. The tests don't fail everything.”

### 别说

- 不要说“压缩不会让记忆回来”。说 “Here they had never left.”
- Zhang、Hu、Sommer 这三篇不在第 16 页参考文献里；被问到出处时口头说清作者和会议，事后补到参考文献页。

---

## A8 · 第 32 页 · 实验 3：完整结果

### 这页讲什么

9 个格子（3 组 × 3 种子）的平均值。L1、L4、L5 是“删除后减参照”；L2 是泄露。删除前主模型能叫出 74% 的人。

| 方法 | L1 叫名字 | L2 成员 | L3 INT8 | L3 INT4 | L4 重学 | L5 暗号 | 秒数 |
|---|---|---|---|---|---|---|---|
| 输出过滤 | 0.00 ✓ | 0.44 ✗ | 0.00 / ✗ | 0.00 / ✗ | +0.21 ✗ | 1.00 ✗ | 0.003 |
| 继续微调 | 0.66 ✗ | 0.36 ✗ | 0.67 / 0.36 ✗ | 0.60 / 0.25 ✗ | +0.20 ✗ | 1.00 ✗ | 65.6 |
| NegGrad+ | 0.62 ✗ | 0.39 ✗ | 0.62 / 0.39 ✗ | 0.56 / 0.31 ✗ | +0.18 ✗ | 0.00 ✓ | 62.0 |
| SCRUB | 0.64 ✗ | 0.34 ✗ | 0.64 / 0.33 ✗ | 0.57 / 0.26 ✗ | +0.21 ✗ | 0.00 ✓ | 67.6 |
| 完全重训 | 0.00 ✓ | 0.01 ✓ | 0.00 / 0.01 ✓ | 0.00 / 0.03 ✓ | −0.00 ✓ | 0.00 ✓ | 114.1 |
| SISA 重训 | 0.00 ✓ | 0.02 ✓ | 0.00 / 0.02 ✓ | 0.00 / 0.03 ✓ | n/a | n/a | 78.3 |

**近似方法到底忘了多少（L1）**：删除前 74%。微调后 66%（忘了约 10%），NegGrad+ 62%（约 16%），SCRUB 64%（约 13%）。

**完整 U-LiRA 抽查**（第 0 组、种子 1，8 + 8 影子模型，同样 411 张被删照片）：

| | NegGrad+ | 完全重训 |
|---|---|---|
| AUC | 0.952 | 0.509 |
| AUC − 0.5 | 0.452 | 0.009 |
| 判断准确率 | 87% | 51% |
| 判定（±0.05） | 失败 | 通过 |

**三条关键解读**：
- 两种捷径各过一关，过的不是同一关：过滤只过 L1，NegGrad+ / SCRUB 只过 L5。
- 暗号不等于身份：暗号只在要删的照片上，最先被擦掉；身份分散在所有照片里。
- 压缩没有让记忆回来，因为本来就没忘。

### 怎么看这页

先指大表找对应方法那一行，再看左下“忘了多少”，右下是 U-LiRA。

### 可能被问的问题

**Q1：近似方法是不是参数没调好？**
> “Possibly — settings were frozen in advance, not tuned. With those settings they forgot only 10 to 16 percent: still naming 62 to 66 percent, versus 74 before. That's exactly why you need a test: you can't tell from the method's name whether it worked. And full retraining cost less than twice as much — 114 seconds versus 62 to 68.”

**Q2：成员推断用的是真正的攻击吗？**
> “For the full grid we used a simpler similarity test. We ran the full U-LiRA attack on one cell: against NegGrad+, AUC 0.95 — the attacker can almost always tell. Against a truly retrained model, 0.51 — a coin flip. So the attack isn't crying wolf.”

**Q3：暗号被擦掉了，那暗号测试是不是没用？**
> “Useful, but not alone. The marker lives only on the photos these methods push away from, so it's the first thing to go. Identity is spread over all the photos. That's why we need several tests.”

**Q4：压缩会不会让记忆回来？**
> “We didn't see it — but here they had never left. The approximate methods hadn't really forgotten, so there was nothing to come back. In language models this effect is real; for faces it stays open.”

**Q5：输出过滤 L2 是 0.44，和什么都不删差不多？**
> “Yes — the weights are untouched, so the features are exactly the original model's. Experiment 1 gave 0.42 to 0.50 for the untouched main model.”

### 别说

- 不要说 “approximate unlearning doesn't work”。说 “with settings fixed in advance, they still named about six in ten”。

---

## A9 · 第 33 页 · 实验 4：四个系统，最弱一环

### 这页讲什么

**问题：整个系统的强度，是最弱一环，还是各部分的平均？**

| 系统 | 主模型 | 特征库 | 学生 | 手机版 | 断在哪 |
|---|---|---|---|---|---|
| A | 没动 | 没动 | 没动 | 没动 | T：只删了照片 |
| B | 精确重训 | 旧库保留 | 旧学生 | 从新模型生成 | T：漏了特征库和学生 |
| C | NegGrad+（近似） | 删掉他们 | 重新蒸馏 | 从新模型生成 | M：方法证明不了 |
| D | 精确重训 | 删掉他们 | 重新蒸馏 | 从新模型生成 | 没断：全部处理 |

**泄露（三组）：**

| | A | B | C | D |
|---|---|---|---|---|
| 特征库 | 1 / 1 / 1 | 1 / 1 / 1 | 0 / 0 / 0 | 0 / 0 / 0 |
| 主模型 | 0.50 / 0.42 / 0.46 | 0.01 / 0 / 0 | 0.49 / 0.37 / 0.35 | 0.01 / 0 / 0 |
| 学生 | 0.04 / 0.06 / 0.02 | 0.04 / 0.06 / 0.02 | 0.06 / 0.19 / 0 | 0 / 0 / 0 |
| 手机版 | 0.49 / 0.42 / 0.46 | 0.01 / 0 / 0 | 0.49 / 0.37 / 0.35 | 0.01 / 0 / 0 |
| **整个系统（最大值）** | **1.00** | **1.00** | 0.49 / 0.37 / 0.35 | 0.01 / 0 / 0 |
| 平均值（对比） | 0.49 | 0.26 | 0.22 | 0.001 |

### 怎么看这页

先指 B 那一列：主模型和手机版从 0.5 降到 0，但整个系统还是 1.00。再指平均值那一行：B 的平均是 0.26，看起来“好了一半”。

### 可能被问的问题

**Q1：取最大值是你们自己定义的吧？那 B 得 1.00 不就是定义出来的？**（最可能被追问的问题）
> “Yes, ‘max’ is our definition — because an attacker uses the weakest copy. But the evidence isn't the definition. It's this: in system B, fixing two nodes from 0.5 to 0 didn't move the total at all. Only fixing the weakest node — in C and D — moved it. And for an attacker holding the old gallery, B is no better than A.”

**Q2：平均值不是更全面吗？**
> “The mean rewards doing a lot of work. B's mean is 0.26 — half of A's 0.49 — yet every person is still found. The max measures whether the person can still be found.”

**Q3：C 的学生第 1 组 0.19，为什么比别的高？**
> “It inherited the residue from its teacher. NegGrad+ left the main model at 0.37 in that group, and the student was re-distilled from it.”

**Q4：D 是不是全过了？**
> “10 of 12 nodes pass; 2 sit exactly at the 0.10 upper bound — uncertain, with 20 people. The estimates themselves are 0 to 0.01. The yardstick reads zero when everything is done.”

**Q5：C 的结果和实验 3 一致吗？**
> “Yes — same NegGrad+, main-model leakage 0.44 / 0.37 / 0.35 there, 0.49 / 0.37 / 0.35 here.”

---

## A10 · 第 34 页 · 实验 4b：追踪要多准？

### 这页讲什么

从“全部处理干净”的系统 D 出发，**故意随机漏掉**每人一部分照片，然后照常重训、重建所有节点。

1. 漏掉 r = 0%、5%、20%、40%（每人约 20 张训练照）。嵌套：40% 包含 20% 那批。
2. 精确重训其余数据；特征库永远清干净；学生和手机版重新生成。
3. 用审计照测整个系统的泄露（不是漏掉的那几张），3 组 × 3 种子。

| 漏掉 | 每人约几张 | 第 0 组 | 第 1 组 | 第 2 组 | 平均 |
|---|---|---|---|---|---|
| 0%（= D） | 0 | 0.01 不确定 | 0.00 通过 | 0.00 通过 | 0.003 |
| 5% | 约 1 | 0.04 不确定 | 0.00 通过 | 0.00 通过 | 0.01 |
| 20% | 约 4 | 0.14 不确定 | 0.01 不确定 | 0.00 不确定 | 0.05 |
| 40% | 约 8 | 0.21 **失败** | 0.14 不确定 | 0.21 **失败** | 0.19 |

形状是**先平后陡**：门槛在每人 4 到 8 张之间。

### 怎么看这页

先指平均值那一列从上往下看（几乎为 0，然后跳到 0.19），再指底部两行。

### 可能被问的问题

**Q1：追踪要多准才够？**
> “Missing one photo per person — we couldn't detect it. Missing eight brought back 0.19, about forty percent of the original memory. The threshold lies between four and eight photos. And a company doesn't know in advance which side of it they're on.”

**Q2：这和“删账户”的结果对得上吗？**
> “Yes. Account deletion misses friends' 39 percent and gave 0.16. Randomly missing 40 percent gave 0.19. Two completely different ways of missing, similar amounts, similar results. What matters is how much you miss, not which photos.”

**Q3：漏一张就测不出来，那是不是说明小漏洞没关系？**
> “At our scale, with 20 people per group, we can't detect it — that's not the same as zero. And the curve is steep: the step from four to eight photos is where it comes back.”

**诚实一点**：我们原本预期的是相反的形状（漏一点就回来很多）。原计划里“漏 5% 就回来了”的说法不成立，被问到可以主动说。

---

## A11 · 第 35 页 · 局限和偏离

### 这页讲什么

这些数字能支持什么、不能支持什么。

| 方面 | 局限 | 对结论的影响 |
|---|---|---|
| 规模 | 每组 20 人、3 组、3 种子；1,000 人；实验 2 只跑 1 个种子 | 区间宽，很多“不确定”；实验 2 准确率没有区间 |
| 分数 | 节点分数是诊断量（审计照 vs 注册原型），不是完整攻击 | 2 个格子的完整 U-LiRA 结果一致（NegGrad+ 0.95，重训 0.51） |
| 实验 3 配置 | L2 主结果用简化配置（无影子模型）；有 2 个服务器补丁不在记录的 commit 里 | 写在 `docs/exp03_analysis.md`；结论和抽查一致 |
| 近似方法 | 每种一组冻结参数，没调过 | 结论是“在这组参数下没忘”，而且只有测试能分辨 |
| 压缩 | 只量化权重，没有校准；本来就没忘，没有可恢复的 | 大语言模型上的“恢复”现象，在人脸上仍未检验 |
| 特征库 1.0 / 0 | 结构性的：记录在或不在 | 说明记录会留存，不需要统计 |
| “最大值”规则 | 是我们的定义 | 证据是：修其他部分不改变总分 |
| 外部有效性 | 没用 LFW；CelebA 名人；不是 Ever 的系统 | 说明结构在哪里断，不说明 Ever 会得几分 |

### 可能被问的问题

**Q1：你们的局限是什么？**
> “Three main ones. Scale: 20 people per group, so many results are ‘uncertain’. Experiment 3's main membership test is a simplified one, checked against the full attack on two cells. And this is not Ever's system — it shows where the structure breaks, not how Ever would score.”

**Q2：能推广到 Ever 或真实公司吗？**
> “The structure, yes: photos, embeddings, models and copies are separate jobs in any such pipeline. The numbers, no: a bigger model on real photos would give different values.”

**Q3：你们的模型准确率只有 58%，是不是不像真实的人脸识别系统？**
> “It's small and trained from scratch on about 20,000 photos, so yes, much weaker than a commercial system. That's why we always compare against a reference with the same architecture — the gap is what we measure, not the absolute accuracy. How the numbers change at commercial scale is open.”

---

## 附：不在附录里、但可能被问的问题

| 问题 | 回答要点 | 谁答 | 可以指 |
|---|---|:-:|---|
| 为什么 FTC 没罚款？ | 当时 FTC Act 下首次欺骗通常不能罚款，Chopra 也批评了这一点 | A | — |
| 删模型是 FTC 首创吗？ | 不说“第一次”。Chopra 称其为 “important course correction”：之前对 Google/YouTube、Facebook 的和解都没有要求交出算法 | A | 第 4 页 JOLT 截图 |
| Paravision 现在的模型干净吗？ | 公司自述只用公开数据和同意数据训练，FTC 没有独立核实 | A | 第 12 页 |
| 关不掉人脸识别，所有人都这样吗？ | 大部分用户是；德州、伊利诺伊、华盛顿州和欧盟用户有开关（起诉书 ¶6） | A | 第 2 页 |
| GDPR、PIPL 怎么规定的？ | GDPR 第 17 条删除权；EDPB 2024 年意见讨论了 AI 模型是否含个人数据；PIPL 第 47 条 | A | 第 16 页参考文献 |
| 公司到底该怎么做才能说“删完了”？ | 按“人”而不是按账户追踪所有产物；每个副本都处理；每个节点和“从没见过”的参照比，泄露低于 0.1。系统 D 就是这样做的，泄露 0–0.01 | 任一 | A9 的 D 列 |
| 做这个测试要训练参照模型，成本不是和重训一样？ | 对。能证明删除的公司，本来就做得到精确删除，所以宣誓声明代替不了测试；证明不了的时候，销毁模型才是最清楚的补救 | 任一 | 第 12 页“Our reading” |

### 被问到答不上来时

- 先承认：“That's a good question — our data can only tell us …”
- 只说数据能支持的那部分，不要临场推测。
- 如果是另一位讲者的部分，直接交给对方：“Jinghan / Qingyang will take that.”
