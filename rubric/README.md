# Final Report 要求梳理（AIAA 2290 · EPS in AI）

> 来源：本文件夹中的三份课程文件（文件名保留原拼写）：
>
> | 文件 | 内容 | 页数 |
> | --- | --- | --- |
> | [FinalReport_EvaluationForm.pdf](FinalReport_EvaluationForm.pdf) | 评分表（Rubric），总分 100 | 1 |
> | [FinalRrojectReport_Examle.pdf](FinalRrojectReport_Examle.pdf) | TA 写的范文：*Ethical Implications of Facial Recognition Systems in Public Spaces: Privacy and Security Concerns* | 9 |
> | [FinalRrojectReport_Examle_Revision.pdf](FinalRrojectReport_Examle_Revision.pdf) | 同一篇范文的批注修改版：对 4 处段落逐条指出 Weakness 并给出 Revision | 12 |
> | [Final_Report_Template.zip](Final_Report_Template.zip) → 解压在 [template/](template/) | 课程指定 LaTeX 模板 = **CVPR 2027 官方 author kit**（未改动） | — |
>
> 格式要求以模板为准，排版效果参照范文（见 §2）。评分表抬头写的是 2025 Spring，沿用到本学期。
>
> **第 1 周课件（Week_1_AIAA2290_2026.pdf 第 8、12 页）的补充要求**：
> - Final Report 占总评 **55 分**；**截止 2026-12-20**，每晚交 24 小时扣总分 3%；5 位老师打分，去掉最高和最低取平均。
> - 篇幅“limited to 8 pages, **double-spaced**”——与模板的单倍行距双栏冲突，待问老师。
> - 内容须包含：引言与背景；对相关问题的详细分析与讨论；**案例或例子**；**结论与建议**。
> - 往年拿不到 A 的主要原因：分析不足、缺乏原创思考、**LLM 生成的内容**；大段照搬已有文章；篇幅不足 3 页等。

---

## 1. 评分表（100 分）

### 1.1 Content Quality（60 分）

| 维度 | 分值 | 满档（描述原文） | 次档 | 中档 | 低档 |
| --- | --- | --- | --- | --- | --- |
| **Fundamental Concept Understanding** | 25 | 22–25：Clearly explains key concepts with **well-structured definitions** and **real-world examples** | 17–21：覆盖关键话题，但**缺深度或缺具体例子** | 10–16：提到概念但解释含糊、缺关键细节 | 0–9：几乎不理解 AI ethics / security / privacy 核心概念 |
| **Review and Analyze Existing Research** | 20 | 18–20：**comprehensive** 文献综述，**relevant and up-to-date** 论文，并**批判性分析其方法与结论** | 14–17：有相关工作，但**缺深入比较或批判评估** | 8–13：只罗列相关工作，几乎不讨论 | 0–7：几乎无引用，或引用过时/无关 |
| **Practical Application & Critical Analysis** | 15 | 13–15：把 AI ethics / security / privacy 概念**应用到真实场景**，有**insightful evaluation**和**innovative solutions** | 10–12：有应用和一些分析，但缺深度、原创性或与实际挑战的联系 | 6–9：应用浅、批判思维有限 | 0–5：几乎无应用，分析不清或错误 |

### 1.2 Expression and Format（40 分）

| 维度 | 分值 | 满档 | 次档 | 中档 | 低档 |
| --- | --- | --- | --- | --- | --- |
| **Language Expression** | 15 | 13–15：清晰流畅、易懂 | 10–12：总体好，个别处不流畅 | 6–9：表达不清，影响理解 | 0–5：严重不清 |
| **Format Adherence** | 15 | 13–15：**严格**遵守格式要求，结构良好 | 10–12：基本遵守，有小偏差 | 6–9：明显偏差 | 0–5：不遵守 |
| **References** | 10 | 9–10：参考文献选择恰当，**引用格式正确** | 7–8：总体恰当，格式或选择有小问题 | 4–6：参考不足或格式错误 | 0–3：严重缺乏或格式不当 |

