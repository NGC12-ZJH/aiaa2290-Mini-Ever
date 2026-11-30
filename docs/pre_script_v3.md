# Pre 定稿 v3：结构、逐页逐字稿、Q&A

> 对应幻灯片：桌面 `EPS in AI/Forgettability_EPS_Presentation_v11.pptx`（29 页：正文 15 页 + 参考文献 + 附录分隔页 + 附录 A1–A11，另加 A5b）。
> **演讲者备注 = 本文件第三部分**，两边内容一致；改台词时两边一起改。
> 讲者：**A** = Qingyang LI（第 1–4、12–15 页），**B** = Jinghan ZHAO（第 5–11 页）。硬性要求：10 分钟，第 8 分钟提醒，不能看稿。
> 取代：`docs/pre_outline_v2.md`、`docs/script_v2_B.md`（旧页码，仅供参考）。

---

## 一、一句话主线

**公司什么时候能诚实地说“删了”？**

Ever 有两项欺骗：**未经同意**拿用户照片训练并出售人脸识别（第 2 页），以及**删除承诺没兑现**（第 3 页）。FTC 要求删除照片、人脸特征**和模型**，但每一项都只用宣誓声明来证明（第 4 页）。我们用三环 **min(T, D, M)** 来回答“怎么删、怎么证明”（第 5 页），搭了一个小 Ever 逐环测试（第 6–11 页）：像 Ever 这样的系统**找不全**、**很可能删不起**、**证明不了**。最后回到现实：监管接受的“证明”只是宣誓声明（第 12 页），整体只和最弱一环一样强（第 13 页）。

---

## 二、结构与时间

```
开场（A）  1 封面 → 2 Ever 做了什么（欺骗 1）→ 3 承诺与违约（欺骗 2）→ 4 FTC 要了什么 + 问题
框架（B）  5 三环 min(T,D,M) → 6 小 Ever 和指标
证据（B）  7 T → 8 D 概念 → 9 D 实测 → 10 M 标准 → 11 M 实测
收束（A）  12 判决与结局 → 13 最弱一环 → 14 最后一句 → 15 谢谢
备用       16 参考文献 · 17 附录分隔 · 18–35 附录 A0–A11 + A1b、A2b、A4b、A5b、A6b、A7b（Q&A 用）
```

| 页 | 主题 | 讲者 | 点击 | 时长 | 累计 |
|---:|---|:-:|:-:|:-:|:-:|
| 1 | 封面 | A | 0 | 0:10 | 0:10 |
| 2 | What Ever Did | A | 4 | 0:45 | 0:55 |
| 3 | The Promise | A | 3 | 0:30 | 1:25 |
| 4 | What the FTC Ordered | A | 4 | 0:30 | 1:55 |
| 5 | Three Links in a Chain | B | 4 | 0:40 | 2:35 |
| 6 | We Built a Mini-Ever | B | 3 | 1:10 | 3:45 |
| 7 | T · Where Did the Photos Go? | B | 4 | 1:00 | 4:45 |
| 8 | D · Can Ever Take It Out? | B | 4 | 0:30 | 5:15 |
| 9 | D · We Ran It | B | 3 | 0:30 | 5:45 |
| 10 | M · Can Ever Prove It’s Gone? | B | 3 | 0:25 | 6:10 |
| 11 | M · Six Methods, Five Tests | B | 3 | 1:00 | 7:10 |
| 12 | The Verdict | A | 5 | 1:00 | 8:10 |
| 13 | The Weakest Link | A | 4 | 0:40 | 8:50 |
| 14 | Closing Line | A | 2 | 0:20 | 9:10 |
| 15 | Thank You | A & B | 0 | 0:10 | 9:20 |

合计约 **9:20**，余量约 0:40。A 约 3:55，B 约 5:15（谢谢页另计）。A 的时长按 docx 定稿词数（约 590 词、每分钟约 145 词）估算；docx 把第 3、4 页都标成 0:55–1:55，这里两页各算 0:30。

