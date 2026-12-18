# 补充实验说明（E1、A1、E2、E2b、E3）

服务于最终报告第 5 节。规划、事先写定的判定规则和偏离记录见 [experiment_plan.md](../../rubric/experiment_plan.md)。

| 文档 | 回答的问题 | 结论 |
| --- | --- | --- |
| [E1b + A1](E1b_trajectory_and_A1.md) | 暗号和人，谁先消失？对多数人成立吗？ | 暗号先消失（9/9 格）；人始终没消失 |
| [E1a](E1a_strength_sweep.md) | 调狠一点，人会忘吗？ | 能让名字消失，但没有设置既达标又不伤其他用户 |
| [E2](E2_ulira_scrub.md) | SCRUB 经得起强攻击吗？ | 经不起，AUC 0.927 |
| [E2b](E2b_ulira_scrub_max3.md)（探索性） | 最接近成功的设置真忘了吗？ | 没有，AUC 0.702 |
| [E3](E3_canary_share.md) | 暗号埋得更多，结论还成立吗？ | SCRUB 成立；NegGrad+ 不成立 |

建议先读 E1b，里面解释了暗号、认出率、参照模型等词。
