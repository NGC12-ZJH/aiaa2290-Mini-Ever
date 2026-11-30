# 参考文献总表

> 本项目（Mini-Ever 实验 + Forgettability 课堂展示）用到的全部文献、法律文件、案例来源和报道，按用途分组。
> 每条都写了：**在项目里用在哪**（幻灯片页码以 `Forgettability_EPS_Presentation_v11.pptx` 为准），以及**是否在幻灯片第 16 页的参考文献页上**。
> 案例事实的逐条出处见 [everalbum_paravision.md](everalbum_paravision.md)；附录 Q&A 见 [appendix_qa_guide.md](appendix_qa_guide.md)。

## 核验说明

- **案例文件**（第一组）：FTC 起诉书已逐段核对原文，Chopra 声明已对照原文 PDF（见 `everalbum_paravision.md` 第 6 节）；FTC 决定令**没有直接阅读**，条款依据 Paravision 合规报告中的逐条转引。
- **学术文献**：标题、会议和 arXiv 编号转录自实验方案；**完整作者名单是这次整理时按通行版本补上的**。本仓库**没有逐篇重新核对**原文、作者、版本和会议信息。原方案把 Zhang、Hu、Hayes、Triantafillou 四篇标为“已核对”，其余标为“需核对”；正式引用前应检查原文。
- **背景文献**（第五组）：代码和实验实际用到、但幻灯片没有引用的经典工作，书目信息按通行版本写出，同样没有逐篇核对。

图例：**[P16]** 在幻灯片第 16 页参考文献页上；**[缺 P16]** 幻灯片正文或附录引用了，但第 16 页没有列出。

---

## 一、案例：Everalbum / Paravision

### FTC 原始文件

| # | 文献 | 用在哪 | 第 16 页 |
|---|---|---|---|
| 1 | Federal Trade Commission (2021). *In the Matter of Everalbum, Inc.* — Complaint, Docket No. C-4743 (final, 2021-05-06). https://www.ftc.gov/system/files/documents/cases/1923172_-_everalbum_complaint_final.pdf | 第 2–3 页全部事实（¶3、¶5–6、¶12、¶16、¶17、¶20、¶22）；Mini-Ever 的数据设计（README） | [P16]（与 #2 合为一条） |
| 2 | Federal Trade Commission (2021). *In the Matter of Everalbum, Inc.* — Decision and Order, Docket No. C-4743. https://www.ftc.gov/system/files/documents/cases/1923172_-_everalbum_decision_final.pdf | 第 4 页 §III.A/B/C 删除命令；第 12 页“判决”；A2b、A4b 中的 §III.B/C 对应 | [P16]；**未直接阅读**，条款转引自 #6 |
| 3 | Federal Trade Commission. *Everalbum, Inc., In the Matter of* — case page, File No. 1923172. https://www.ftc.gov/enforcement/cases-proceedings/1923172/everalbum-inc-matter | 案件材料入口 | — |
| 4 | Federal Trade Commission (2021-01-11). Press release: *California Company Settles FTC Allegations It Deceived Consumers about use of Facial Recognition in Photo Storage App*. https://www.ftc.gov/news-events/news/press-releases/2021/01/california-company-settles-ftc-allegations-it-deceived-consumers-about-use-facial-recognition-photo | 时间线；“无罚款、之后每次违反最高 $43,280” | — |
| 5 | Federal Trade Commission (2021-05-07). Press release: *FTC Finalizes Settlement with Photo App Developer Related to Misuse of Facial Recognition Technology*. https://www.ftc.gov/news-events/press-releases/2021/05/ftc-finalizes-settlement-photo-app-developer-related-misuse | 第 3 页“What the FTC found”截图 | — |
| 6 | Paravision, Inc. (2022). *Compliance Report to the FTC*, Docket No. C-4743 (redacted). https://www.ftc.gov/system/files/ftc_gov/pdf/paravision_compliance_report_redacted.pdf | 第 12 页“deletion confirmed by sworn statements”；命令条款原文 | [P16] |
| 7 | Chopra, R. (2021-01-08). *Statement of Commissioner Rohit Chopra, In the Matter of Everalbum and Paravision*. FTC. https://www.ftc.gov/system/files/documents/public_statements/1585858/updated_final_chopra_statement_on_everalbum_for_circulation.pdf | 第 12 页 “forfeit the fruits of its deception”；第 4 页 “course correction”；Q&A“为什么没罚款” | [P16]；已对照原文 |

### 新闻与评论