### 1.3 读评分表得出的要点

- **内容占 60%，其中“概念理解”最重（25）**。满档要求同时具备两样东西：结构化的**定义** + **真实世界例子**。只有其一会落到 17–21 档。
- **文献综述要“批判”，不是“罗列”**。满档关键词是 *critically analyzing methodologies and findings*；只列举 → 8–13 档；有列举但没比较 → 14–17 档。文献还要 **up-to-date**。
- **应用与分析要有“方案”**。满档关键词是 *innovative solutions*；只指出问题、不给对策，最多 10–12 档。
- 评分表通篇围绕 **AI ethics, security and privacy** 三个概念出现（概念理解低档、应用分析满档都点名），报告要明确落在这三者上。
- 格式 + 引用共 25 分，几乎是“照着做就能拿”的分，不应丢。

---

## 2. 格式要求（模板 + 范文）

### 2.0 模板（[template/](template/)）

模板就是 CVPR 2027 官方 LaTeX author kit，原样未改。范文正是用它排出来的。评分表中 “Strictly follows format requirements” 指的就是遵守这份模板的规定。

**文件结构**

| 文件 | 作用 | 写报告时 |
| --- | --- | --- |
| `main.tex` | 主文件：选择模式、标题、作者，依次 `\input` 各节 | 改标题/作者/模式，替换各节的 `\input` |
| `sec/0_abstract.tex` | 摘要 | 改写 |
| `sec/1_intro.tex`、`sec/2_formatting.tex`、`sec/3_finalcopy.tex` | 模板自带的**格式说明正文**（不是报告内容） | 读完后删除或替换为自己的章节 |
| `sec/X_suppl.tex` | 附录/补充材料（`\maketitlesupplementary` 会另起页、重印标题） | 需要附录时使用 |
| `main.bib` | BibTeX 文献库 | 换成自己的条目 |
| `preamble.tex` | 额外宏包；预置 `\TODO{}` 红字批注 | 提交前取消注释 “disable” 两行，让 TODO 不显示 |
| `cvpr.sty`、`ieeenat_fullname.bst` | 样式与引用格式 | **不要改** |
| `rebuttal.tex` | 会议 rebuttal 模板 | 本课程用不到 |

**必须改的一处：模式开关**（`main.tex` 第 6–8 行）

模板默认 `\usepackage[review]{cvpr}`，会产生**匿名作者（“Anonymous CVPR submission”）、左右行号标尺、页眉 “CONFIDENTIAL REVIEW COPY”**。范文没有这些，且有作者信息和页码，对应的是：

```latex
\usepackage[pagenumbers]{cvpr}   % 显示作者 + 页码，无行号
```

同时把 `\def\confName{CVPR}`、`\def\confYear{2027}` 留着即可（只在 review 模式的页眉里出现），并删除 `sec/` 中三份示例正文。已在本机用 `pdflatex → bibtex → pdflatex ×2` 试编译通过（[pagenumbers] 模式，0 错误）。

**模板中写明的硬性规定**（摘自 `sec/1_intro.tex`、`sec/2_formatting.tex`）

| 项目 | 规定 |
| --- | --- |
| 语言 | 英文 |
| 篇幅 | 正文**不超过 8 页**，参考文献不计页数、不限长度；超长会被拒 |
| 版面 | 双栏，10pt Times，单倍行距，两端对齐；不得改页边距 |
| 标题 | 14pt 加粗；实词首字母大写，冠词/连词/介词小写 |
| 摘要 | 斜体、两端对齐，置于左栏顶部 |
| 标题层级 | 一级 `1. Introduction`（12pt 加粗）、二级 `1.1. ...`（11pt 加粗）；只有首词首字母大写；**不鼓励三级标题** |
| 公式 | **所有**行间公式都编号 |
| 图表 | 9pt 题注；**表题在表上方，图题在图下方**；用 `\centering`，不用 `center` 环境；图中字号与正文相当，打印可读 |
| 交叉引用 | 用 `\cref{}`（句首用 `\Cref{}`）引用图、表、公式、章节 |
| 引用 | 方括号数字；同处多篇按编号顺序；`ieeenat_fullname` 样式自动按作者排序并附回链页码 |
| 缩写 | 用宏 `\eg`、`\ie`、`\etal`；`\etal` 仅用于三位及以上作者 |
| 脚注 | 尽量不用 |
| 颜色 | 不要只靠红/绿区分曲线，需加线型或标记 |