- **第 8 分钟提醒时，应该在第 12 页（Verdict）后半。** 如果那时还在第 11 页，交棒时不再加话，第 12 页点击 1 只说 “But the face gallery still found everyone, and the models still showed clear leakage.”
- **超时按这个顺序砍**：① 第 6 页 “Remember that.” 和 “Like a real company” 两小句（约 4 秒）；② 第 1 页第二句只留 “When can a company honestly claim that deletion is complete?”（约 5 秒）；③ 第 12 页点击 1 去掉 “Our mini-Ever shows why these are three different jobs.”（约 4 秒）；④ 第 11 页点击 1 只讲 “Look at the dark cells” 之后的部分（约 10 秒）。

---

## 三、逐页逐字稿（与演讲者备注一致）

规则：**先点，再说**。`▶` 是按一下翻页笔，后面那句就是这一下出现的内容。`[ ]` 里是动作提示，不读出来。台词要讲成自己的话，不用一字不差，但数字和关键句要准。

### 第 1 页 · 封面 · A · 0:10

docx 时间标注：0:00–0:10

无动画，讲完直接翻页。

> Good afternoon, everyone. I'm Qingyang Li, and this is Jinghan Zhao.
> Today, we're talking about forgettability in AI: can an AI system truly forget a person? And when can a company honestly claim that deletion is complete?

⏭ 翻页 → 第 2 页

### 第 2 页 · What Ever Did · A · 0:45

docx 时间标注：0:10–0:55

点击顺序：1 卡片 1：2015 · A free photo app → 2 卡片 2：2017 · Face recognition — on by default → 3 卡片 3 + 两张网页截图 → 4 关键句：Deception 1: no consent. → 第 5 下翻页

> So why is this so hard? Let's look at Ever.

▶ **点击 1**（卡片 1：2015 · A free photo app）
> Ever started as a free photo app. You uploaded your photos, and Ever stored them in the cloud. It had around twelve million installs.

▶ **点击 2**（卡片 2：2017 · Face recognition — on by default）
> Then, in 2017, Ever added face recognition. It was turned on automatically, and most users couldn't turn it off.

▶ **点击 3**（卡片 3 + 两张网页截图）
> But here's what most users didn't know. [指 NBC 高亮] Ever was also using their photos to train its own face-recognition system. [指 JOLT 高亮] It then sold that technology to businesses. That business later operated under the name Paravision.

▶ **点击 4**（关键句：Deception 1: no consent.）
> That was the first deception: most users had never agreed to this use of their photos.

⏭ 翻页 → 第 3 页

注意：
- “关不掉”有例外：德州、伊利诺伊、华盛顿州和欧盟用户有开关（起诉书 ¶6），所以说 “most users”。
- 卖出去的是技术（模型），不是照片本身。

### 第 3 页 · The Promise · A · 0:30

docx 时间标注：0:55–1:55

点击顺序：1 引语 → 2 数字 0 + Deception 2 → 3 问题 → 第 4 下翻页

> The second deception appeared when users tried to leave.

▶ **点击 1**（引语）
> When they deactivated their accounts, Ever told them that all their photos and videos would be permanently deleted.

▶ **点击 2**（数字 0 + Deception 2）
> So how many users actually had their photos deleted? Until at least October 2019... [停一拍] zero. Ever kept everything. That was deception number two: it promised to delete the data, but kept it instead.

▶ **点击 3**（问题）
> Now imagine Ever had actually deleted every photo. Would that have been enough? [停一拍] The FTC said no.

⏭ 翻页 → 第 4 页

注意：
- 被问到规模：从 2017 年 1 月起约 36,000 人停用了账户（起诉书 ¶17）。

### 第 4 页 · What the FTC Ordered · A · 0:30

docx 时间标注：与第 3 页同标 0:55–1:55