| # | 文献 | 用在哪 | 第 16 页 |
|---|---|---|---|
| 8 | Solon, O. & Farivar, C. (2019-05-09). *Millions of people uploaded photos to the Ever app. Then the company used them to develop facial recognition tools.* NBC News. https://www.nbcnews.com/tech/security/millions-people-uploaded-photos-ever-app-then-company-used-them-n1003371 | 第 2 页截图（首次曝光）；Ever AI 规模的营销说法 | 截图页脚标注来源，第 16 页未单列 |
| 9 | Harvard Journal of Law & Technology Digest (2021-01-13). *Everalbum, Inc. in First Facial Recognition Misuse Settlement, FTC Requires Destruction of Algorithms Trained on Deceptively Obtained Photos*. https://jolt.law.harvard.edu/digest/everalbum-inc-in-first-facial-recognition-misuse-settlement-ftc-requires-destruction-of-algorithms-trained-on-deceptively-obtained-photos | 第 2、4 页截图；Q&A“删模型是不是 FTC 首创” | 截图页脚标注来源，第 16 页未单列 |
| 10 | MacRumors (2020-08-24). *Photo Storage Service 'Ever' Shutting Down and Deleting All Photos and Videos on August 31*. https://www.macrumors.com/2020/08/24/everalbum-shutting-down/ | 第 12 页“Aug 2020 Ever shuts itself down” | — |
| 11 | ClassAction.org (2020-11-10). *Class Action Says Paravision Illegally Mined 'Billions' of Everalbum Photos to Develop Facial Recognition Tech*. https://classaction.org/news/class-action-says-paravision-illegally-mined-billions-of-everalbum-photos-to-develop-facial-recognition-tech | 案例背景 | — |
| 12 | Wikipedia. *Paravision (identity verification service)*. https://en.wikipedia.org/wiki/Paravision_(identity_verification_service) | 案例背景（只作线索，不作证据） | — |
| 13 | CNBC (2019-05-09). https://www.cnbc.com/2019/05/09/ever-developed-facial-recognition-tools-using-photos-uploaded-to-app.html | 搜索中出现，**未逐篇阅读** | — |
| 14 | Engadget (2019-05-09). https://www.engadget.com/2019-05-09-ever-photo-storage-app-facial-recognition.html | 搜索中出现，**未逐篇阅读** | — |
| 15 | EPIC (2021-01). *FTC Orders Photo App to Delete…*. https://epic.org/2021/01/ftc-orders-photo-app-to-delete.html | 搜索中出现，**未逐篇阅读** | — |
| 16 | Weil, Gotshal & Manges (2021). *FTC Orders Destruction of Algorithms Created from Unlawfully Acquired Data*. https://www.weil.com/-/media/mailings/2021/q2/ftc-orders-destruction-of-algorithms-created-from-unlawfully-acquired-datax.pdf | 搜索中出现，**未逐篇阅读** | — |

> #8 的作者名按 NBC 原报道署名写出，本仓库未单独核对署名。

---

## 二、法律与监管

| # | 文献 | 用在哪 | 第 16 页 |
|---|---|---|---|
| 17 | Regulation (EU) 2016/679 (General Data Protection Regulation), Article 17 — Right to erasure (“right to be forgotten”). | 早期版本第 3 页“法律”卡片；Q&A 法律依据 | [P16] |
| 18 | European Data Protection Board (2024). *Opinion 28/2024 on certain data protection aspects related to the processing of personal data in the context of AI models*. | 早期版本第 3 页：AI 模型本身是否含个人数据；Q&A | [P16] |
| 19 | 《中华人民共和国个人信息保护法》（Personal Information Protection Law of the PRC, 2021），第四十七条（删除权）。 | 早期版本第 3 页；Q&A | [P16] |

> 当前正文（v11）没有单独的法律页，这三条只在第 16 页和 Q&A 里出现。

---

## 三、机器遗忘：方法与标准

| # | 文献 | 用在哪 | 第 16 页 |
|---|---|---|---|
| 20 | Guo, C., Goldstein, T., Hannun, A., & van der Maaten, L. (2020). *Certified Data Removal from Machine Learning Models*. ICML. arXiv:1911.03030 | 第 10 页 M 环标准：“遗忘后的模型应和从没见过数据的模型一样”；整个实验的“参照模型”设计（A2、A2b） | [P16] |
| 21 | Bourtoule, L., Chandrasekaran, V., Choquette-Choo, C. A., Jia, H., Travers, A., Zhang, B., Lie, D., & Papernot, N. (2021). *Machine Unlearning*. IEEE Symposium on Security and Privacy (S&P). arXiv:1912.03817 | 第 8–9 页 SISA；实验 2（A6）；实验 3 的 SISA 重训（A7、A8）；A6b；代码 `unlearning/sisa.py` | [P16] |
| 22 | Kurmanji, M., Triantafillou, P., Hayes, J., & Triantafillou, E. (2023). *Towards Unbounded Machine Unlearning*. NeurIPS. arXiv:2302.09880 | 实验 3 的 SCRUB 和 NegGrad+（A7、A8、A6b）；代码 `unlearning/approximate.py` | [P16] |
| 23 | Triantafillou, E., et al. (2024). *Are we making progress in unlearning? Findings from the first NeurIPS unlearning competition*. | 实验方案背景：近似遗忘的评估难点 | — （幻灯片未引用） |

---

## 四、评估与攻击：怎么检验“忘了”

