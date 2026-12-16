# Machine Unlearning：文献与现实案例清单（不限于 Mini-Ever）

> 整理于 2026-12-01，用于两人各自的 Final Report。配合 [directions.md](directions.md) 使用。
>
> **核验程度**：下面每一条都**经过一次网络检索**，标题、作者、会议和核心结论来自论文摘要页（arXiv / 会议官网）或机构原始页面（FTC、DOJ、EDPB、DPC、noyb 等）。**没有逐篇读全文**。写进报告前，至少要打开原文确认你引用的那句话。标 ⚠️ 的条目在检索中发现了疑点，需要额外核对。
>
> 项目已有的文献（Guo、Bourtoule、Kurmanji、Hayes、Carlini 2022 LiRA、Sommer Athena、Zhang 量化、Hu 重学等）见 [docs/references.md](../docs/references.md)，这里不重复列出。

---

## 一、学术文献

### 1. 奠基与综述（写 Background 时用）

| 文献 | 一句话 | 链接 |
| --- | --- | --- |
| Cao & Yang (2015). *Towards Making Systems Forget with Machine Unlearning*. IEEE S&P, pp. 463–480 | 首次提出 “machine unlearning”；把学习算法改写成求和形式，遗忘时只更新少数求和项；同时提出了**数据血缘（lineage）**的概念 | [PDF](https://www.ieee-security.org/TC/SP2015/papers-archived/6949a463.pdf) |
| Ginart, Guan, Valiant & Zou (2019). *Making AI Forget You: Data Deletion in Machine Learning* | 早期研究“高效删除”的工作（k-means 场景）。⚠️ 检索只确认了题目和作者，会议（NeurIPS 2019）待核 | — |
| Nguyen et al. (2022). *A Survey of Machine Unlearning*. arXiv:2209.02299 | 常被引用的通用综述 | ⚠️ 本次未检索，凭记忆列出，需核对 |
| Li et al. (2024). *Machine Unlearning: Taxonomy, Metrics, Applications, Challenges, and Prospects*. arXiv:2403.08254 | 覆盖集中式与分布式遗忘、验证指标和攻击的细分类 | [arXiv](https://arxiv.org/abs/2403.08254) |
| Wang et al. (2024). *Machine Unlearning: A Comprehensive Survey*. arXiv:2405.07406 | 四大块：集中式、联邦、验证、隐私与安全 | [arXiv](https://arxiv.org/abs/2405.07406) |
| Liu, Yao, Jia et al. (2025). *Rethinking Machine Unlearning for Large Language Models*. Nature Machine Intelligence 7(2): 181–194 | LLM 遗忘的范围、数据与模型的关系、怎么评估；指出遗忘范式本身需要更新 | [arXiv](https://arxiv.org/abs/2402.08787) |
| *A Survey of Machine Unlearning in Large Language Models* (2025). arXiv:2503.01854 | LLM 遗忘方法分类：表示工程、先定位再遗忘、辅助模型、输入/输出端方法 | [arXiv](https://arxiv.org/abs/2503.01854) |

### 2. 方法

| 文献 | 一句话 | 链接 |
| --- | --- | --- |
| Golatkar, Achille & Soatto (2020). *Eternal Sunshine of the Spotless Net*. CVPR | 基于 Fisher 信息的选择性遗忘。⚠️ 本次检索没有返回这篇，需核对 | — |
| Liu et al. (2021). *FedEraser* . arXiv:2012.13891 | 第一个联邦遗忘方法：用服务器存储的历史客户端更新重建模型，约比重训快 4 倍；只能删一个客户端的全部贡献 | [arXiv](https://arxiv.org/abs/2012.13891) |
| Eldan & Russinovich (2023). *Who's Harry Potter? Approximate Unlearning in LLMs*. arXiv:2310.02238 | 用约 1 GPU 小时微调，让 Llama-2-7B “忘掉”哈利·波特 | [arXiv](https://arxiv.org/abs/2310.02238) |
| Zhang, Lin, Bai & Mei (2024). *Negative Preference Optimization: From Catastrophic Collapse to Effective Unlearning*. arXiv:2404.05868 | 梯度上升类方法容易让模型崩溃；NPO 让崩溃速度指数级变慢 | [arXiv](https://arxiv.org/abs/2404.05868) |
| Li et al. (2024). *The WMDP Benchmark* (含 RMU 方法). ICML | 3,668 道生物、网络、化学安全题；提出 RMU 遗忘危险知识。⚠️ 检索没有返回原文页，以上数据来自引用它的论文 | — |
| Gandikota, Materzyńska, Fiotto-Kaufman & Bau (2023). *Erasing Concepts from Diffusion Models* (ESD)。⚠️ 会议（ICCV 2023）凭记忆，待核 | 只用一句文本描述，就能把一个概念（如裸露、某画家风格）从 Stable Diffusion 里微调掉 | [arXiv](https://arxiv.org/abs/2303.07345) |

### 3. 基准与评估

| 文献 | 一句话 | 链接 |
| --- | --- | --- |
| Maini et al. (2024). *TOFU: A Task of Fictitious Unlearning for LLMs*. arXiv:2401.06121 | 200 个虚构作者、每人 20 个问答，先学进去再遗忘；主指标 Truth Ratio | [arXiv](https://arxiv.org/abs/2401.06121) |
| Shi et al. (2024). *MUSE: Machine Unlearning Six-Way Evaluation for Language Models*. arXiv:2407.06460 | 遗忘书籍（哈利·波特）和新闻；从逐字复现、知识问答、成员推断等六个维度评估 | [arXiv](https://arxiv.org/abs/2407.06460) |
| Triantafillou et al. (2024). *Are we making progress in unlearning? Findings from the first NeurIPS unlearning competition*. arXiv:2406.09073 | Google 主办的 NeurIPS 2023 遗忘竞赛：**人脸年龄预测**模型，用受 LiRA 启发的方法评估遗忘；1,338 人参赛 | [arXiv](https://arxiv.org/abs/2406.09073) · [Google 公告](https://research.google/blog/announcing-the-first-machine-unlearning-challenge/) |
| OpenUnlearning (2025). arXiv:2506.12618 | 统一框架：13 种算法、16 种评估、3 个基准；指出 TOFU 复用训练问题，可能高估效果 | [arXiv](https://arxiv.org/abs/2506.12618) |
| Lu, Gandikota, Bau et al. (2025). *When Are Concepts Erased From Diffusion Models?* NeurIPS | 区分“引导式回避”和“破坏式移除”，用一组探针检查概念是否真的被删掉 | [NeurIPS](https://papers.nips.cc/paper_files/paper/2025/hash/15bbe6ddfc88d8e7f59c8f7d4e2541f5-Abstract-Conference.html) |

### 4. “看起来忘了，其实没忘”：攻击与恢复

这一组是**批判性综述**的核心材料，和 Mini-Ever 实验 3 的结论同一个方向。

| 文献 | 一句话 | 链接 |
| --- | --- | --- |
| *The Boy Who Survived* (2024). arXiv:2403.12082 | 复查 WHP 模型：十几次测试后，模型多次提到或接近说出 Harry Potter | [arXiv](https://arxiv.org/abs/2403.12082) |
| Lynch et al. (2024). *Eight Methods to Evaluate Robust Unlearning in LLMs*. arXiv:2402.16835 | 红队测试 WHP：遗忘有一定泛化，但能稳定抽取出高于基线的知识 | [arXiv](https://arxiv.org/abs/2402.16835) |
| Łucki, Wei, Huang, Henderson, Tramèr & Rando (2024/25). *An Adversarial Perspective on Machine Unlearning for AI Safety*. TMLR | 用 **10 个无关样本微调**或去掉激活空间中的几个方向，就能恢复 RMU 遗忘掉的大部分危险能力；结论：现有方法多是**遮蔽**而非**删除** | [arXiv](https://arxiv.org/abs/2409.18025) |
| Zhang, Jia et al. (2024). *To Generate or Not? Safety-Driven Unlearned Diffusion Models Are Still Easy to Generate Unsafe Images* (UnlearnDiffAtk)。⚠️ 会议（ECCV 2024）凭记忆，待核 | 对 ESD 等遗忘过的扩散模型做对抗提示攻击，仍能生成被“删掉”的内容 | [arXiv](https://arxiv.org/abs/2310.11868) |
| Pawelczyk, Di, Lu, Kamath, Sekhari & Neel (2025). *Machine Unlearning Fails to Remove Data Poisoning Attacks*. ICLR | 8 种近似遗忘方法在图像和 LLM 上都**删不掉投毒的影响**；“还没准备好投入使用”，相比重训优势有限 | [arXiv](https://arxiv.org/abs/2406.17216) |
| Thudi, Jia, Shumailov & Papernot (2022). *On the Necessity of Auditable Algorithmic Definitions for Machine Unlearning*. USENIX Security, pp. 4007–4022 | **“伪造”（forging）**：不同数据集可以训练出同一个模型，所以**只看权重无法证明遗忘**；遗忘只能在**算法层面**定义和审计 | [USENIX](https://www.usenix.org/conference/usenixsecurity22/presentation/thudi) |

### 5. 遗忘本身带来的新风险（安全 / 隐私角度）

很适合用来写“批判性分析”：遗忘不只是“删得不干净”，还会**制造新问题**。

| 文献 | 一句话 | 链接 |
| --- | --- | --- |
| Chen, Zhang, Wang, Backes, Humbert & Zhang (2021). *When Machine Unlearning Jeopardizes Privacy*. CCS, pp. 896–911 | 比较遗忘**前后**两个模型的输出，可以推断出“被删的是谁”；对泛化好的模型，这个攻击比传统成员推断还强 | [arXiv](https://arxiv.org/abs/2005.02205) |
| Carlini, Jagielski, Zhang, Papernot, Terzis & Tramèr (2022). *The Privacy Onion Effect: Memorization is Relative*. NeurIPS | 删掉最容易被攻击的一层样本后，**下一层原本安全的样本会暴露**；遗忘可能伤害**其他用户**的隐私 | [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2022/hash/564b5f8289ba846ebc498417e834c253-Abstract.html) |
| Carlini et al. (2023). *Extracting Training Data from Diffusion Models*. USENIX Security, pp. 5253–5270 | 从 Stable Diffusion、Imagen 中提取出上千张训练图，**包括个人照片** —— 说明“需要被遗忘的东西”确实在模型里 | [arXiv](https://arxiv.org/abs/2301.13188) |

### 6. 立场论文：遗忘能不能解决法律和政策问题

| 文献 | 一句话 | 链接 |
| --- | --- | --- |
| Cooper, Choquette-Choo, Bogen, …, Lee et al. (2024/25). *Machine Unlearning Doesn't Do What You Think: Lessons for Generative AI Policy and Research*. NeurIPS 2025 (Position) | 遗忘技术与政策目标之间有系统性错配：从参数里删掉信息，**不能保证输出里不出现**；隐私、版权、安全三个领域都如此 | [arXiv](https://arxiv.org/abs/2412.06966) |
| Shumailov et al. (2024). *UnUnlearning: Unlearning is not sufficient for content regulation in advanced generative AI*. arXiv:2407.00106 | 即使**精确**遗忘，被删的知识也能通过上下文提示“回来”；内容管控最终仍需要过滤 | [arXiv](https://arxiv.org/abs/2407.00106) |
| Peng, Mathur & Narayanan (2021). *Mitigating Dataset Harms Requires Stewardship: Lessons from 1000 Papers*. NeurIPS Datasets & Benchmarks. arXiv:2108.02922 | 数据集下架后，派生数据集和预训练模型仍在流通（以 MS-Celeb-1M 为例）；**下架 ≠ 消失** | [arXiv](https://arxiv.org/abs/2108.02922) |

---

## 二、现实案例

### 1. 监管机构下令“删模型”（algorithmic disgorgement）

| 年份 | 案例 | 发生了什么 | 与遗忘的关系 | 来源 |
| --- | --- | --- | --- | --- |
| 2019 | **FTC v. Cambridge Analytica** | 最终命令（5:0 通过）要求删除通过 GSRApp 收集的 Facebook 数据，以及由此得到的**算法和输出** | 第一个把“删数据”扩展到“删派生物”的 FTC 命令；但公司 2018 年已破产，执行效果存疑 | [FTC 最终命令 PDF](https://www.ftc.gov/system/files/documents/cases/d09389_comm_final_orderpublic.pdf) |
| 2021 | **FTC v. Everalbum** | 删照片、人脸特征、模型与算法 | 项目已有案例，见 [docs/everalbum_paravision.md](../docs/everalbum_paravision.md) | — |
| 2022 | **FTC/DOJ v. WW International & Kurbo** | 非法收集 13 岁以下儿童数据；罚款 150 万美元，删除数据，并销毁“全部或部分使用儿童数据开发的模型或算法” | 第一个 COPPA 框架下的算法删除令 | [FTC 新闻稿](https://www.ftc.gov/news-events/news/press-releases/2022/03/ftc-takes-action-against-company-formerly-known-weight-watchers-illegally-collecting-kids-sensitive) · [DOJ](https://www.justice.gov/opa/pr/weight-management-companies-kurbo-inc-and-ww-international-inc-agree-15-million-civil-penalty) |
| 2023 | **FTC/DOJ v. Amazon (Alexa)** | 默认无限期保留儿童语音；家长要求删除后**没有删干净**；民事罚款 2,500 万美元；要求删除数据，并禁止用这些数据训练算法 | “删除请求没被兑现”，且被保留的数据正是训练语音模型的素材 | [DOJ 新闻稿](https://www.justice.gov/opa/pr/amazon-agrees-injunctive-relief-and-25-million-civil-penalty-alleged-violations-childrens) · [FTC 博客](https://www.ftc.gov/business-guidance/blog/2023/05/out-mouths-babes-ftc-says-amazon-kept-kids-alexa-voice-data-forever-even-after-parents-ordered) |
| 2023 | **FTC v. Ring** | 员工和承包商可随意查看用户视频，并未经同意用视频训练算法；580 万美元退款；删除由这些视频得到的数据、**模型和算法**（报道称包括 2018 年前的人脸特征） | 和 Everalbum 一样同时涉及视频、人脸特征和模型 | [FTC](https://www.ftc.gov/node/81095) · [EPIC](https://epic.org/ftc-finds-amazon-ring-cameras-egregious-violations-of-users-privacy-requires-data-deletion/) |
| 2023 | **FTC v. Rite Aid** | 门店人脸识别大量误报（把顾客错标成小偷），且对有色人种影响更大；5 年内禁止使用人脸识别；删除 2012–2020 年收集的图像，以及由此构建的数据、模型、算法，并**要求第三方也删** | 第一次以“不公平”条款处理带歧视后果的 AI；“通知第三方删除”对应 T 环的追踪问题。⚠️ 公司当时处于破产程序，命令需破产法院批准，最终状态待核 | [FTC 新闻稿（ACLU 存档）](https://data.aclum.org/storage/2025/01/FTC_www_ftc_gov_news-events_news_press-releases_2023_12_rite-aid-banned-using-ai-facial-recognition-after-ftc-says-retailer-deployed-technology-without.pdf) · [EPIC](https://epic.org/ftcs-strong-rite-aid-enforcement-order-is-a-warning-to-companies-using-biometric-ai-systems/) |

> 另有 Edmodo（2023）也被律所列为算法删除令案例，本次未单独检索。

### 2. 欧洲数据保护机构与生成式 AI

| 年份 | 案例 | 发生了什么 | 与遗忘的关系 | 来源 |
| --- | --- | --- | --- | --- |
| 2022–2024 | **Clearview AI** | 抓取网上人脸建库。法国、意大利、希腊各罚 2,000 万欧元（2022）；荷兰罚 3,050 万欧元（2024），另设最高 510 万欧元的违令罚款；英国 ICO 罚 750 万英镑并要求删除英国数据，但 2023 年被裁判所推翻、ICO 表示上诉 | 公司不承认欧盟管辖、不配合，罚款基本收不上来：**删除令的执行问题** | [荷兰 DPA（经 EDPB）](https://www.edpb.europa.eu/news/dutch-supervisory-authority-imposes-a-fine-on-clearview-because-of-illegal-data-collection-for_hr) · [TechCrunch](https://techcrunch.com/2024/09/03/clearview-ai-hit-with-its-largest-gdpr-fine-yet-as-dutch-regulator-considers-holding-execs-personally-liable) |
| 2024 | **意大利 Garante 罚 OpenAI 1,500 万欧元** | 无充分法律依据就用个人数据训练 ChatGPT、透明度不足、未按规定报告 2023 年 3 月的数据泄露；另需做 6 个月的公众宣传 | 首个针对生成式 AI 的 GDPR 罚款。⚠️ 检索中有一份 2026 年的文件提到法院接受了 OpenAI 的异议，结果待核 | [Garante 决定](https://www.garanteprivacy.it/home/docweb/-/docweb-display/print/10085432) · [Euronews](https://www.euronews.com/2024/12/20/italys-privacy-watchdog-fines-openai-15-million-after-probe-into-chatgpt-data-collection) |
| 2024–2025 | **noyb 诉 OpenAI（“幻觉”投诉）** | 2024 年第一起：ChatGPT 给出错误的生日，OpenAI 表示无法更正，只能在部分提示下屏蔽；2025 年 3 月第二起：ChatGPT 编造一名挪威男子“杀害自己孩子”。noyb 要求删除错误输出并**微调模型**消除错误 | **LLM 能否履行更正权和删除权**的标志性案例；OpenAI 的回应（只能屏蔽输出）正是“输出过滤 ≠ 遗忘” | [noyb](https://noyb.eu/node/1532) · [投诉书 PDF](https://noyb.eu/sites/default/files/2025-03/OpenAI_complaint_redacted.pdf) |
| 2024 | **EDPB Opinion 28/2024** | 欧盟数据保护委员会：用个人数据训练的模型**不一定是匿名的**，要逐案判断，门槛很高；也讨论了训练阶段违法处理对后续模型使用的影响 | 回答“模型参数本身是不是个人数据”——决定了删除权能不能延伸到模型 | [意见原文 PDF](https://edpb.europa.eu/system/files/2024-12/edpb_opinion_202428_ai-models_en.pdf) |
| 2024–2025 | **Meta 在欧盟用公开帖子训练 AI** | 2024 年 6 月应爱尔兰 DPC 要求暂停；2025 年 5 月更新反对表单和告知后恢复（27 日开始训练），私密帖子不在范围内 | “训练前反对”（opt-out）是预防性方案，和“训练后遗忘”互补 | [DPC 声明](https://www.dataprotection.ie/news-media/latest-news/dpc-statement-meta-ai) · [TechCrunch](https://techcrunch.com/2024/06/14/meta-pauses-plans-to-train-ai-using-european-users-data-bowing-to-regulatory-pressure) |

### 3. 数据集下架之后：派生物还在

| 年份 | 案例 | 发生了什么 | 与遗忘的关系 | 来源 |
| --- | --- | --- | --- | --- |
| 2019 | **微软下架 MS-Celeb-1M** | 约 10 万名人、1,000 万张照片的人脸数据集被下架，官方说法是“研究挑战已结束”；之后派生数据集和预训练模型仍被大量使用（2020 年抽样中被用了 54 次），许可证限制也常被丢掉 | 与人脸场景最接近的现实例子：**原始数据删了，训练出的模型还在流通** | [Vice](https://www.vice.com/en/article/microsoft-deleted-a-facial-recognition-database-but-its-not-dead/) · Peng et al. 2021 |
| 2023–2024 | **LAION-5B 与 CSAM** | 斯坦福互联网观察站发现数据集里有疑似儿童性虐待内容的链接（报道中的数字从 1,008 到 3,000 多不等）；LAION 下架数据集，2024 年 8 月发布清理后的 Re-LAION-5B（移除 2,236 个链接）；斯坦福建议停止分发基于 SD 1.5 的无安全措施模型，Runway 随后从 Hugging Face 撤下 SD 1.5（原因未经 Runway 证实） | **数据集可以清理，已训练的模型怎么办？**——只能下架或重训，没有可用的遗忘方案 | [404 Media](https://www.404media.co/laion-datasets-removed-stanford-csam-child-abuse/) · [TechCrunch](https://www.techcrunch.com/2024/08/30/the-org-behind-the-data-set-used-to-train-stable-diffusion-claims-it-has-removed-csam) |
| 2022–2023 | **Stable Diffusion 3 的艺术家 opt-out** | Stability AI 承诺在训练 SD3 前尊重通过 Spawning “Have I Been Trained” 提交的退出请求；报道称约 8,000 万件作品退出（多来自合作平台，网站本身约 4 万件） | 训练前退出的现实做法；批评者认为把负担推给了艺术家，也不符合 GDPR 对“同意”的定义 | [VentureBeat](https://venturebeat.com/ai/stability-ai-to-honor-artist-opt-out-requests-for-stable-diffusion-3) · [AI Snake Oil](https://www.aisnakeoil.com/p/artists-can-now-opt-out-of-generative) |

### 4. 删除与其他法律义务的冲突

| 年份 | 案例 | 发生了什么 | 与遗忘的关系 | 来源 |
| --- | --- | --- | --- | --- |
| 2025 | **NYT 诉 OpenAI：保留已删除聊天记录的命令** | 2025 年 5 月 13 日，法官要求 OpenAI 保存原本应被删除的全部输出日志（包括用户已删除的对话），作为版权诉讼证据；OpenAI 认为违背隐私承诺；后来该义务被部分解除（报道称 9 月 26 日后不再需要保留，但已保存的和被点名账户的除外） | **删除权 vs 证据保全**：用户“删除”的东西被法院要求留下。⚠️ 解除日期只有一家报道，需查案卷 No. 1:23-cv-11195 (S.D.N.Y.) | [Simon Willison 整理](https://simonwillison.net/2025/Jun/5/openai-court-order) · [Engadget](https://www.engadget.com/ai/openai-appeals-court-order-forcing-it-to-preserve-all-chatgpt-data-120032364.html) |

### 5. “遗忘”在现实中被实现成“遮住不说”或“埋标记检查”（2026-12-10 补充）

| 年份 | 案例 | 发生了什么 | 与遗忘的关系 | 来源 |
| --- | --- | --- | --- | --- |
| 2014 | **Google Spain 案（欧盟法院 C-131/12）** | “被遗忘权”的起点。法院要求搜索引擎在按姓名搜索的结果中**删除链接**，原网页（La Vanguardia 报纸）仍然在线 | “被遗忘”从一开始就被实现为**不显示**，而不是删除源头 | [EUR-Lex 摘要](https://eur-lex.europa.eu/EN/legal-content/summary/right-to-be-forgotten-on-the-internet.html) · [FRA](https://fra.europa.eu/mt/caselaw-reference/cjeu-c-13112-judgment) |
| 2024 | **ChatGPT 说不出 “David Mayer”** | 2024 年 12 月用户发现 ChatGPT 遇到这个名字就报错中断；Brian Hood、Jonathan Turley、Jonathan Zittrain 等名字也会。OpenAI 称“我们的一个工具错误地标记了这个名字，阻止它出现在回答中”，并说会为保护隐私而不提供某些人的信息。有用户发现用 base64 编码输入时模型能正常理解这个名字 | **现实中的“输出过滤”**：名字被挡在应用层，模型本身照样知道。⚠️ 过滤与 Brian Hood 诽谤和解（2023 年 4 月）有关只是媒体推测；“base64 能绕过”是论坛用户观察 | [TechCrunch](https://techcrunch.com/2024/12/03/why-does-the-name-david-mayer-crash-chatgpt-digital-privacy-requests-may-be-at-fault) · [Techdirt](https://www.techdirt.com/tag/david-mayer/) · [OpenAI 论坛](https://community.openai.com/t/david-mayer-bug-triggers-error-sending-his-name-or-when-reciving-it/1039406) |
| 2022–2024 | **BIG-bench 金丝雀字符串** | BIG-bench 在每个任务文件里放了一串唯一 GUID，供训练方过滤掉测试集；后来有人发现 GPT-4-base 能复现这串字符，说明测试集仍进了训练数据 | **现实中的“暗号”**：业界确实用“模型能不能说出暗号”来判断数据在不在模型里 | [LessWrong](https://www.lesswrong.com/posts/kSmHMoaLKGcGgyWzs/big-bench-canary-contamination-in-gpt-4) · [arXiv:2310.10628](https://arxiv.org/abs/2310.10628) |
| 2020 | **Radioactive data（Sablayrolles 等，ICML 2020）** | 给图片加肉眼不可见的标记，只标 1% 的训练数据，就能以 p &lt; 0.0001 检出模型用过这些数据 | 图像领域的“暗号”：数据所有者用来查自己的数据是否被拿去训练 | [PMLR](https://proceedings.mlr.press/v119/sablayrolles20a.html) |
| 2024 | **Copyright traps（Meeus 等，ICML 2024）** | 在书里插入虚构的“陷阱句”，用来检查模型是否用这本书训练过；思路来自地图商故意画的“陷阱街道”；在真实训练的 CroissantLLM 上测试 | 版权方的“暗号” | [PMLR](https://proceedings.mlr.press/v235/meeus24a.html) |
| 2021–2025 | **韩国 Lee Luda（이루다）聊天机器人** | ScatterLab 未经明确同意用约 60 万人的 94 亿句 KakaoTalk 对话开发聊天机器人；公司自行宣布废弃数据库和模型；监管罚款 1.033 亿韩元；2025 年法院判用户胜诉 | 公司在法庭上抗辩“证明不了原告的对话在系统里”。详见 [case_lee_luda.md](case_lee_luda.md) | [韩国政策简报](https://www.korea.kr/briefing/policyBriefingView.do?newsId=156449232) · [FPF](https://fpf.org/blog/south-korea-the-first-case-where-the-personal-information-protection-act-was-applied-to-an-ai-system/) |

---

## 三、跳出 Mini-Ever 后可以选的方向

下面每个方向都可以**以文献和案例为主体**，Mini-Ever 只作为一节“自己的证据”（1 页左右），不再是全文的骨架。

| # | 方向 | 核心问题 | 主要文献 | 主要案例 | Mini-Ever 能贡献什么 |
| --- | --- | --- | --- | --- | --- |
| A | **遗忘的验证与审计** | 公司说“已遗忘”，谁能核查、凭什么核查？ | Thudi 2022、Hayes 2025、Triantafillou 2024、Łucki 2024、Lynch 2024、Lu 2025 | Paravision 的宣誓声明、Everalbum、Kurbo | 实验 3：单一测试会误判 |
| B | **遗忘本身的安全与隐私风险** | 遗忘会不会泄露被删的人、暴露其他人、或被恶意请求利用？ | Chen 2021、Carlini 2022 洋葱效应、Pawelczyk 2025、Thudi 2022（伪造） | noyb（删除请求本身暴露了谁在乎什么）、Alexa（删除没兑现） | 需新做实验才能直接支撑（例如比较删除前后模型的差分攻击）；否则只作背景 |
| C | **生成式 AI 中的删除权与更正权** | LLM 能不能履行 GDPR 的删除权、更正权？输出过滤够不够？ | Cooper 2024、Shumailov 2024、Liu 2025、TOFU、MUSE、Eldan 2023 | noyb 两起投诉、Garante 罚款、EDPB 28/2024、Meta 暂停、NYT 保留令 | 实验 3 的输出过滤：L1 0%，但权重仍认得 74% |
| D | **派生物问题与算法删除令** | 数据删了、数据集下架了，模型和派生物怎么办？监管命令能否执行？ | Cao & Yang 2015（血缘）、Bourtoule 2021、Peng 2021、Carlini 2023（扩散模型提取） | Cambridge Analytica、Everalbum、Kurbo、Ring、Rite Aid、MS-Celeb-1M、LAION、Clearview | 实验 1、4：漏一个节点，泄露就回到 1.0 |
| E | **内容安全与版权遗忘** | 用遗忘删除危险知识、受版权保护的作品或画家风格，靠得住吗？ | WMDP/RMU、Łucki 2024、ESD、UnlearnDiffAtk、MUSE、Shumailov 2024 | SD3 opt-out、LAION、NYT v. OpenAI | 基本用不上，Mini-Ever 是人脸隐私场景 |

### 推荐搭配

- **Jinghan：A（验证与审计）+ B 的一部分**。A 是 pre 里 M 环的延伸，B 提供“遗忘自身风险”这一安全视角，正好对上课程的 *security*。
- **Qingyang：C 或 D**。两者都以真实案例和法规为主，延续 pre 里 Ever 案例和 FTC 判决的部分。C 更新、更热（LLM），D 和 Everalbum 衔接最自然。

E 和课程的“privacy”关联较弱，Mini-Ever 也帮不上，除非两人都特别感兴趣，否则不建议。

两篇的分工原则仍然按 [directions.md](directions.md) 第 5 节：研究问题不同、文献综述各管一块、测试台描述各自写。