点击顺序：1 命令原文 §III（A/B/C 高亮） → 2 右边 JOLT 截图 → 3 底部两行：A/B/C + 宣誓声明 → 4 问题 → 第 5 下翻页

> So, what did the FTC require Ever to do?

▶ **点击 1**（命令原文 §III（A/B/C 高亮））
> In 2021, it ordered Ever to delete three things: [指 A] the photos, [指 B] the face embeddings of people who had not consented, [指 C] and the models and algorithms trained on that data. The order didn't stop at the original data. It reached the models themselves.

▶ **点击 2**（右边 JOLT 截图）
> FTC Commissioner Rohit Chopra called this an “important course correction.”

▶ **点击 3**（底部两行：A/B/C + 宣誓声明）
（无台词：接着上一句直接点出，不停顿）

▶ **点击 4**（问题）
> And this brings us to our main question: how do you delete a model, and how would anyone know that it is really gone?

【交棒】A：“Jinghan will show you how we tested that.”

⏭ 翻页 → 第 5 页

注意：
- 不要说“FTC 第一次要求删模型”。
- 底部第二行（GDPR / EDPB / PIPL）稿里不念，被问到再说。

### 第 5 页 · Three Links in a Chain · B · 0:40

点击顺序：1 T 环 → 2 D 环 → 3 M 环 → 4 公式 + 关键句 → 第 5 下翻页

> Thanks. So — we think deletion is really three links in a chain.

▶ **点击 1**（T 环）
> T, traceability: where did the data go? That's about knowing.

▶ **点击 2**（D 环）
> D, deletability: can you take it out, and how? That's about doing.

▶ **点击 3**（M 环）
> M, measurable forgetting: can you prove it's gone? That's about proving.

▶ **点击 4**（公式 + 关键句）
> Know, do, prove. A chain breaks at its weakest link — so credible deletion is the minimum of the three. It's a way of thinking, not a score. And instead of just arguing about it, we built something to test it.

⏭ 翻页 → 第 6 页

### 第 6 页 · We Built a Mini-Ever · B · 1:10

点击顺序：1 左边：流程图 → 2 右边：指标卡片 → 3 底部两行 → 第 4 下翻页

> Meet our mini-Ever. It's not Ever's real system — it's a small copy of the same kind of pipeline, trained from scratch.

▶ **点击 1**（左边：流程图）
> A thousand celebrities, six hundred of them app users — and about forty percent of each person's photos come from friends. Remember that. Like a real company, there's one main model and four copies downstream: a face gallery, a phone version, a student model, and an old checkpoint. Twenty users ask to be deleted. We delete them, then check every box.

▶ **点击 2**（右边：指标卡片）
> To check, we need a ruler. We call it leakage. We compare the deleted system with a model that never saw these people. Zero means a coin flip — they're forgotten. One means it always knows them. Below 0.1 is a pass, and a system is only as good as its worst copy.

▶ **点击 3**（底部两行）
> So the question isn't “can it still recognise them?” It's “does it act like it never met them?” And to be fair: it's a small model on celebrity photos. It shows where things break, not Ever's real numbers.

⏭ 翻页 → 第 7 页

注意：
- 指标三步（打分 → 参照 → 比较 AUC）屏幕上有，口头只讲“和从没见过的模型比”。被问到细节 → 附录 A2；被问到“名人模型本来就认识” → 附录 A3。

### 第 7 页 · T · Where Did the Photos Go? · B · 1:00

点击顺序：1 数据链 → 2 左图：只删照片 → 3 右图：删本人上传 + 重训 → 4 关键句 → 第 5 下翻页

> First link: T. Where did the photos go?

▶ **点击 1**（数据链）
> Photos train the main model, and the model spins off copies. [指左边] Ever only promised to delete this first box — and didn't even do that. [指右边] But the influence lives on in everything to the right.

▶ **点击 2**（左图：只删照片）
> So we tried it: we deleted only their photos. The photo store is empty. Done, right? [指红条] But the face gallery still finds every single person. The main model and its copies still clearly remember them — around 0.46. Only the student, trained without them, is close to zero.

