# 逐字稿 v3 · B（Jinghan ZHAO）· 第 5–11 页

> 从 `docs/pre_script_v3.md` 抽出，和 `Forgettability_EPS_Presentation_v11.pptx` 的演讲者备注一致。约 **5:15**（1:55 → 7:10）。
> `▶` = 按一下翻页笔，**先点再说**。`[ ]` 里是动作，不读出来。

## 时间表

| 页 | 主题 | 点击 | 词数 | 时长 | 累计 |
|---:|---|:-:|:-:|:-:|:-:|
| 5 | Three Links in a Chain | 4 | 85 | 0:40 | 2:35 |
| 6 | We Built a Mini-Ever | 3 | 171 | 1:10 | 3:45 |
| 7 | T · Where Did the Photos Go? | 4 | 134 | 1:00 | 4:45 |
| 8 | D · Can Ever Take It Out? | 4 | 81 | 0:30 | 5:15 |
| 9 | D · We Ran It | 3 | 65 | 0:30 | 5:45 |
| 10 | M · Can Ever Prove It’s Gone? | 3 | 64 | 0:25 | 6:10 |
| 11 | M · Six Methods, Five Tests | 3 | 147 | 1:00 | 7:10 |

合计 **747 词**，约 142 词/分钟。
讲完第 11 页的目标时间是 7:10。如果超过 7:45，交棒时不要再加话，细节留给 Q&A。

---

## 一、带提示的完整版（排练用）

**接棒**：A 在第 4 页结尾说 “Jinghan will show you how we tested that.”

### 第 5 页 · Three Links in a Chain · 0:40

> Thanks. So — we think deletion is really three links in a chain.

▶ **点击 1**（T 环）
> T, traceability: where did the data go? That's about knowing.

▶ **点击 2**（D 环）
> D, deletability: can you take it out, and how? That's about doing.

▶ **点击 3**（M 环）
> M, measurable forgetting: can you prove it's gone? That's about proving.

▶ **点击 4**（公式 + 关键句）
> Know, do, prove. A chain breaks at its weakest link — so credible deletion is the minimum of the three. It's a way of thinking, not a score. And instead of just arguing about it, we built something to test it.

### 第 6 页 · We Built a Mini-Ever · 1:10

> Meet our mini-Ever. It's not Ever's real system — it's a small copy of the same kind of pipeline, trained from scratch.

▶ **点击 1**（左边：流程图）
> A thousand celebrities, six hundred of them app users — and about forty percent of each person's photos come from friends. Remember that. Like a real company, there's one main model and four copies downstream: a face gallery, a phone version, a student model, and an old checkpoint. Twenty users ask to be deleted. We delete them, then check every box.

▶ **点击 2**（右边：指标卡片）
> To check, we need a ruler. We call it leakage. We compare the deleted system with a model that never saw these people. Zero means a coin flip — they're forgotten. One means it always knows them. Below 0.1 is a pass, and a system is only as good as its worst copy.

▶ **点击 3**（底部两行）
> So the question isn't “can it still recognise them?” It's “does it act like it never met them?” And to be fair: it's a small model on celebrity photos. It shows where things break, not Ever's real numbers.

注意：
- 指标三步（打分 → 参照 → 比较 AUC）屏幕上有，口头只讲“和从没见过的模型比”。被问到细节 → 附录 A2；被问到“名人模型本来就认识” → 附录 A3。

### 第 7 页 · T · Where Did the Photos Go? · 1:00

> First link: T. Where did the photos go?

▶ **点击 1**（数据链）
> Photos train the main model, and the model spins off copies. [指左边] Ever only promised to delete this first box — and didn't even do that. [指右边] But the influence lives on in everything to the right.

▶ **点击 2**（左图：只删照片）
> So we tried it: we deleted only their photos. The photo store is empty. Done, right? [指红条] But the face gallery still finds every single person. The main model and its copies still clearly remember them — around 0.46. Only the student, trained without them, is close to zero.

▶ **点击 3**（右图：删本人上传 + 重训）
> OK, let's be a careful company: delete everything they uploaded themselves, and retrain from scratch. It drops to 0.16 — better, but not zero. About a third is still there, because their friends uploaded photos of them too.