> 已与课程确认：**参考文献和附录都不计入 8 页**。附录接在参考文献之后（同范文 A–D 的做法），正文 ≤ 8 页即可。
>
> 本课程 Final Report **每人单独撰写**（两人在 Mini-Ever 同一大主题下各选方向，见 [directions.md](directions.md)）。

### 2.1 版式（范文实际效果）

| 项目 | 范文做法 |
| --- | --- |
| 模板 | CVPR LaTeX（双栏，Letter，Times），`[pagenumbers]` 模式 |
| 标题 | 居中加粗，可用“主标题: 副标题”形式 |
| 作者块 | 姓名 / 所属（AI Thrust）/ 学校（HKUST(GZ)）/ 邮箱（`@connect.hkust-gz.edu.cn`），居中 |
| 摘要 | 单段，约 200–250 词，斜体，位于左栏首 |
| 章节 | `1. Introduction`、`2.1 ...` 两级编号 |
| 图表 | 图注在图下 `Figure 1. ...`，表注在表下 `Table 1. ...`；跨双栏的大图/大表放页顶；**正文必须引用**（“As shown in Table 1”） |
| 引用 | 数字方括号 `[3, 10, 12]`；参考文献按第一作者姓氏字母排序，编号连续 |
| 篇幅 | 正文 + 参考文献 8 页，附录另起（范文附录 1 页） |
| 附录 | 参考文献之后，用字母编号 `A. B. C. D.`（术语表、技术细节、补充案例数据、伦理要点清单） |

> 范文中的表格把表题放在了表**下方**（“Table 1.” 在表下），与模板规定（表题在上）不符，不要照学。

### 2.2 章节结构（范文骨架）

| 节 | 范文内容 | 对应评分维度 |
| --- | --- | --- |
| Abstract | 背景 → 争议双方 → 本文做什么 → 关注哪些具体问题 → 结论 | 全部（第一印象） |
| 1. Introduction | 技术背景与用途 → 好处 → 隐私风险 → 安全风险 → 社会影响 → 本文结构 → 贡献 | Concept Understanding |
| 2. Privacy Concerns | 同意与透明 / 大规模监控 / 数据滥用与再识别 | Concept Understanding |
| 3. Security Risks | 误识别 / 攻击与伪造 / 数据保护不足 | Concept Understanding |
| 4. Ethical Frameworks | 功利主义 vs 义务论 / 公平与偏见 / 问责与透明 | Concept Understanding + Critical Analysis |
| 5. Case Studies | 美国机场与执法 / Amazon Rekognition / 英国警方 / 零售；**Table 1 汇总** | Practical Application |
| 6. Regulatory & Policy | GDPR / 美国州与城市立法 / 英国；**Figure 1 系统泄露点图** | Existing Research + Practical Application |
| 7. Solutions & Recommendations | 每条按 **Recommendation → Rationale** 写 | Practical Application（innovative solutions） |
| 8. Conclusion | 一段收束 | — |
| References | 12 篇 | References |
| Appendix A–D | 术语表 / 技术细节 / 补充案例 / 伦理要点 | Concept Understanding（加分材料） |

---

## 3. Revision 版揭示的扣分点（最重要）

Revision 版的标注方式：**黑色加粗** = 被点评的原段落；**红色 Weakness** = 问题，每条都在括号里写明对应评分维度；**蓝色 Revision** = 改写示范，末尾有一句话说明改了什么。共批注 4 处：