▶ **点击 3**（右图：删本人上传 + 重训）
> OK, let's be a careful company: delete everything they uploaded themselves, and retrain from scratch. It drops to 0.16 — better, but not zero. About a third is still there, because their friends uploaded photos of them too.

▶ **点击 4**（关键句）
> Deleting an account is not forgetting a person.

⏭ 翻页 → 第 8 页

注意：
- 口头只说三个数：特征库（指红条，不念 1.0）、0.46、0.16。
- 不要说 “the influence had already travelled down the chain”：训练集构建时排除了已停用账户。
- 被问到 0.16 是不是噪声 → 附录 A5；“朋友上传”是怎么区分出来的 → 附录 A5b（模拟的：约 61% 记本人账户，其余分给两个虚拟朋友）；学生模型为什么干净 → 附录 A4。

### 第 8 页 · D · Can Ever Take It Out? · B · 0:30

点击顺序：1 左卡：一个模型 → 2 右卡：切成 10 片 → 3 取舍 → 4 过渡框 + 关键句 → 第 5 下翻页

> Second link: D. Say Ever found everything. Can it take it out?

▶ **点击 1**（左卡：一个模型）
> With one big model for everyone, forgetting someone means retraining everything — or taking a shortcut.

▶ **点击 2**（右卡：切成 10 片）
> A design called SISA splits the data into shards. If the people to forget are in shards three and seven, you only retrain those two.

▶ **点击 3**（取舍）
> The catch: each shard sees less data. So you trade accuracy for cheap deletion.

▶ **点击 4**（过渡框 + 关键句）
> Design sets the ceiling. We don't know Ever's real setup — so we just ran it.

⏭ 翻页 → 第 9 页

### 第 9 页 · D · We Ran It · B · 0:30

点击顺序：1 左图：GPU 秒数 → 2 右图：准确率 → 3 关键句 → 第 4 下翻页

> Twenty deletion requests, coming in one by one.

▶ **点击 1**（左图：GPU 秒数）
> With sixteen shards, retraining just the model gets about eight times cheaper. Nice. But a real deletion also rebuilds everything downstream — that's the red line. Count the whole chain, and it costs about the same as one big model.

▶ **点击 2**（右图：准确率）
> Meanwhile, accuracy falls from forty-three percent to twenty-five.

▶ **点击 3**（关键句）
> Design sets the ceiling — and the ceiling has a price.

⏭ 翻页 → 第 10 页

注意：
- 秒数（65 → 8、167 对 186）屏幕上有，口头不念，指着线说“about the same”。
- 被问到 ResNet-18 和 ResNet-50 比较公不公平 → 附录 A6。

### 第 10 页 · M · Can Ever Prove It’s Gone? · B · 0:25

点击顺序：1 标准卡片 → 2 关键句 → 3 过渡框 → 第 4 下翻页

> Last link: M. Can Ever prove it's gone? First — what even counts as proof?

▶ **点击 1**（标准卡片）
> Guo and colleagues set the standard: a model that unlearned should look like a model that never saw the data. Not just “it can't recognise them” — face models recognise strangers too.

▶ **点击 2**（关键句）
> So the benchmark isn't silence. It's the never-trained model.

▶ **点击 3**（过渡框）
> And that's exactly what we tested: six methods, five tests.

⏭ 翻页 → 第 11 页

### 第 11 页 · M · Six Methods, Five Tests · B · 1:00

点击顺序：1 表格 → 2 左下两个数字 + 成本 → 3 关键句 → 第 4 下翻页

▶ **点击 1**（表格）
> Six ways to delete: one shortcut that only changes the output, three that edit the weights, and two that retrain without those people. Each faces five tests, from “does it say the name?” to “does a hidden marker fire?” Look at the dark cells. Hiding the names passes only the first test. NegGrad+ and SCRUB pass only the last one — they wiped the marker. Each looks deleted, but isn't. Only full retraining passes all five.

