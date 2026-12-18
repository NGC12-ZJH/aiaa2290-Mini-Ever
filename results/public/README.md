# 公开汇总结果

| 文件 | 内容 |
| --- | --- |
| `exp00_celeba_v1.json` | 实验 0（CelebA，配置 `celeba_v1`）：各组均值、差值、90% 区间与判定，不含身份编号 |
| `exp01_celeba_v1.json` | 实验 1 与 1b：逐节点泄露、端到端泄露、账户删除对比人物删除、噪声底线、受影响产物计数 |
| `exp02_celeba_v1.json` | 实验 2：单体模型与 SISA S1/4/8/16 的单次删除 GPU 秒数、全链路成本（学生、特征库、手机版）、删除前后的 1:N top-1 |
| `exp03_celeba_v1_lite.json` | 实验 3（配置 `celeba_v1_exp03_lite`，L2 用简化基线而非 U-LiRA）：6 种方法 × 3 组 × 3 种子的 L1–L5 估计值、区间与判定，更新耗时与 1:N top-1 |
| `exp03_celeba_v1_ulira_spotcheck.json` | 实验 3 U-LiRA 抽查（冻结配置 `celeba_v1`，8 对影子模型）：NegGrad+、第 0 组、种子 1 |
| `exp03_celeba_v1_ulira_retrain_control.json` | 实验 3 U-LiRA 对照（冻结配置 `celeba_v1`，8 对影子模型）：全量重训、第 0 组、种子 1，检验攻击的误报率 |
| `exp03_celeba_v1_diagnostics.json` | 实验 3 只读诊断：删除前主模型对各遗忘组的识别率、种子 1 的 L4 重新学习曲线（原权重对参照） |
| `e1b_trajectory.json` | 补充实验 E1b / A1：遗忘过程中暗号触发率和认出率的组平均，逐人分析只有人数和分位数 |
| `e1a_strength_sweep.json` | 补充实验 E1a：10 个遗忘力度设置 × 9 格 |
| `e2_ulira_scrub.json` | 补充实验 E2：SCRUB 冻结设置的 U-LiRA，第 0 组、种子 1 |
| `e2b_ulira_scrub_max3.json` | 补充实验 E2b（探索性）：SCRUB 远离 3 轮的 U-LiRA，同一格 |
| `e3_canary50.json` | 补充实验 E3：暗号比例 50%，3 种方法 × 9 格，及删除前状态 |
| `exp04_celeba_v1.json` | 实验 4 与 4b：配置 A–D 的逐节点泄露、端到端泄露（最大值）与平均值对照、漏追踪比例 0/5%/20%/40% 的曲线 |

每份结果记录代码版本、配置摘要、参照定义、重复次数、区间和局限。只放汇总统计，不放身份映射和生物特征。PNG 默认被忽略，如需发布应逐文件检查后显式添加，或使用 SVG/PDF 图表。