### 3.1 Abstract（4 条）

| Weakness | 对应维度 | 改法 |
| --- | --- | --- |
| 只提概念，缺具体真实例子 | Concept Understanding | 加入不同行业/案例的具体例子 |
| 未引用任何已有文献或研究结论 | Existing Research | 在摘要里简要点出关键研究或发现，表明立足于已有工作 |
| 只列担忧，没有方案 | Practical Application | 提出针对误报、种族偏见等问题的实际对策 |
| 讨论复杂议题时部分句子不流畅 | Language Expression | 拆分重组长句 |

> 值得注意：TA 认为**摘要也应该含例子、文献依据和方案**，不只是概述。

### 3.2 Introduction 最后一段（同样 4 条）

TA 把摘要的 4 条批评原样套用到 Introduction 的“本文结构”段，并给出相同的改写。含义：**Introduction 末尾的路线图段也要交代具体问题与解决思路，不能只是“先讲 A、再讲 B”。**

### 3.3 §3.2 Hacking & Spoofing（3 条）

| Weakness | 对应维度 | Revision 怎么改 |
| --- | --- | --- |
| 没有真实攻击事件或案例 | Existing Research + Practical Application | 加入具体事件（范文例：2018 年用高分辨率照片绕过机场人脸识别） |
| 只说 “spoofing”，没讲**攻击怎么实现** | Concept Understanding | 说明技术手段：3D 打印、deepfake |
| 只指出漏洞，没给对策 | Practical Application | 提出 multi-factor authentication、**liveness detection** 等防御 |

### 3.4 §6.2 美国立法（4 条）

| Weakness | 对应维度 | Revision 怎么改 |
| --- | --- | --- |
| 列了地方禁令，但没讲**实施效果与真实影响** | Existing Research + Practical Application | 讨论执行问题（如 CCPA 对跨州系统的执行难题）、地方禁令引发的安全 vs 自由争论 |
| 只说“没有联邦法”，未讨论联邦提案 | Existing Research | 点名具体法案（*Facial Recognition and Biometric Technology Moratorium Act*）及其未通过的状态 |
| 承认法规不统一，但不分析**后果** | Practical Application | 分析不一致对企业合规、个人权利、执法机构的影响 |
| 伦理问题与具体法规之间没有连上 | Concept Understanding | 把隐私、偏见、问责逐一对应到具体法条 |

### 3.5 归纳：TA 反复要求的四件事

1. **每个概念配一个真实例子**（事件、年份、机构、数字）。
2. **每个问题追问“机制”**：攻击/失效是怎么发生的，而不只是“存在风险”。
3. **每个问题给出对策**，最好是具体技术或制度措施。
4. **每个现象评估“影响”**：对谁、造成什么后果，而不是停在描述。

---

## 4. 范文自身还存在的问题（不要照抄）

范文是示范性的 TA 文本，Revision 只批注了 4 处，下面这些问题它没有指出，但按评分表会扣分：