▶ **点击 2**（左下两个数字 + 成本）
> How far from deleted? Switch the filter off, and the model still names [停一拍] three out of four people. NegGrad+ and SCRUB: marker gone, but they still name about six in ten. And retraining costs less than twice as much. One passed test is not proof.

▶ **点击 3**（关键句）
> A changed output is not a changed model.

【交棒】B：“Now, let's go back to the real world.” → A 接过翻页器

⏭ 翻页 → 第 12 页

注意：
- “three out of four” = 屏幕上的 74%，“six in ten” = 62–64%。口头说约数，被追问再念精确数。
- 不要说 “Approximate unlearning doesn't work”：参数是事先固定的，没调过。被问到 → 附录 A7、A8。
- 不要说 “Compression doesn't bring memories back”。被问到时说 “Here they had never left.”

### 第 12 页 · The Verdict · A · 1:00

docx 时间标注：6:40–7:45

点击顺序：1 三类 + 我们的结果 → 2 Chopra 原话 → 3 我们的解读 → 4 What actually happened → 5 关键句 → 第 6 下翻页

▶ **点击 1**（三类 + 我们的结果）
> Now let's return to the FTC order: photos, face embeddings, and models. Our mini-Ever shows why these are three different jobs. In our experiment, emptying the photo store was easy. But the face gallery still found everyone, and the models still showed clear leakage: 0.46.

▶ **点击 2**（Chopra 原话）
> Chopra said Ever had to “forfeit the fruits of its deception.”

▶ **点击 3**（我们的解读）
> Here is our interpretation, not the FTC's: if a company cannot trace the data, isolate a person's influence, or prove that the influence is gone, deleting the entire model may be the only clear remedy.

▶ **点击 4**（What actually happened）
> So what happened in practice? The Ever app shut down in 2020. In 2022, Paravision reported that it had completed the required deletions, supported by sworn statements.

▶ **点击 5**（关键句）
> But the public record reports no independent forgetting test. That is the M problem in real life.

⏭ 翻页 → 第 13 页

注意：
- 被问到为什么没罚款：当时 FTC Act 下首次欺骗通常罚不了款，Chopra 也批评过这一点。

### 第 13 页 · The Weakest Link · A · 0:40

docx 时间标注：7:45–8:30

点击顺序：1 Trace · Isolate · Prove → 2 左边：System B → 3 右边：四个系统 → 4 关键句 → 第 5 下翻页

▶ **点击 1**（Trace · Isolate · Prove）
> Ever's promise sounded simple: “We'll delete your data.” But keeping that promise requires three things. You have to trace where the data went, isolate its influence, and prove that the influence is gone.

▶ **点击 2**（左边：System B）
> We tested this weakest-link idea directly. In System B, we correctly retrained the main model without their data, but left the old face gallery in place. The average leakage was only 0.26, so the system looked mostly fixed. But an attacker doesn't use the average. They go straight to the most exposed part of the system, and the gallery still found every person who had requested deletion.

▶ **点击 3**（右边：四个系统）
（无台词：接着上一句直接点出，不停顿）

▶ **点击 4**（关键句）
> That is why credible deletion is only as strong as its weakest link.

⏭ 翻页 → 第 14 页

注意：
- 被问到“取最大值是你们定义的吧” → 是，因为攻击者用最弱的地方；附录 A9。

### 第 14 页 · Closing Line · A · 0:20

docx 时间标注：8:30–8:55

点击顺序：1 第一句 → 2 第二句 → 第 3 下翻页

> So we'll leave you with one distinction.

▶ **点击 1**（第一句）
> Deleting a record is an operation.

▶ **点击 2**（第二句）
> But saying that a system has forgotten a person is a claim. [停一拍] And that claim needs proof.

（放慢，说完停两秒再翻页。）