▶ **点击 4**（关键句）
> Deleting an account is not forgetting a person.

注意：
- 口头只说三个数：特征库（指红条，不念 1.0）、0.46、0.16。
- 不要说 “the influence had already travelled down the chain”：训练集构建时排除了已停用账户。
- 被问到 0.16 是不是噪声 → 附录 A5；“朋友上传”是怎么区分出来的 → 附录 A5b（模拟的：约 61% 记本人账户，其余分给两个虚拟朋友）；学生模型为什么干净 → 附录 A4。

### 第 8 页 · D · Can Ever Take It Out? · 0:30

> Second link: D. Say Ever found everything. Can it take it out?

▶ **点击 1**（左卡：一个模型）
> With one big model for everyone, forgetting someone means retraining everything — or taking a shortcut.

▶ **点击 2**（右卡：切成 10 片）
> A design called SISA splits the data into shards. If the people to forget are in shards three and seven, you only retrain those two.

▶ **点击 3**（取舍）
> The catch: each shard sees less data. So you trade accuracy for cheap deletion.

▶ **点击 4**（过渡框 + 关键句）
> Design sets the ceiling. We don't know Ever's real setup — so we just ran it.

### 第 9 页 · D · We Ran It · 0:30

> Twenty deletion requests, coming in one by one.

▶ **点击 1**（左图：GPU 秒数）
> With sixteen shards, retraining just the model gets about eight times cheaper. Nice. But a real deletion also rebuilds everything downstream — that's the red line. Count the whole chain, and it costs about the same as one big model.

▶ **点击 2**（右图：准确率）
> Meanwhile, accuracy falls from forty-three percent to twenty-five.

▶ **点击 3**（关键句）
> Design sets the ceiling — and the ceiling has a price.

注意：
- 秒数（65 → 8、167 对 186）屏幕上有，口头不念，指着线说“about the same”。
- 被问到 ResNet-18 和 ResNet-50 比较公不公平 → 附录 A6。

### 第 10 页 · M · Can Ever Prove It’s Gone? · 0:25

> Last link: M. Can Ever prove it's gone? First — what even counts as proof?

▶ **点击 1**（标准卡片）
> Guo and colleagues set the standard: a model that unlearned should look like a model that never saw the data. Not just “it can't recognise them” — face models recognise strangers too.

▶ **点击 2**（关键句）
> So the benchmark isn't silence. It's the never-trained model.

▶ **点击 3**（过渡框）
> And that's exactly what we tested: six methods, five tests.

### 第 11 页 · M · Six Methods, Five Tests · 1:00

▶ **点击 1**（表格）
> Six ways to delete: one shortcut that only changes the output, three that edit the weights, and two that retrain without those people. Each faces five tests, from “does it say the name?” to “does a hidden marker fire?” Look at the dark cells. Hiding the names passes only the first test. NegGrad+ and SCRUB pass only the last one — they wiped the marker. Each looks deleted, but isn't. Only full retraining passes all five.

▶ **点击 2**（左下两个数字 + 成本）
> How far from deleted? Switch the filter off, and the model still names [停一拍] three out of four people. NegGrad+ and SCRUB: marker gone, but they still name about six in ten. And retraining costs less than twice as much. One passed test is not proof.

▶ **点击 3**（关键句）
> A changed output is not a changed model.

**交棒**：B：“Now, let's go back to the real world.” → A 接过翻页器

注意：
- “three out of four” = 屏幕上的 74%，“six in ten” = 62–64%。口头说约数，被追问再念精确数。
- 不要说 “Approximate unlearning doesn't work”：参数是事先固定的，没调过。被问到 → 附录 A7、A8。
- 不要说 “Compression doesn't bring memories back”。被问到时说 “Here they had never left.”

**谢谢页（第 15 页）**：A 说 “Thank you.”，你接 “We welcome your questions.”

---

## 二、纯台词版（背词用，去掉了所有提示）

每个 `▶` 是一次点击，空行是换页。