| 问题 | 位置 | 影响维度 |
| --- | --- | --- |
| 章节编号错乱：“6.4 The United Kingdom” 混入第 5 节正文，且未成为独立标题 | p.5 | Format |
| 小节标题出现乱码 “GDPR) { European Union”（LaTeX 破折号转义错误） | §6.1 | Format |
| “penalties ... can reach up to 4” —— `%` 未转义导致后半句丢失 | §6.1 | Format / Language |
| §6.3 写“as shown in Figure 1”，但 Figure 1 是 CCTV 泄露点示意，与英国禁令无关 | §6.3 | Format / Concept |
| 大量具体事实**无引用**：ACLU 测试 28 名议员误匹配、2020 GAO 报告、2020 英国高等法院判决、Rekognition 暂停销售、San Francisco 禁令等 | §5, §6 | References / Existing Research |
| 引用堆在节首或节尾（“[1, 9, 11]”），没有和具体论断对应 | §5, §6, §7 | References |
| 参考文献多为技术综述（1986、2003、2006 年），伦理/法律类一手来源（法规原文、判决、GAO 报告）缺失 | References | Existing Research（up-to-date） |
| “Studies have shown...” 多次出现但不给出处（如 NIST FRVT 人口统计差异研究） | §3.1, §5.1, §7.2 | Existing Research |
| 附录 C 引入了正文从未讨论的案例（中国社会信用体系） | Appendix C | Format / 结构 |
| “2020 年英国推出 National AI Strategy” —— 实际发布于 2021 年 9 月 | §6.3 | Concept（事实准确性） |

---

## 5. 写作自查清单

**内容**
- [ ] 每个核心概念（如 traceability、machine unlearning、membership inference 等）都有**正式定义**，并配一个**真实例子**
- [ ] 讲清楚每个风险/攻击的**技术机制**，不只是名称
- [ ] 文献综述按主题组织，对每类方法写出**方法 → 结论 → 局限/对比**，不是逐篇罗列
- [ ] 引用中有近 2–3 年的论文
- [ ] 至少有一个完整的真实案例分析（事件、机构、时间、后果、出处）
- [ ] 每个问题都配**具体对策**，并说明理由（Recommendation → Rationale）
- [ ] 分析中写出**影响对象和后果**（个人 / 企业 / 监管方）
- [ ] 摘要和 Introduction 末段也包含：例子、文献依据、方案

**格式**
- [ ] 使用 [template/](template/) 中的 CVPR 模板，`main.tex` 改为 `\usepackage[pagenumbers]{cvpr}`，不改 `cvpr.sty` 和页边距
- [ ] 删除模板自带的 `sec/1_intro.tex` 等示例正文；`preamble.tex` 中关闭 `\TODO` 显示
- [ ] 表题在表上方、图题在图下方；行间公式全部编号；用 `\cref` 交叉引用
- [ ] 两级编号章节，编号连续、无错位
- [ ] 每个图、表都有编号图注，正文中都有引用，且引用内容与图表一致
- [ ] 编译后检查 `%`、`—`、`&` 等特殊字符没有丢失或变成乱码
- [ ] 正文约 8 页；附录放在参考文献之后，用 A/B/C 编号，且附录内容在正文中有提及

**引用**
- [ ] 每个具体事实（数字、事件、判决、法规）**就地**引用
- [ ] 参考文献格式统一（作者、标题、期刊/会议、卷期、页码、年份），用 BibTeX 生成
- [ ] 法规、判决、政府报告等一手来源纳入参考文献

**语言**
- [ ] 复杂议题处避免长句堆叠；通读一遍去掉含糊表述（“studies have shown” 必须带出处）

---

## 6. 对 Mini-Ever 报告的直接启示

范文主题（人脸识别的隐私与安全）与本项目高度相关，可借用其结构，但本项目的优势在于**有自己的实验**，这正好补上范文最弱的两项：

| 评分维度 | 范文的弱点 | Mini-Ever 可以怎么做 |
| --- | --- | --- |
| Concept Understanding | 概念只有描述 | 给 T / D / M 三个环节写正式定义；以 Everalbum（FTC 案）作贯穿全文的真实例子（见 [docs/everalbum_paravision.md](../docs/everalbum_paravision.md)） |
| Existing Research | 只列综述，不分析方法 | 按 machine unlearning（SISA 等）、遗忘验证（MIA 等）、数据溯源分类综述，写出各类方法的假设与局限，再说明本项目实验针对哪一个局限 |
| Practical Application | 方案停在“应透明、应审计” | 用实验 1–4 的结果支撑具体建议（如 SISA 分片的成本—效用、为什么单一测试不足以支持遗忘声明、追踪遗漏率的影响） |
| References | 事实无出处 | 案例事实引用 FTC 起诉书与命令条款编号；参考文献统一到 [docs/references.md](../docs/references.md) 并转成 BibTeX |