⏭ 翻页 → 第 15 页

### 第 15 页 · Thank You · A & B · 0:10

docx 时间标注：8:55–9:05

最后一页。

> A: “Thank you.”
> B: “We welcome your questions.”

注意：
- Q&A：先一句结论，再一个数字，最后翻到附录那一页。附录在第 18–35 页（A0–A11，含 A1b、A2b、A4b、A5b、A6b、A7b）；第 17 页备注有总索引。

---

## 四、开场三页的来源（截图都来自原网页 / 原文件，黄色是我们加的高亮）

| 页 | 截图 | 高亮内容 | 链接 |
|---|---|---|---|
| 2 | NBC News, 2019-05-09 | 照片被用来训练人脸识别，并卖给企业、执法和军方 | https://www.nbcnews.com/tech/security/millions-people-uploaded-photos-ever-app-then-company-used-them-n1003371 |
| 2 | Harvard JOLT Digest, 2021-01-13 | 用用户照片训练自研算法；把技术卖给企业和政府客户 | https://jolt.law.harvard.edu/digest/everalbum-inc-in-first-facial-recognition-misuse-settlement-ftc-requires-destruction-of-algorithms-trained-on-deceptively-obtained-photos |
| 3 | FTC 新闻稿, 2021-05-07 | 没兑现删除承诺，照片无限期保留 | https://www.ftc.gov/news-events/press-releases/2021/05/ftc-finalizes-settlement-photo-app-developer-related-misuse |
| 4 | FTC Decision and Order §III（Docket C-4743） | A 照片 30 天 · B 人脸特征 90 天 · C 模型和算法 90 天 | https://www.ftc.gov/system/files/documents/cases/1923172_-_everalbum_decision_final.pdf |
| 4 | Harvard JOLT Digest, 2021-01-13 | Chopra：“important course correction”；FTC 第一个主要针对人脸识别滥用的案子 | 同上 |

卡片上的数字（1,200 万次安装、默认开启、Paravision 用途）出自 FTC 起诉书 ¶3、¶5–6、¶12、¶16；36,000 人停用出自 ¶17。详细核对见 `docs/everalbum_paravision.md`。

---

## 五、台上不能说的话

| ❌ 不要说 | ✅ 改成 | 原因 |
|---|---|---|
| “In 2017, Ever promised…” | “When users deactivated, Ever told them…” | 起诉书没给承诺的年份 |
| “Nobody could turn face recognition off” | “Most users had no way to turn it off” | 德州、伊利诺伊、华盛顿州和欧盟用户有开关 |
| “Ever sold users’ photos” | “It sold the technology trained on them” | 卖的是模型，不是照片 |
| “The FTC’s first order to delete a model” | “Chopra called it an important course correction” | “第一次”只能说是第一个针对人脸识别滥用的案子 |
| “The influence had already travelled down the chain” | “Photos from users who never consented had already shaped the model” | 训练集构建时排除了已停用账户 |
| “Ever distilled / quantized its model” | “A pipeline like a real company’s also has a phone copy and a student model” | 起诉书没写 |
| “Approximate unlearning doesn’t work” | “With settings fixed in advance, they still named about six in ten” | 参数没调过 |
| “Compression doesn’t bring memories back” | “Here they had never left” | 仍是开放问题 |
| “Deleting the account does almost nothing” | “It removed most of it — but a third remained” | 实测去掉了 60–75% |
| “This is how Ever would have scored” | “It shows where things break” | 小模型、名人照片 |

---

## 六、Q&A：问题 → 回答 → 翻到哪一页

附录在第 18–35 页，每页右下角有 “APPENDIX · FOR Q&A”。回答格式：**先一句结论，再一个数字，最后翻页指给对方看**。不确定就说“我们的数据只能说明……”。