**5 · Three Links in a Chain**  
Thanks. So — we think deletion is really three links in a chain.  
▶ T, traceability: where did the data go? That's about knowing.  
▶ D, deletability: can you take it out, and how? That's about doing.  
▶ M, measurable forgetting: can you prove it's gone? That's about proving.  
▶ Know, do, prove. A chain breaks at its weakest link — so credible deletion is the minimum of the three. It's a way of thinking, not a score. And instead of just arguing about it, we built something to test it.  

**6 · We Built a Mini-Ever**  
Meet our mini-Ever. It's not Ever's real system — it's a small copy of the same kind of pipeline, trained from scratch.  
▶ A thousand celebrities, six hundred of them app users — and about forty percent of each person's photos come from friends. Remember that. Like a real company, there's one main model and four copies downstream: a face gallery, a phone version, a student model, and an old checkpoint. Twenty users ask to be deleted. We delete them, then check every box.  
▶ To check, we need a ruler. We call it leakage. We compare the deleted system with a model that never saw these people. Zero means a coin flip — they're forgotten. One means it always knows them. Below 0.1 is a pass, and a system is only as good as its worst copy.  
▶ So the question isn't “can it still recognise them?” It's “does it act like it never met them?” And to be fair: it's a small model on celebrity photos. It shows where things break, not Ever's real numbers.  

**7 · T · Where Did the Photos Go?**  
First link: T. Where did the photos go?  
▶ Photos train the main model, and the model spins off copies. Ever only promised to delete this first box — and didn't even do that. But the influence lives on in everything to the right.  
▶ So we tried it: we deleted only their photos. The photo store is empty. Done, right? But the face gallery still finds every single person. The main model and its copies still clearly remember them — around 0.46. Only the student, trained without them, is close to zero.  
▶ OK, let's be a careful company: delete everything they uploaded themselves, and retrain from scratch. It drops to 0.16 — better, but not zero. About a third is still there, because their friends uploaded photos of them too.  
▶ Deleting an account is not forgetting a person.  

**8 · D · Can Ever Take It Out?**  
Second link: D. Say Ever found everything. Can it take it out?  
▶ With one big model for everyone, forgetting someone means retraining everything — or taking a shortcut.  
▶ A design called SISA splits the data into shards. If the people to forget are in shards three and seven, you only retrain those two.  
▶ The catch: each shard sees less data. So you trade accuracy for cheap deletion.  
▶ Design sets the ceiling. We don't know Ever's real setup — so we just ran it.  

**9 · D · We Ran It**  
Twenty deletion requests, coming in one by one.  
▶ With sixteen shards, retraining just the model gets about eight times cheaper. Nice. But a real deletion also rebuilds everything downstream — that's the red line. Count the whole chain, and it costs about the same as one big model.  
▶ Meanwhile, accuracy falls from forty-three percent to twenty-five.  
▶ Design sets the ceiling — and the ceiling has a price.  

**10 · M · Can Ever Prove It’s Gone?**  
Last link: M. Can Ever prove it's gone? First — what even counts as proof?  
▶ Guo and colleagues set the standard: a model that unlearned should look like a model that never saw the data. Not just “it can't recognise them” — face models recognise strangers too.  
▶ So the benchmark isn't silence. It's the never-trained model.  
▶ And that's exactly what we tested: six methods, five tests.  

**11 · M · Six Methods, Five Tests**  
▶ Six ways to delete: one shortcut that only changes the output, three that edit the weights, and two that retrain without those people. Each faces five tests, from “does it say the name?” to “does a hidden marker fire?” Look at the dark cells. Hiding the names passes only the first test. NegGrad+ and SCRUB pass only the last one — they wiped the marker. Each looks deleted, but isn't. Only full retraining passes all five.  
▶ How far from deleted? Switch the filter off, and the model still names three out of four people. NegGrad+ and SCRUB: marker gone, but they still name about six in ten. And retraining costs less than twice as much. One passed test is not proof.  
▶ A changed output is not a changed model.  
Now, let's go back to the real world.  
（A 接过翻页器）  

**15 · Thank You**  
We welcome your questions.