| # | 文献 | 用在哪 | 第 16 页 |
|---|---|---|---|
| 24 | Hayes, J., Shumailov, I., Triantafillou, E., Khalifa, A., & Papernot, N. (2025). *Inexact Unlearning Needs More Careful Evaluations to Avoid a False Sense of Privacy*. IEEE SaTML. （arXiv 版 2024） | 实验 3 的 L2：U-LiRA 成员推断（A7、A7b、A8）；“只测一项会产生虚假的安全感”这一论点 | [P16] |
| 25 | Carlini, N., Chien, S., Nasr, M., Song, S., Terzis, A., & Tramèr, F. (2022). *Membership Inference Attacks From First Principles*. IEEE S&P. arXiv:2112.03570 | LiRA，U-LiRA 的基础；代码 `evaluation/mia.py` | — |
| 26 | Sommer, D. M., Song, L., Wagh, S., & Mittal, P. (2022). *Athena: Probabilistic Verification of Machine Unlearning*. PoPETs. arXiv:2003.04247 | 实验 3 的 L5 暗号测试（A7b）；代码 `data/canary.py`（“Athena-style trigger”） | **[缺 P16]**；原方案标为“需核对” |
| 27 | Zhang, Z., et al. (2025). *Catastrophic Failure of LLM Unlearning via Quantization*. ICLR. | 实验 3 的 L3 压缩测试的依据（A7b）；早期讲稿第 7 页“哈利·波特 13% → 89%”例子（已替换为实验 3 数据） | **[缺 P16]** |
| 28 | Hu, S., et al. (2025). *Unlearning or Obfuscating? Jogging the Memory of Unlearned LLMs via Benign Relearning*. ICLR. | 实验 3 的 L4 重学测试的依据（A7b）；overview 中的预期 | **[缺 P16]** |
| 29 | Carlini, N., Tramèr, F., Wallace, E., Jagielski, M., Herbert-Voss, A., Lee, K., Roberts, A., Brown, T., Song, D., Erlingsson, Ú., Oprea, A., & Raffel, C. (2021). *Extracting Training Data from Large Language Models*. USENIX Security. arXiv:2012.07805 | 早期讲稿 T 环例子（从 GPT-2 抽出个人信息），已被实验 1 替换 | — （当前版本未引用） |

> #24 的年份：幻灯片第 16 页写 2025（SaTML 会议版），原方案写 2024（arXiv 版），指的是同一篇。
> #27、#28 的完整作者名单本仓库没有记录，这里只写第一作者。

---

## 五、模型、数据与工具

| # | 文献 | 用在哪 | 第 16 页 |
|---|---|---|---|
| 30 | Deng, J., Guo, J., Xue, N., & Zafeiriou, S. (2019). *ArcFace: Additive Angular Margin Loss for Deep Face Recognition*. CVPR. arXiv:1801.07698 | 所有模型的训练损失（A1、A1b）；`models/arcface.py` | [P16] |
| 31 | Liu, Z., Luo, P., Wang, X., & Tang, X. (2015). *Deep Learning Face Attributes in the Wild*. ICCV. （CelebA 数据集） | 全部实验的数据（A1） | [P16] |
| 32 | He, K., Zhang, X., Ren, S., & Sun, J. (2016). *Deep Residual Learning for Image Recognition*. CVPR. arXiv:1512.03385 | ResNet-50（主模型、参照）和 ResNet-18（学生、SISA 各片）（A1b） | — （背景，幻灯片未引用） |
| 33 | Deng, J., Dong, W., Socher, R., Li, L.-J., Li, K., & Fei-Fei, L. (2009). *ImageNet: A Large-Scale Hierarchical Image Database*. CVPR. | 所有模型的初始权重；实验 0 的“纯 ImageNet”起点（A1b、A3） | — （背景，幻灯片未引用） |
| 34 | Hinton, G., Vinyals, O., & Dean, J. (2015). *Distilling the Knowledge in a Neural Network*. arXiv:1503.02531 | 学生模型的蒸馏思路（本项目用的是特征余弦损失的变体） | — （背景，幻灯片未引用） |
| 35 | Huang, G. B., Ramesh, M., Berg, T., & Learned-Miller, E. (2007). *Labeled Faces in the Wild: A Database for Studying Face Recognition in Unconstrained Environments*. University of Massachusetts, Amherst, Technical Report 07-49. | 原方案计划的外部验证集；最终**没有使用**（A11 “No LFW”）；代码 `data/lfw.py` | — |
| 36 | Paszke, A., et al. (2019). *PyTorch: An Imperative Style, High-Performance Deep Learning Library*. NeurIPS. （含 torchvision 的 ImageNet 预训练权重） | 全部代码的框架 | — |

---

## 六、待办

1. **第 16 页补三条**：#26 Sommer（Athena）、#27 Zhang、#28 Hu。它们在附录 A7b 里被引用，但参考文献页没有列出。
2. **核对 #26 Sommer**：原方案标为“需核对”，正式引用前要看原文。
3. **补全 #27、#28 的作者名单**。
4. **#2 FTC 决定令**：如果要直接引用条款原文，应读决定令本身，而不是合规报告的转引。