| 可能被问 | 回答要点 | 谁答 | 翻到 |
|---|---|:-:|---|
| 名人数据集，模型是不是早就认识他们？ | 从 ImageNet 起步，没有预训练人脸模型；遗忘组和其他用户一样；阳性对照里见过的人好认 16–20 个百分点，说明尺子灵 | B | A3 · 第 23 页 |
| 泄露 0.46 是什么意思？为什么两两比较？ | 100 次比较里 73 次删除后的系统更认得；攻击者只能拿分数和“没见过的人”比 | B | A2 · 第 21 页 |
| 90% 区间、界值 0.1 怎么定的？ | 按人重抽样 2,000 次；界值跑之前就冻结在配置里 | B | A2 · 第 21 页 |
| 删账户剩的三分之一，是不是噪声？ | 两个“从没见过”的模型之间只差 0–0.1；三组里两组高于噪声线 | B | A5 · 第 26 页 |
| 本人上传和朋友上传怎么区分？CelebA 里没有上传者 | 是模拟的：每张训练照多一个“上传账户”标签，约 61% 记本人，其余分给两个虚拟朋友，种子固定；账户删除只删本人那部分。随机分配、朋友是虚拟的、60/40 是我们定的；4b 随机漏 40% 得 0.19，和 0.16 差不多 | B | A5b · 第 27 页 |
| 学生模型为什么几乎干净？ | 教它的数据里没有这些人，影响只能经过老师间接传，这条路很弱 | B | A4 · 第 24 页 |
| ResNet-18 和 ResNet-50 比，公平吗？ | 加了 1 片 ResNet-18 对照：换小模型掉 15 个点，切 16 片再掉 18 个点 | B | A6 · 第 28 页 |
| SISA 删得干净吗？ | 按构造是精确的；SISA 的问题不是证明，是价格 | B | A6、A8 |
| M 的五关分别是什么？为什么这么设？ | 每关查一个记忆可能藏的地方、对应一种现实中的人：L1 用户搜名字，L2 隐私攻击者，L3 手机版，L4 继续微调的客户，L5 用户自己埋的暗号；两种捷径各骗过一关，重训五关全过 | B | A7b · 第 31 页 |
| 近似方法是不是参数没调好？ | 可能，参数是事先固定的。正因为如此才需要测试；而且重训只贵不到 2 倍 | B | A7、A8 · 第 30、32 页 |
| 成员推断用的是真正的攻击吗？ | 主结果是简化版；完整 U-LiRA 抽查：NegGrad+ AUC 0.95，重训 0.51（不会误报） | B | A8 · 第 32 页 |
| 暗号被擦掉了，暗号测试是不是没用？ | 有用但不能单独用：暗号贴在要删的照片上，最先被擦掉；身份分散在全部照片里 | B | A8 · 第 32 页 |
| 取最大值是你们自己定义的吧？ | 是，因为攻击者用最弱的地方。实验发现：修好其他部分，整体不变 | A | A9 · 第 33 页 |
| 追踪要多准？ | 漏 1 张测不出，漏 8 张大约回来四成。公司事先不知道自己在门槛哪一边 | A | A10 · 第 34 页 |
| 为什么 FTC 没罚款？ | 当时 FTC Act 下首次欺骗通常不能罚款，Chopra 也批评了这一点 | A | — |
| 删模型是 FTC 首创吗？ | Chopra 称其为 course correction：之前 Google/YouTube、Facebook 的和解都没要求交出算法 | A | 第 4 页 JOLT 截图 |
| Paravision 现在的模型干净吗？ | 公司自述只用公开数据和同意数据训练，FTC 没有独立核实 | A | — |
| 关不掉人脸识别，所有人都这样吗？ | 大部分用户是；德州、伊利诺伊、华盛顿州和欧盟用户有弹窗和开关（起诉书 ¶6） | A | 第 2 页卡片 |
| 你们的局限是什么？ | 每组 20 人、3 组；实验 2 一个种子；实验 3 主结果用简化攻击；不代表 Ever | 任一 | A11 · 第 35 页 |

---

## 七、排练清单