---

## 三、口头要说的数字（只有这些，其余数字指屏幕不念）

| 页 | 怎么说 | 意思 |
|---:|---|---|
| 6 | a thousand / six hundred / forty percent | 名人总数 / 其中 app 用户 / 每人朋友上传的照片比例 |
| 6 | 0.1 | 通过线 |
| 7 | 0.46 | 只删照片后，主模型和它的副本 |
| 7 | 0.16 · a third | 删本人上传再精确重训，还剩约三分之一 |
| 9 | eight times cheaper | 只重训模型：16 片 vs 1 片 |
| 9 | forty-three → twenty-five percent | 准确率：1 片 → 16 片 |
| 11 | three out of four | = 屏幕上的 74%：关掉名字过滤后仍叫得出名字 |
| 11 | about six in ten | = 屏幕上的 62–64%：NegGrad+ / SCRUB 擦掉暗号后仍叫得出名字 |
| 11 | less than twice | 重训的成本 |

---

## 四、我负责回答的 Q&A

回答格式：先一句结论，再一个数字，最后翻到附录那一页。

| 可能被问 | 回答要点 | 翻到 |
|---|---|---|
| 名人数据集，模型是不是早就认识他们？ | 从 ImageNet 起步，没有预训练人脸模型；遗忘组和其他用户一样；阳性对照里见过的人好认 16–20 个百分点，说明尺子灵 | A3 · 第 23 页 |
| 泄露 0.46 是什么意思？为什么两两比较？ | 100 次比较里 73 次删除后的系统更认得；攻击者只能拿分数和“没见过的人”比 | A2 · 第 21 页 |
| 90% 区间、界值 0.1 怎么定的？ | 按人重抽样 2,000 次；界值跑之前就冻结在配置里 | A2 · 第 21 页 |
| 删账户剩的三分之一，是不是噪声？ | 两个“从没见过”的模型之间只差 0–0.1；三组里两组高于噪声线 | A5 · 第 26 页 |
| 本人上传和朋友上传怎么区分？CelebA 里没有上传者 | 是模拟的：每张训练照多一个“上传账户”标签，约 61% 记本人，其余分给两个虚拟朋友，种子固定；账户删除只删本人那部分。随机分配、朋友是虚拟的、60/40 是我们定的；4b 随机漏 40% 得 0.19，和 0.16 差不多 | A5b · 第 27 页 |
| 学生模型为什么几乎干净？ | 教它的数据里没有这些人，影响只能经过老师间接传，这条路很弱 | A4 · 第 24 页 |
| ResNet-18 和 ResNet-50 比，公平吗？ | 加了 1 片 ResNet-18 对照：换小模型掉 15 个点，切 16 片再掉 18 个点 | A6 · 第 28 页 |
| SISA 删得干净吗？ | 按构造是精确的；SISA 的问题不是证明，是价格 | A6、A8 |
| M 的五关分别是什么？为什么这么设？ | 每关查一个记忆可能藏的地方、对应一种现实中的人：L1 用户搜名字，L2 隐私攻击者，L3 手机版，L4 继续微调的客户，L5 用户自己埋的暗号；两种捷径各骗过一关，重训五关全过 | A7b · 第 31 页 |
| 近似方法是不是参数没调好？ | 可能，参数是事先固定的。正因为如此才需要测试；而且重训只贵不到 2 倍 | A7、A8 · 第 30、32 页 |
| 成员推断用的是真正的攻击吗？ | 主结果是简化版；完整 U-LiRA 抽查：NegGrad+ AUC 0.95，重训 0.51（不会误报） | A8 · 第 32 页 |
| 暗号被擦掉了，暗号测试是不是没用？ | 有用但不能单独用：暗号贴在要删的照片上，最先被擦掉；身份分散在全部照片里 | A8 · 第 32 页 |
| 你们的局限是什么？ | 每组 20 人、3 组；实验 2 一个种子；实验 3 主结果用简化攻击；不代表 Ever | A11 · 第 35 页 |

A5b（朋友上传怎么来的）的完整说明见 `docs/pre_script_v3.md` 第八部分。