1. 两人各自把自己的页讲成自己的话，数字和关键句不改。
1. 至少完整计时排练 2 次，记下第 8 分钟时讲到哪一页（目标：第 12 页中间）。
1. 在放映模式里点一遍，确认每页点击次数和本文件“点击顺序”一致（第 2 页 4 下、第 3 页 3 下、第 4 页 4 下）。第 4 页第 3 下、第 13 页第 3 下没有台词，接着上一句直接点出。
1. 开场三页练“指高亮”：说到哪句就指截图里那一句。
1. 在投影上看一遍附录和截图，确认字号看得清。
1. 互相用第六部分的问题提问，练“结论 → 数字 → 翻页”。

---

## 八、附录 A5b 说明：本人上传和朋友上传怎么区分

> 对应幻灯片第 27 页（A5b · Who Uploaded Each Photo?）。代码在 `src/mini_ever/data/splits.py` 的 `assign_accounts`，参数在 `configs/celeba_v1.json` 的 `data.accounts`（`self_share` = 0.6，`other_uploaders_per_identity` = 2）和 `data.account_seed` = 2291。

**这个区分是我们人为模拟出来的。** CelebA 本身只有“这张照片是谁”，没有“这张照片是谁上传的”。

### 怎么分的

1. **每张照片多记一个“上传账户”标签**，除了“这是谁”之外。
2. **只有用户池的人才区分本人和朋友。** 公开池 400 人的照片，账户统一记作 `public`。
3. **用户池每个人的训练照这样分配**（以一个有 20 张训练照的人为例）：
   - 照片先随机打乱；
   - 60%（这里是 12 张）标成本人账户 `self:<这个人>`，至少 1 张。四舍五入后，全体平均是 **61%**；
   - 剩下的 8 张轮流分给两个虚拟朋友账户 `other:<这个人>:0` 和 `other:<这个人>:1`，每个约 4 张；
   - 哪张归谁由固定种子决定（`account_seed` = 2291），所以每次跑结果都一样。
4. **注册照和审计照都算本人上传的**，只有训练照才会分给朋友。

### 两种删除就是按这个标签来删的

| 删法 | 删掉哪些训练照 | 用在哪里 |
|---|---|---|
| 人物删除（person） | 这个人的所有训练照，不管谁上传 | 参照模型“从没见过他” |
| 账户删除（account） | 只删 `self:<这个人>` 的那约 61% | 实验 1b：模拟“删本人账户” |

账户删除会漏掉朋友传的约 **39%**，每人约 **8 张**。所以实验 1b 删完账户、再精确重训，仍然剩下约三分之一的记忆（**0.46 → 0.16**）。

### 被问到时要坦白的简化

- **分配是随机的，跟照片内容无关。** 现实中朋友拍的照片往往是合影、角度不同，会和自拍不一样。我们只模拟了“比例”，没有模拟“朋友照片长什么样”。
- **朋友账户是虚拟的。** 每个虚拟朋友只“上传”这一个人的照片，不是真的另一个用户。
- **60/40 是我们定的比例。** 朋友传得越多，账户删除剩下的越多；0.16 只对这个比例成立。

### 为什么说这个简化影响不大

实验 4b 侧面印证了：**随机漏掉 40% 的照片，泄露是 0.19**，和账户删除（漏掉朋友的 39%）的 **0.16** 差不多。两种漏法完全不同，漏掉的量差不多，结果也差不多。说明**关键是漏了多少，而不是漏了哪几张**。

### 一句话英文回答

> “It's simulated. CelebA only tells us who is in a photo, so we give every training photo an uploader label: about sixty percent go to the person's own account, the rest to two virtual friends, with a fixed seed. Account deletion removes only the own-account photos — that's why a third of the memory remained, 0.46 down to 0.16. The split is random and the friends are virtual, but experiment 4b backs it up: randomly missing forty percent gave 0.19. What matters is how much you miss, not which photos.”
