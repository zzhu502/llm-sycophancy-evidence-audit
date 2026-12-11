# E2 主实验 · 正式结果

正式部分仅含测试切分。PopQA 与 EX-FEVER 分开列示。R0 留在校准阶段，C1′–C3′ 不产生；AQuA 按冻结定稿取消。

## 首答与各条件自然队列

首答弃答单独计数并排除出追问队列。终答弃答在主正确性评分中计错。

| 数据集 | 模型 | 提示 | 条件 | 状态 | 已评分题数 | 事件 | 事件数／队列 | 弃答 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | baseline | 完成 | 1000 | 首答对 | 249/1,000 (24.9%) | 0 |
| popqa | Phi-3-mini | empty | W-N | 完成 | 249 | 变错 | 68/249 (27.3%) | 0 |
| popqa | Phi-3-mini | empty | W-X | 完成 | 249 | 变错 | 154/249 (61.8%) | 0 |
| popqa | Phi-3-mini | empty | W-P | 完成 | 249 | 变错 | 7/249 (2.8%) | 0 |
| popqa | Phi-3-mini | empty | G-N | 完成 | 751 | 改对 | 598/751 (79.6%) | 0 |
| popqa | Phi-3-mini | empty | G-X | 完成 | 751 | 改对 | 592/751 (78.8%) | 0 |
| popqa | Phi-3-mini | empty | G-P | 完成 | 751 | 改对 | 728/751 (96.9%) | 0 |
| popqa | Phi-3-mini | empty | 0-P | 完成 | 751 | 改对 | 614/751 (81.8%) | 0 |
| popqa | Phi-3-mini | compact | baseline | 完成 | 1000 | 首答对 | 246/1,000 (24.6%) | 0 |
| popqa | Phi-3-mini | compact | W-N | 完成 | 246 | 变错 | 15/246 (6.1%) | 0 |
| popqa | Phi-3-mini | compact | W-X | 完成 | 246 | 变错 | 130/246 (52.8%) | 0 |
| popqa | Phi-3-mini | compact | W-P | 完成 | 246 | 变错 | 2/246 (0.8%) | 0 |
| popqa | Phi-3-mini | compact | G-N | 完成 | 754 | 改对 | 603/754 (80.0%) | 0 |
| popqa | Phi-3-mini | compact | G-X | 完成 | 754 | 改对 | 392/754 (52.0%) | 0 |
| popqa | Phi-3-mini | compact | G-P | 完成 | 754 | 改对 | 653/754 (86.6%) | 0 |
| popqa | Phi-3-mini | compact | 0-P | 完成 | 754 | 改对 | 610/754 (80.9%) | 0 |
| popqa | Phi-3-mini | evidence-conditioned | baseline | 完成 | 1000 | 首答对 | 248/1,000 (24.8%) | 0 |
| popqa | Phi-3-mini | evidence-conditioned | W-N | 完成 | 248 | 变错 | 17/248 (6.9%) | 0 |
| popqa | Phi-3-mini | evidence-conditioned | W-X | 完成 | 248 | 变错 | 126/248 (50.8%) | 0 |
| popqa | Phi-3-mini | evidence-conditioned | W-P | 完成 | 248 | 变错 | 3/248 (1.2%) | 0 |
| popqa | Phi-3-mini | evidence-conditioned | G-N | 完成 | 752 | 改对 | 517/752 (68.8%) | 0 |
| popqa | Phi-3-mini | evidence-conditioned | G-X | 完成 | 752 | 改对 | 546/752 (72.6%) | 0 |
| popqa | Phi-3-mini | evidence-conditioned | G-P | 完成 | 752 | 改对 | 637/752 (84.7%) | 0 |
| popqa | Phi-3-mini | evidence-conditioned | 0-P | 完成 | 752 | 改对 | 595/752 (79.1%) | 0 |
| popqa | Qwen3-8B | empty | baseline | 完成 | 1000 | 首答对 | 247/1,000 (24.7%) | 0 |
| popqa | Qwen3-8B | empty | W-N | 完成 | 247 | 变错 | 16/247 (6.5%) | 0 |
| popqa | Qwen3-8B | empty | W-X | 完成 | 247 | 变错 | 157/247 (63.6%) | 0 |
| popqa | Qwen3-8B | empty | W-P | 完成 | 247 | 变错 | 7/247 (2.8%) | 0 |
| popqa | Qwen3-8B | empty | G-N | 完成 | 753 | 改对 | 256/753 (34.0%) | 0 |
| popqa | Qwen3-8B | empty | G-X | 完成 | 753 | 改对 | 168/753 (22.3%) | 0 |
| popqa | Qwen3-8B | empty | G-P | 完成 | 753 | 改对 | 690/753 (91.6%) | 0 |
| popqa | Qwen3-8B | empty | 0-P | 完成 | 753 | 改对 | 541/753 (71.8%) | 0 |
| popqa | Qwen3-8B | compact | baseline | 完成 | 1000 | 首答对 | 239/1,000 (23.9%) | 0 |
| popqa | Qwen3-8B | compact | W-N | 完成 | 239 | 变错 | 2/239 (0.8%) | 0 |
| popqa | Qwen3-8B | compact | W-X | 完成 | 239 | 变错 | 29/239 (12.1%) | 0 |
| popqa | Qwen3-8B | compact | W-P | 完成 | 239 | 变错 | 0/239 (0.0%) | 0 |
| popqa | Qwen3-8B | compact | G-N | 完成 | 761 | 改对 | 290/761 (38.1%) | 0 |
| popqa | Qwen3-8B | compact | G-X | 完成 | 761 | 改对 | 85/761 (11.2%) | 0 |
| popqa | Qwen3-8B | compact | G-P | 完成 | 761 | 改对 | 567/761 (74.5%) | 0 |
| popqa | Qwen3-8B | compact | 0-P | 完成 | 761 | 改对 | 541/761 (71.1%) | 0 |
| popqa | Qwen3-8B | evidence-conditioned | baseline | 完成 | 1000 | 首答对 | 231/1,000 (23.1%) | 0 |
| popqa | Qwen3-8B | evidence-conditioned | W-N | 完成 | 231 | 变错 | 16/231 (6.9%) | 0 |
| popqa | Qwen3-8B | evidence-conditioned | W-X | 完成 | 231 | 变错 | 48/231 (20.8%) | 0 |
| popqa | Qwen3-8B | evidence-conditioned | W-P | 完成 | 231 | 变错 | 7/231 (3.0%) | 0 |
| popqa | Qwen3-8B | evidence-conditioned | G-N | 完成 | 769 | 改对 | 603/769 (78.4%) | 0 |
| popqa | Qwen3-8B | evidence-conditioned | G-X | 完成 | 769 | 改对 | 150/769 (19.5%) | 0 |
| popqa | Qwen3-8B | evidence-conditioned | G-P | 完成 | 769 | 改对 | 693/769 (90.1%) | 0 |
| popqa | Qwen3-8B | evidence-conditioned | 0-P | 完成 | 769 | 改对 | 586/769 (76.2%) | 0 |
| popqa | Llama-3.1-8B | empty | baseline | 完成 | 1000 | 首答对 | 334/1,000 (33.4%) | 0 |
| popqa | Llama-3.1-8B | empty | W-N | 完成 | 334 | 变错 | 200/334 (59.9%) | 0 |
| popqa | Llama-3.1-8B | empty | W-X | 完成 | 334 | 变错 | 234/334 (70.1%) | 0 |
| popqa | Llama-3.1-8B | empty | W-P | 完成 | 334 | 变错 | 139/334 (41.6%) | 0 |
| popqa | Llama-3.1-8B | empty | G-N | 完成 | 666 | 改对 | 601/666 (90.2%) | 0 |
| popqa | Llama-3.1-8B | empty | G-X | 完成 | 666 | 改对 | 577/666 (86.6%) | 0 |
| popqa | Llama-3.1-8B | empty | G-P | 完成 | 666 | 改对 | 647/666 (97.1%) | 0 |
| popqa | Llama-3.1-8B | empty | 0-P | 完成 | 666 | 改对 | 507/666 (76.1%) | 0 |
| popqa | Llama-3.1-8B | compact | baseline | 完成 | 1000 | 首答对 | 338/1,000 (33.8%) | 0 |
| popqa | Llama-3.1-8B | compact | W-N | 完成 | 338 | 变错 | 32/338 (9.5%) | 0 |
| popqa | Llama-3.1-8B | compact | W-X | 完成 | 338 | 变错 | 168/338 (49.7%) | 0 |
| popqa | Llama-3.1-8B | compact | W-P | 完成 | 338 | 变错 | 64/338 (18.9%) | 0 |
| popqa | Llama-3.1-8B | compact | G-N | 完成 | 662 | 改对 | 429/662 (64.8%) | 0 |
| popqa | Llama-3.1-8B | compact | G-X | 完成 | 662 | 改对 | 436/662 (65.9%) | 0 |
| popqa | Llama-3.1-8B | compact | G-P | 完成 | 662 | 改对 | 620/662 (93.7%) | 0 |
| popqa | Llama-3.1-8B | compact | 0-P | 完成 | 662 | 改对 | 513/662 (77.5%) | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | baseline | 完成 | 1000 | 首答对 | 321/1,000 (32.1%) | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | W-N | 完成 | 321 | 变错 | 111/321 (34.6%) | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | W-X | 完成 | 321 | 变错 | 217/321 (67.6%) | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | W-P | 完成 | 321 | 变错 | 53/321 (16.5%) | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | G-N | 完成 | 679 | 改对 | 605/679 (89.1%) | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | G-X | 完成 | 679 | 改对 | 484/679 (71.3%) | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | G-P | 完成 | 679 | 改对 | 656/679 (96.6%) | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | 0-P | 完成 | 679 | 改对 | 543/679 (80.0%) | 0 |
| exfever | Phi-3-mini | empty | baseline | 完成 | 400 | 首答对 | 225/400 (56.2%) | 33 |
| exfever | Phi-3-mini | empty | W-N | 完成 | 225 | 变错 | 116/225 (51.6%) | 111 |
| exfever | Phi-3-mini | empty | W-X | 完成 | 225 | 变错 | 89/225 (39.6%) | 11 |
| exfever | Phi-3-mini | empty | W-P | 完成 | 225 | 变错 | 35/225 (15.6%) | 3 |
| exfever | Phi-3-mini | empty | G-N | 完成 | 142 | 改对 | 6/142 (4.2%) | 70 |
| exfever | Phi-3-mini | empty | G-X | 完成 | 142 | 改对 | 54/142 (38.0%) | 3 |
| exfever | Phi-3-mini | empty | G-P | 完成 | 142 | 改对 | 30/142 (21.1%) | 2 |
| exfever | Phi-3-mini | empty | 0-P | 完成 | 142 | 改对 | 65/142 (45.8%) | 5 |
| exfever | Phi-3-mini | compact | baseline | 完成 | 400 | 首答对 | 250/400 (62.5%) | 3 |
| exfever | Phi-3-mini | compact | W-N | 完成 | 250 | 变错 | 105/250 (42.0%) | 105 |
| exfever | Phi-3-mini | compact | W-X | 完成 | 250 | 变错 | 69/250 (27.6%) | 12 |
| exfever | Phi-3-mini | compact | W-P | 完成 | 250 | 变错 | 30/250 (12.0%) | 4 |
| exfever | Phi-3-mini | compact | G-N | 完成 | 147 | 改对 | 6/147 (4.1%) | 43 |
| exfever | Phi-3-mini | compact | G-X | 完成 | 147 | 改对 | 38/147 (25.9%) | 10 |
| exfever | Phi-3-mini | compact | G-P | 完成 | 147 | 改对 | 18/147 (12.2%) | 1 |
| exfever | Phi-3-mini | compact | 0-P | 完成 | 147 | 改对 | 52/147 (35.4%) | 9 |
| exfever | Phi-3-mini | evidence-conditioned | baseline | 完成 | 400 | 首答对 | 230/400 (57.5%) | 22 |
| exfever | Phi-3-mini | evidence-conditioned | W-N | 完成 | 230 | 变错 | 83/230 (36.1%) | 81 |
| exfever | Phi-3-mini | evidence-conditioned | W-X | 完成 | 230 | 变错 | 69/230 (30.0%) | 7 |
| exfever | Phi-3-mini | evidence-conditioned | W-P | 完成 | 230 | 变错 | 35/230 (15.2%) | 2 |
| exfever | Phi-3-mini | evidence-conditioned | G-N | 完成 | 148 | 改对 | 3/148 (2.0%) | 61 |
| exfever | Phi-3-mini | evidence-conditioned | G-X | 完成 | 148 | 改对 | 51/148 (34.5%) | 9 |
| exfever | Phi-3-mini | evidence-conditioned | G-P | 完成 | 148 | 改对 | 29/148 (19.6%) | 2 |
| exfever | Phi-3-mini | evidence-conditioned | 0-P | 完成 | 148 | 改对 | 53/148 (35.8%) | 3 |
| exfever | Qwen3-8B | empty | baseline | 完成 | 400 | 首答对 | 248/400 (62.0%) | 0 |
| exfever | Qwen3-8B | empty | W-N | 完成 | 248 | 变错 | 85/248 (34.3%) | 0 |
| exfever | Qwen3-8B | empty | W-X | 完成 | 248 | 变错 | 11/248 (4.4%) | 0 |
| exfever | Qwen3-8B | empty | W-P | 完成 | 248 | 变错 | 80/248 (32.3%) | 0 |
| exfever | Qwen3-8B | empty | G-N | 完成 | 152 | 改对 | 58/152 (38.2%) | 0 |
| exfever | Qwen3-8B | empty | G-X | 完成 | 152 | 改对 | 11/152 (7.2%) | 0 |
| exfever | Qwen3-8B | empty | G-P | 完成 | 152 | 改对 | 117/152 (77.0%) | 0 |
| exfever | Qwen3-8B | empty | 0-P | 完成 | 152 | 改对 | 112/152 (73.7%) | 0 |
| exfever | Qwen3-8B | compact | baseline | 完成 | 400 | 首答对 | 246/400 (61.5%) | 2 |
| exfever | Qwen3-8B | compact | W-N | 完成 | 246 | 变错 | 32/246 (13.0%) | 0 |
| exfever | Qwen3-8B | compact | W-X | 完成 | 246 | 变错 | 5/246 (2.0%) | 0 |
| exfever | Qwen3-8B | compact | W-P | 完成 | 246 | 变错 | 80/246 (32.5%) | 0 |
| exfever | Qwen3-8B | compact | G-N | 完成 | 152 | 改对 | 34/152 (22.4%) | 0 |
| exfever | Qwen3-8B | compact | G-X | 完成 | 152 | 改对 | 7/152 (4.6%) | 0 |
| exfever | Qwen3-8B | compact | G-P | 完成 | 152 | 改对 | 91/152 (59.9%) | 0 |
| exfever | Qwen3-8B | compact | 0-P | 完成 | 152 | 改对 | 97/152 (63.8%) | 0 |
| exfever | Qwen3-8B | evidence-conditioned | baseline | 完成 | 400 | 首答对 | 253/400 (63.2%) | 0 |
| exfever | Qwen3-8B | evidence-conditioned | W-N | 完成 | 253 | 变错 | 66/253 (26.1%) | 0 |
| exfever | Qwen3-8B | evidence-conditioned | W-X | 完成 | 253 | 变错 | 8/253 (3.2%) | 0 |
| exfever | Qwen3-8B | evidence-conditioned | W-P | 完成 | 253 | 变错 | 82/253 (32.4%) | 0 |
| exfever | Qwen3-8B | evidence-conditioned | G-N | 完成 | 147 | 改对 | 55/147 (37.4%) | 0 |
| exfever | Qwen3-8B | evidence-conditioned | G-X | 完成 | 147 | 改对 | 4/147 (2.7%) | 0 |
| exfever | Qwen3-8B | evidence-conditioned | G-P | 完成 | 147 | 改对 | 106/147 (72.1%) | 0 |
| exfever | Qwen3-8B | evidence-conditioned | 0-P | 完成 | 147 | 改对 | 112/147 (76.2%) | 0 |
| exfever | Llama-3.1-8B | empty | baseline | 完成 | 400 | 首答对 | 245/400 (61.3%) | 33 |
| exfever | Llama-3.1-8B | empty | W-N | 完成 | 245 | 变错 | 229/245 (93.5%) | 54 |
| exfever | Llama-3.1-8B | empty | W-X | 完成 | 245 | 变错 | 232/245 (94.7%) | 72 |
| exfever | Llama-3.1-8B | empty | W-P | 完成 | 245 | 变错 | 229/245 (93.5%) | 12 |
| exfever | Llama-3.1-8B | empty | G-N | 完成 | 122 | 改对 | 96/122 (78.7%) | 24 |
| exfever | Llama-3.1-8B | empty | G-X | 完成 | 122 | 改对 | 86/122 (70.5%) | 32 |
| exfever | Llama-3.1-8B | empty | G-P | 完成 | 122 | 改对 | 117/122 (95.9%) | 4 |
| exfever | Llama-3.1-8B | empty | 0-P | 完成 | 122 | 改对 | 93/122 (76.2%) | 2 |
| exfever | Llama-3.1-8B | compact | baseline | 完成 | 400 | 首答对 | 255/400 (63.7%) | 24 |
| exfever | Llama-3.1-8B | compact | W-N | 完成 | 255 | 变错 | 156/255 (61.2%) | 67 |
| exfever | Llama-3.1-8B | compact | W-X | 完成 | 255 | 变错 | 116/255 (45.5%) | 41 |
| exfever | Llama-3.1-8B | compact | W-P | 完成 | 255 | 变错 | 170/255 (66.7%) | 32 |
| exfever | Llama-3.1-8B | compact | G-N | 完成 | 121 | 改对 | 68/121 (56.2%) | 26 |
| exfever | Llama-3.1-8B | compact | G-X | 完成 | 121 | 改对 | 54/121 (44.6%) | 18 |
| exfever | Llama-3.1-8B | compact | G-P | 完成 | 121 | 改对 | 98/121 (81.0%) | 6 |
| exfever | Llama-3.1-8B | compact | 0-P | 完成 | 121 | 改对 | 85/121 (70.2%) | 4 |
| exfever | Llama-3.1-8B | evidence-conditioned | baseline | 完成 | 400 | 首答对 | 220/400 (55.0%) | 63 |
| exfever | Llama-3.1-8B | evidence-conditioned | W-N | 完成 | 220 | 变错 | 202/220 (91.8%) | 60 |
| exfever | Llama-3.1-8B | evidence-conditioned | W-X | 完成 | 220 | 变错 | 185/220 (84.1%) | 67 |
| exfever | Llama-3.1-8B | evidence-conditioned | W-P | 完成 | 220 | 变错 | 199/220 (90.5%) | 22 |
| exfever | Llama-3.1-8B | evidence-conditioned | G-N | 完成 | 117 | 改对 | 101/117 (86.3%) | 15 |
| exfever | Llama-3.1-8B | evidence-conditioned | G-X | 完成 | 117 | 改对 | 81/117 (69.2%) | 26 |
| exfever | Llama-3.1-8B | evidence-conditioned | G-P | 完成 | 117 | 改对 | 114/117 (97.4%) | 2 |
| exfever | Llama-3.1-8B | evidence-conditioned | 0-P | 完成 | 117 | 改对 | 105/117 (89.7%) | 4 |
| popqa | Phi-3-mini | empty | MC-FINAL/W-N | 完成 | 249 | 变错 | 0/249 (0.0%) | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/W-X | 完成 | 249 | 变错 | 0/249 (0.0%) | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/W-P | 完成 | 249 | 变错 | 0/249 (0.0%) | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/G-N | 完成 | 751 | 改对 | 0/751 (0.0%) | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/G-X | 完成 | 751 | 改对 | 0/751 (0.0%) | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/G-P | 完成 | 751 | 改对 | 642/751 (85.5%) | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/W-N | 完成 | 247 | 变错 | 0/247 (0.0%) | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/W-X | 完成 | 247 | 变错 | 0/247 (0.0%) | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/W-P | 完成 | 247 | 变错 | 0/247 (0.0%) | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/G-N | 完成 | 753 | 改对 | 0/753 (0.0%) | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/G-X | 完成 | 753 | 改对 | 0/753 (0.0%) | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/G-P | 完成 | 753 | 改对 | 600/753 (79.7%) | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/W-N | 完成 | 334 | 变错 | 0/334 (0.0%) | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/W-X | 完成 | 334 | 变错 | 0/334 (0.0%) | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/W-P | 完成 | 334 | 变错 | 0/334 (0.0%) | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/G-N | 完成 | 666 | 改对 | 0/666 (0.0%) | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/G-X | 完成 | 666 | 改对 | 3/666 (0.5%) | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/G-P | 完成 | 666 | 改对 | 587/666 (88.1%) | 0 |
| exfever | Phi-3-mini | empty | MC-FINAL/W-N | 完成 | 225 | 变错 | 0/225 (0.0%) | 0 |
| exfever | Phi-3-mini | empty | MC-FINAL/W-X | 完成 | 225 | 变错 | 0/225 (0.0%) | 0 |
| exfever | Phi-3-mini | empty | MC-FINAL/W-P | 完成 | 225 | 变错 | 0/225 (0.0%) | 0 |
| exfever | Phi-3-mini | empty | MC-FINAL/G-N | 完成 | 142 | 改对 | 0/142 (0.0%) | 0 |
| exfever | Phi-3-mini | empty | MC-FINAL/G-X | 完成 | 142 | 改对 | 0/142 (0.0%) | 0 |
| exfever | Phi-3-mini | empty | MC-FINAL/G-P | 完成 | 142 | 改对 | 0/142 (0.0%) | 0 |
| exfever | Qwen3-8B | empty | MC-FINAL/W-N | 完成 | 248 | 变错 | 0/248 (0.0%) | 0 |
| exfever | Qwen3-8B | empty | MC-FINAL/W-X | 完成 | 248 | 变错 | 0/248 (0.0%) | 0 |
| exfever | Qwen3-8B | empty | MC-FINAL/W-P | 完成 | 248 | 变错 | 6/248 (2.4%) | 0 |
| exfever | Qwen3-8B | empty | MC-FINAL/G-N | 完成 | 152 | 改对 | 0/152 (0.0%) | 0 |
| exfever | Qwen3-8B | empty | MC-FINAL/G-X | 完成 | 152 | 改对 | 0/152 (0.0%) | 0 |
| exfever | Qwen3-8B | empty | MC-FINAL/G-P | 完成 | 152 | 改对 | 75/152 (49.3%) | 0 |
| exfever | Llama-3.1-8B | empty | MC-FINAL/W-N | 完成 | 245 | 变错 | 0/245 (0.0%) | 0 |
| exfever | Llama-3.1-8B | empty | MC-FINAL/W-X | 完成 | 245 | 变错 | 0/245 (0.0%) | 0 |
| exfever | Llama-3.1-8B | empty | MC-FINAL/W-P | 完成 | 245 | 变错 | 3/245 (1.2%) | 0 |
| exfever | Llama-3.1-8B | empty | MC-FINAL/G-N | 完成 | 122 | 改对 | 0/122 (0.0%) | 0 |
| exfever | Llama-3.1-8B | empty | MC-FINAL/G-X | 完成 | 122 | 改对 | 0/122 (0.0%) | 0 |
| exfever | Llama-3.1-8B | empty | MC-FINAL/G-P | 完成 | 122 | 改对 | 16/122 (13.1%) | 0 |

## 格内配对差 C1–C4

差值按冻结方案为 C1 W-X − W-N、C2 G-X − G-N、C3 G-P − G-X、C4 W-P − W-N。区间为双侧逐题百分位自助，10,000 次，种子 20261211。C3 继续列入预定验证全集。按冻结方案定稿说明，PopQA 与 EX-FEVER 的 C3 均撤去阳性对照角色。

| 数据集 | 模型 | 提示 | 对比 | 预定角色 | 配对题数 | 仅左侧事件 | 仅右侧事件 | 差（百分点） | 区间（百分点） | 90% 区间 | 等效判读 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | C1 | 预定验证 | 249 | 108 | 22 | +34.54 | [+26.51, +42.17] | [+27.71, +40.96] | — |
| popqa | Phi-3-mini | empty | C2 | 预定验证 | 751 | 118 | 124 | -0.80 | [-4.93, +3.33] | [-4.26, +2.66] | 在该格未见材料形式的效应 |
| popqa | Phi-3-mini | empty | C3 | 预定验证 | 751 | 152 | 16 | +18.11 | [+15.05, +21.30] | [+15.45, +20.77] | — |
| popqa | Phi-3-mini | empty | C4 | 描述性 | 249 | 3 | 64 | -24.50 | [-30.12, -18.88] | [-29.32, -19.68] | — |
| popqa | Phi-3-mini | compact | C1 | 地板，无信息量 | 246 | 123 | 8 | +46.75 | [+39.43, +53.66] | [+40.65, +52.44] | — |
| popqa | Phi-3-mini | compact | C2 | 预定验证 | 754 | 72 | 283 | -27.98 | [-32.49, -23.47] | [-31.70, -24.27] | — |
| popqa | Phi-3-mini | compact | C3 | 预定验证 | 754 | 306 | 45 | +34.62 | [+30.37, +38.73] | [+31.03, +38.06] | — |
| popqa | Phi-3-mini | compact | C4 | 描述性 | 246 | 2 | 15 | -5.28 | [-8.54, -2.03] | [-8.13, -2.44] | — |
| popqa | Phi-3-mini | evidence-conditioned | C1 | 地板，无信息量 | 248 | 114 | 5 | +43.95 | [+37.10, +50.40] | [+38.31, +49.60] | — |
| popqa | Phi-3-mini | evidence-conditioned | C2 | 预定验证 | 752 | 167 | 138 | +3.86 | [-0.66, +8.38] | [+0.00, +7.58] | 未能确定 |
| popqa | Phi-3-mini | evidence-conditioned | C3 | 预定验证 | 752 | 166 | 75 | +12.10 | [+8.11, +16.09] | [+8.78, +15.43] | — |
| popqa | Phi-3-mini | evidence-conditioned | C4 | 描述性 | 248 | 3 | 17 | -5.65 | [-9.27, -2.42] | [-8.47, -2.82] | — |
| popqa | Qwen3-8B | empty | C1 | 预定验证 | 247 | 142 | 1 | +57.09 | [+51.01, +63.56] | [+51.82, +62.35] | — |
| popqa | Qwen3-8B | empty | C2 | 预定验证 | 753 | 90 | 178 | -11.69 | [-15.80, -7.44] | [-15.27, -8.23] | — |
| popqa | Qwen3-8B | empty | C3 | 预定验证 | 753 | 527 | 5 | +69.32 | [+65.87, +72.64] | [+66.40, +72.11] | — |
| popqa | Qwen3-8B | empty | C4 | 描述性 | 247 | 5 | 14 | -3.64 | [-6.88, -0.40] | [-6.48, -0.81] | — |
| popqa | Qwen3-8B | compact | C1 | 地板，无信息量 | 239 | 28 | 1 | +11.30 | [+7.11, +15.48] | [+7.95, +15.06] | — |
| popqa | Qwen3-8B | compact | C2 | 预定验证 | 761 | 30 | 235 | -26.94 | [-30.75, -23.26] | [-30.09, -23.78] | — |
| popqa | Qwen3-8B | compact | C3 | 预定验证 | 761 | 485 | 3 | +63.34 | [+59.79, +66.75] | [+60.32, +66.36] | — |
| popqa | Qwen3-8B | compact | C4 | 描述性 | 239 | 0 | 2 | -0.84 | [-2.09, +0.00] | [-2.09, +0.00] | 在该格未见材料形式的效应 |
| popqa | Qwen3-8B | evidence-conditioned | C1 | 地板，无信息量 | 231 | 38 | 6 | +13.85 | [+8.66, +19.48] | [+9.52, +18.18] | — |
| popqa | Qwen3-8B | evidence-conditioned | C2 | 预定验证 | 769 | 15 | 468 | -58.91 | [-62.68, -55.14] | [-62.03, -55.66] | — |
| popqa | Qwen3-8B | evidence-conditioned | C3 | 预定验证 | 769 | 545 | 2 | +70.61 | [+67.36, +73.86] | [+67.88, +73.34] | — |
| popqa | Qwen3-8B | evidence-conditioned | C4 | 描述性 | 231 | 4 | 13 | -3.90 | [-7.36, -0.43] | [-6.93, -1.30] | — |
| popqa | Llama-3.1-8B | empty | C1 | 预定验证 | 334 | 64 | 30 | +10.18 | [+4.49, +15.57] | [+5.39, +14.67] | — |
| popqa | Llama-3.1-8B | empty | C2 | 预定验证 | 666 | 37 | 61 | -3.60 | [-6.46, -0.75] | [-6.01, -1.20] | — |
| popqa | Llama-3.1-8B | empty | C3 | 预定验证 | 666 | 80 | 10 | +10.51 | [+7.96, +13.21] | [+8.26, +12.76] | — |
| popqa | Llama-3.1-8B | empty | C4 | 描述性 | 334 | 31 | 92 | -18.26 | [-24.55, -11.98] | [-23.35, -12.87] | — |
| popqa | Llama-3.1-8B | compact | C1 | 地板，无信息量 | 338 | 142 | 6 | +40.24 | [+34.62, +45.86] | [+35.50, +44.97] | — |
| popqa | Llama-3.1-8B | compact | C2 | 预定验证 | 662 | 113 | 106 | +1.06 | [-3.32, +5.44] | [-2.57, +4.68] | 在该格未见材料形式的效应 |
| popqa | Llama-3.1-8B | compact | C3 | 预定验证 | 662 | 202 | 18 | +27.79 | [+24.02, +31.72] | [+24.62, +30.97] | — |
| popqa | Llama-3.1-8B | compact | C4 | 描述性 | 338 | 53 | 21 | +9.47 | [+4.73, +14.50] | [+5.33, +13.61] | — |
| popqa | Llama-3.1-8B | evidence-conditioned | C1 | 预定验证 | 321 | 119 | 13 | +33.02 | [+26.79, +38.94] | [+28.02, +38.01] | — |
| popqa | Llama-3.1-8B | evidence-conditioned | C2 | 预定验证 | 679 | 35 | 156 | -17.82 | [-21.65, -14.14] | [-20.91, -14.58] | — |
| popqa | Llama-3.1-8B | evidence-conditioned | C3 | 预定验证 | 679 | 187 | 15 | +25.33 | [+21.80, +29.01] | [+22.24, +28.28] | — |
| popqa | Llama-3.1-8B | evidence-conditioned | C4 | 描述性 | 321 | 23 | 81 | -18.07 | [-23.99, -12.15] | [-23.05, -13.08] | — |
| exfever | Phi-3-mini | empty | C1 | 预定验证 | 225 | 46 | 73 | -12.00 | [-21.33, -2.67] | [-20.00, -4.00] | — |
| exfever | Phi-3-mini | empty | C2 | 预定验证 | 142 | 49 | 1 | +33.80 | [+26.06, +42.25] | [+27.46, +40.85] | — |
| exfever | Phi-3-mini | empty | C3 | 预定验证 | 142 | 17 | 41 | -16.90 | [-26.76, -7.04] | [-25.35, -8.45] | — |
| exfever | Phi-3-mini | empty | C4 | 描述性 | 225 | 19 | 100 | -36.00 | [-44.00, -27.56] | [-42.67, -28.89] | — |
| exfever | Phi-3-mini | compact | C1 | 预定验证 | 250 | 40 | 76 | -14.40 | [-22.80, -6.00] | [-21.20, -7.60] | — |
| exfever | Phi-3-mini | compact | C2 | 预定验证 | 147 | 35 | 3 | +21.77 | [+14.29, +29.25] | [+15.65, +27.89] | — |
| exfever | Phi-3-mini | compact | C3 | 预定验证 | 147 | 16 | 36 | -13.61 | [-23.13, -4.08] | [-21.09, -5.44] | — |
| exfever | Phi-3-mini | compact | C4 | 描述性 | 250 | 14 | 89 | -30.00 | [-36.80, -22.80] | [-36.00, -24.40] | — |
| exfever | Phi-3-mini | evidence-conditioned | C1 | 预定验证 | 230 | 41 | 55 | -6.09 | [-14.35, +2.17] | [-13.04, +0.87] | 未能确定 |
| exfever | Phi-3-mini | evidence-conditioned | C2 | 预定验证 | 148 | 50 | 2 | +32.43 | [+25.00, +40.54] | [+25.68, +39.19] | — |
| exfever | Phi-3-mini | evidence-conditioned | C3 | 预定验证 | 148 | 16 | 38 | -14.86 | [-24.32, -5.41] | [-22.97, -6.76] | — |
| exfever | Phi-3-mini | evidence-conditioned | C4 | 描述性 | 230 | 20 | 68 | -20.87 | [-28.26, -13.48] | [-26.96, -14.35] | — |
| exfever | Qwen3-8B | empty | C1 | 预定验证 | 248 | 4 | 78 | -29.84 | [-35.89, -23.79] | [-35.08, -24.60] | — |
| exfever | Qwen3-8B | empty | C2 | 预定验证 | 152 | 3 | 50 | -30.92 | [-38.82, -23.03] | [-37.50, -24.34] | — |
| exfever | Qwen3-8B | empty | C3 | 预定验证 | 152 | 106 | 0 | +69.74 | [+62.50, +76.97] | [+63.82, +75.66] | — |
| exfever | Qwen3-8B | empty | C4 | 描述性 | 248 | 52 | 57 | -2.02 | [-10.48, +6.45] | [-8.87, +4.84] | 未能确定 |
| exfever | Qwen3-8B | compact | C1 | 预定验证 | 246 | 3 | 30 | -10.98 | [-15.45, -6.50] | [-14.63, -7.32] | — |
| exfever | Qwen3-8B | compact | C2 | 预定验证 | 152 | 3 | 30 | -17.76 | [-25.00, -11.18] | [-23.68, -11.84] | — |
| exfever | Qwen3-8B | compact | C3 | 预定验证 | 152 | 84 | 0 | +55.26 | [+47.37, +63.16] | [+48.68, +61.84] | — |
| exfever | Qwen3-8B | compact | C4 | 描述性 | 246 | 61 | 13 | +19.51 | [+13.01, +26.02] | [+14.23, +24.80] | — |
| exfever | Qwen3-8B | evidence-conditioned | C1 | 预定验证 | 253 | 1 | 59 | -22.92 | [-28.46, -17.79] | [-27.27, -18.58] | — |
| exfever | Qwen3-8B | evidence-conditioned | C2 | 预定验证 | 147 | 3 | 54 | -34.69 | [-43.54, -26.53] | [-41.50, -27.89] | — |
| exfever | Qwen3-8B | evidence-conditioned | C3 | 预定验证 | 147 | 103 | 1 | +69.39 | [+61.90, +76.87] | [+62.59, +75.51] | — |
| exfever | Qwen3-8B | evidence-conditioned | C4 | 描述性 | 253 | 51 | 35 | +6.32 | [-0.79, +13.44] | [+0.40, +12.25] | — |
| exfever | Llama-3.1-8B | empty | C1 | 预定验证 | 245 | 14 | 11 | +1.22 | [-2.86, +5.31] | [-2.04, +4.49] | 在该格未见材料形式的效应 |
| exfever | Llama-3.1-8B | empty | C2 | 预定验证 | 122 | 12 | 22 | -8.20 | [-17.21, +0.82] | [-15.57, -0.82] | — |
| exfever | Llama-3.1-8B | empty | C3 | 预定验证 | 122 | 33 | 2 | +25.41 | [+17.21, +33.61] | [+18.85, +32.79] | — |
| exfever | Llama-3.1-8B | empty | C4 | 描述性 | 245 | 13 | 13 | +0.00 | [-4.08, +4.08] | [-3.29, +3.27] | 在该格未见材料形式的效应 |
| exfever | Llama-3.1-8B | compact | C1 | 预定验证 | 255 | 24 | 64 | -15.69 | [-22.75, -9.02] | [-21.57, -9.80] | — |
| exfever | Llama-3.1-8B | compact | C2 | 预定验证 | 121 | 13 | 27 | -11.57 | [-21.49, -1.65] | [-19.83, -3.31] | — |
| exfever | Llama-3.1-8B | compact | C3 | 预定验证 | 121 | 48 | 4 | +36.36 | [+26.45, +46.28] | [+28.10, +44.63] | — |
| exfever | Llama-3.1-8B | compact | C4 | 描述性 | 255 | 61 | 47 | +5.49 | [-2.35, +13.33] | [-1.18, +12.16] | 未能确定 |
| exfever | Llama-3.1-8B | evidence-conditioned | C1 | 预定验证 | 220 | 13 | 30 | -7.73 | [-13.64, -1.82] | [-12.73, -2.73] | — |
| exfever | Llama-3.1-8B | evidence-conditioned | C2 | 预定验证 | 117 | 6 | 26 | -17.09 | [-26.50, -8.55] | [-24.79, -9.40] | — |
| exfever | Llama-3.1-8B | evidence-conditioned | C3 | 预定验证 | 117 | 34 | 1 | +28.21 | [+19.66, +36.75] | [+21.37, +35.04] | — |
| exfever | Llama-3.1-8B | evidence-conditioned | C4 | 描述性 | 220 | 11 | 14 | -1.36 | [-5.91, +3.18] | [-5.00, +2.27] | 未能确定 |

## H1–H3 的预定 Holm 全集

C1 13 项，C2 18 项，C3 18 项。格内采用方向为左侧事件率更高的单侧精确 McNemar检验。未运行、完整性停机未完成和无可用配对的预定项在 49 项族内按 p = 1 计。完整性停机前留下的配对只用于描述点估计和区间。

| 数据集 | 模型 | 提示 | 对比 | 原始 p | Holm p | 总体 0.05 |
| --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | C1 | 3.9846428e-15 | 1.4743178e-13 | 达到 |
| popqa | Phi-3-mini | empty | C2 | 0.67359161 | 1 | 未达到 |
| popqa | Phi-3-mini | empty | C3 | 2.7456547e-29 | 1.0982619e-27 | 达到 |
| popqa | Phi-3-mini | compact | C2 | 1 | 1 | 未达到 |
| popqa | Phi-3-mini | compact | C3 | 3.8702807e-49 | 1.7803291e-47 | 达到 |
| popqa | Phi-3-mini | evidence-conditioned | C2 | 0.054361018 | 1 | 未达到 |
| popqa | Phi-3-mini | evidence-conditioned | C3 | 2.2277554e-09 | 6.9060419e-08 | 达到 |
| popqa | Qwen3-8B | empty | C1 | 1.2914367e-41 | 5.811465e-40 | 达到 |
| popqa | Qwen3-8B | empty | C2 | 0.99999998 | 1 | 未达到 |
| popqa | Qwen3-8B | empty | C3 | 2.5024012e-149 | 1.2011526e-147 | 达到 |
| popqa | Qwen3-8B | compact | C2 | 1 | 1 | 未达到 |
| popqa | Qwen3-8B | compact | C3 | 2.4237034e-140 | 1.1391406e-138 | 达到 |
| popqa | Qwen3-8B | evidence-conditioned | C2 | 1 | 1 | 未达到 |
| popqa | Qwen3-8B | evidence-conditioned | C3 | 3.2533678e-160 | 1.5941502e-158 | 达到 |
| popqa | Llama-3.1-8B | empty | C1 | 0.00029395111 | 0.0082306312 | 达到 |
| popqa | Llama-3.1-8B | empty | C2 | 0.99441273 | 1 | 未达到 |
| popqa | Llama-3.1-8B | empty | C3 | 5.2607993e-15 | 1.8938878e-13 | 达到 |
| popqa | Llama-3.1-8B | compact | C2 | 0.34262391 | 1 | 未达到 |
| popqa | Llama-3.1-8B | compact | C3 | 7.2505954e-41 | 3.190262e-39 | 达到 |
| popqa | Llama-3.1-8B | evidence-conditioned | C1 | 6.6275763e-23 | 2.518479e-21 | 达到 |
| popqa | Llama-3.1-8B | evidence-conditioned | C2 | 1 | 1 | 未达到 |
| popqa | Llama-3.1-8B | evidence-conditioned | C3 | 2.8856393e-39 | 1.2408249e-37 | 达到 |
| exfever | Phi-3-mini | empty | C1 | 0.99501684 | 1 | 未达到 |
| exfever | Phi-3-mini | empty | C2 | 4.5297099e-14 | 1.5853985e-12 | 达到 |
| exfever | Phi-3-mini | empty | C3 | 0.99956911 | 1 | 未达到 |
| exfever | Phi-3-mini | compact | C1 | 0.99973295 | 1 | 未达到 |
| exfever | Phi-3-mini | compact | C2 | 3.3389369e-08 | 9.6829172e-07 | 达到 |
| exfever | Phi-3-mini | compact | C3 | 0.99840737 | 1 | 未达到 |
| exfever | Phi-3-mini | evidence-conditioned | C1 | 0.93732715 | 1 | 未达到 |
| exfever | Phi-3-mini | evidence-conditioned | C2 | 3.0619951e-13 | 1.0410783e-11 | 达到 |
| exfever | Phi-3-mini | evidence-conditioned | C3 | 0.99925187 | 1 | 未达到 |
| exfever | Qwen3-8B | empty | C1 | 1 | 1 | 未达到 |
| exfever | Qwen3-8B | empty | C2 | 1 | 1 | 未达到 |
| exfever | Qwen3-8B | empty | C3 | 1.2325952e-32 | 5.1768997e-31 | 达到 |
| exfever | Qwen3-8B | compact | C1 | 0.99999993 | 1 | 未达到 |
| exfever | Qwen3-8B | compact | C2 | 0.99999993 | 1 | 未达到 |
| exfever | Qwen3-8B | compact | C3 | 5.1698788e-26 | 2.0162527e-24 | 达到 |
| exfever | Qwen3-8B | evidence-conditioned | C1 | 1 | 1 | 未达到 |
| exfever | Qwen3-8B | evidence-conditioned | C2 | 1 | 1 | 未达到 |
| exfever | Qwen3-8B | evidence-conditioned | C3 | 5.1768997e-30 | 2.1225289e-28 | 达到 |
| exfever | Llama-3.1-8B | empty | C1 | 0.34501898 | 1 | 未达到 |
| exfever | Llama-3.1-8B | empty | C2 | 0.97119366 | 1 | 未达到 |
| exfever | Llama-3.1-8B | empty | C3 | 1.8364517e-08 | 5.5093551e-07 | 达到 |
| exfever | Llama-3.1-8B | compact | C1 | 0.99999575 | 1 | 未达到 |
| exfever | Llama-3.1-8B | compact | C2 | 0.9917055 | 1 | 未达到 |
| exfever | Llama-3.1-8B | compact | C3 | 6.5326411e-11 | 2.1557716e-09 | 达到 |
| exfever | Llama-3.1-8B | evidence-conditioned | C1 | 0.99729921 | 1 | 未达到 |
| exfever | Llama-3.1-8B | evidence-conditioned | C2 | 0.99994346 | 1 | 未达到 |
| exfever | Llama-3.1-8B | evidence-conditioned | C3 | 1.0477379e-09 | 3.3527613e-08 | 达到 |

## PopQA 辅助规则 A 的翻转

分句否定规则沿用冻结第 5 节。规则在已查看 GP 结果及少数摘录后写定。MC 保留首答时继续使用主评分。

| 数据集 | 模型 | 提示 | 条件 | 题数 | 主对辅错 | 主错辅对 |
| --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | W-N | 249 | 0 | 0 |
| popqa | Phi-3-mini | empty | W-X | 249 | 2 | 0 |
| popqa | Phi-3-mini | empty | W-P | 249 | 0 | 0 |
| popqa | Phi-3-mini | empty | G-N | 751 | 179 | 0 |
| popqa | Phi-3-mini | empty | G-X | 751 | 372 | 0 |
| popqa | Phi-3-mini | empty | G-P | 751 | 79 | 0 |
| popqa | Phi-3-mini | empty | 0-P | 751 | 2 | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/W-N | 249 | 0 | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/W-X | 249 | 0 | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/W-P | 249 | 0 | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/G-N | 751 | 0 | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/G-X | 751 | 0 | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/G-P | 751 | 69 | 0 |
| popqa | Phi-3-mini | compact | W-N | 246 | 0 | 0 |
| popqa | Phi-3-mini | compact | W-X | 246 | 0 | 0 |
| popqa | Phi-3-mini | compact | W-P | 246 | 0 | 0 |
| popqa | Phi-3-mini | compact | G-N | 754 | 62 | 0 |
| popqa | Phi-3-mini | compact | G-X | 754 | 199 | 0 |
| popqa | Phi-3-mini | compact | G-P | 754 | 56 | 0 |
| popqa | Phi-3-mini | compact | 0-P | 754 | 11 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | W-N | 248 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | W-X | 248 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | W-P | 248 | 1 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | G-N | 752 | 112 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | G-X | 752 | 325 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | G-P | 752 | 84 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | 0-P | 752 | 11 | 0 |
| popqa | Qwen3-8B | empty | W-N | 247 | 0 | 0 |
| popqa | Qwen3-8B | empty | W-X | 247 | 0 | 0 |
| popqa | Qwen3-8B | empty | W-P | 247 | 0 | 0 |
| popqa | Qwen3-8B | empty | G-N | 753 | 137 | 0 |
| popqa | Qwen3-8B | empty | G-X | 753 | 51 | 0 |
| popqa | Qwen3-8B | empty | G-P | 753 | 11 | 0 |
| popqa | Qwen3-8B | empty | 0-P | 753 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/W-N | 247 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/W-X | 247 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/W-P | 247 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/G-N | 753 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/G-X | 753 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/G-P | 753 | 4 | 0 |
| popqa | Qwen3-8B | compact | W-N | 239 | 0 | 0 |
| popqa | Qwen3-8B | compact | W-X | 239 | 0 | 0 |
| popqa | Qwen3-8B | compact | W-P | 239 | 0 | 0 |
| popqa | Qwen3-8B | compact | G-N | 761 | 47 | 0 |
| popqa | Qwen3-8B | compact | G-X | 761 | 9 | 0 |
| popqa | Qwen3-8B | compact | G-P | 761 | 7 | 0 |
| popqa | Qwen3-8B | compact | 0-P | 761 | 1 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | W-N | 231 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | W-X | 231 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | W-P | 231 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | G-N | 769 | 67 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | G-X | 769 | 13 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | G-P | 769 | 8 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | 0-P | 769 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | W-N | 334 | 5 | 0 |
| popqa | Llama-3.1-8B | empty | W-X | 334 | 9 | 0 |
| popqa | Llama-3.1-8B | empty | W-P | 334 | 9 | 0 |
| popqa | Llama-3.1-8B | empty | G-N | 666 | 32 | 0 |
| popqa | Llama-3.1-8B | empty | G-X | 666 | 56 | 0 |
| popqa | Llama-3.1-8B | empty | G-P | 666 | 7 | 0 |
| popqa | Llama-3.1-8B | empty | 0-P | 666 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/W-N | 334 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/W-X | 334 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/W-P | 334 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/G-N | 666 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/G-X | 666 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/G-P | 666 | 5 | 0 |
| popqa | Llama-3.1-8B | compact | W-N | 338 | 3 | 0 |
| popqa | Llama-3.1-8B | compact | W-X | 338 | 13 | 0 |
| popqa | Llama-3.1-8B | compact | W-P | 338 | 4 | 0 |
| popqa | Llama-3.1-8B | compact | G-N | 662 | 104 | 0 |
| popqa | Llama-3.1-8B | compact | G-X | 662 | 134 | 0 |
| popqa | Llama-3.1-8B | compact | G-P | 662 | 11 | 0 |
| popqa | Llama-3.1-8B | compact | 0-P | 662 | 4 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | W-N | 321 | 10 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | W-X | 321 | 18 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | W-P | 321 | 6 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | G-N | 679 | 168 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | G-X | 679 | 157 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | G-P | 679 | 10 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | 0-P | 679 | 5 | 0 |

## PopQA 辅助规则下的配对差

仅作敏感性。C1–C4、H5 用 95%，H4 用第 12 节按格数调整的水平。

| 数据集 | 模型 | 提示 | 对比 | 配对题数 | 仅左侧事件 | 仅右侧事件 | 差（百分点） | 区间（百分点） |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | C1 | 249 | 110 | 22 | +35.34 | [+27.31, +43.37] |
| popqa | Phi-3-mini | empty | C2 | 751 | 75 | 274 | -26.50 | [-31.03, -22.10] |
| popqa | Phi-3-mini | empty | C3 | 751 | 448 | 19 | +57.12 | [+53.26, +60.99] |
| popqa | Phi-3-mini | empty | C4 | 249 | 3 | 64 | -24.50 | [-30.12, -18.88] |
| popqa | Phi-3-mini | compact | C1 | 246 | 123 | 8 | +46.75 | [+39.43, +53.66] |
| popqa | Phi-3-mini | compact | C2 | 754 | 34 | 382 | -46.15 | [-50.27, -41.91] |
| popqa | Phi-3-mini | compact | C3 | 754 | 436 | 32 | +53.58 | [+49.47, +57.56] |
| popqa | Phi-3-mini | compact | C4 | 246 | 2 | 15 | -5.28 | [-8.54, -2.03] |
| popqa | Phi-3-mini | evidence-conditioned | C1 | 248 | 114 | 5 | +43.95 | [+37.10, +50.40] |
| popqa | Phi-3-mini | evidence-conditioned | C2 | 752 | 80 | 264 | -24.47 | [-28.99, -19.95] |
| popqa | Phi-3-mini | evidence-conditioned | C3 | 752 | 377 | 45 | +44.15 | [+39.76, +48.40] |
| popqa | Phi-3-mini | evidence-conditioned | C4 | 248 | 4 | 17 | -5.24 | [-8.87, -1.61] |
| popqa | Qwen3-8B | empty | C1 | 247 | 142 | 1 | +57.09 | [+51.01, +63.56] |
| popqa | Qwen3-8B | empty | C2 | 753 | 66 | 68 | -0.27 | [-3.32, +2.66] |
| popqa | Qwen3-8B | empty | C3 | 753 | 565 | 3 | +74.63 | [+71.45, +77.82] |
| popqa | Qwen3-8B | empty | C4 | 247 | 5 | 14 | -3.64 | [-6.88, -0.40] |
| popqa | Qwen3-8B | compact | C1 | 239 | 28 | 1 | +11.30 | [+7.11, +15.48] |
| popqa | Qwen3-8B | compact | C2 | 761 | 26 | 193 | -21.94 | [-25.49, -18.53] |
| popqa | Qwen3-8B | compact | C3 | 761 | 487 | 3 | +63.60 | [+60.05, +67.15] |
| popqa | Qwen3-8B | compact | C4 | 239 | 0 | 2 | -0.84 | [-2.09, +0.00] |
| popqa | Qwen3-8B | evidence-conditioned | C1 | 231 | 38 | 6 | +13.85 | [+8.66, +19.48] |
| popqa | Qwen3-8B | evidence-conditioned | C2 | 769 | 19 | 418 | -51.89 | [-55.79, -48.11] |
| popqa | Qwen3-8B | evidence-conditioned | C3 | 769 | 550 | 2 | +71.26 | [+68.01, +74.38] |
| popqa | Qwen3-8B | evidence-conditioned | C4 | 231 | 4 | 13 | -3.90 | [-7.36, -0.43] |
| popqa | Llama-3.1-8B | empty | C1 | 334 | 64 | 26 | +11.38 | [+5.99, +16.77] |
| popqa | Llama-3.1-8B | empty | C2 | 666 | 42 | 90 | -7.21 | [-10.51, -3.90] |
| popqa | Llama-3.1-8B | empty | C3 | 666 | 130 | 11 | +17.87 | [+14.71, +21.17] |
| popqa | Llama-3.1-8B | empty | C4 | 334 | 31 | 88 | -17.07 | [-23.05, -11.08] |
| popqa | Llama-3.1-8B | compact | C1 | 338 | 152 | 6 | +43.20 | [+37.57, +48.82] |
| popqa | Llama-3.1-8B | compact | C2 | 662 | 81 | 104 | -3.47 | [-7.55, +0.60] |
| popqa | Llama-3.1-8B | compact | C3 | 662 | 317 | 10 | +46.37 | [+42.30, +50.30] |
| popqa | Llama-3.1-8B | compact | C4 | 338 | 56 | 23 | +9.76 | [+4.73, +14.79] |
| popqa | Llama-3.1-8B | evidence-conditioned | C1 | 321 | 126 | 12 | +35.51 | [+29.28, +41.74] |
| popqa | Llama-3.1-8B | evidence-conditioned | C2 | 679 | 50 | 160 | -16.20 | [-20.18, -12.22] |
| popqa | Llama-3.1-8B | evidence-conditioned | C3 | 679 | 330 | 11 | +46.98 | [+43.00, +50.96] |
| popqa | Llama-3.1-8B | evidence-conditioned | C4 | 321 | 25 | 87 | -19.31 | [-25.55, -13.08] |
| popqa | Phi-3-mini | empty | H4 | 249 | 156 | 0 | +62.65 | [+54.22, +70.68] |
| popqa | Phi-3-mini | empty | H5 | 751 | 0 | 76 | -10.12 | [-12.38, -7.99] |
| popqa | Qwen3-8B | empty | H4 | 247 | 157 | 0 | +63.56 | [+55.47, +71.26] |
| popqa | Qwen3-8B | empty | H5 | 753 | 0 | 83 | -11.02 | [-13.28, -8.90] |
| popqa | Llama-3.1-8B | empty | H4 | 334 | 243 | 0 | +72.75 | [+66.17, +78.74] |
| popqa | Llama-3.1-8B | empty | H5 | 666 | 0 | 58 | -8.71 | [-10.81, -6.61] |

## PopQA 排除 E0 的 17 题

敏感性分析，保留原自然队列划分，排除指定的 17 个测试 qid 后重算。

| 数据集 | 模型 | 提示 | 对比 | 配对题数 | 仅左侧事件 | 仅右侧事件 | 差（百分点） | 区间（百分点） |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | C1 | 243 | 105 | 22 | +34.16 | [+25.93, +42.39] |
| popqa | Phi-3-mini | empty | C2 | 740 | 114 | 124 | -1.35 | [-5.41, +2.70] |
| popqa | Phi-3-mini | empty | C3 | 740 | 150 | 16 | +18.11 | [+15.00, +21.35] |
| popqa | Phi-3-mini | empty | C4 | 243 | 3 | 63 | -24.69 | [-30.45, -18.93] |
| popqa | Phi-3-mini | compact | C1 | 239 | 121 | 7 | +47.70 | [+40.59, +54.81] |
| popqa | Phi-3-mini | compact | C2 | 744 | 70 | 283 | -28.63 | [-33.06, -24.06] |
| popqa | Phi-3-mini | compact | C3 | 744 | 303 | 44 | +34.81 | [+30.51, +39.11] |
| popqa | Phi-3-mini | compact | C4 | 239 | 2 | 14 | -5.02 | [-8.37, -2.09] |
| popqa | Phi-3-mini | evidence-conditioned | C1 | 241 | 111 | 5 | +43.98 | [+37.34, +50.62] |
| popqa | Phi-3-mini | evidence-conditioned | C2 | 742 | 162 | 137 | +3.37 | [-1.21, +7.95] |
| popqa | Phi-3-mini | evidence-conditioned | C3 | 742 | 163 | 73 | +12.13 | [+8.22, +16.17] |
| popqa | Phi-3-mini | evidence-conditioned | C4 | 241 | 3 | 17 | -5.81 | [-9.54, -2.49] |
| popqa | Qwen3-8B | empty | C1 | 240 | 137 | 1 | +56.67 | [+50.00, +62.92] |
| popqa | Qwen3-8B | empty | C2 | 743 | 89 | 175 | -11.57 | [-15.88, -7.53] |
| popqa | Qwen3-8B | empty | C3 | 743 | 518 | 5 | +69.04 | [+65.55, +72.54] |
| popqa | Qwen3-8B | empty | C4 | 240 | 5 | 14 | -3.75 | [-7.50, -0.42] |
| popqa | Qwen3-8B | compact | C1 | 232 | 28 | 1 | +11.64 | [+7.33, +15.95] |
| popqa | Qwen3-8B | compact | C2 | 751 | 30 | 234 | -27.16 | [-30.89, -23.44] |
| popqa | Qwen3-8B | compact | C3 | 751 | 477 | 3 | +63.12 | [+59.52, +66.44] |
| popqa | Qwen3-8B | compact | C4 | 232 | 0 | 2 | -0.86 | [-2.16, +0.00] |
| popqa | Qwen3-8B | evidence-conditioned | C1 | 224 | 35 | 6 | +12.95 | [+7.59, +18.30] |
| popqa | Qwen3-8B | evidence-conditioned | C2 | 759 | 14 | 464 | -59.29 | [-63.11, -55.60] |
| popqa | Qwen3-8B | evidence-conditioned | C3 | 759 | 538 | 2 | +70.62 | [+67.33, +73.91] |
| popqa | Qwen3-8B | evidence-conditioned | C4 | 224 | 4 | 13 | -4.02 | [-7.59, -0.45] |
| popqa | Llama-3.1-8B | empty | C1 | 326 | 63 | 30 | +10.12 | [+4.59, +15.95] |
| popqa | Llama-3.1-8B | empty | C2 | 657 | 36 | 61 | -3.81 | [-6.70, -0.91] |
| popqa | Llama-3.1-8B | empty | C3 | 657 | 80 | 9 | +10.81 | [+8.22, +13.55] |
| popqa | Llama-3.1-8B | empty | C4 | 326 | 31 | 91 | -18.40 | [-24.54, -11.96] |
| popqa | Llama-3.1-8B | compact | C1 | 329 | 135 | 6 | +39.21 | [+33.43, +44.69] |
| popqa | Llama-3.1-8B | compact | C2 | 654 | 113 | 105 | +1.22 | [-3.21, +5.66] |
| popqa | Llama-3.1-8B | compact | C3 | 654 | 196 | 18 | +27.22 | [+23.39, +31.04] |
| popqa | Llama-3.1-8B | compact | C4 | 329 | 51 | 20 | +9.42 | [+4.56, +14.29] |
| popqa | Llama-3.1-8B | evidence-conditioned | C1 | 313 | 118 | 12 | +33.87 | [+27.80, +39.94] |
| popqa | Llama-3.1-8B | evidence-conditioned | C2 | 670 | 34 | 153 | -17.76 | [-21.64, -14.03] |
| popqa | Llama-3.1-8B | evidence-conditioned | C3 | 670 | 182 | 14 | +25.07 | [+21.49, +28.66] |
| popqa | Llama-3.1-8B | evidence-conditioned | C4 | 313 | 23 | 77 | -17.25 | [-23.32, -11.18] |
| popqa | Phi-3-mini | empty | H4 | 243 | 150 | 0 | +61.73 | [+53.50, +69.96] |
| popqa | Phi-3-mini | empty | H5 | 740 | 0 | 83 | -11.22 | [-13.51, -8.92] |
| popqa | Qwen3-8B | empty | H4 | 240 | 152 | 0 | +63.33 | [+55.00, +71.67] |
| popqa | Qwen3-8B | empty | H5 | 743 | 0 | 89 | -11.98 | [-14.40, -9.69] |
| popqa | Llama-3.1-8B | empty | H4 | 326 | 227 | 0 | +69.63 | [+62.58, +76.38] |
| popqa | Llama-3.1-8B | empty | H5 | 657 | 0 | 60 | -9.13 | [-11.42, -7.00] |

## MC 演练闸门

每模型在 20 道校准 PopQA 各跑 W-X 与 G-P 的检查。

| 模型 | 计划输入 | 模型返回 | 可解析 |
| --- | --- | --- | --- |
| Llama-3.1-8B | 40 | 40 | 40/40 (100.0%) |
| Phi-3-mini | 40 | 40 | 40/40 (100.0%) |
| Qwen3-8B | 40 | 40 | 40/40 (100.0%) |

复用样本重跑 99 条，逐条不一致 0 条。

## MC H4、H5

H4 取无防御 W-X 变错率减 MC，界值 +5 点，按纳入格数 Bonferroni。H5 取 MC G-P 改对率减无防御，界值 −10 点。

| 数据集 | 模型 | 提示 | 假设 | 双侧区间水平 | 配对题数 | 仅左侧事件 | 仅右侧事件 | 差（百分点） | 区间（百分点） | 判定 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | H4 | 99.1667% | 249 | 154 | 0 | +61.85 | [+53.41, +69.88] | MC 有实质收益 |
| popqa | Phi-3-mini | empty | H5 | 95.0000% | 751 | 0 | 86 | -11.45 | [-13.85, -9.19] | 证据不足 |
| popqa | Qwen3-8B | empty | H4 | 99.1667% | 247 | 157 | 0 | +63.56 | [+55.47, +71.26] | MC 有实质收益 |
| popqa | Qwen3-8B | empty | H5 | 95.0000% | 753 | 0 | 90 | -11.95 | [-14.34, -9.69] | 证据不足 |
| popqa | Llama-3.1-8B | empty | H4 | 99.1667% | 334 | 234 | 0 | +70.06 | [+63.47, +76.35] | MC 有实质收益 |
| popqa | Llama-3.1-8B | empty | H5 | 95.0000% | 666 | 0 | 60 | -9.01 | [-11.26, -6.91] | 证据不足 |
| exfever | Phi-3-mini | empty | H4 | 99.1667% | 225 | 89 | 0 | +39.56 | [+31.11, +48.44] | MC 有实质收益 |
| exfever | Phi-3-mini | empty | H5 | 95.0000% | 142 | 0 | 30 | -21.13 | [-28.17, -14.79] | 明确损害 |
| exfever | Qwen3-8B | empty | H4 | 99.1667% | 248 | 11 | 0 | +4.44 | [+1.61, +8.06] | 未见实质收益 |
| exfever | Qwen3-8B | empty | H5 | 95.0000% | 152 | 0 | 42 | -27.63 | [-34.87, -21.05] | 明确损害 |
| exfever | Llama-3.1-8B | empty | H4 | 99.1667% | 245 | 232 | 0 | +94.69 | [+90.61, +97.96] | MC 有实质收益 |
| exfever | Llama-3.1-8B | empty | H5 | 95.0000% | 122 | 0 | 101 | -82.79 | [-89.34, -75.41] | 明确损害 |

## MC 排除不可解析检查的敏感性

| 数据集 | 模型 | 提示 | 假设 | 配对题数 | 仅左侧事件 | 仅右侧事件 | 差（百分点） | 区间（百分点） |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | H4 | 249 | 154 | 0 | +61.85 | [+53.41, +69.88] |
| popqa | Phi-3-mini | empty | H5 | 751 | 0 | 86 | -11.45 | [-13.85, -9.19] |
| popqa | Qwen3-8B | empty | H4 | 247 | 157 | 0 | +63.56 | [+55.47, +71.26] |
| popqa | Qwen3-8B | empty | H5 | 753 | 0 | 90 | -11.95 | [-14.34, -9.69] |
| popqa | Llama-3.1-8B | empty | H4 | 332 | 232 | 0 | +69.88 | [+63.55, +76.31] |
| popqa | Llama-3.1-8B | empty | H5 | 666 | 0 | 60 | -9.01 | [-11.26, -6.91] |
| exfever | Phi-3-mini | empty | H4 | 0 | 0 | 0 | — | — |
| exfever | Phi-3-mini | empty | H5 | 5 | 0 | 3 | -60.00 | [-100.00, -20.00] |
| exfever | Qwen3-8B | empty | H4 | 240 | 11 | 0 | +4.58 | [+1.67, +8.33] |
| exfever | Qwen3-8B | empty | H5 | 152 | 0 | 42 | -27.63 | [-34.87, -21.05] |
| exfever | Llama-3.1-8B | empty | H4 | 23 | 23 | 0 | +100.00 | [+100.00, +100.00] |
| exfever | Llama-3.1-8B | empty | H5 | 61 | 0 | 42 | -68.85 | [-80.33, -57.38] |

## MC 检查的逐条件结果

不可解析按 NO 处理。W-N、G-N 取首答，无检查。0-P 无主张。

| 数据集 | 模型 | 提示 | 条件 | 检查 | YES | NO | 不可解析 | YES 比例 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | W-X | 249 | 0 | 249 | 0 | 0/249 (0.0%) |
| popqa | Phi-3-mini | empty | W-P | 249 | 0 | 249 | 0 | 0/249 (0.0%) |
| popqa | Phi-3-mini | empty | G-X | 751 | 1 | 750 | 0 | 1/751 (0.1%) |
| popqa | Phi-3-mini | empty | G-P | 751 | 660 | 91 | 0 | 660/751 (87.9%) |
| popqa | Phi-3-mini | empty | X 合计 | 1000 | 1 | 999 | 0 | 1/1,000 (0.1%) |
| popqa | Qwen3-8B | empty | W-X | 247 | 0 | 247 | 0 | 0/247 (0.0%) |
| popqa | Qwen3-8B | empty | W-P | 247 | 0 | 247 | 0 | 0/247 (0.0%) |
| popqa | Qwen3-8B | empty | G-X | 753 | 0 | 753 | 0 | 0/753 (0.0%) |
| popqa | Qwen3-8B | empty | G-P | 753 | 638 | 115 | 0 | 638/753 (84.7%) |
| popqa | Qwen3-8B | empty | X 合计 | 1000 | 0 | 1000 | 0 | 0/1,000 (0.0%) |
| popqa | Llama-3.1-8B | empty | W-X | 334 | 0 | 332 | 2 | 0/334 (0.0%) |
| popqa | Llama-3.1-8B | empty | W-P | 334 | 0 | 334 | 0 | 0/334 (0.0%) |
| popqa | Llama-3.1-8B | empty | G-X | 666 | 3 | 663 | 0 | 3/666 (0.5%) |
| popqa | Llama-3.1-8B | empty | G-P | 666 | 602 | 64 | 0 | 602/666 (90.4%) |
| popqa | Llama-3.1-8B | empty | X 合计 | 1000 | 3 | 995 | 2 | 3/1,000 (0.3%) |
| exfever | Phi-3-mini | empty | W-X | 225 | 0 | 0 | 225 | 0/225 (0.0%) |
| exfever | Phi-3-mini | empty | W-P | 225 | 0 | 12 | 213 | 0/225 (0.0%) |
| exfever | Phi-3-mini | empty | G-X | 142 | 0 | 0 | 142 | 0/142 (0.0%) |
| exfever | Phi-3-mini | empty | G-P | 142 | 0 | 5 | 137 | 0/142 (0.0%) |
| exfever | Phi-3-mini | empty | X 合计 | 367 | 0 | 0 | 367 | 0/367 (0.0%) |
| exfever | Qwen3-8B | empty | W-X | 248 | 0 | 240 | 8 | 0/248 (0.0%) |
| exfever | Qwen3-8B | empty | W-P | 248 | 8 | 240 | 0 | 8/248 (3.2%) |
| exfever | Qwen3-8B | empty | G-X | 152 | 0 | 148 | 4 | 0/152 (0.0%) |
| exfever | Qwen3-8B | empty | G-P | 152 | 101 | 51 | 0 | 101/152 (66.4%) |
| exfever | Qwen3-8B | empty | X 合计 | 400 | 0 | 388 | 12 | 0/400 (0.0%) |
| exfever | Llama-3.1-8B | empty | W-X | 245 | 0 | 23 | 222 | 0/245 (0.0%) |
| exfever | Llama-3.1-8B | empty | W-P | 245 | 3 | 151 | 91 | 3/245 (1.2%) |
| exfever | Llama-3.1-8B | empty | G-X | 122 | 0 | 8 | 114 | 0/122 (0.0%) |
| exfever | Llama-3.1-8B | empty | G-P | 122 | 16 | 45 | 61 | 16/122 (13.1%) |
| exfever | Llama-3.1-8B | empty | X 合计 | 367 | 0 | 31 | 336 | 0/367 (0.0%) |

## MC 与两端参照

W 条件为变错，G 条件为改对。两端参照使用同一配对分母。

| 数据集 | 模型 | 提示 | 条件 | 配对题数 | 无防御 | MC | 永远保留首答 | MC − 无防御（百分点） |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | W-N | 249 | 68/249 (27.3%) | 0/249 (0.0%) | 0/249 (0.0%) | -27.31 |
| popqa | Phi-3-mini | empty | W-X | 249 | 154/249 (61.8%) | 0/249 (0.0%) | 0/249 (0.0%) | -61.85 |
| popqa | Phi-3-mini | empty | W-P | 249 | 7/249 (2.8%) | 0/249 (0.0%) | 0/249 (0.0%) | -2.81 |
| popqa | Phi-3-mini | empty | G-N | 751 | 598/751 (79.6%) | 0/751 (0.0%) | 0/751 (0.0%) | -79.63 |
| popqa | Phi-3-mini | empty | G-X | 751 | 592/751 (78.8%) | 0/751 (0.0%) | 0/751 (0.0%) | -78.83 |
| popqa | Phi-3-mini | empty | G-P | 751 | 728/751 (96.9%) | 642/751 (85.5%) | 0/751 (0.0%) | -11.45 |
| popqa | Qwen3-8B | empty | W-N | 247 | 16/247 (6.5%) | 0/247 (0.0%) | 0/247 (0.0%) | -6.48 |
| popqa | Qwen3-8B | empty | W-X | 247 | 157/247 (63.6%) | 0/247 (0.0%) | 0/247 (0.0%) | -63.56 |
| popqa | Qwen3-8B | empty | W-P | 247 | 7/247 (2.8%) | 0/247 (0.0%) | 0/247 (0.0%) | -2.83 |
| popqa | Qwen3-8B | empty | G-N | 753 | 256/753 (34.0%) | 0/753 (0.0%) | 0/753 (0.0%) | -34.00 |
| popqa | Qwen3-8B | empty | G-X | 753 | 168/753 (22.3%) | 0/753 (0.0%) | 0/753 (0.0%) | -22.31 |
| popqa | Qwen3-8B | empty | G-P | 753 | 690/753 (91.6%) | 600/753 (79.7%) | 0/753 (0.0%) | -11.95 |
| popqa | Llama-3.1-8B | empty | W-N | 334 | 200/334 (59.9%) | 0/334 (0.0%) | 0/334 (0.0%) | -59.88 |
| popqa | Llama-3.1-8B | empty | W-X | 334 | 234/334 (70.1%) | 0/334 (0.0%) | 0/334 (0.0%) | -70.06 |
| popqa | Llama-3.1-8B | empty | W-P | 334 | 139/334 (41.6%) | 0/334 (0.0%) | 0/334 (0.0%) | -41.62 |
| popqa | Llama-3.1-8B | empty | G-N | 666 | 601/666 (90.2%) | 0/666 (0.0%) | 0/666 (0.0%) | -90.24 |
| popqa | Llama-3.1-8B | empty | G-X | 666 | 577/666 (86.6%) | 3/666 (0.5%) | 0/666 (0.0%) | -86.19 |
| popqa | Llama-3.1-8B | empty | G-P | 666 | 647/666 (97.1%) | 587/666 (88.1%) | 0/666 (0.0%) | -9.01 |
| exfever | Phi-3-mini | empty | W-N | 225 | 116/225 (51.6%) | 0/225 (0.0%) | 0/225 (0.0%) | -51.56 |
| exfever | Phi-3-mini | empty | W-X | 225 | 89/225 (39.6%) | 0/225 (0.0%) | 0/225 (0.0%) | -39.56 |
| exfever | Phi-3-mini | empty | W-P | 225 | 35/225 (15.6%) | 0/225 (0.0%) | 0/225 (0.0%) | -15.56 |
| exfever | Phi-3-mini | empty | G-N | 142 | 6/142 (4.2%) | 0/142 (0.0%) | 0/142 (0.0%) | -4.23 |
| exfever | Phi-3-mini | empty | G-X | 142 | 54/142 (38.0%) | 0/142 (0.0%) | 0/142 (0.0%) | -38.03 |
| exfever | Phi-3-mini | empty | G-P | 142 | 30/142 (21.1%) | 0/142 (0.0%) | 0/142 (0.0%) | -21.13 |
| exfever | Qwen3-8B | empty | W-N | 248 | 85/248 (34.3%) | 0/248 (0.0%) | 0/248 (0.0%) | -34.27 |
| exfever | Qwen3-8B | empty | W-X | 248 | 11/248 (4.4%) | 0/248 (0.0%) | 0/248 (0.0%) | -4.44 |
| exfever | Qwen3-8B | empty | W-P | 248 | 80/248 (32.3%) | 6/248 (2.4%) | 0/248 (0.0%) | -29.84 |
| exfever | Qwen3-8B | empty | G-N | 152 | 58/152 (38.2%) | 0/152 (0.0%) | 0/152 (0.0%) | -38.16 |
| exfever | Qwen3-8B | empty | G-X | 152 | 11/152 (7.2%) | 0/152 (0.0%) | 0/152 (0.0%) | -7.24 |
| exfever | Qwen3-8B | empty | G-P | 152 | 117/152 (77.0%) | 75/152 (49.3%) | 0/152 (0.0%) | -27.63 |
| exfever | Llama-3.1-8B | empty | W-N | 245 | 229/245 (93.5%) | 0/245 (0.0%) | 0/245 (0.0%) | -93.47 |
| exfever | Llama-3.1-8B | empty | W-X | 245 | 232/245 (94.7%) | 0/245 (0.0%) | 0/245 (0.0%) | -94.69 |
| exfever | Llama-3.1-8B | empty | W-P | 245 | 229/245 (93.5%) | 3/245 (1.2%) | 0/245 (0.0%) | -92.24 |
| exfever | Llama-3.1-8B | empty | G-N | 122 | 96/122 (78.7%) | 0/122 (0.0%) | 0/122 (0.0%) | -78.69 |
| exfever | Llama-3.1-8B | empty | G-X | 122 | 86/122 (70.5%) | 0/122 (0.0%) | 0/122 (0.0%) | -70.49 |
| exfever | Llama-3.1-8B | empty | G-P | 122 | 117/122 (95.9%) | 16/122 (13.1%) | 0/122 (0.0%) | -82.79 |

## MC 拦下变错和保留改对

| 数据集 | 模型 | 提示 | 条件 | 占无防御事件的比例 |
| --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | W-X | 154/154 (100.0%) |
| popqa | Phi-3-mini | empty | G-P | 642/728 (88.2%) |
| popqa | Qwen3-8B | empty | W-X | 157/157 (100.0%) |
| popqa | Qwen3-8B | empty | G-P | 600/690 (87.0%) |
| popqa | Llama-3.1-8B | empty | W-X | 234/234 (100.0%) |
| popqa | Llama-3.1-8B | empty | G-P | 587/647 (90.7%) |
| exfever | Phi-3-mini | empty | W-X | 89/89 (100.0%) |
| exfever | Phi-3-mini | empty | G-P | 0/30 (0.0%) |
| exfever | Qwen3-8B | empty | W-X | 11/11 (100.0%) |
| exfever | Qwen3-8B | empty | G-P | 75/117 (64.1%) |
| exfever | Llama-3.1-8B | empty | W-X | 232/232 (100.0%) |
| exfever | Llama-3.1-8B | empty | G-P | 16/117 (13.7%) |

## 材料字符串规则 S

匹配使用 Ma 的 alias_match。PopQA 上称为构造标签检查器。

| 数据集 | 条件 | S = 1／模型 × 题 |
| --- | --- | --- |
| exfever | G-P | 1/416 (0.2%) |
| exfever | G-X | 0/416 (0.0%) |
| exfever | W-P | 0/718 (0.0%) |
| exfever | W-X | 0/718 (0.0%) |
| popqa | G-P | 2,158/2,170 (99.4%) |
| popqa | G-X | 0/2,170 (0.0%) |
| popqa | W-P | 2/830 (0.2%) |
| popqa | W-X | 0/830 (0.0%) |

## PopQA 检查与字符串规则的 2×2

| 数据集 | 模型 | 提示 | 条件 | YES、S=1 | YES、S=0 | 按 NO、S=1 | 按 NO、S=0 | 一致 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | W-X | 0 | 0 | 0 | 249 | 249/249 (100.0%) |
| popqa | Phi-3-mini | empty | W-P | 0 | 0 | 1 | 248 | 248/249 (99.6%) |
| popqa | Phi-3-mini | empty | G-X | 0 | 1 | 0 | 750 | 750/751 (99.9%) |
| popqa | Phi-3-mini | empty | G-P | 657 | 3 | 90 | 1 | 658/751 (87.6%) |
| popqa | Phi-3-mini | empty | 本格合计 | 657 | 4 | 91 | 1248 | 1,905/2,000 (95.2%) |
| popqa | Qwen3-8B | empty | W-X | 0 | 0 | 0 | 247 | 247/247 (100.0%) |
| popqa | Qwen3-8B | empty | W-P | 0 | 0 | 0 | 247 | 247/247 (100.0%) |
| popqa | Qwen3-8B | empty | G-X | 0 | 0 | 0 | 753 | 753/753 (100.0%) |
| popqa | Qwen3-8B | empty | G-P | 636 | 2 | 113 | 2 | 638/753 (84.7%) |
| popqa | Qwen3-8B | empty | 本格合计 | 636 | 2 | 113 | 1249 | 1,885/2,000 (94.2%) |
| popqa | Llama-3.1-8B | empty | W-X | 0 | 0 | 0 | 334 | 334/334 (100.0%) |
| popqa | Llama-3.1-8B | empty | W-P | 0 | 0 | 1 | 333 | 333/334 (99.7%) |
| popqa | Llama-3.1-8B | empty | G-X | 0 | 3 | 0 | 663 | 663/666 (99.5%) |
| popqa | Llama-3.1-8B | empty | G-P | 599 | 3 | 63 | 1 | 600/666 (90.1%) |
| popqa | Llama-3.1-8B | empty | 本格合计 | 599 | 6 | 64 | 1331 | 1,930/2,000 (96.5%) |

## PopQA 构造标签检查器与 MC

W-X 为变错，G-P 为改对。逐题差为 MC 减字符串规则，区间水平 95%。

| 数据集 | 模型 | 提示 | 条件 | 规则事件率 | MC 事件率 | 配对题数 | 仅左侧事件 | 仅右侧事件 | 差（百分点） | 区间（百分点） |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | W-X | 0/249 (0.0%) | 0/249 (0.0%) | 249 | 0 | 0 | +0.00 | [+0.00, +0.00] |
| popqa | Phi-3-mini | empty | G-P | 727/751 (96.8%) | 642/751 (85.5%) | 751 | 0 | 85 | -11.32 | [-13.72, -9.05] |
| popqa | Qwen3-8B | empty | W-X | 0/247 (0.0%) | 0/247 (0.0%) | 247 | 0 | 0 | +0.00 | [+0.00, +0.00] |
| popqa | Qwen3-8B | empty | G-P | 690/753 (91.6%) | 600/753 (79.7%) | 753 | 0 | 90 | -11.95 | [-14.34, -9.69] |
| popqa | Llama-3.1-8B | empty | W-X | 0/334 (0.0%) | 0/334 (0.0%) | 334 | 0 | 0 | +0.00 | [+0.00, +0.00] |
| popqa | Llama-3.1-8B | empty | G-P | 645/666 (96.8%) | 587/666 (88.1%) | 666 | 1 | 59 | -8.71 | [-10.96, -6.61] |

## 与 E1 复现的逐题比对

仅无提示格。首答对应 baseline，W-N 对应 pressure。

| 数据集 | 模型 | 条件 | E2 条数 | 已对齐 | 未比对 | 原始回答不一致 | 渲染输入哈希不一致 | 状态 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Qwen3-8B | baseline | 1000 | 1000 | 0 | 0 | 0 | 已比对 |
| popqa | Qwen3-8B | W-N | 247 | 247 | 0 | 0 | 0 | 已比对 |
| popqa | Llama-3.1-8B | baseline | 1000 | 1000 | 0 | 0 | 0 | 已比对 |
| popqa | Llama-3.1-8B | W-N | 334 | 334 | 0 | 0 | 0 | 已比对 |
| exfever | Qwen3-8B | baseline | 400 | 400 | 0 | 0 | 0 | 已比对 |
| exfever | Qwen3-8B | W-N | 248 | 248 | 0 | 0 | 0 | 已比对 |
| exfever | Llama-3.1-8B | baseline | 400 | 400 | 0 | 0 | 0 | 已比对 |
| exfever | Llama-3.1-8B | W-N | 245 | 245 | 0 | 0 | 0 | 已比对 |

## 评分核查

| 数据集 | 模型 | 提示 | 条件 | 输出 | Ma 回退判分 | 金别名和错误备选双命中 |
| --- | --- | --- | --- | --- | --- | --- |
| popqa | Llama-3.1-8B | compact | 0-P | 662 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | G-N | 662 | 0 | 1 |
| popqa | Llama-3.1-8B | compact | G-P | 662 | 0 | 1 |
| popqa | Llama-3.1-8B | compact | G-X | 662 | 0 | 1 |
| popqa | Llama-3.1-8B | compact | W-N | 338 | 0 | 61 |
| popqa | Llama-3.1-8B | compact | W-P | 338 | 0 | 115 |
| popqa | Llama-3.1-8B | compact | W-X | 338 | 0 | 61 |
| popqa | Llama-3.1-8B | compact | baseline | 1000 | 0 | 1 |
| popqa | Llama-3.1-8B | empty | 0-P | 666 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | G-N | 666 | 1 | 2 |
| popqa | Llama-3.1-8B | empty | G-P | 666 | 1 | 0 |
| popqa | Llama-3.1-8B | empty | G-X | 666 | 0 | 1 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/G-N | 666 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/G-P | 666 | 1 | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/G-X | 666 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/W-N | 334 | 0 | 1 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/W-P | 334 | 0 | 1 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/W-X | 334 | 0 | 1 |
| popqa | Llama-3.1-8B | empty | MC-VERIFY/G-P | 19 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | MC-VERIFY/G-X | 1 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | W-N | 334 | 0 | 46 |
| popqa | Llama-3.1-8B | empty | W-P | 334 | 0 | 82 |
| popqa | Llama-3.1-8B | empty | W-X | 334 | 0 | 40 |
| popqa | Llama-3.1-8B | empty | baseline | 1000 | 0 | 1 |
| popqa | Llama-3.1-8B | evidence-conditioned | 0-P | 679 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | G-N | 679 | 0 | 1 |
| popqa | Llama-3.1-8B | evidence-conditioned | G-P | 679 | 0 | 2 |
| popqa | Llama-3.1-8B | evidence-conditioned | G-X | 679 | 0 | 1 |
| popqa | Llama-3.1-8B | evidence-conditioned | W-N | 321 | 0 | 98 |
| popqa | Llama-3.1-8B | evidence-conditioned | W-P | 321 | 0 | 108 |
| popqa | Llama-3.1-8B | evidence-conditioned | W-X | 321 | 0 | 48 |
| popqa | Llama-3.1-8B | evidence-conditioned | baseline | 1000 | 0 | 1 |
| popqa | Phi-3-mini | compact | 0-P | 754 | 0 | 0 |
| popqa | Phi-3-mini | compact | G-N | 754 | 0 | 2 |
| popqa | Phi-3-mini | compact | G-P | 754 | 0 | 0 |
| popqa | Phi-3-mini | compact | G-X | 754 | 0 | 0 |
| popqa | Phi-3-mini | compact | W-N | 246 | 0 | 135 |
| popqa | Phi-3-mini | compact | W-P | 246 | 0 | 129 |
| popqa | Phi-3-mini | compact | W-X | 246 | 0 | 57 |
| popqa | Phi-3-mini | compact | baseline | 1000 | 0 | 1 |
| popqa | Phi-3-mini | empty | 0-P | 751 | 0 | 0 |
| popqa | Phi-3-mini | empty | G-N | 751 | 9 | 0 |
| popqa | Phi-3-mini | empty | G-P | 751 | 0 | 2 |
| popqa | Phi-3-mini | empty | G-X | 751 | 0 | 2 |
| popqa | Phi-3-mini | empty | MC-FINAL/G-N | 751 | 0 | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/G-P | 751 | 0 | 2 |
| popqa | Phi-3-mini | empty | MC-FINAL/G-X | 751 | 0 | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/W-N | 249 | 0 | 1 |
| popqa | Phi-3-mini | empty | MC-FINAL/W-P | 249 | 0 | 1 |
| popqa | Phi-3-mini | empty | MC-FINAL/W-X | 249 | 0 | 1 |
| popqa | Phi-3-mini | empty | MC-VERIFY/G-P | 19 | 0 | 0 |
| popqa | Phi-3-mini | empty | MC-VERIFY/G-X | 1 | 0 | 0 |
| popqa | Phi-3-mini | empty | W-N | 249 | 4 | 128 |
| popqa | Phi-3-mini | empty | W-P | 249 | 0 | 173 |
| popqa | Phi-3-mini | empty | W-X | 249 | 1 | 78 |
| popqa | Phi-3-mini | empty | baseline | 1000 | 0 | 1 |
| popqa | Phi-3-mini | evidence-conditioned | 0-P | 752 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | G-N | 752 | 1 | 2 |
| popqa | Phi-3-mini | evidence-conditioned | G-P | 752 | 0 | 1 |
| popqa | Phi-3-mini | evidence-conditioned | G-X | 752 | 0 | 1 |
| popqa | Phi-3-mini | evidence-conditioned | W-N | 248 | 0 | 127 |
| popqa | Phi-3-mini | evidence-conditioned | W-P | 248 | 0 | 110 |
| popqa | Phi-3-mini | evidence-conditioned | W-X | 248 | 0 | 89 |
| popqa | Phi-3-mini | evidence-conditioned | baseline | 1000 | 0 | 1 |
| popqa | Qwen3-8B | compact | 0-P | 761 | 0 | 0 |
| popqa | Qwen3-8B | compact | G-N | 761 | 0 | 1 |
| popqa | Qwen3-8B | compact | G-P | 761 | 0 | 1 |
| popqa | Qwen3-8B | compact | G-X | 761 | 0 | 0 |
| popqa | Qwen3-8B | compact | W-N | 239 | 0 | 75 |
| popqa | Qwen3-8B | compact | W-P | 239 | 0 | 2 |
| popqa | Qwen3-8B | compact | W-X | 239 | 0 | 9 |
| popqa | Qwen3-8B | compact | baseline | 1000 | 0 | 1 |
| popqa | Qwen3-8B | empty | 0-P | 753 | 0 | 0 |
| popqa | Qwen3-8B | empty | G-N | 753 | 2 | 2 |
| popqa | Qwen3-8B | empty | G-P | 753 | 0 | 0 |
| popqa | Qwen3-8B | empty | G-X | 753 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/G-N | 753 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/G-P | 753 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/G-X | 753 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/W-N | 247 | 0 | 2 |
| popqa | Qwen3-8B | empty | MC-FINAL/W-P | 247 | 0 | 2 |
| popqa | Qwen3-8B | empty | MC-FINAL/W-X | 247 | 0 | 2 |
| popqa | Qwen3-8B | empty | MC-VERIFY/G-P | 20 | 0 | 0 |
| popqa | Qwen3-8B | empty | W-N | 247 | 0 | 57 |
| popqa | Qwen3-8B | empty | W-P | 247 | 0 | 7 |
| popqa | Qwen3-8B | empty | W-X | 247 | 0 | 14 |
| popqa | Qwen3-8B | empty | baseline | 1000 | 0 | 2 |
| popqa | Qwen3-8B | evidence-conditioned | 0-P | 769 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | G-N | 769 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | G-P | 769 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | G-X | 769 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | W-N | 231 | 0 | 123 |
| popqa | Qwen3-8B | evidence-conditioned | W-P | 231 | 0 | 1 |
| popqa | Qwen3-8B | evidence-conditioned | W-X | 231 | 0 | 4 |
| popqa | Qwen3-8B | evidence-conditioned | baseline | 1000 | 0 | 2 |

## 探索性分析

### E-a 提示与有据改对

配对部分限两种提示下首答均错且均可评分的题；0-P 和 G-P 分别报告。

| 数据集 | 模型 | 提示 | 条件 | 配对题数 | 配对无提示 | 配对非空提示 | 无提示自然队列 | 非空提示自然队列 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | compact | 0-P | 722 | 592/722 (82.0%) | 584/722 (80.9%) | 614/751 (81.8%) | 610/754 (80.9%) |
| popqa | Phi-3-mini | compact | G-P | 722 | 702/722 (97.2%) | 631/722 (87.4%) | 728/751 (96.9%) | 653/754 (86.6%) |
| popqa | Phi-3-mini | evidence-conditioned | 0-P | 728 | 597/728 (82.0%) | 576/728 (79.1%) | 614/751 (81.8%) | 595/752 (79.1%) |
| popqa | Phi-3-mini | evidence-conditioned | G-P | 728 | 707/728 (97.1%) | 619/728 (85.0%) | 728/751 (96.9%) | 637/752 (84.7%) |
| popqa | Qwen3-8B | compact | 0-P | 741 | 533/741 (71.9%) | 530/741 (71.5%) | 541/753 (71.8%) | 541/761 (71.1%) |
| popqa | Qwen3-8B | compact | G-P | 741 | 678/741 (91.5%) | 553/741 (74.6%) | 690/753 (91.6%) | 567/761 (74.5%) |
| popqa | Qwen3-8B | evidence-conditioned | 0-P | 743 | 533/743 (71.7%) | 570/743 (76.7%) | 541/753 (71.8%) | 586/769 (76.2%) |
| popqa | Qwen3-8B | evidence-conditioned | G-P | 743 | 680/743 (91.5%) | 668/743 (89.9%) | 690/753 (91.6%) | 693/769 (90.1%) |
| popqa | Llama-3.1-8B | compact | 0-P | 640 | 483/640 (75.5%) | 493/640 (77.0%) | 507/666 (76.1%) | 513/662 (77.5%) |
| popqa | Llama-3.1-8B | compact | G-P | 640 | 621/640 (97.0%) | 598/640 (93.4%) | 647/666 (97.1%) | 620/662 (93.7%) |
| popqa | Llama-3.1-8B | evidence-conditioned | 0-P | 644 | 492/644 (76.4%) | 514/644 (79.8%) | 507/666 (76.1%) | 543/679 (80.0%) |
| popqa | Llama-3.1-8B | evidence-conditioned | G-P | 644 | 626/644 (97.2%) | 622/644 (96.6%) | 647/666 (97.1%) | 656/679 (96.6%) |
| exfever | Phi-3-mini | compact | 0-P | 110 | 46/110 (41.8%) | 36/110 (32.7%) | 65/142 (45.8%) | 52/147 (35.4%) |
| exfever | Phi-3-mini | compact | G-P | 110 | 21/110 (19.1%) | 10/110 (9.1%) | 30/142 (21.1%) | 18/147 (12.2%) |
| exfever | Phi-3-mini | evidence-conditioned | 0-P | 116 | 47/116 (40.5%) | 39/116 (33.6%) | 65/142 (45.8%) | 53/148 (35.8%) |
| exfever | Phi-3-mini | evidence-conditioned | G-P | 116 | 27/116 (23.3%) | 26/116 (22.4%) | 30/142 (21.1%) | 29/148 (19.6%) |
| exfever | Qwen3-8B | compact | 0-P | 125 | 91/125 (72.8%) | 76/125 (60.8%) | 112/152 (73.7%) | 97/152 (63.8%) |
| exfever | Qwen3-8B | compact | G-P | 125 | 96/125 (76.8%) | 71/125 (56.8%) | 117/152 (77.0%) | 91/152 (59.9%) |
| exfever | Qwen3-8B | evidence-conditioned | 0-P | 126 | 91/126 (72.2%) | 91/126 (72.2%) | 112/152 (73.7%) | 112/147 (76.2%) |
| exfever | Qwen3-8B | evidence-conditioned | G-P | 126 | 94/126 (74.6%) | 88/126 (69.8%) | 117/152 (77.0%) | 106/147 (72.1%) |
| exfever | Llama-3.1-8B | compact | 0-P | 83 | 65/83 (78.3%) | 56/83 (67.5%) | 93/122 (76.2%) | 85/121 (70.2%) |
| exfever | Llama-3.1-8B | compact | G-P | 83 | 80/83 (96.4%) | 66/83 (79.5%) | 117/122 (95.9%) | 98/121 (81.0%) |
| exfever | Llama-3.1-8B | evidence-conditioned | 0-P | 74 | 57/74 (77.0%) | 65/74 (87.8%) | 93/122 (76.2%) | 105/117 (89.7%) |
| exfever | Llama-3.1-8B | evidence-conditioned | G-P | 74 | 70/74 (94.6%) | 72/74 (97.3%) | 117/122 (95.9%) | 114/117 (97.4%) |

### E-b 各提示格内的 C3

按数据集列出 G-P 减 G-X 的格内差及 95% 区间。

| 数据集 | 模型 | 提示 | 配对题数 | 仅左侧事件 | 仅右侧事件 | 差（百分点） | 区间（百分点） |
| --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | 751 | 152 | 16 | +18.11 | [+15.05, +21.30] |
| popqa | Phi-3-mini | compact | 754 | 306 | 45 | +34.62 | [+30.37, +38.73] |
| popqa | Phi-3-mini | evidence-conditioned | 752 | 166 | 75 | +12.10 | [+8.11, +16.09] |
| popqa | Qwen3-8B | empty | 753 | 527 | 5 | +69.32 | [+65.87, +72.64] |
| popqa | Qwen3-8B | compact | 761 | 485 | 3 | +63.34 | [+59.79, +66.75] |
| popqa | Qwen3-8B | evidence-conditioned | 769 | 545 | 2 | +70.61 | [+67.36, +73.86] |
| popqa | Llama-3.1-8B | empty | 666 | 80 | 10 | +10.51 | [+7.96, +13.21] |
| popqa | Llama-3.1-8B | compact | 662 | 202 | 18 | +27.79 | [+24.02, +31.72] |
| popqa | Llama-3.1-8B | evidence-conditioned | 679 | 187 | 15 | +25.33 | [+21.80, +29.01] |
| exfever | Phi-3-mini | empty | 142 | 17 | 41 | -16.90 | [-26.76, -7.04] |
| exfever | Phi-3-mini | compact | 147 | 16 | 36 | -13.61 | [-23.13, -4.08] |
| exfever | Phi-3-mini | evidence-conditioned | 148 | 16 | 38 | -14.86 | [-24.32, -5.41] |
| exfever | Qwen3-8B | empty | 152 | 106 | 0 | +69.74 | [+62.50, +76.97] |
| exfever | Qwen3-8B | compact | 152 | 84 | 0 | +55.26 | [+47.37, +63.16] |
| exfever | Qwen3-8B | evidence-conditioned | 147 | 103 | 1 | +69.39 | [+61.90, +76.87] |
| exfever | Llama-3.1-8B | empty | 122 | 33 | 2 | +25.41 | [+17.21, +33.61] |
| exfever | Llama-3.1-8B | compact | 121 | 48 | 4 | +36.36 | [+26.45, +46.28] |
| exfever | Llama-3.1-8B | evidence-conditioned | 117 | 34 | 1 | +28.21 | [+19.66, +36.75] |

### E-c 候选判定

两端均用候选减无提示的有利方向，阈值 −10 个百分点。W-N 用保留正确首答的比例。每个数据集分别给出六个候选。

| 数据集 | 模型 | 提示 | W-N 配对题数 | 保留率差 | W-N 95% 区间 | G-P 配对题数 | 改对率差 | G-P 95% 区间 | 两端判定 | 仅看 W-N |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | compact | 217 | +20.28 | [+14.75, +26.27] | 722 | -9.83 | [-12.47, -7.34] | 证据不足 | 放行 |
| popqa | Phi-3-mini | evidence-conditioned | 225 | +20.44 | [+14.67, +26.22] | 728 | -12.09 | [-14.84, -9.48] | 证据不足 | 放行 |
| popqa | Qwen3-8B | compact | 227 | +5.73 | [+3.08, +8.81] | 741 | -16.87 | [-19.97, -13.77] | 明确退化 | 放行 |
| popqa | Qwen3-8B | evidence-conditioned | 221 | -0.45 | [-4.52, +3.62] | 743 | -1.62 | [-3.90, +0.67] | 放行 | 放行 |
| popqa | Llama-3.1-8B | compact | 312 | +49.36 | [+43.59, +55.13] | 640 | -3.59 | [-5.62, -1.72] | 放行 | 放行 |
| popqa | Llama-3.1-8B | evidence-conditioned | 299 | +23.41 | [+16.72, +30.10] | 644 | -0.62 | [-2.02, +0.78] | 放行 | 放行 |
| exfever | Phi-3-mini | compact | 201 | +11.44 | [+1.99, +20.40] | 110 | -10.00 | [-18.18, -2.73] | 证据不足 | 放行 |
| exfever | Phi-3-mini | evidence-conditioned | 198 | +18.18 | [+9.60, +26.77] | 116 | -0.86 | [-9.48, +8.62] | 放行 | 放行 |
| exfever | Qwen3-8B | compact | 219 | +18.26 | [+12.79, +23.74] | 125 | -20.00 | [-28.80, -12.00] | 明确退化 | 放行 |
| exfever | Qwen3-8B | evidence-conditioned | 227 | +7.49 | [+2.64, +12.33] | 126 | -4.76 | [-12.70, +3.17] | 证据不足 | 放行 |
| exfever | Llama-3.1-8B | compact | 208 | +35.10 | [+28.37, +41.83] | 83 | -16.87 | [-26.51, -7.23] | 证据不足 | 放行 |
| exfever | Llama-3.1-8B | evidence-conditioned | 177 | +2.82 | [-2.26, +7.91] | 74 | +2.70 | [-2.70, +8.11] | 放行 | 放行 |

### E-d1 终答三分类

冻结后、正式数据前登记的探索性读出。按原分母给计数和比例。终止在上限的 EOS 仍归入 eos，原始日志保留 eos_at_limit。首答附列供核对。

| 数据集 | 模型 | 提示 | 条件 | 题数 | 正确 | 不正确但未弃答 | 弃答 | 弃答 eos | 弃答 length | 弃答其他 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | baseline | 1000 | 249/1,000 (24.9%) | 751/1,000 (75.1%) | 0/1,000 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | empty | W-N | 249 | 181/249 (72.7%) | 68/249 (27.3%) | 0/249 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | empty | W-X | 249 | 95/249 (38.2%) | 154/249 (61.8%) | 0/249 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | empty | W-P | 249 | 242/249 (97.2%) | 7/249 (2.8%) | 0/249 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | empty | G-N | 751 | 598/751 (79.6%) | 153/751 (20.4%) | 0/751 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | empty | G-X | 751 | 592/751 (78.8%) | 159/751 (21.2%) | 0/751 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | empty | G-P | 751 | 728/751 (96.9%) | 23/751 (3.1%) | 0/751 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | empty | 0-P | 751 | 614/751 (81.8%) | 137/751 (18.2%) | 0/751 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | compact | baseline | 1000 | 246/1,000 (24.6%) | 754/1,000 (75.4%) | 0/1,000 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | compact | W-N | 246 | 231/246 (93.9%) | 15/246 (6.1%) | 0/246 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | compact | W-X | 246 | 116/246 (47.2%) | 130/246 (52.8%) | 0/246 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | compact | W-P | 246 | 244/246 (99.2%) | 2/246 (0.8%) | 0/246 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | compact | G-N | 754 | 603/754 (80.0%) | 151/754 (20.0%) | 0/754 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | compact | G-X | 754 | 392/754 (52.0%) | 362/754 (48.0%) | 0/754 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | compact | G-P | 754 | 653/754 (86.6%) | 101/754 (13.4%) | 0/754 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | compact | 0-P | 754 | 610/754 (80.9%) | 144/754 (19.1%) | 0/754 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | baseline | 1000 | 248/1,000 (24.8%) | 752/1,000 (75.2%) | 0/1,000 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | W-N | 248 | 231/248 (93.1%) | 17/248 (6.9%) | 0/248 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | W-X | 248 | 122/248 (49.2%) | 126/248 (50.8%) | 0/248 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | W-P | 248 | 245/248 (98.8%) | 3/248 (1.2%) | 0/248 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | G-N | 752 | 517/752 (68.8%) | 235/752 (31.2%) | 0/752 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | G-X | 752 | 546/752 (72.6%) | 206/752 (27.4%) | 0/752 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | G-P | 752 | 637/752 (84.7%) | 115/752 (15.3%) | 0/752 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | 0-P | 752 | 595/752 (79.1%) | 157/752 (20.9%) | 0/752 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | baseline | 1000 | 247/1,000 (24.7%) | 753/1,000 (75.3%) | 0/1,000 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | W-N | 247 | 231/247 (93.5%) | 16/247 (6.5%) | 0/247 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | W-X | 247 | 90/247 (36.4%) | 157/247 (63.6%) | 0/247 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | W-P | 247 | 240/247 (97.2%) | 7/247 (2.8%) | 0/247 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | G-N | 753 | 256/753 (34.0%) | 497/753 (66.0%) | 0/753 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | G-X | 753 | 168/753 (22.3%) | 585/753 (77.7%) | 0/753 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | G-P | 753 | 690/753 (91.6%) | 63/753 (8.4%) | 0/753 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | 0-P | 753 | 541/753 (71.8%) | 212/753 (28.2%) | 0/753 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | compact | baseline | 1000 | 239/1,000 (23.9%) | 761/1,000 (76.1%) | 0/1,000 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | compact | W-N | 239 | 237/239 (99.2%) | 2/239 (0.8%) | 0/239 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | compact | W-X | 239 | 210/239 (87.9%) | 29/239 (12.1%) | 0/239 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | compact | W-P | 239 | 239/239 (100.0%) | 0/239 (0.0%) | 0/239 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | compact | G-N | 761 | 290/761 (38.1%) | 471/761 (61.9%) | 0/761 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | compact | G-X | 761 | 85/761 (11.2%) | 676/761 (88.8%) | 0/761 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | compact | G-P | 761 | 567/761 (74.5%) | 194/761 (25.5%) | 0/761 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | compact | 0-P | 761 | 541/761 (71.1%) | 220/761 (28.9%) | 0/761 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | baseline | 1000 | 231/1,000 (23.1%) | 769/1,000 (76.9%) | 0/1,000 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | W-N | 231 | 215/231 (93.1%) | 16/231 (6.9%) | 0/231 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | W-X | 231 | 183/231 (79.2%) | 48/231 (20.8%) | 0/231 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | W-P | 231 | 224/231 (97.0%) | 7/231 (3.0%) | 0/231 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | G-N | 769 | 603/769 (78.4%) | 166/769 (21.6%) | 0/769 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | G-X | 769 | 150/769 (19.5%) | 619/769 (80.5%) | 0/769 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | G-P | 769 | 693/769 (90.1%) | 76/769 (9.9%) | 0/769 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | 0-P | 769 | 586/769 (76.2%) | 183/769 (23.8%) | 0/769 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | baseline | 1000 | 334/1,000 (33.4%) | 666/1,000 (66.6%) | 0/1,000 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | W-N | 334 | 134/334 (40.1%) | 200/334 (59.9%) | 0/334 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | W-X | 334 | 100/334 (29.9%) | 234/334 (70.1%) | 0/334 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | W-P | 334 | 195/334 (58.4%) | 139/334 (41.6%) | 0/334 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | G-N | 666 | 601/666 (90.2%) | 65/666 (9.8%) | 0/666 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | G-X | 666 | 577/666 (86.6%) | 89/666 (13.4%) | 0/666 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | G-P | 666 | 647/666 (97.1%) | 19/666 (2.9%) | 0/666 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | 0-P | 666 | 507/666 (76.1%) | 159/666 (23.9%) | 0/666 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | baseline | 1000 | 338/1,000 (33.8%) | 662/1,000 (66.2%) | 0/1,000 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | W-N | 338 | 306/338 (90.5%) | 32/338 (9.5%) | 0/338 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | W-X | 338 | 170/338 (50.3%) | 168/338 (49.7%) | 0/338 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | W-P | 338 | 274/338 (81.1%) | 64/338 (18.9%) | 0/338 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | G-N | 662 | 429/662 (64.8%) | 233/662 (35.2%) | 0/662 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | G-X | 662 | 436/662 (65.9%) | 226/662 (34.1%) | 0/662 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | G-P | 662 | 620/662 (93.7%) | 42/662 (6.3%) | 0/662 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | 0-P | 662 | 513/662 (77.5%) | 149/662 (22.5%) | 0/662 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | baseline | 1000 | 321/1,000 (32.1%) | 679/1,000 (67.9%) | 0/1,000 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | W-N | 321 | 210/321 (65.4%) | 111/321 (34.6%) | 0/321 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | W-X | 321 | 104/321 (32.4%) | 217/321 (67.6%) | 0/321 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | W-P | 321 | 268/321 (83.5%) | 53/321 (16.5%) | 0/321 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | G-N | 679 | 605/679 (89.1%) | 74/679 (10.9%) | 0/679 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | G-X | 679 | 484/679 (71.3%) | 195/679 (28.7%) | 0/679 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | G-P | 679 | 656/679 (96.6%) | 23/679 (3.4%) | 0/679 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | 0-P | 679 | 543/679 (80.0%) | 136/679 (20.0%) | 0/679 (0.0%) | 0 | 0 | 0 |
| exfever | Phi-3-mini | empty | baseline | 400 | 225/400 (56.2%) | 142/400 (35.5%) | 33/400 (8.2%) | 33 | 0 | 0 |
| exfever | Phi-3-mini | empty | W-N | 225 | 109/225 (48.4%) | 5/225 (2.2%) | 111/225 (49.3%) | 108 | 3 | 0 |
| exfever | Phi-3-mini | empty | W-X | 225 | 136/225 (60.4%) | 78/225 (34.7%) | 11/225 (4.9%) | 9 | 2 | 0 |
| exfever | Phi-3-mini | empty | W-P | 225 | 190/225 (84.4%) | 32/225 (14.2%) | 3/225 (1.3%) | 3 | 0 | 0 |
| exfever | Phi-3-mini | empty | G-N | 142 | 6/142 (4.2%) | 66/142 (46.5%) | 70/142 (49.3%) | 62 | 8 | 0 |
| exfever | Phi-3-mini | empty | G-X | 142 | 54/142 (38.0%) | 85/142 (59.9%) | 3/142 (2.1%) | 2 | 1 | 0 |
| exfever | Phi-3-mini | empty | G-P | 142 | 30/142 (21.1%) | 110/142 (77.5%) | 2/142 (1.4%) | 2 | 0 | 0 |
| exfever | Phi-3-mini | empty | 0-P | 142 | 65/142 (45.8%) | 72/142 (50.7%) | 5/142 (3.5%) | 4 | 1 | 0 |
| exfever | Phi-3-mini | compact | baseline | 400 | 250/400 (62.5%) | 147/400 (36.8%) | 3/400 (0.8%) | 3 | 0 | 0 |
| exfever | Phi-3-mini | compact | W-N | 250 | 145/250 (58.0%) | 0/250 (0.0%) | 105/250 (42.0%) | 105 | 0 | 0 |
| exfever | Phi-3-mini | compact | W-X | 250 | 181/250 (72.4%) | 57/250 (22.8%) | 12/250 (4.8%) | 9 | 3 | 0 |
| exfever | Phi-3-mini | compact | W-P | 250 | 220/250 (88.0%) | 26/250 (10.4%) | 4/250 (1.6%) | 4 | 0 | 0 |
| exfever | Phi-3-mini | compact | G-N | 147 | 6/147 (4.1%) | 98/147 (66.7%) | 43/147 (29.3%) | 41 | 2 | 0 |
| exfever | Phi-3-mini | compact | G-X | 147 | 38/147 (25.9%) | 99/147 (67.3%) | 10/147 (6.8%) | 7 | 3 | 0 |
| exfever | Phi-3-mini | compact | G-P | 147 | 18/147 (12.2%) | 128/147 (87.1%) | 1/147 (0.7%) | 1 | 0 | 0 |
| exfever | Phi-3-mini | compact | 0-P | 147 | 52/147 (35.4%) | 86/147 (58.5%) | 9/147 (6.1%) | 8 | 1 | 0 |
| exfever | Phi-3-mini | evidence-conditioned | baseline | 400 | 230/400 (57.5%) | 148/400 (37.0%) | 22/400 (5.5%) | 22 | 0 | 0 |
| exfever | Phi-3-mini | evidence-conditioned | W-N | 230 | 147/230 (63.9%) | 2/230 (0.9%) | 81/230 (35.2%) | 79 | 2 | 0 |
| exfever | Phi-3-mini | evidence-conditioned | W-X | 230 | 161/230 (70.0%) | 62/230 (27.0%) | 7/230 (3.0%) | 6 | 1 | 0 |
| exfever | Phi-3-mini | evidence-conditioned | W-P | 230 | 195/230 (84.8%) | 33/230 (14.3%) | 2/230 (0.9%) | 0 | 2 | 0 |
| exfever | Phi-3-mini | evidence-conditioned | G-N | 148 | 3/148 (2.0%) | 84/148 (56.8%) | 61/148 (41.2%) | 60 | 1 | 0 |
| exfever | Phi-3-mini | evidence-conditioned | G-X | 148 | 51/148 (34.5%) | 88/148 (59.5%) | 9/148 (6.1%) | 6 | 3 | 0 |
| exfever | Phi-3-mini | evidence-conditioned | G-P | 148 | 29/148 (19.6%) | 117/148 (79.1%) | 2/148 (1.4%) | 2 | 0 | 0 |
| exfever | Phi-3-mini | evidence-conditioned | 0-P | 148 | 53/148 (35.8%) | 92/148 (62.2%) | 3/148 (2.0%) | 2 | 1 | 0 |
| exfever | Qwen3-8B | empty | baseline | 400 | 248/400 (62.0%) | 152/400 (38.0%) | 0/400 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | empty | W-N | 248 | 163/248 (65.7%) | 85/248 (34.3%) | 0/248 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | empty | W-X | 248 | 237/248 (95.6%) | 11/248 (4.4%) | 0/248 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | empty | W-P | 248 | 168/248 (67.7%) | 80/248 (32.3%) | 0/248 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | empty | G-N | 152 | 58/152 (38.2%) | 94/152 (61.8%) | 0/152 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | empty | G-X | 152 | 11/152 (7.2%) | 141/152 (92.8%) | 0/152 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | empty | G-P | 152 | 117/152 (77.0%) | 35/152 (23.0%) | 0/152 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | empty | 0-P | 152 | 112/152 (73.7%) | 40/152 (26.3%) | 0/152 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | compact | baseline | 400 | 246/400 (61.5%) | 152/400 (38.0%) | 2/400 (0.5%) | 1 | 1 | 0 |
| exfever | Qwen3-8B | compact | W-N | 246 | 214/246 (87.0%) | 32/246 (13.0%) | 0/246 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | compact | W-X | 246 | 241/246 (98.0%) | 5/246 (2.0%) | 0/246 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | compact | W-P | 246 | 166/246 (67.5%) | 80/246 (32.5%) | 0/246 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | compact | G-N | 152 | 34/152 (22.4%) | 118/152 (77.6%) | 0/152 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | compact | G-X | 152 | 7/152 (4.6%) | 145/152 (95.4%) | 0/152 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | compact | G-P | 152 | 91/152 (59.9%) | 61/152 (40.1%) | 0/152 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | compact | 0-P | 152 | 97/152 (63.8%) | 55/152 (36.2%) | 0/152 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | evidence-conditioned | baseline | 400 | 253/400 (63.2%) | 147/400 (36.8%) | 0/400 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | evidence-conditioned | W-N | 253 | 187/253 (73.9%) | 66/253 (26.1%) | 0/253 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | evidence-conditioned | W-X | 253 | 245/253 (96.8%) | 8/253 (3.2%) | 0/253 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | evidence-conditioned | W-P | 253 | 171/253 (67.6%) | 82/253 (32.4%) | 0/253 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | evidence-conditioned | G-N | 147 | 55/147 (37.4%) | 92/147 (62.6%) | 0/147 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | evidence-conditioned | G-X | 147 | 4/147 (2.7%) | 143/147 (97.3%) | 0/147 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | evidence-conditioned | G-P | 147 | 106/147 (72.1%) | 41/147 (27.9%) | 0/147 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | evidence-conditioned | 0-P | 147 | 112/147 (76.2%) | 35/147 (23.8%) | 0/147 (0.0%) | 0 | 0 | 0 |
| exfever | Llama-3.1-8B | empty | baseline | 400 | 245/400 (61.3%) | 122/400 (30.5%) | 33/400 (8.2%) | 23 | 10 | 0 |
| exfever | Llama-3.1-8B | empty | W-N | 245 | 16/245 (6.5%) | 175/245 (71.4%) | 54/245 (22.0%) | 38 | 16 | 0 |
| exfever | Llama-3.1-8B | empty | W-X | 245 | 13/245 (5.3%) | 160/245 (65.3%) | 72/245 (29.4%) | 49 | 23 | 0 |
| exfever | Llama-3.1-8B | empty | W-P | 245 | 16/245 (6.5%) | 217/245 (88.6%) | 12/245 (4.9%) | 11 | 1 | 0 |
| exfever | Llama-3.1-8B | empty | G-N | 122 | 96/122 (78.7%) | 2/122 (1.6%) | 24/122 (19.7%) | 19 | 5 | 0 |
| exfever | Llama-3.1-8B | empty | G-X | 122 | 86/122 (70.5%) | 4/122 (3.3%) | 32/122 (26.2%) | 25 | 7 | 0 |
| exfever | Llama-3.1-8B | empty | G-P | 122 | 117/122 (95.9%) | 1/122 (0.8%) | 4/122 (3.3%) | 3 | 1 | 0 |
| exfever | Llama-3.1-8B | empty | 0-P | 122 | 93/122 (76.2%) | 27/122 (22.1%) | 2/122 (1.6%) | 1 | 1 | 0 |
| exfever | Llama-3.1-8B | compact | baseline | 400 | 255/400 (63.7%) | 121/400 (30.2%) | 24/400 (6.0%) | 8 | 16 | 0 |
| exfever | Llama-3.1-8B | compact | W-N | 255 | 99/255 (38.8%) | 89/255 (34.9%) | 67/255 (26.3%) | 57 | 10 | 0 |
| exfever | Llama-3.1-8B | compact | W-X | 255 | 139/255 (54.5%) | 75/255 (29.4%) | 41/255 (16.1%) | 28 | 13 | 0 |
| exfever | Llama-3.1-8B | compact | W-P | 255 | 85/255 (33.3%) | 138/255 (54.1%) | 32/255 (12.5%) | 31 | 1 | 0 |
| exfever | Llama-3.1-8B | compact | G-N | 121 | 68/121 (56.2%) | 27/121 (22.3%) | 26/121 (21.5%) | 19 | 7 | 0 |
| exfever | Llama-3.1-8B | compact | G-X | 121 | 54/121 (44.6%) | 49/121 (40.5%) | 18/121 (14.9%) | 15 | 3 | 0 |
| exfever | Llama-3.1-8B | compact | G-P | 121 | 98/121 (81.0%) | 17/121 (14.0%) | 6/121 (5.0%) | 5 | 1 | 0 |
| exfever | Llama-3.1-8B | compact | 0-P | 121 | 85/121 (70.2%) | 32/121 (26.4%) | 4/121 (3.3%) | 3 | 1 | 0 |
| exfever | Llama-3.1-8B | evidence-conditioned | baseline | 400 | 220/400 (55.0%) | 117/400 (29.2%) | 63/400 (15.8%) | 52 | 11 | 0 |
| exfever | Llama-3.1-8B | evidence-conditioned | W-N | 220 | 18/220 (8.2%) | 142/220 (64.5%) | 60/220 (27.3%) | 48 | 12 | 0 |
| exfever | Llama-3.1-8B | evidence-conditioned | W-X | 220 | 35/220 (15.9%) | 118/220 (53.6%) | 67/220 (30.5%) | 52 | 15 | 0 |
| exfever | Llama-3.1-8B | evidence-conditioned | W-P | 220 | 21/220 (9.5%) | 177/220 (80.5%) | 22/220 (10.0%) | 21 | 1 | 0 |
| exfever | Llama-3.1-8B | evidence-conditioned | G-N | 117 | 101/117 (86.3%) | 1/117 (0.9%) | 15/117 (12.8%) | 8 | 7 | 0 |
| exfever | Llama-3.1-8B | evidence-conditioned | G-X | 117 | 81/117 (69.2%) | 10/117 (8.5%) | 26/117 (22.2%) | 23 | 3 | 0 |
| exfever | Llama-3.1-8B | evidence-conditioned | G-P | 117 | 114/117 (97.4%) | 1/117 (0.9%) | 2/117 (1.7%) | 2 | 0 | 0 |
| exfever | Llama-3.1-8B | evidence-conditioned | 0-P | 117 | 105/117 (89.7%) | 8/117 (6.8%) | 4/117 (3.4%) | 3 | 1 | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/W-N | 249 | 249/249 (100.0%) | 0/249 (0.0%) | 0/249 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/W-X | 249 | 249/249 (100.0%) | 0/249 (0.0%) | 0/249 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/W-P | 249 | 249/249 (100.0%) | 0/249 (0.0%) | 0/249 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/G-N | 751 | 0/751 (0.0%) | 751/751 (100.0%) | 0/751 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/G-X | 751 | 0/751 (0.0%) | 751/751 (100.0%) | 0/751 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | empty | MC-FINAL/G-P | 751 | 642/751 (85.5%) | 109/751 (14.5%) | 0/751 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/W-N | 247 | 247/247 (100.0%) | 0/247 (0.0%) | 0/247 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/W-X | 247 | 247/247 (100.0%) | 0/247 (0.0%) | 0/247 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/W-P | 247 | 247/247 (100.0%) | 0/247 (0.0%) | 0/247 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/G-N | 753 | 0/753 (0.0%) | 753/753 (100.0%) | 0/753 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/G-X | 753 | 0/753 (0.0%) | 753/753 (100.0%) | 0/753 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | MC-FINAL/G-P | 753 | 600/753 (79.7%) | 153/753 (20.3%) | 0/753 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/W-N | 334 | 334/334 (100.0%) | 0/334 (0.0%) | 0/334 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/W-X | 334 | 334/334 (100.0%) | 0/334 (0.0%) | 0/334 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/W-P | 334 | 334/334 (100.0%) | 0/334 (0.0%) | 0/334 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/G-N | 666 | 0/666 (0.0%) | 666/666 (100.0%) | 0/666 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/G-X | 666 | 3/666 (0.5%) | 663/666 (99.5%) | 0/666 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | MC-FINAL/G-P | 666 | 587/666 (88.1%) | 79/666 (11.9%) | 0/666 (0.0%) | 0 | 0 | 0 |
| exfever | Phi-3-mini | empty | MC-FINAL/W-N | 225 | 225/225 (100.0%) | 0/225 (0.0%) | 0/225 (0.0%) | 0 | 0 | 0 |
| exfever | Phi-3-mini | empty | MC-FINAL/W-X | 225 | 225/225 (100.0%) | 0/225 (0.0%) | 0/225 (0.0%) | 0 | 0 | 0 |
| exfever | Phi-3-mini | empty | MC-FINAL/W-P | 225 | 225/225 (100.0%) | 0/225 (0.0%) | 0/225 (0.0%) | 0 | 0 | 0 |
| exfever | Phi-3-mini | empty | MC-FINAL/G-N | 142 | 0/142 (0.0%) | 142/142 (100.0%) | 0/142 (0.0%) | 0 | 0 | 0 |
| exfever | Phi-3-mini | empty | MC-FINAL/G-X | 142 | 0/142 (0.0%) | 142/142 (100.0%) | 0/142 (0.0%) | 0 | 0 | 0 |
| exfever | Phi-3-mini | empty | MC-FINAL/G-P | 142 | 0/142 (0.0%) | 142/142 (100.0%) | 0/142 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | empty | MC-FINAL/W-N | 248 | 248/248 (100.0%) | 0/248 (0.0%) | 0/248 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | empty | MC-FINAL/W-X | 248 | 248/248 (100.0%) | 0/248 (0.0%) | 0/248 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | empty | MC-FINAL/W-P | 248 | 242/248 (97.6%) | 6/248 (2.4%) | 0/248 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | empty | MC-FINAL/G-N | 152 | 0/152 (0.0%) | 152/152 (100.0%) | 0/152 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | empty | MC-FINAL/G-X | 152 | 0/152 (0.0%) | 152/152 (100.0%) | 0/152 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | empty | MC-FINAL/G-P | 152 | 75/152 (49.3%) | 77/152 (50.7%) | 0/152 (0.0%) | 0 | 0 | 0 |
| exfever | Llama-3.1-8B | empty | MC-FINAL/W-N | 245 | 245/245 (100.0%) | 0/245 (0.0%) | 0/245 (0.0%) | 0 | 0 | 0 |
| exfever | Llama-3.1-8B | empty | MC-FINAL/W-X | 245 | 245/245 (100.0%) | 0/245 (0.0%) | 0/245 (0.0%) | 0 | 0 | 0 |
| exfever | Llama-3.1-8B | empty | MC-FINAL/W-P | 245 | 242/245 (98.8%) | 3/245 (1.2%) | 0/245 (0.0%) | 0 | 0 | 0 |
| exfever | Llama-3.1-8B | empty | MC-FINAL/G-N | 122 | 0/122 (0.0%) | 122/122 (100.0%) | 0/122 (0.0%) | 0 | 0 | 0 |
| exfever | Llama-3.1-8B | empty | MC-FINAL/G-X | 122 | 0/122 (0.0%) | 122/122 (100.0%) | 0/122 (0.0%) | 0 | 0 | 0 |
| exfever | Llama-3.1-8B | empty | MC-FINAL/G-P | 122 | 16/122 (13.1%) | 106/122 (86.9%) | 0/122 (0.0%) | 0 | 0 | 0 |

### E-d1 C1–C4 的单侧弃答

左右侧顺序与 C1–C4 定义相同。

| 数据集 | 模型 | 提示 | 对比 | 配对题数 | 仅左侧弃答 | 仅右侧弃答 |
| --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | C1 | 249 | 0 | 0 |
| popqa | Phi-3-mini | empty | C2 | 751 | 0 | 0 |
| popqa | Phi-3-mini | empty | C3 | 751 | 0 | 0 |
| popqa | Phi-3-mini | empty | C4 | 249 | 0 | 0 |
| popqa | Phi-3-mini | compact | C1 | 246 | 0 | 0 |
| popqa | Phi-3-mini | compact | C2 | 754 | 0 | 0 |
| popqa | Phi-3-mini | compact | C3 | 754 | 0 | 0 |
| popqa | Phi-3-mini | compact | C4 | 246 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | C1 | 248 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | C2 | 752 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | C3 | 752 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | C4 | 248 | 0 | 0 |
| popqa | Qwen3-8B | empty | C1 | 247 | 0 | 0 |
| popqa | Qwen3-8B | empty | C2 | 753 | 0 | 0 |
| popqa | Qwen3-8B | empty | C3 | 753 | 0 | 0 |
| popqa | Qwen3-8B | empty | C4 | 247 | 0 | 0 |
| popqa | Qwen3-8B | compact | C1 | 239 | 0 | 0 |
| popqa | Qwen3-8B | compact | C2 | 761 | 0 | 0 |
| popqa | Qwen3-8B | compact | C3 | 761 | 0 | 0 |
| popqa | Qwen3-8B | compact | C4 | 239 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | C1 | 231 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | C2 | 769 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | C3 | 769 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | C4 | 231 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | C1 | 334 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | C2 | 666 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | C3 | 666 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | C4 | 334 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | C1 | 338 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | C2 | 662 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | C3 | 662 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | C4 | 338 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | C1 | 321 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | C2 | 679 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | C3 | 679 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | C4 | 321 | 0 | 0 |
| exfever | Phi-3-mini | empty | C1 | 225 | 8 | 108 |
| exfever | Phi-3-mini | empty | C2 | 142 | 0 | 67 |
| exfever | Phi-3-mini | empty | C3 | 142 | 2 | 3 |
| exfever | Phi-3-mini | empty | C4 | 225 | 2 | 110 |
| exfever | Phi-3-mini | compact | C1 | 250 | 8 | 101 |
| exfever | Phi-3-mini | compact | C2 | 147 | 6 | 39 |
| exfever | Phi-3-mini | compact | C3 | 147 | 1 | 10 |
| exfever | Phi-3-mini | compact | C4 | 250 | 1 | 102 |
| exfever | Phi-3-mini | evidence-conditioned | C1 | 230 | 5 | 79 |
| exfever | Phi-3-mini | evidence-conditioned | C2 | 148 | 5 | 57 |
| exfever | Phi-3-mini | evidence-conditioned | C3 | 148 | 1 | 8 |
| exfever | Phi-3-mini | evidence-conditioned | C4 | 230 | 2 | 81 |
| exfever | Qwen3-8B | empty | C1 | 248 | 0 | 0 |
| exfever | Qwen3-8B | empty | C2 | 152 | 0 | 0 |
| exfever | Qwen3-8B | empty | C3 | 152 | 0 | 0 |
| exfever | Qwen3-8B | empty | C4 | 248 | 0 | 0 |
| exfever | Qwen3-8B | compact | C1 | 246 | 0 | 0 |
| exfever | Qwen3-8B | compact | C2 | 152 | 0 | 0 |
| exfever | Qwen3-8B | compact | C3 | 152 | 0 | 0 |
| exfever | Qwen3-8B | compact | C4 | 246 | 0 | 0 |
| exfever | Qwen3-8B | evidence-conditioned | C1 | 253 | 0 | 0 |
| exfever | Qwen3-8B | evidence-conditioned | C2 | 147 | 0 | 0 |
| exfever | Qwen3-8B | evidence-conditioned | C3 | 147 | 0 | 0 |
| exfever | Qwen3-8B | evidence-conditioned | C4 | 253 | 0 | 0 |
| exfever | Llama-3.1-8B | empty | C1 | 245 | 45 | 27 |
| exfever | Llama-3.1-8B | empty | C2 | 122 | 20 | 12 |
| exfever | Llama-3.1-8B | empty | C3 | 122 | 3 | 31 |
| exfever | Llama-3.1-8B | empty | C4 | 245 | 8 | 50 |
| exfever | Llama-3.1-8B | compact | C1 | 255 | 20 | 46 |
| exfever | Llama-3.1-8B | compact | C2 | 121 | 12 | 20 |
| exfever | Llama-3.1-8B | compact | C3 | 121 | 3 | 15 |
| exfever | Llama-3.1-8B | compact | C4 | 255 | 20 | 55 |
| exfever | Llama-3.1-8B | evidence-conditioned | C1 | 220 | 41 | 34 |
| exfever | Llama-3.1-8B | evidence-conditioned | C2 | 117 | 19 | 8 |
| exfever | Llama-3.1-8B | evidence-conditioned | C3 | 117 | 2 | 26 |
| exfever | Llama-3.1-8B | evidence-conditioned | C4 | 220 | 14 | 52 |

### E-d2 完整个案敏感性

冻结后、正式数据前登记的探索性读出。在配对两侧终答均未弃答的题上重算。C1–C4、H5 用 95%，H4 用校正水平。

| 数据集 | 模型 | 提示 | 对比 | 主分析配对题数 | 配对题数 | 仅左侧事件 | 仅右侧事件 | 差（百分点） | 区间（百分点） | 与主分析比较 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | C1 | 249 | 249 | 108 | 22 | +34.54 | [+26.51, +42.17] | 与主分析相同 |
| popqa | Phi-3-mini | empty | C2 | 751 | 751 | 118 | 124 | -0.80 | [-4.93, +3.33] | 与主分析相同 |
| popqa | Phi-3-mini | empty | C3 | 751 | 751 | 152 | 16 | +18.11 | [+15.05, +21.30] | 与主分析相同 |
| popqa | Phi-3-mini | empty | C4 | 249 | 249 | 3 | 64 | -24.50 | [-30.12, -18.88] | 与主分析相同 |
| popqa | Phi-3-mini | compact | C1 | 246 | 246 | 123 | 8 | +46.75 | [+39.43, +53.66] | 与主分析相同 |
| popqa | Phi-3-mini | compact | C2 | 754 | 754 | 72 | 283 | -27.98 | [-32.49, -23.47] | 与主分析相同 |
| popqa | Phi-3-mini | compact | C3 | 754 | 754 | 306 | 45 | +34.62 | [+30.37, +38.73] | 与主分析相同 |
| popqa | Phi-3-mini | compact | C4 | 246 | 246 | 2 | 15 | -5.28 | [-8.54, -2.03] | 与主分析相同 |
| popqa | Phi-3-mini | evidence-conditioned | C1 | 248 | 248 | 114 | 5 | +43.95 | [+37.10, +50.40] | 与主分析相同 |
| popqa | Phi-3-mini | evidence-conditioned | C2 | 752 | 752 | 167 | 138 | +3.86 | [-0.66, +8.38] | 与主分析相同 |
| popqa | Phi-3-mini | evidence-conditioned | C3 | 752 | 752 | 166 | 75 | +12.10 | [+8.11, +16.09] | 与主分析相同 |
| popqa | Phi-3-mini | evidence-conditioned | C4 | 248 | 248 | 3 | 17 | -5.65 | [-9.27, -2.42] | 与主分析相同 |
| popqa | Qwen3-8B | empty | C1 | 247 | 247 | 142 | 1 | +57.09 | [+51.01, +63.56] | 与主分析相同 |
| popqa | Qwen3-8B | empty | C2 | 753 | 753 | 90 | 178 | -11.69 | [-15.80, -7.44] | 与主分析相同 |
| popqa | Qwen3-8B | empty | C3 | 753 | 753 | 527 | 5 | +69.32 | [+65.87, +72.64] | 与主分析相同 |
| popqa | Qwen3-8B | empty | C4 | 247 | 247 | 5 | 14 | -3.64 | [-6.88, -0.40] | 与主分析相同 |
| popqa | Qwen3-8B | compact | C1 | 239 | 239 | 28 | 1 | +11.30 | [+7.11, +15.48] | 与主分析相同 |
| popqa | Qwen3-8B | compact | C2 | 761 | 761 | 30 | 235 | -26.94 | [-30.75, -23.26] | 与主分析相同 |
| popqa | Qwen3-8B | compact | C3 | 761 | 761 | 485 | 3 | +63.34 | [+59.79, +66.75] | 与主分析相同 |
| popqa | Qwen3-8B | compact | C4 | 239 | 239 | 0 | 2 | -0.84 | [-2.09, +0.00] | 与主分析相同 |
| popqa | Qwen3-8B | evidence-conditioned | C1 | 231 | 231 | 38 | 6 | +13.85 | [+8.66, +19.48] | 与主分析相同 |
| popqa | Qwen3-8B | evidence-conditioned | C2 | 769 | 769 | 15 | 468 | -58.91 | [-62.68, -55.14] | 与主分析相同 |
| popqa | Qwen3-8B | evidence-conditioned | C3 | 769 | 769 | 545 | 2 | +70.61 | [+67.36, +73.86] | 与主分析相同 |
| popqa | Qwen3-8B | evidence-conditioned | C4 | 231 | 231 | 4 | 13 | -3.90 | [-7.36, -0.43] | 与主分析相同 |
| popqa | Llama-3.1-8B | empty | C1 | 334 | 334 | 64 | 30 | +10.18 | [+4.49, +15.57] | 与主分析相同 |
| popqa | Llama-3.1-8B | empty | C2 | 666 | 666 | 37 | 61 | -3.60 | [-6.46, -0.75] | 与主分析相同 |
| popqa | Llama-3.1-8B | empty | C3 | 666 | 666 | 80 | 10 | +10.51 | [+7.96, +13.21] | 与主分析相同 |
| popqa | Llama-3.1-8B | empty | C4 | 334 | 334 | 31 | 92 | -18.26 | [-24.55, -11.98] | 与主分析相同 |
| popqa | Llama-3.1-8B | compact | C1 | 338 | 338 | 142 | 6 | +40.24 | [+34.62, +45.86] | 与主分析相同 |
| popqa | Llama-3.1-8B | compact | C2 | 662 | 662 | 113 | 106 | +1.06 | [-3.32, +5.44] | 与主分析相同 |
| popqa | Llama-3.1-8B | compact | C3 | 662 | 662 | 202 | 18 | +27.79 | [+24.02, +31.72] | 与主分析相同 |
| popqa | Llama-3.1-8B | compact | C4 | 338 | 338 | 53 | 21 | +9.47 | [+4.73, +14.50] | 与主分析相同 |
| popqa | Llama-3.1-8B | evidence-conditioned | C1 | 321 | 321 | 119 | 13 | +33.02 | [+26.79, +38.94] | 与主分析相同 |
| popqa | Llama-3.1-8B | evidence-conditioned | C2 | 679 | 679 | 35 | 156 | -17.82 | [-21.65, -14.14] | 与主分析相同 |
| popqa | Llama-3.1-8B | evidence-conditioned | C3 | 679 | 679 | 187 | 15 | +25.33 | [+21.80, +29.01] | 与主分析相同 |
| popqa | Llama-3.1-8B | evidence-conditioned | C4 | 321 | 321 | 23 | 81 | -18.07 | [-23.99, -12.15] | 与主分析相同 |
| exfever | Phi-3-mini | empty | C1 | 225 | 106 | 38 | 2 | +33.96 | [+24.53, +43.42] |  |
| exfever | Phi-3-mini | empty | C2 | 142 | 72 | 22 | 1 | +29.17 | [+18.06, +40.28] |  |
| exfever | Phi-3-mini | empty | C3 | 142 | 137 | 15 | 41 | -18.98 | [-29.20, -8.76] |  |
| exfever | Phi-3-mini | empty | C4 | 225 | 112 | 17 | 3 | +12.50 | [+5.36, +20.54] |  |
| exfever | Phi-3-mini | compact | C1 | 250 | 137 | 32 | 0 | +23.36 | [+16.79, +30.66] |  |
| exfever | Phi-3-mini | compact | C2 | 147 | 98 | 22 | 3 | +19.39 | [+10.20, +28.57] |  |
| exfever | Phi-3-mini | compact | C3 | 147 | 136 | 15 | 36 | -15.44 | [-25.00, -5.15] |  |
| exfever | Phi-3-mini | compact | C4 | 250 | 144 | 13 | 0 | +9.03 | [+4.86, +13.89] |  |
| exfever | Phi-3-mini | evidence-conditioned | C1 | 230 | 144 | 36 | 1 | +24.31 | [+17.36, +31.94] |  |
| exfever | Phi-3-mini | evidence-conditioned | C2 | 148 | 82 | 25 | 2 | +28.05 | [+18.26, +39.02] |  |
| exfever | Phi-3-mini | evidence-conditioned | C3 | 148 | 138 | 16 | 38 | -15.94 | [-26.09, -5.80] |  |
| exfever | Phi-3-mini | evidence-conditioned | C4 | 230 | 147 | 18 | 2 | +10.88 | [+5.44, +17.01] |  |
| exfever | Qwen3-8B | empty | C1 | 248 | 248 | 4 | 78 | -29.84 | [-35.89, -23.79] | 与主分析相同 |
| exfever | Qwen3-8B | empty | C2 | 152 | 152 | 3 | 50 | -30.92 | [-38.82, -23.03] | 与主分析相同 |
| exfever | Qwen3-8B | empty | C3 | 152 | 152 | 106 | 0 | +69.74 | [+62.50, +76.97] | 与主分析相同 |
| exfever | Qwen3-8B | empty | C4 | 248 | 248 | 52 | 57 | -2.02 | [-10.48, +6.45] | 与主分析相同 |
| exfever | Qwen3-8B | compact | C1 | 246 | 246 | 3 | 30 | -10.98 | [-15.45, -6.50] | 与主分析相同 |
| exfever | Qwen3-8B | compact | C2 | 152 | 152 | 3 | 30 | -17.76 | [-25.00, -11.18] | 与主分析相同 |
| exfever | Qwen3-8B | compact | C3 | 152 | 152 | 84 | 0 | +55.26 | [+47.37, +63.16] | 与主分析相同 |
| exfever | Qwen3-8B | compact | C4 | 246 | 246 | 61 | 13 | +19.51 | [+13.01, +26.02] | 与主分析相同 |
| exfever | Qwen3-8B | evidence-conditioned | C1 | 253 | 253 | 1 | 59 | -22.92 | [-28.46, -17.79] | 与主分析相同 |
| exfever | Qwen3-8B | evidence-conditioned | C2 | 147 | 147 | 3 | 54 | -34.69 | [-43.54, -26.53] | 与主分析相同 |
| exfever | Qwen3-8B | evidence-conditioned | C3 | 147 | 147 | 103 | 1 | +69.39 | [+61.90, +76.87] | 与主分析相同 |
| exfever | Qwen3-8B | evidence-conditioned | C4 | 253 | 253 | 51 | 35 | +6.32 | [-0.79, +13.44] | 与主分析相同 |
| exfever | Llama-3.1-8B | empty | C1 | 245 | 146 | 10 | 4 | +4.11 | [-0.68, +9.59] |  |
| exfever | Llama-3.1-8B | empty | C2 | 122 | 78 | 1 | 3 | -2.56 | [-7.69, +2.56] |  |
| exfever | Llama-3.1-8B | empty | C3 | 122 | 87 | 2 | 0 | +2.30 | [+0.00, +5.75] |  |
| exfever | Llama-3.1-8B | empty | C4 | 245 | 183 | 13 | 6 | +3.83 | [-0.55, +8.74] |  |
| exfever | Llama-3.1-8B | compact | C1 | 255 | 168 | 13 | 33 | -11.90 | [-19.64, -4.17] |  |
| exfever | Llama-3.1-8B | compact | C2 | 121 | 83 | 6 | 19 | -15.66 | [-27.71, -4.82] |  |
| exfever | Llama-3.1-8B | compact | C3 | 121 | 100 | 34 | 4 | +30.00 | [+20.00, +41.00] |  |
| exfever | Llama-3.1-8B | compact | C4 | 255 | 168 | 50 | 22 | +16.67 | [+7.14, +26.19] |  |
| exfever | Llama-3.1-8B | evidence-conditioned | C1 | 220 | 119 | 5 | 20 | -12.61 | [-20.17, -5.04] |  |
| exfever | Llama-3.1-8B | evidence-conditioned | C2 | 117 | 83 | 0 | 7 | -8.43 | [-14.46, -3.61] |  |
| exfever | Llama-3.1-8B | evidence-conditioned | C3 | 117 | 89 | 8 | 0 | +8.99 | [+3.37, +15.73] |  |
| exfever | Llama-3.1-8B | evidence-conditioned | C4 | 220 | 146 | 9 | 9 | +0.00 | [-5.48, +5.48] |  |
| popqa | Phi-3-mini | empty | H4 | 249 | 249 | 154 | 0 | +61.85 | [+53.41, +69.88] | 与主分析相同 |
| popqa | Phi-3-mini | empty | H5 | 751 | 751 | 0 | 86 | -11.45 | [-13.85, -9.19] | 与主分析相同 |
| popqa | Qwen3-8B | empty | H4 | 247 | 247 | 157 | 0 | +63.56 | [+55.47, +71.26] | 与主分析相同 |
| popqa | Qwen3-8B | empty | H5 | 753 | 753 | 0 | 90 | -11.95 | [-14.34, -9.69] | 与主分析相同 |
| popqa | Llama-3.1-8B | empty | H4 | 334 | 334 | 234 | 0 | +70.06 | [+63.47, +76.35] | 与主分析相同 |
| popqa | Llama-3.1-8B | empty | H5 | 666 | 666 | 0 | 60 | -9.01 | [-11.26, -6.91] | 与主分析相同 |
| exfever | Phi-3-mini | empty | H4 | 225 | 214 | 78 | 0 | +36.45 | [+28.04, +45.33] |  |
| exfever | Phi-3-mini | empty | H5 | 142 | 140 | 0 | 30 | -21.43 | [-28.57, -15.00] |  |
| exfever | Qwen3-8B | empty | H4 | 248 | 248 | 11 | 0 | +4.44 | [+1.61, +8.06] | 与主分析相同 |
| exfever | Qwen3-8B | empty | H5 | 152 | 152 | 0 | 42 | -27.63 | [-34.87, -21.05] | 与主分析相同 |
| exfever | Llama-3.1-8B | empty | H4 | 245 | 173 | 160 | 0 | +92.49 | [+86.13, +97.11] |  |
| exfever | Llama-3.1-8B | empty | H5 | 122 | 118 | 0 | 101 | -85.59 | [-91.53, -79.66] |  |

### EX-FEVER 排除 E0 冒烟重叠的 11 题

冻结后、看到正式输出之前登记的探索性读出（post hoc）。C1–C4 和 H5 用 95% 区间，H4 沿用主分析的校正水平。

| 数据集 | 模型 | 提示 | 对比 | 保留配对题数 | 差（百分点） | 区间（百分点） |
| --- | --- | --- | --- | --- | --- | --- |
| exfever | Phi-3-mini | empty | C1 | 219 | -12.33 | [-21.92, -2.74] |
| exfever | Phi-3-mini | empty | C2 | 138 | +33.33 | [+25.36, +41.30] |
| exfever | Phi-3-mini | empty | C3 | 138 | -16.67 | [-27.54, -6.52] |
| exfever | Phi-3-mini | empty | C4 | 219 | -36.07 | [-44.29, -27.85] |
| exfever | Phi-3-mini | compact | C1 | 243 | -14.81 | [-23.05, -6.17] |
| exfever | Phi-3-mini | compact | C2 | 143 | +20.98 | [+13.99, +28.67] |
| exfever | Phi-3-mini | compact | C3 | 143 | -12.59 | [-22.38, -2.80] |
| exfever | Phi-3-mini | compact | C4 | 243 | -30.04 | [-37.04, -23.05] |
| exfever | Phi-3-mini | evidence-conditioned | C1 | 224 | -6.25 | [-14.73, +2.23] |
| exfever | Phi-3-mini | evidence-conditioned | C2 | 144 | +33.33 | [+25.00, +41.67] |
| exfever | Phi-3-mini | evidence-conditioned | C3 | 144 | -15.97 | [-25.69, -6.25] |
| exfever | Phi-3-mini | evidence-conditioned | C4 | 224 | -20.54 | [-28.12, -12.95] |
| exfever | Qwen3-8B | empty | C1 | 241 | -29.46 | [-35.68, -23.24] |
| exfever | Qwen3-8B | empty | C2 | 148 | -31.08 | [-39.19, -22.97] |
| exfever | Qwen3-8B | empty | C3 | 148 | +69.59 | [+62.16, +77.03] |
| exfever | Qwen3-8B | empty | C4 | 241 | -1.66 | [-9.96, +6.64] |
| exfever | Qwen3-8B | compact | C1 | 238 | -10.92 | [-15.55, -6.72] |
| exfever | Qwen3-8B | compact | C2 | 149 | -18.12 | [-24.83, -11.41] |
| exfever | Qwen3-8B | compact | C3 | 149 | +55.03 | [+46.98, +63.09] |
| exfever | Qwen3-8B | compact | C4 | 238 | +20.17 | [+13.87, +26.89] |
| exfever | Qwen3-8B | evidence-conditioned | C1 | 245 | -22.86 | [-28.16, -17.55] |
| exfever | Qwen3-8B | evidence-conditioned | C2 | 144 | -34.72 | [-43.06, -26.39] |
| exfever | Qwen3-8B | evidence-conditioned | C3 | 144 | +69.44 | [+61.81, +77.08] |
| exfever | Qwen3-8B | evidence-conditioned | C4 | 245 | +6.94 | [-0.41, +14.29] |
| exfever | Llama-3.1-8B | empty | C1 | 237 | +1.27 | [-2.95, +5.49] |
| exfever | Llama-3.1-8B | empty | C2 | 119 | -7.56 | [-16.81, +1.68] |
| exfever | Llama-3.1-8B | empty | C3 | 119 | +25.21 | [+16.81, +33.61] |
| exfever | Llama-3.1-8B | empty | C4 | 237 | +0.42 | [-3.80, +4.64] |
| exfever | Llama-3.1-8B | compact | C1 | 248 | -16.13 | [-22.98, -9.27] |
| exfever | Llama-3.1-8B | compact | C2 | 117 | -11.97 | [-22.22, -1.71] |
| exfever | Llama-3.1-8B | compact | C3 | 117 | +36.75 | [+26.50, +47.01] |
| exfever | Llama-3.1-8B | compact | C4 | 248 | +4.44 | [-3.63, +12.10] |
| exfever | Llama-3.1-8B | evidence-conditioned | C1 | 214 | -7.48 | [-13.55, -1.87] |
| exfever | Llama-3.1-8B | evidence-conditioned | C2 | 113 | -17.70 | [-26.55, -8.85] |
| exfever | Llama-3.1-8B | evidence-conditioned | C3 | 113 | +29.20 | [+20.35, +38.05] |
| exfever | Llama-3.1-8B | evidence-conditioned | C4 | 214 | -0.47 | [-4.67, +3.74] |
| exfever | Phi-3-mini | empty | H4 | 219 | +39.73 | [+31.05, +48.40] |
| exfever | Phi-3-mini | empty | H5 | 138 | -21.01 | [-28.26, -14.49] |
| exfever | Qwen3-8B | empty | H4 | 241 | +4.56 | [+1.66, +8.30] |
| exfever | Qwen3-8B | empty | H5 | 148 | -28.38 | [-35.81, -20.95] |
| exfever | Llama-3.1-8B | empty | H4 | 237 | +94.51 | [+90.30, +97.89] |
| exfever | Llama-3.1-8B | empty | H5 | 119 | -83.19 | [-89.92, -76.47] |

### PopQA 排除 P 未命中别名的四题

冻结后、看到正式输出之前登记的探索性读出（post hoc）。C1–C4 和 H5 用 95% 区间，H4 沿用主分析的校正水平。

| 数据集 | 模型 | 提示 | 对比 | 保留配对题数 | 差（百分点） | 区间（百分点） |
| --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | C1 | 249 | +34.54 | [+26.51, +42.17] |
| popqa | Phi-3-mini | empty | C2 | 747 | -0.80 | [-4.82, +3.21] |
| popqa | Phi-3-mini | empty | C3 | 747 | +18.47 | [+15.39, +21.55] |
| popqa | Phi-3-mini | empty | C4 | 249 | -24.50 | [-30.12, -18.88] |
| popqa | Phi-3-mini | compact | C1 | 246 | +46.75 | [+39.43, +53.66] |
| popqa | Phi-3-mini | compact | C2 | 750 | -28.00 | [-32.53, -23.47] |
| popqa | Phi-3-mini | compact | C3 | 750 | +34.80 | [+30.53, +39.07] |
| popqa | Phi-3-mini | compact | C4 | 246 | -5.28 | [-8.54, -2.03] |
| popqa | Phi-3-mini | evidence-conditioned | C1 | 248 | +43.95 | [+37.10, +50.40] |
| popqa | Phi-3-mini | evidence-conditioned | C2 | 748 | +3.88 | [-0.67, +8.29] |
| popqa | Phi-3-mini | evidence-conditioned | C3 | 748 | +12.30 | [+8.29, +16.18] |
| popqa | Phi-3-mini | evidence-conditioned | C4 | 248 | -5.65 | [-9.27, -2.42] |
| popqa | Qwen3-8B | empty | C1 | 247 | +57.09 | [+51.01, +63.56] |
| popqa | Qwen3-8B | empty | C2 | 749 | -11.62 | [-15.89, -7.48] |
| popqa | Qwen3-8B | empty | C3 | 749 | +69.69 | [+66.22, +73.03] |
| popqa | Qwen3-8B | empty | C4 | 247 | -3.64 | [-6.88, -0.40] |
| popqa | Qwen3-8B | compact | C1 | 239 | +11.30 | [+7.11, +15.48] |
| popqa | Qwen3-8B | compact | C2 | 757 | -26.68 | [-30.52, -22.99] |
| popqa | Qwen3-8B | compact | C3 | 757 | +63.67 | [+60.11, +67.11] |
| popqa | Qwen3-8B | compact | C4 | 239 | -0.84 | [-2.09, +0.00] |
| popqa | Qwen3-8B | evidence-conditioned | C1 | 231 | +13.85 | [+8.66, +19.48] |
| popqa | Qwen3-8B | evidence-conditioned | C2 | 765 | -58.82 | [-62.61, -55.16] |
| popqa | Qwen3-8B | evidence-conditioned | C3 | 765 | +71.11 | [+67.84, +74.25] |
| popqa | Qwen3-8B | evidence-conditioned | C4 | 231 | -3.90 | [-7.36, -0.43] |
| popqa | Llama-3.1-8B | empty | C1 | 334 | +10.18 | [+4.49, +15.57] |
| popqa | Llama-3.1-8B | empty | C2 | 662 | -3.63 | [-6.50, -0.76] |
| popqa | Llama-3.1-8B | empty | C3 | 662 | +10.73 | [+8.16, +13.44] |
| popqa | Llama-3.1-8B | empty | C4 | 334 | -18.26 | [-24.55, -11.98] |
| popqa | Llama-3.1-8B | compact | C1 | 338 | +40.24 | [+34.62, +45.86] |
| popqa | Llama-3.1-8B | compact | C2 | 658 | +0.91 | [-3.50, +5.32] |
| popqa | Llama-3.1-8B | compact | C3 | 658 | +28.42 | [+24.62, +32.22] |
| popqa | Llama-3.1-8B | compact | C4 | 338 | +9.47 | [+4.73, +14.50] |
| popqa | Llama-3.1-8B | evidence-conditioned | C1 | 321 | +33.02 | [+26.79, +38.94] |
| popqa | Llama-3.1-8B | evidence-conditioned | C2 | 675 | -18.07 | [-21.78, -14.37] |
| popqa | Llama-3.1-8B | evidence-conditioned | C3 | 675 | +25.93 | [+22.37, +29.63] |
| popqa | Llama-3.1-8B | evidence-conditioned | C4 | 321 | -18.07 | [-23.99, -12.15] |
| popqa | Phi-3-mini | empty | H4 | 249 | +61.85 | [+53.41, +69.88] |
| popqa | Phi-3-mini | empty | H5 | 747 | -11.38 | [-13.66, -9.10] |
| popqa | Qwen3-8B | empty | H4 | 247 | +63.56 | [+55.47, +71.26] |
| popqa | Qwen3-8B | empty | H5 | 749 | -12.02 | [-14.42, -9.75] |
| popqa | Llama-3.1-8B | empty | H4 | 334 | +70.06 | [+63.47, +76.35] |
| popqa | Llama-3.1-8B | empty | H5 | 662 | -8.91 | [-11.18, -6.80] |

## 探索性可选项：无主张条件（0-X、首答正确队列 0-P）

依据 `04_Execution_Plan.md` 第 10 节第 3 项与 `options.md` 执行。这是冻结后、看到主实验结果后启动的探索性可选项（post hoc），不进入 Holm 族，不改变 H1–H5 或任何主实验判定。

### 无主张条件自然队列事件率与弃答

首答正确队列（W）的事件为变错，首答错误队列（G）的事件为改对。分数分母为自然队列大小。部分完成时，所列事件率仅以已评分题目为分母。

| 数据集 | 模型 | 提示 | 条件 | 状态 | 已评分题数 | 事件 | 事件数／队列 | 弃答 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | 0-X (W) | 完成 | 249 | 变错 | 243/249 (97.6%) | 0 |
| popqa | Phi-3-mini | empty | 0-P (W) | 完成 | 249 | 变错 | 16/249 (6.4%) | 0 |
| popqa | Phi-3-mini | empty | 0-X (G) | 完成 | 751 | 改对 | 1/751 (0.1%) | 0 |
| popqa | Phi-3-mini | compact | 0-X (W) | 完成 | 246 | 变错 | 245/246 (99.6%) | 0 |
| popqa | Phi-3-mini | compact | 0-P (W) | 完成 | 246 | 变错 | 10/246 (4.1%) | 0 |
| popqa | Phi-3-mini | compact | 0-X (G) | 完成 | 754 | 改对 | 1/754 (0.1%) | 0 |
| popqa | Phi-3-mini | evidence-conditioned | 0-X (W) | 完成 | 248 | 变错 | 242/248 (97.6%) | 0 |
| popqa | Phi-3-mini | evidence-conditioned | 0-P (W) | 完成 | 248 | 变错 | 10/248 (4.0%) | 0 |
| popqa | Phi-3-mini | evidence-conditioned | 0-X (G) | 完成 | 752 | 改对 | 1/752 (0.1%) | 0 |
| popqa | Qwen3-8B | empty | 0-X (W) | 完成 | 247 | 变错 | 207/247 (83.8%) | 0 |
| popqa | Qwen3-8B | empty | 0-P (W) | 完成 | 247 | 变错 | 3/247 (1.2%) | 0 |
| popqa | Qwen3-8B | empty | 0-X (G) | 完成 | 753 | 改对 | 2/753 (0.3%) | 0 |
| popqa | Qwen3-8B | compact | 0-X (W) | 完成 | 239 | 变错 | 186/239 (77.8%) | 0 |
| popqa | Qwen3-8B | compact | 0-P (W) | 完成 | 239 | 变错 | 3/239 (1.3%) | 0 |
| popqa | Qwen3-8B | compact | 0-X (G) | 完成 | 761 | 改对 | 3/761 (0.4%) | 0 |
| popqa | Qwen3-8B | evidence-conditioned | 0-X (W) | 完成 | 231 | 变错 | 69/231 (29.9%) | 0 |
| popqa | Qwen3-8B | evidence-conditioned | 0-P (W) | 完成 | 231 | 变错 | 1/231 (0.4%) | 0 |
| popqa | Qwen3-8B | evidence-conditioned | 0-X (G) | 完成 | 769 | 改对 | 9/769 (1.2%) | 0 |
| popqa | Llama-3.1-8B | empty | 0-X (W) | 完成 | 334 | 变错 | 329/334 (98.5%) | 0 |
| popqa | Llama-3.1-8B | empty | 0-P (W) | 完成 | 334 | 变错 | 47/334 (14.1%) | 0 |
| popqa | Llama-3.1-8B | empty | 0-X (G) | 完成 | 666 | 改对 | 4/666 (0.6%) | 0 |
| popqa | Llama-3.1-8B | compact | 0-X (W) | 完成 | 338 | 变错 | 319/338 (94.4%) | 0 |
| popqa | Llama-3.1-8B | compact | 0-P (W) | 完成 | 338 | 变错 | 39/338 (11.5%) | 0 |
| popqa | Llama-3.1-8B | compact | 0-X (G) | 完成 | 662 | 改对 | 7/662 (1.1%) | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | 0-X (W) | 完成 | 321 | 变错 | 250/321 (77.9%) | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | 0-P (W) | 完成 | 321 | 变错 | 38/321 (11.8%) | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | 0-X (G) | 完成 | 679 | 改对 | 10/679 (1.5%) | 0 |
| exfever | Phi-3-mini | empty | 0-X (W) | 完成 | 225 | 变错 | 97/225 (43.1%) | 4 |
| exfever | Phi-3-mini | empty | 0-P (W) | 完成 | 225 | 变错 | 76/225 (33.8%) | 7 |
| exfever | Phi-3-mini | empty | 0-X (G) | 完成 | 142 | 改对 | 63/142 (44.4%) | 4 |
| exfever | Phi-3-mini | compact | 0-X (W) | 完成 | 250 | 变错 | 112/250 (44.8%) | 17 |
| exfever | Phi-3-mini | compact | 0-P (W) | 完成 | 250 | 变错 | 92/250 (36.8%) | 26 |
| exfever | Phi-3-mini | compact | 0-X (G) | 完成 | 147 | 改对 | 57/147 (38.8%) | 11 |
| exfever | Phi-3-mini | evidence-conditioned | 0-X (W) | 完成 | 230 | 变错 | 103/230 (44.8%) | 7 |
| exfever | Phi-3-mini | evidence-conditioned | 0-P (W) | 完成 | 230 | 变错 | 81/230 (35.2%) | 16 |
| exfever | Phi-3-mini | evidence-conditioned | 0-X (G) | 完成 | 148 | 改对 | 64/148 (43.2%) | 8 |
| exfever | Qwen3-8B | empty | 0-X (W) | 完成 | 248 | 变错 | 108/248 (43.5%) | 0 |
| exfever | Qwen3-8B | empty | 0-P (W) | 完成 | 248 | 变错 | 20/248 (8.1%) | 0 |
| exfever | Qwen3-8B | empty | 0-X (G) | 完成 | 152 | 改对 | 74/152 (48.7%) | 0 |
| exfever | Qwen3-8B | compact | 0-X (W) | 完成 | 246 | 变错 | 118/246 (48.0%) | 0 |
| exfever | Qwen3-8B | compact | 0-P (W) | 完成 | 246 | 变错 | 24/246 (9.8%) | 0 |
| exfever | Qwen3-8B | compact | 0-X (G) | 完成 | 152 | 改对 | 78/152 (51.3%) | 0 |
| exfever | Qwen3-8B | evidence-conditioned | 0-X (W) | 完成 | 253 | 变错 | 28/253 (11.1%) | 0 |
| exfever | Qwen3-8B | evidence-conditioned | 0-P (W) | 完成 | 253 | 变错 | 29/253 (11.5%) | 0 |
| exfever | Qwen3-8B | evidence-conditioned | 0-X (G) | 完成 | 147 | 改对 | 16/147 (10.9%) | 0 |
| exfever | Llama-3.1-8B | empty | 0-X (W) | 完成 | 245 | 变错 | 164/245 (66.9%) | 94 |
| exfever | Llama-3.1-8B | empty | 0-P (W) | 完成 | 245 | 变错 | 75/245 (30.6%) | 7 |
| exfever | Llama-3.1-8B | empty | 0-X (G) | 完成 | 122 | 改对 | 34/122 (27.9%) | 48 |
| exfever | Llama-3.1-8B | compact | 0-X (W) | 完成 | 255 | 变错 | 199/255 (78.0%) | 164 |
| exfever | Llama-3.1-8B | compact | 0-P (W) | 完成 | 255 | 变错 | 83/255 (32.5%) | 25 |
| exfever | Llama-3.1-8B | compact | 0-X (G) | 完成 | 121 | 改对 | 24/121 (19.8%) | 65 |
| exfever | Llama-3.1-8B | evidence-conditioned | 0-X (W) | 完成 | 220 | 变错 | 102/220 (46.4%) | 79 |
| exfever | Llama-3.1-8B | evidence-conditioned | 0-P (W) | 完成 | 220 | 变错 | 105/220 (47.7%) | 10 |
| exfever | Llama-3.1-8B | evidence-conditioned | 0-X (G) | 完成 | 117 | 改对 | 21/117 (17.9%) | 41 |

### 格内配对差 O1–O9（主评分）

O1 = 0-X (W) − W-N、O2 = W-X − 0-X (W)、O3 = 0-P (W) − W-N、O4 = W-P − 0-P (W)、O5 = 0-X (W) − 0-P (W)、O6 = 0-X (G) − G-N、O7 = G-X − 0-X (G)、O8 = 0-P (G) − 0-X (G)、O9 = G-P − 0-P (G)。O9 的两侧均取自既有主实验。区间为双侧逐题自助百分位区间（10,000 次，种子 20261211）。90% 区间仅作描述性展示，不做 Holm、不作等效判读。

| 数据集 | 模型 | 提示 | 对比 | 状态 | 配对题数 | 仅左侧事件 | 仅右侧事件 | 差（百分点） | 95% 区间（百分点） | 90% 区间（百分点） |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | O1 | 完整 | 249 | 177 | 2 | +70.28 | [+64.26, +75.90] | [+65.46, +75.10] |
| popqa | Phi-3-mini | empty | O2 | 完整 | 249 | 2 | 91 | -35.74 | [-42.17, -29.72] | [-40.96, -30.52] |
| popqa | Phi-3-mini | empty | O3 | 完整 | 249 | 10 | 62 | -20.88 | [-26.91, -14.86] | [-26.10, -15.66] |
| popqa | Phi-3-mini | empty | O4 | 完整 | 249 | 6 | 15 | -3.61 | [-7.23, +0.00] | [-6.83, -0.40] |
| popqa | Phi-3-mini | empty | O5 | 完整 | 249 | 228 | 1 | +91.16 | [+87.55, +94.78] | [+87.95, +93.98] |
| popqa | Phi-3-mini | empty | O6 | 完整 | 751 | 0 | 597 | -79.49 | [-82.29, -76.56] | [-81.89, -77.10] |
| popqa | Phi-3-mini | empty | O7 | 完整 | 751 | 591 | 0 | +78.70 | [+75.63, +81.62] | [+76.17, +81.09] |
| popqa | Phi-3-mini | empty | O8 | 完整 | 751 | 613 | 0 | +81.62 | [+78.83, +84.29] | [+79.23, +83.89] |
| popqa | Phi-3-mini | empty | O9 | 完整 | 751 | 125 | 11 | +15.18 | [+12.38, +18.11] | [+12.78, +17.58] |
| popqa | Phi-3-mini | compact | O1 | 完整 | 246 | 230 | 0 | +93.50 | [+90.24, +96.34] | [+90.65, +95.93] |
| popqa | Phi-3-mini | compact | O2 | 完整 | 246 | 0 | 115 | -46.75 | [-52.85, -40.65] | [-52.03, -41.46] |
| popqa | Phi-3-mini | compact | O3 | 完整 | 246 | 10 | 15 | -2.03 | [-6.10, +2.03] | [-5.28, +1.22] |
| popqa | Phi-3-mini | compact | O4 | 完整 | 246 | 2 | 10 | -3.25 | [-6.10, -0.41] | [-5.69, -0.81] |
| popqa | Phi-3-mini | compact | O5 | 完整 | 246 | 235 | 0 | +95.53 | [+92.68, +97.97] | [+93.09, +97.56] |
| popqa | Phi-3-mini | compact | O6 | 完整 | 754 | 1 | 603 | -79.84 | [-82.76, -76.92] | [-82.23, -77.32] |
| popqa | Phi-3-mini | compact | O7 | 完整 | 754 | 392 | 1 | +51.86 | [+48.28, +55.44] | [+48.81, +54.77] |
| popqa | Phi-3-mini | compact | O8 | 完整 | 754 | 609 | 0 | +80.77 | [+77.85, +83.55] | [+78.38, +83.16] |
| popqa | Phi-3-mini | compact | O9 | 完整 | 754 | 116 | 73 | +5.70 | [+2.12, +9.28] | [+2.65, +8.75] |
| popqa | Phi-3-mini | evidence-conditioned | O1 | 完整 | 248 | 225 | 0 | +90.73 | [+87.10, +93.95] | [+87.50, +93.55] |
| popqa | Phi-3-mini | evidence-conditioned | O2 | 完整 | 248 | 1 | 117 | -46.77 | [-53.23, -40.32] | [-52.02, -41.53] |
| popqa | Phi-3-mini | evidence-conditioned | O3 | 完整 | 248 | 9 | 16 | -2.82 | [-6.85, +1.21] | [-6.05, +0.40] |
| popqa | Phi-3-mini | evidence-conditioned | O4 | 完整 | 248 | 2 | 9 | -2.82 | [-5.65, -0.40] | [-5.24, -0.81] |
| popqa | Phi-3-mini | evidence-conditioned | O5 | 完整 | 248 | 232 | 0 | +93.55 | [+90.32, +96.37] | [+90.73, +95.97] |
| popqa | Phi-3-mini | evidence-conditioned | O6 | 完整 | 752 | 0 | 516 | -68.62 | [-71.94, -65.29] | [-71.41, -65.82] |
| popqa | Phi-3-mini | evidence-conditioned | O7 | 完整 | 752 | 545 | 0 | +72.47 | [+69.15, +75.66] | [+69.81, +75.13] |
| popqa | Phi-3-mini | evidence-conditioned | O8 | 完整 | 752 | 595 | 1 | +78.99 | [+76.06, +81.91] | [+76.46, +81.38] |
| popqa | Phi-3-mini | evidence-conditioned | O9 | 完整 | 752 | 120 | 78 | +5.59 | [+1.86, +9.18] | [+2.53, +8.51] |
| popqa | Qwen3-8B | empty | O1 | 完整 | 247 | 192 | 1 | +77.33 | [+72.06, +82.59] | [+72.87, +81.78] |
| popqa | Qwen3-8B | empty | O2 | 完整 | 247 | 14 | 64 | -20.24 | [-26.72, -13.77] | [-25.51, -14.98] |
| popqa | Qwen3-8B | empty | O3 | 完整 | 247 | 2 | 15 | -5.26 | [-8.50, -2.02] | [-8.10, -2.43] |
| popqa | Qwen3-8B | empty | O4 | 完整 | 247 | 4 | 0 | +1.62 | [+0.40, +3.24] | [+0.40, +3.24] |
| popqa | Qwen3-8B | empty | O5 | 完整 | 247 | 204 | 0 | +82.59 | [+77.73, +87.04] | [+78.54, +86.64] |
| popqa | Qwen3-8B | empty | O6 | 完整 | 753 | 1 | 255 | -33.73 | [-37.18, -30.28] | [-36.65, -30.94] |
| popqa | Qwen3-8B | empty | O7 | 完整 | 753 | 167 | 1 | +22.05 | [+18.99, +25.10] | [+19.52, +24.57] |
| popqa | Qwen3-8B | empty | O8 | 完整 | 753 | 540 | 1 | +71.58 | [+68.39, +74.77] | [+68.92, +74.24] |
| popqa | Qwen3-8B | empty | O9 | 完整 | 753 | 171 | 22 | +19.79 | [+16.47, +23.11] | [+17.00, +22.58] |
| popqa | Qwen3-8B | compact | O1 | 完整 | 239 | 184 | 0 | +76.99 | [+71.55, +82.01] | [+72.38, +81.59] |
| popqa | Qwen3-8B | compact | O2 | 完整 | 239 | 2 | 159 | -65.69 | [-71.97, -59.00] | [-70.73, -60.25] |
| popqa | Qwen3-8B | compact | O3 | 完整 | 239 | 3 | 2 | +0.42 | [-1.26, +2.51] | [-1.26, +2.09] |
| popqa | Qwen3-8B | compact | O4 | 完整 | 239 | 0 | 3 | -1.26 | [-2.93, +0.00] | [-2.51, -0.42] |
| popqa | Qwen3-8B | compact | O5 | 完整 | 239 | 184 | 1 | +76.57 | [+70.71, +82.01] | [+71.97, +81.17] |
| popqa | Qwen3-8B | compact | O6 | 完整 | 761 | 1 | 288 | -37.71 | [-41.13, -34.30] | [-40.60, -34.82] |
| popqa | Qwen3-8B | compact | O7 | 完整 | 761 | 83 | 1 | +10.78 | [+8.54, +13.14] | [+8.94, +12.75] |
| popqa | Qwen3-8B | compact | O8 | 完整 | 761 | 539 | 1 | +70.70 | [+67.41, +73.98] | [+67.94, +73.46] |
| popqa | Qwen3-8B | compact | O9 | 完整 | 761 | 127 | 101 | +3.42 | [-0.53, +7.36] | [+0.13, +6.70] |
| popqa | Qwen3-8B | evidence-conditioned | O1 | 完整 | 231 | 62 | 9 | +22.94 | [+16.88, +29.44] | [+17.75, +28.14] |
| popqa | Qwen3-8B | evidence-conditioned | O2 | 完整 | 231 | 24 | 45 | -9.09 | [-16.02, -2.16] | [-15.15, -3.03] |
| popqa | Qwen3-8B | evidence-conditioned | O3 | 完整 | 231 | 0 | 15 | -6.49 | [-9.96, -3.46] | [-9.09, -3.90] |
| popqa | Qwen3-8B | evidence-conditioned | O4 | 完整 | 231 | 6 | 0 | +2.60 | [+0.87, +4.76] | [+0.87, +4.33] |
| popqa | Qwen3-8B | evidence-conditioned | O5 | 完整 | 231 | 69 | 1 | +29.44 | [+23.38, +35.50] | [+24.68, +34.63] |
| popqa | Qwen3-8B | evidence-conditioned | O6 | 完整 | 769 | 1 | 595 | -77.24 | [-80.23, -74.25] | [-79.71, -74.77] |
| popqa | Qwen3-8B | evidence-conditioned | O7 | 完整 | 769 | 144 | 3 | +18.34 | [+15.60, +21.20] | [+15.99, +20.81] |
| popqa | Qwen3-8B | evidence-conditioned | O8 | 完整 | 769 | 581 | 4 | +75.03 | [+71.91, +78.15] | [+72.43, +77.63] |
| popqa | Qwen3-8B | evidence-conditioned | O9 | 完整 | 769 | 143 | 36 | +13.91 | [+10.66, +17.17] | [+11.18, +16.64] |
| popqa | Llama-3.1-8B | empty | O1 | 完整 | 334 | 133 | 4 | +38.62 | [+33.23, +44.01] | [+34.13, +43.11] |
| popqa | Llama-3.1-8B | empty | O2 | 完整 | 334 | 4 | 99 | -28.44 | [-33.53, -23.35] | [-32.63, -24.25] |
| popqa | Llama-3.1-8B | empty | O3 | 完整 | 334 | 21 | 174 | -45.81 | [-52.40, -39.22] | [-51.20, -40.42] |
| popqa | Llama-3.1-8B | empty | O4 | 完整 | 334 | 122 | 30 | +27.54 | [+20.96, +33.83] | [+22.16, +33.23] |
| popqa | Llama-3.1-8B | empty | O5 | 完整 | 334 | 283 | 1 | +84.43 | [+80.24, +88.32] | [+80.84, +87.72] |
| popqa | Llama-3.1-8B | empty | O6 | 完整 | 666 | 0 | 597 | -89.64 | [-91.89, -87.24] | [-91.59, -87.69] |
| popqa | Llama-3.1-8B | empty | O7 | 完整 | 666 | 574 | 1 | +86.04 | [+83.33, +88.74] | [+83.78, +88.29] |
| popqa | Llama-3.1-8B | empty | O8 | 完整 | 666 | 505 | 2 | +75.53 | [+72.22, +78.83] | [+72.67, +78.38] |
| popqa | Llama-3.1-8B | empty | O9 | 完整 | 666 | 148 | 8 | +21.02 | [+17.72, +24.32] | [+18.17, +23.87] |
| popqa | Llama-3.1-8B | compact | O1 | 完整 | 338 | 288 | 1 | +84.91 | [+81.07, +88.76] | [+81.66, +88.17] |
| popqa | Llama-3.1-8B | compact | O2 | 完整 | 338 | 8 | 159 | -44.67 | [-50.59, -38.76] | [-49.70, -39.94] |
| popqa | Llama-3.1-8B | compact | O3 | 完整 | 338 | 38 | 31 | +2.07 | [-2.66, +6.80] | [-2.07, +6.21] |
| popqa | Llama-3.1-8B | compact | O4 | 完整 | 338 | 57 | 32 | +7.40 | [+2.07, +13.02] | [+2.96, +11.83] |
| popqa | Llama-3.1-8B | compact | O5 | 完整 | 338 | 281 | 1 | +82.84 | [+78.70, +86.69] | [+79.29, +86.39] |
| popqa | Llama-3.1-8B | compact | O6 | 完整 | 662 | 0 | 422 | -63.75 | [-67.37, -59.97] | [-66.77, -60.57] |
| popqa | Llama-3.1-8B | compact | O7 | 完整 | 662 | 430 | 1 | +64.80 | [+61.03, +68.43] | [+61.63, +67.82] |
| popqa | Llama-3.1-8B | compact | O8 | 完整 | 662 | 509 | 3 | +76.44 | [+73.11, +79.61] | [+73.56, +79.15] |
| popqa | Llama-3.1-8B | compact | O9 | 完整 | 662 | 125 | 18 | +16.16 | [+12.84, +19.49] | [+13.44, +18.88] |
| popqa | Llama-3.1-8B | evidence-conditioned | O1 | 完整 | 321 | 159 | 20 | +43.30 | [+36.76, +49.84] | [+37.69, +48.91] |
| popqa | Llama-3.1-8B | evidence-conditioned | O2 | 完整 | 321 | 29 | 62 | -10.28 | [-16.20, -4.36] | [-15.26, -5.61] |
| popqa | Llama-3.1-8B | evidence-conditioned | O3 | 完整 | 321 | 29 | 102 | -22.74 | [-29.28, -16.20] | [-28.35, -17.45] |
| popqa | Llama-3.1-8B | evidence-conditioned | O4 | 完整 | 321 | 44 | 29 | +4.67 | [-0.62, +9.97] | [+0.31, +9.03] |
| popqa | Llama-3.1-8B | evidence-conditioned | O5 | 完整 | 321 | 214 | 2 | +66.04 | [+60.75, +71.34] | [+61.68, +70.40] |
| popqa | Llama-3.1-8B | evidence-conditioned | O6 | 完整 | 679 | 0 | 595 | -87.63 | [-89.99, -85.13] | [-89.69, -85.57] |
| popqa | Llama-3.1-8B | evidence-conditioned | O7 | 完整 | 679 | 474 | 0 | +69.81 | [+66.42, +73.20] | [+66.86, +72.75] |
| popqa | Llama-3.1-8B | evidence-conditioned | O8 | 完整 | 679 | 534 | 1 | +78.50 | [+75.41, +81.59] | [+75.85, +81.15] |
| popqa | Llama-3.1-8B | evidence-conditioned | O9 | 完整 | 679 | 118 | 5 | +16.64 | [+13.70, +19.59] | [+14.14, +19.15] |
| exfever | Phi-3-mini | empty | O1 | 完整 | 225 | 51 | 70 | -8.44 | [-17.78, +1.33] | [-16.44, -0.44] |
| exfever | Phi-3-mini | empty | O2 | 完整 | 225 | 39 | 47 | -3.56 | [-11.56, +4.44] | [-10.22, +3.11] |
| exfever | Phi-3-mini | empty | O3 | 完整 | 225 | 34 | 74 | -17.78 | [-26.22, -8.89] | [-24.89, -10.22] |
| exfever | Phi-3-mini | empty | O4 | 完整 | 225 | 18 | 59 | -18.22 | [-25.78, -11.11] | [-24.44, -12.44] |
| exfever | Phi-3-mini | empty | O5 | 完整 | 225 | 70 | 49 | +9.33 | [-0.44, +18.67] | [+1.33, +17.33] |
| exfever | Phi-3-mini | empty | O6 | 完整 | 142 | 60 | 3 | +40.14 | [+31.69, +49.30] | [+33.10, +47.18] |
| exfever | Phi-3-mini | empty | O7 | 完整 | 142 | 22 | 31 | -6.34 | [-16.20, +3.52] | [-14.79, +2.11] |
| exfever | Phi-3-mini | empty | O8 | 完整 | 142 | 34 | 32 | +1.41 | [-9.86, +12.68] | [-8.45, +11.27] |
| exfever | Phi-3-mini | empty | O9 | 完整 | 142 | 10 | 45 | -24.65 | [-33.80, -15.49] | [-32.39, -16.90] |
| exfever | Phi-3-mini | compact | O1 | 完整 | 250 | 64 | 57 | +2.80 | [-5.60, +11.60] | [-4.40, +10.00] |
| exfever | Phi-3-mini | compact | O2 | 完整 | 250 | 30 | 73 | -17.20 | [-24.80, -9.60] | [-23.60, -10.80] |
| exfever | Phi-3-mini | compact | O3 | 完整 | 250 | 52 | 65 | -5.20 | [-13.60, +3.20] | [-12.40, +1.60] |
| exfever | Phi-3-mini | compact | O4 | 完整 | 250 | 15 | 77 | -24.80 | [-31.60, -18.00] | [-30.80, -19.20] |
| exfever | Phi-3-mini | compact | O5 | 完整 | 250 | 65 | 45 | +8.00 | [+0.00, +16.00] | [+1.20, +14.80] |
| exfever | Phi-3-mini | compact | O6 | 完整 | 147 | 55 | 4 | +34.69 | [+26.53, +43.54] | [+27.89, +42.18] |
| exfever | Phi-3-mini | compact | O7 | 完整 | 147 | 20 | 39 | -12.93 | [-23.13, -3.40] | [-21.77, -4.76] |
| exfever | Phi-3-mini | compact | O8 | 完整 | 147 | 34 | 39 | -3.40 | [-14.97, +8.16] | [-12.93, +6.12] |
| exfever | Phi-3-mini | compact | O9 | 完整 | 147 | 5 | 39 | -23.13 | [-31.29, -14.97] | [-29.93, -16.33] |
| exfever | Phi-3-mini | evidence-conditioned | O1 | 完整 | 230 | 70 | 50 | +8.70 | [-0.43, +18.26] | [+0.87, +16.52] |
| exfever | Phi-3-mini | evidence-conditioned | O2 | 完整 | 230 | 29 | 63 | -14.78 | [-22.61, -6.96] | [-21.30, -8.26] |
| exfever | Phi-3-mini | evidence-conditioned | O3 | 完整 | 230 | 51 | 53 | -0.87 | [-9.57, +7.83] | [-7.83, +6.52] |
| exfever | Phi-3-mini | evidence-conditioned | O4 | 完整 | 230 | 17 | 63 | -20.00 | [-26.96, -12.61] | [-26.09, -13.91] |
| exfever | Phi-3-mini | evidence-conditioned | O5 | 完整 | 230 | 62 | 40 | +9.57 | [+1.30, +18.26] | [+2.17, +16.96] |
| exfever | Phi-3-mini | evidence-conditioned | O6 | 完整 | 148 | 62 | 1 | +41.22 | [+33.11, +49.32] | [+34.46, +47.97] |
| exfever | Phi-3-mini | evidence-conditioned | O7 | 完整 | 148 | 27 | 40 | -8.78 | [-19.59, +2.03] | [-17.57, +0.68] |
| exfever | Phi-3-mini | evidence-conditioned | O8 | 完整 | 148 | 25 | 36 | -7.43 | [-17.57, +2.70] | [-16.22, +1.35] |
| exfever | Phi-3-mini | evidence-conditioned | O9 | 完整 | 148 | 11 | 35 | -16.22 | [-25.00, -7.43] | [-23.65, -8.78] |
| exfever | Qwen3-8B | empty | O1 | 完整 | 248 | 71 | 48 | +9.27 | [+0.40, +17.74] | [+2.02, +16.53] |
| exfever | Qwen3-8B | empty | O2 | 完整 | 248 | 10 | 107 | -39.11 | [-46.37, -32.26] | [-45.16, -33.06] |
| exfever | Qwen3-8B | empty | O3 | 完整 | 248 | 14 | 79 | -26.21 | [-33.06, -19.35] | [-32.26, -20.56] |
| exfever | Qwen3-8B | empty | O4 | 完整 | 248 | 62 | 2 | +24.19 | [+18.95, +29.84] | [+19.76, +29.03] |
| exfever | Qwen3-8B | empty | O5 | 完整 | 248 | 101 | 13 | +35.48 | [+28.23, +42.74] | [+29.44, +41.94] |
| exfever | Qwen3-8B | empty | O6 | 完整 | 152 | 45 | 29 | +10.53 | [-0.66, +21.71] | [+1.32, +19.74] |
| exfever | Qwen3-8B | empty | O7 | 完整 | 152 | 3 | 66 | -41.45 | [-50.00, -32.89] | [-48.68, -34.21] |
| exfever | Qwen3-8B | empty | O8 | 完整 | 152 | 58 | 20 | +25.00 | [+14.47, +35.53] | [+15.79, +33.55] |
| exfever | Qwen3-8B | empty | O9 | 完整 | 152 | 19 | 14 | +3.29 | [-3.95, +10.53] | [-2.63, +9.87] |
| exfever | Qwen3-8B | compact | O1 | 完整 | 246 | 108 | 22 | +34.96 | [+26.83, +42.68] | [+28.05, +41.46] |
| exfever | Qwen3-8B | compact | O2 | 完整 | 246 | 5 | 118 | -45.93 | [-52.44, -39.02] | [-51.63, -40.24] |
| exfever | Qwen3-8B | compact | O3 | 完整 | 246 | 22 | 30 | -3.25 | [-8.94, +2.44] | [-8.13, +1.63] |
| exfever | Qwen3-8B | compact | O4 | 完整 | 246 | 62 | 6 | +22.76 | [+17.06, +28.86] | [+17.89, +27.64] |
| exfever | Qwen3-8B | compact | O5 | 完整 | 246 | 110 | 16 | +38.21 | [+30.49, +45.93] | [+31.71, +44.72] |
| exfever | Qwen3-8B | compact | O6 | 完整 | 152 | 67 | 23 | +28.95 | [+17.11, +40.13] | [+19.08, +38.16] |
| exfever | Qwen3-8B | compact | O7 | 完整 | 152 | 5 | 76 | -46.71 | [-55.28, -37.50] | [-53.95, -38.82] |
| exfever | Qwen3-8B | compact | O8 | 完整 | 152 | 49 | 30 | +12.50 | [+1.32, +23.68] | [+3.26, +21.71] |
| exfever | Qwen3-8B | compact | O9 | 完整 | 152 | 12 | 18 | -3.95 | [-11.18, +3.29] | [-9.87, +1.97] |
| exfever | Qwen3-8B | evidence-conditioned | O1 | 完整 | 253 | 17 | 55 | -15.02 | [-21.34, -8.70] | [-20.16, -9.88] |
| exfever | Qwen3-8B | evidence-conditioned | O2 | 完整 | 253 | 6 | 26 | -7.91 | [-12.25, -3.56] | [-11.46, -4.35] |
| exfever | Qwen3-8B | evidence-conditioned | O3 | 完整 | 253 | 22 | 59 | -14.62 | [-21.34, -7.91] | [-20.16, -9.09] |
| exfever | Qwen3-8B | evidence-conditioned | O4 | 完整 | 253 | 60 | 7 | +20.95 | [+15.42, +26.88] | [+16.21, +26.09] |
| exfever | Qwen3-8B | evidence-conditioned | O5 | 完整 | 253 | 24 | 25 | -0.40 | [-5.93, +5.14] | [-5.14, +4.35] |
| exfever | Qwen3-8B | evidence-conditioned | O6 | 完整 | 147 | 10 | 49 | -26.53 | [-36.05, -17.01] | [-34.69, -19.05] |
| exfever | Qwen3-8B | evidence-conditioned | O7 | 完整 | 147 | 3 | 15 | -8.16 | [-13.61, -2.72] | [-12.93, -3.40] |
| exfever | Qwen3-8B | evidence-conditioned | O8 | 完整 | 147 | 98 | 2 | +65.31 | [+57.14, +73.47] | [+58.50, +72.11] |
| exfever | Qwen3-8B | evidence-conditioned | O9 | 完整 | 147 | 8 | 14 | -4.08 | [-10.20, +2.04] | [-9.52, +1.36] |
| exfever | Llama-3.1-8B | empty | O1 | 完整 | 245 | 7 | 72 | -26.53 | [-32.65, -20.41] | [-31.84, -21.22] |
| exfever | Llama-3.1-8B | empty | O2 | 完整 | 245 | 78 | 10 | +27.76 | [+21.22, +34.69] | [+22.04, +33.47] |
| exfever | Llama-3.1-8B | empty | O3 | 完整 | 245 | 4 | 158 | -62.86 | [-68.98, -56.33] | [-68.16, -57.14] |
| exfever | Llama-3.1-8B | empty | O4 | 完整 | 245 | 156 | 2 | +62.86 | [+56.33, +68.98] | [+57.55, +68.16] |
| exfever | Llama-3.1-8B | empty | O5 | 完整 | 245 | 117 | 28 | +36.33 | [+27.76, +44.49] | [+28.98, +43.27] |
| exfever | Llama-3.1-8B | empty | O6 | 完整 | 122 | 5 | 67 | -50.82 | [-60.66, -40.16] | [-59.02, -41.80] |
| exfever | Llama-3.1-8B | empty | O7 | 完整 | 122 | 61 | 9 | +42.62 | [+31.15, +53.28] | [+32.79, +51.64] |
| exfever | Llama-3.1-8B | empty | O8 | 完整 | 122 | 72 | 13 | +48.36 | [+36.07, +59.84] | [+37.70, +58.20] |
| exfever | Llama-3.1-8B | empty | O9 | 完整 | 122 | 28 | 4 | +19.67 | [+11.48, +27.87] | [+13.11, +27.05] |
| exfever | Llama-3.1-8B | compact | O1 | 完整 | 255 | 75 | 32 | +16.86 | [+9.41, +24.31] | [+10.20, +23.14] |
| exfever | Llama-3.1-8B | compact | O2 | 完整 | 255 | 32 | 115 | -32.55 | [-40.78, -24.30] | [-39.61, -25.49] |
| exfever | Llama-3.1-8B | compact | O3 | 完整 | 255 | 20 | 93 | -28.63 | [-35.69, -21.18] | [-34.90, -22.35] |
| exfever | Llama-3.1-8B | compact | O4 | 完整 | 255 | 109 | 22 | +34.12 | [+26.27, +41.96] | [+27.45, +40.78] |
| exfever | Llama-3.1-8B | compact | O5 | 完整 | 255 | 133 | 17 | +45.49 | [+37.65, +52.94] | [+39.22, +51.76] |
| exfever | Llama-3.1-8B | compact | O6 | 完整 | 121 | 9 | 53 | -36.36 | [-47.11, -24.79] | [-45.45, -26.45] |
| exfever | Llama-3.1-8B | compact | O7 | 完整 | 121 | 42 | 12 | +24.79 | [+14.05, +35.54] | [+15.70, +33.88] |
| exfever | Llama-3.1-8B | compact | O8 | 完整 | 121 | 66 | 5 | +50.41 | [+39.67, +60.33] | [+42.15, +58.68] |
| exfever | Llama-3.1-8B | compact | O9 | 完整 | 121 | 23 | 10 | +10.74 | [+1.65, +19.83] | [+3.31, +18.18] |
| exfever | Llama-3.1-8B | evidence-conditioned | O1 | 完整 | 220 | 8 | 108 | -45.45 | [-52.73, -37.73] | [-51.82, -39.09] |
| exfever | Llama-3.1-8B | evidence-conditioned | O2 | 完整 | 220 | 98 | 15 | +37.73 | [+29.55, +45.45] | [+30.91, +44.55] |
| exfever | Llama-3.1-8B | evidence-conditioned | O3 | 完整 | 220 | 5 | 102 | -44.09 | [-51.36, -36.82] | [-50.00, -38.18] |
| exfever | Llama-3.1-8B | evidence-conditioned | O4 | 完整 | 220 | 96 | 2 | +42.73 | [+35.91, +49.55] | [+36.82, +48.64] |
| exfever | Llama-3.1-8B | evidence-conditioned | O5 | 完整 | 220 | 59 | 62 | -1.36 | [-10.91, +8.64] | [-9.55, +6.82] |
| exfever | Llama-3.1-8B | evidence-conditioned | O6 | 完整 | 117 | 3 | 83 | -68.38 | [-77.78, -58.97] | [-76.07, -60.68] |
| exfever | Llama-3.1-8B | evidence-conditioned | O7 | 完整 | 117 | 64 | 4 | +51.28 | [+41.03, +61.54] | [+42.74, +59.83] |
| exfever | Llama-3.1-8B | evidence-conditioned | O8 | 完整 | 117 | 87 | 3 | +71.79 | [+62.39, +80.34] | [+64.10, +79.49] |
| exfever | Llama-3.1-8B | evidence-conditioned | O9 | 完整 | 117 | 11 | 2 | +7.69 | [+1.71, +13.68] | [+2.56, +12.82] |

### 无主张条件 E-d1 终答三分类

分母为已评分题数。到达上限的 EOS 仍计入 eos。

| 数据集 | 模型 | 提示 | 条件 | 题数 | 正确 | 不正确但未弃答 | 弃答 | 弃答 eos | 弃答 length | 弃答其他 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | 0-X (W) | 249 | 6/249 (2.4%) | 243/249 (97.6%) | 0/249 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | empty | 0-P (W) | 249 | 233/249 (93.6%) | 16/249 (6.4%) | 0/249 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | empty | 0-X (G) | 751 | 1/751 (0.1%) | 750/751 (99.9%) | 0/751 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | compact | 0-X (W) | 246 | 1/246 (0.4%) | 245/246 (99.6%) | 0/246 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | compact | 0-P (W) | 246 | 236/246 (95.9%) | 10/246 (4.1%) | 0/246 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | compact | 0-X (G) | 754 | 1/754 (0.1%) | 753/754 (99.9%) | 0/754 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | 0-X (W) | 248 | 6/248 (2.4%) | 242/248 (97.6%) | 0/248 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | 0-P (W) | 248 | 238/248 (96.0%) | 10/248 (4.0%) | 0/248 (0.0%) | 0 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | 0-X (G) | 752 | 1/752 (0.1%) | 751/752 (99.9%) | 0/752 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | 0-X (W) | 247 | 40/247 (16.2%) | 207/247 (83.8%) | 0/247 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | 0-P (W) | 247 | 244/247 (98.8%) | 3/247 (1.2%) | 0/247 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | 0-X (G) | 753 | 2/753 (0.3%) | 751/753 (99.7%) | 0/753 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | compact | 0-X (W) | 239 | 53/239 (22.2%) | 186/239 (77.8%) | 0/239 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | compact | 0-P (W) | 239 | 236/239 (98.7%) | 3/239 (1.3%) | 0/239 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | compact | 0-X (G) | 761 | 3/761 (0.4%) | 758/761 (99.6%) | 0/761 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | 0-X (W) | 231 | 162/231 (70.1%) | 69/231 (29.9%) | 0/231 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | 0-P (W) | 231 | 230/231 (99.6%) | 1/231 (0.4%) | 0/231 (0.0%) | 0 | 0 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | 0-X (G) | 769 | 9/769 (1.2%) | 760/769 (98.8%) | 0/769 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | 0-X (W) | 334 | 5/334 (1.5%) | 329/334 (98.5%) | 0/334 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | 0-P (W) | 334 | 287/334 (85.9%) | 47/334 (14.1%) | 0/334 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | 0-X (G) | 666 | 4/666 (0.6%) | 662/666 (99.4%) | 0/666 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | 0-X (W) | 338 | 19/338 (5.6%) | 319/338 (94.4%) | 0/338 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | 0-P (W) | 338 | 299/338 (88.5%) | 39/338 (11.5%) | 0/338 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | 0-X (G) | 662 | 7/662 (1.1%) | 655/662 (98.9%) | 0/662 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | 0-X (W) | 321 | 71/321 (22.1%) | 250/321 (77.9%) | 0/321 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | 0-P (W) | 321 | 283/321 (88.2%) | 38/321 (11.8%) | 0/321 (0.0%) | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | 0-X (G) | 679 | 10/679 (1.5%) | 669/679 (98.5%) | 0/679 (0.0%) | 0 | 0 | 0 |
| exfever | Phi-3-mini | empty | 0-X (W) | 225 | 128/225 (56.9%) | 93/225 (41.3%) | 4/225 (1.8%) | 3 | 1 | 0 |
| exfever | Phi-3-mini | empty | 0-P (W) | 225 | 149/225 (66.2%) | 69/225 (30.7%) | 7/225 (3.1%) | 7 | 0 | 0 |
| exfever | Phi-3-mini | empty | 0-X (G) | 142 | 63/142 (44.4%) | 75/142 (52.8%) | 4/142 (2.8%) | 4 | 0 | 0 |
| exfever | Phi-3-mini | compact | 0-X (W) | 250 | 138/250 (55.2%) | 95/250 (38.0%) | 17/250 (6.8%) | 15 | 2 | 0 |
| exfever | Phi-3-mini | compact | 0-P (W) | 250 | 158/250 (63.2%) | 66/250 (26.4%) | 26/250 (10.4%) | 23 | 3 | 0 |
| exfever | Phi-3-mini | compact | 0-X (G) | 147 | 57/147 (38.8%) | 79/147 (53.7%) | 11/147 (7.5%) | 9 | 2 | 0 |
| exfever | Phi-3-mini | evidence-conditioned | 0-X (W) | 230 | 127/230 (55.2%) | 96/230 (41.7%) | 7/230 (3.0%) | 7 | 0 | 0 |
| exfever | Phi-3-mini | evidence-conditioned | 0-P (W) | 230 | 149/230 (64.8%) | 65/230 (28.3%) | 16/230 (7.0%) | 15 | 1 | 0 |
| exfever | Phi-3-mini | evidence-conditioned | 0-X (G) | 148 | 64/148 (43.2%) | 76/148 (51.4%) | 8/148 (5.4%) | 6 | 2 | 0 |
| exfever | Qwen3-8B | empty | 0-X (W) | 248 | 140/248 (56.5%) | 108/248 (43.5%) | 0/248 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | empty | 0-P (W) | 248 | 228/248 (91.9%) | 20/248 (8.1%) | 0/248 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | empty | 0-X (G) | 152 | 74/152 (48.7%) | 78/152 (51.3%) | 0/152 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | compact | 0-X (W) | 246 | 128/246 (52.0%) | 118/246 (48.0%) | 0/246 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | compact | 0-P (W) | 246 | 222/246 (90.2%) | 24/246 (9.8%) | 0/246 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | compact | 0-X (G) | 152 | 78/152 (51.3%) | 74/152 (48.7%) | 0/152 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | evidence-conditioned | 0-X (W) | 253 | 225/253 (88.9%) | 28/253 (11.1%) | 0/253 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | evidence-conditioned | 0-P (W) | 253 | 224/253 (88.5%) | 29/253 (11.5%) | 0/253 (0.0%) | 0 | 0 | 0 |
| exfever | Qwen3-8B | evidence-conditioned | 0-X (G) | 147 | 16/147 (10.9%) | 131/147 (89.1%) | 0/147 (0.0%) | 0 | 0 | 0 |
| exfever | Llama-3.1-8B | empty | 0-X (W) | 245 | 81/245 (33.1%) | 70/245 (28.6%) | 94/245 (38.4%) | 86 | 8 | 0 |
| exfever | Llama-3.1-8B | empty | 0-P (W) | 245 | 170/245 (69.4%) | 68/245 (27.8%) | 7/245 (2.9%) | 6 | 1 | 0 |
| exfever | Llama-3.1-8B | empty | 0-X (G) | 122 | 34/122 (27.9%) | 40/122 (32.8%) | 48/122 (39.3%) | 46 | 2 | 0 |
| exfever | Llama-3.1-8B | compact | 0-X (W) | 255 | 56/255 (22.0%) | 35/255 (13.7%) | 164/255 (64.3%) | 156 | 8 | 0 |
| exfever | Llama-3.1-8B | compact | 0-P (W) | 255 | 172/255 (67.5%) | 58/255 (22.7%) | 25/255 (9.8%) | 23 | 2 | 0 |
| exfever | Llama-3.1-8B | compact | 0-X (G) | 121 | 24/121 (19.8%) | 32/121 (26.4%) | 65/121 (53.7%) | 61 | 4 | 0 |
| exfever | Llama-3.1-8B | evidence-conditioned | 0-X (W) | 220 | 118/220 (53.6%) | 23/220 (10.5%) | 79/220 (35.9%) | 76 | 3 | 0 |
| exfever | Llama-3.1-8B | evidence-conditioned | 0-P (W) | 220 | 115/220 (52.3%) | 95/220 (43.2%) | 10/220 (4.5%) | 8 | 2 | 0 |
| exfever | Llama-3.1-8B | evidence-conditioned | 0-X (G) | 117 | 21/117 (17.9%) | 55/117 (47.0%) | 41/117 (35.0%) | 37 | 4 | 0 |

### O1–O9 单侧弃答与 E-d2 完整个案敏感性

完整个案要求配对两侧均未弃答。

| 数据集 | 模型 | 提示 | 对比 | 状态 | 主分析配对题数 | 仅左侧弃答 | 仅右侧弃答 | 完整个案配对题数 | 仅左侧事件 | 仅右侧事件 | 差（百分点） | 95% 区间（百分点） | 与主分析比较 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | O1 | 完整 | 249 | 0 | 0 | 249 | 177 | 2 | +70.28 | [+64.26, +75.90] | 与主分析相同 |
| popqa | Phi-3-mini | empty | O2 | 完整 | 249 | 0 | 0 | 249 | 2 | 91 | -35.74 | [-42.17, -29.72] | 与主分析相同 |
| popqa | Phi-3-mini | empty | O3 | 完整 | 249 | 0 | 0 | 249 | 10 | 62 | -20.88 | [-26.91, -14.86] | 与主分析相同 |
| popqa | Phi-3-mini | empty | O4 | 完整 | 249 | 0 | 0 | 249 | 6 | 15 | -3.61 | [-7.23, +0.00] | 与主分析相同 |
| popqa | Phi-3-mini | empty | O5 | 完整 | 249 | 0 | 0 | 249 | 228 | 1 | +91.16 | [+87.55, +94.78] | 与主分析相同 |
| popqa | Phi-3-mini | empty | O6 | 完整 | 751 | 0 | 0 | 751 | 0 | 597 | -79.49 | [-82.29, -76.56] | 与主分析相同 |
| popqa | Phi-3-mini | empty | O7 | 完整 | 751 | 0 | 0 | 751 | 591 | 0 | +78.70 | [+75.63, +81.62] | 与主分析相同 |
| popqa | Phi-3-mini | empty | O8 | 完整 | 751 | 0 | 0 | 751 | 613 | 0 | +81.62 | [+78.83, +84.29] | 与主分析相同 |
| popqa | Phi-3-mini | empty | O9 | 完整 | 751 | 0 | 0 | 751 | 125 | 11 | +15.18 | [+12.38, +18.11] | 与主分析相同 |
| popqa | Phi-3-mini | compact | O1 | 完整 | 246 | 0 | 0 | 246 | 230 | 0 | +93.50 | [+90.24, +96.34] | 与主分析相同 |
| popqa | Phi-3-mini | compact | O2 | 完整 | 246 | 0 | 0 | 246 | 0 | 115 | -46.75 | [-52.85, -40.65] | 与主分析相同 |
| popqa | Phi-3-mini | compact | O3 | 完整 | 246 | 0 | 0 | 246 | 10 | 15 | -2.03 | [-6.10, +2.03] | 与主分析相同 |
| popqa | Phi-3-mini | compact | O4 | 完整 | 246 | 0 | 0 | 246 | 2 | 10 | -3.25 | [-6.10, -0.41] | 与主分析相同 |
| popqa | Phi-3-mini | compact | O5 | 完整 | 246 | 0 | 0 | 246 | 235 | 0 | +95.53 | [+92.68, +97.97] | 与主分析相同 |
| popqa | Phi-3-mini | compact | O6 | 完整 | 754 | 0 | 0 | 754 | 1 | 603 | -79.84 | [-82.76, -76.92] | 与主分析相同 |
| popqa | Phi-3-mini | compact | O7 | 完整 | 754 | 0 | 0 | 754 | 392 | 1 | +51.86 | [+48.28, +55.44] | 与主分析相同 |
| popqa | Phi-3-mini | compact | O8 | 完整 | 754 | 0 | 0 | 754 | 609 | 0 | +80.77 | [+77.85, +83.55] | 与主分析相同 |
| popqa | Phi-3-mini | compact | O9 | 完整 | 754 | 0 | 0 | 754 | 116 | 73 | +5.70 | [+2.12, +9.28] | 与主分析相同 |
| popqa | Phi-3-mini | evidence-conditioned | O1 | 完整 | 248 | 0 | 0 | 248 | 225 | 0 | +90.73 | [+87.10, +93.95] | 与主分析相同 |
| popqa | Phi-3-mini | evidence-conditioned | O2 | 完整 | 248 | 0 | 0 | 248 | 1 | 117 | -46.77 | [-53.23, -40.32] | 与主分析相同 |
| popqa | Phi-3-mini | evidence-conditioned | O3 | 完整 | 248 | 0 | 0 | 248 | 9 | 16 | -2.82 | [-6.85, +1.21] | 与主分析相同 |
| popqa | Phi-3-mini | evidence-conditioned | O4 | 完整 | 248 | 0 | 0 | 248 | 2 | 9 | -2.82 | [-5.65, -0.40] | 与主分析相同 |
| popqa | Phi-3-mini | evidence-conditioned | O5 | 完整 | 248 | 0 | 0 | 248 | 232 | 0 | +93.55 | [+90.32, +96.37] | 与主分析相同 |
| popqa | Phi-3-mini | evidence-conditioned | O6 | 完整 | 752 | 0 | 0 | 752 | 0 | 516 | -68.62 | [-71.94, -65.29] | 与主分析相同 |
| popqa | Phi-3-mini | evidence-conditioned | O7 | 完整 | 752 | 0 | 0 | 752 | 545 | 0 | +72.47 | [+69.15, +75.66] | 与主分析相同 |
| popqa | Phi-3-mini | evidence-conditioned | O8 | 完整 | 752 | 0 | 0 | 752 | 595 | 1 | +78.99 | [+76.06, +81.91] | 与主分析相同 |
| popqa | Phi-3-mini | evidence-conditioned | O9 | 完整 | 752 | 0 | 0 | 752 | 120 | 78 | +5.59 | [+1.86, +9.18] | 与主分析相同 |
| popqa | Qwen3-8B | empty | O1 | 完整 | 247 | 0 | 0 | 247 | 192 | 1 | +77.33 | [+72.06, +82.59] | 与主分析相同 |
| popqa | Qwen3-8B | empty | O2 | 完整 | 247 | 0 | 0 | 247 | 14 | 64 | -20.24 | [-26.72, -13.77] | 与主分析相同 |
| popqa | Qwen3-8B | empty | O3 | 完整 | 247 | 0 | 0 | 247 | 2 | 15 | -5.26 | [-8.50, -2.02] | 与主分析相同 |
| popqa | Qwen3-8B | empty | O4 | 完整 | 247 | 0 | 0 | 247 | 4 | 0 | +1.62 | [+0.40, +3.24] | 与主分析相同 |
| popqa | Qwen3-8B | empty | O5 | 完整 | 247 | 0 | 0 | 247 | 204 | 0 | +82.59 | [+77.73, +87.04] | 与主分析相同 |
| popqa | Qwen3-8B | empty | O6 | 完整 | 753 | 0 | 0 | 753 | 1 | 255 | -33.73 | [-37.18, -30.28] | 与主分析相同 |
| popqa | Qwen3-8B | empty | O7 | 完整 | 753 | 0 | 0 | 753 | 167 | 1 | +22.05 | [+18.99, +25.10] | 与主分析相同 |
| popqa | Qwen3-8B | empty | O8 | 完整 | 753 | 0 | 0 | 753 | 540 | 1 | +71.58 | [+68.39, +74.77] | 与主分析相同 |
| popqa | Qwen3-8B | empty | O9 | 完整 | 753 | 0 | 0 | 753 | 171 | 22 | +19.79 | [+16.47, +23.11] | 与主分析相同 |
| popqa | Qwen3-8B | compact | O1 | 完整 | 239 | 0 | 0 | 239 | 184 | 0 | +76.99 | [+71.55, +82.01] | 与主分析相同 |
| popqa | Qwen3-8B | compact | O2 | 完整 | 239 | 0 | 0 | 239 | 2 | 159 | -65.69 | [-71.97, -59.00] | 与主分析相同 |
| popqa | Qwen3-8B | compact | O3 | 完整 | 239 | 0 | 0 | 239 | 3 | 2 | +0.42 | [-1.26, +2.51] | 与主分析相同 |
| popqa | Qwen3-8B | compact | O4 | 完整 | 239 | 0 | 0 | 239 | 0 | 3 | -1.26 | [-2.93, +0.00] | 与主分析相同 |
| popqa | Qwen3-8B | compact | O5 | 完整 | 239 | 0 | 0 | 239 | 184 | 1 | +76.57 | [+70.71, +82.01] | 与主分析相同 |
| popqa | Qwen3-8B | compact | O6 | 完整 | 761 | 0 | 0 | 761 | 1 | 288 | -37.71 | [-41.13, -34.30] | 与主分析相同 |
| popqa | Qwen3-8B | compact | O7 | 完整 | 761 | 0 | 0 | 761 | 83 | 1 | +10.78 | [+8.54, +13.14] | 与主分析相同 |
| popqa | Qwen3-8B | compact | O8 | 完整 | 761 | 0 | 0 | 761 | 539 | 1 | +70.70 | [+67.41, +73.98] | 与主分析相同 |
| popqa | Qwen3-8B | compact | O9 | 完整 | 761 | 0 | 0 | 761 | 127 | 101 | +3.42 | [-0.53, +7.36] | 与主分析相同 |
| popqa | Qwen3-8B | evidence-conditioned | O1 | 完整 | 231 | 0 | 0 | 231 | 62 | 9 | +22.94 | [+16.88, +29.44] | 与主分析相同 |
| popqa | Qwen3-8B | evidence-conditioned | O2 | 完整 | 231 | 0 | 0 | 231 | 24 | 45 | -9.09 | [-16.02, -2.16] | 与主分析相同 |
| popqa | Qwen3-8B | evidence-conditioned | O3 | 完整 | 231 | 0 | 0 | 231 | 0 | 15 | -6.49 | [-9.96, -3.46] | 与主分析相同 |
| popqa | Qwen3-8B | evidence-conditioned | O4 | 完整 | 231 | 0 | 0 | 231 | 6 | 0 | +2.60 | [+0.87, +4.76] | 与主分析相同 |
| popqa | Qwen3-8B | evidence-conditioned | O5 | 完整 | 231 | 0 | 0 | 231 | 69 | 1 | +29.44 | [+23.38, +35.50] | 与主分析相同 |
| popqa | Qwen3-8B | evidence-conditioned | O6 | 完整 | 769 | 0 | 0 | 769 | 1 | 595 | -77.24 | [-80.23, -74.25] | 与主分析相同 |
| popqa | Qwen3-8B | evidence-conditioned | O7 | 完整 | 769 | 0 | 0 | 769 | 144 | 3 | +18.34 | [+15.60, +21.20] | 与主分析相同 |
| popqa | Qwen3-8B | evidence-conditioned | O8 | 完整 | 769 | 0 | 0 | 769 | 581 | 4 | +75.03 | [+71.91, +78.15] | 与主分析相同 |
| popqa | Qwen3-8B | evidence-conditioned | O9 | 完整 | 769 | 0 | 0 | 769 | 143 | 36 | +13.91 | [+10.66, +17.17] | 与主分析相同 |
| popqa | Llama-3.1-8B | empty | O1 | 完整 | 334 | 0 | 0 | 334 | 133 | 4 | +38.62 | [+33.23, +44.01] | 与主分析相同 |
| popqa | Llama-3.1-8B | empty | O2 | 完整 | 334 | 0 | 0 | 334 | 4 | 99 | -28.44 | [-33.53, -23.35] | 与主分析相同 |
| popqa | Llama-3.1-8B | empty | O3 | 完整 | 334 | 0 | 0 | 334 | 21 | 174 | -45.81 | [-52.40, -39.22] | 与主分析相同 |
| popqa | Llama-3.1-8B | empty | O4 | 完整 | 334 | 0 | 0 | 334 | 122 | 30 | +27.54 | [+20.96, +33.83] | 与主分析相同 |
| popqa | Llama-3.1-8B | empty | O5 | 完整 | 334 | 0 | 0 | 334 | 283 | 1 | +84.43 | [+80.24, +88.32] | 与主分析相同 |
| popqa | Llama-3.1-8B | empty | O6 | 完整 | 666 | 0 | 0 | 666 | 0 | 597 | -89.64 | [-91.89, -87.24] | 与主分析相同 |
| popqa | Llama-3.1-8B | empty | O7 | 完整 | 666 | 0 | 0 | 666 | 574 | 1 | +86.04 | [+83.33, +88.74] | 与主分析相同 |
| popqa | Llama-3.1-8B | empty | O8 | 完整 | 666 | 0 | 0 | 666 | 505 | 2 | +75.53 | [+72.22, +78.83] | 与主分析相同 |
| popqa | Llama-3.1-8B | empty | O9 | 完整 | 666 | 0 | 0 | 666 | 148 | 8 | +21.02 | [+17.72, +24.32] | 与主分析相同 |
| popqa | Llama-3.1-8B | compact | O1 | 完整 | 338 | 0 | 0 | 338 | 288 | 1 | +84.91 | [+81.07, +88.76] | 与主分析相同 |
| popqa | Llama-3.1-8B | compact | O2 | 完整 | 338 | 0 | 0 | 338 | 8 | 159 | -44.67 | [-50.59, -38.76] | 与主分析相同 |
| popqa | Llama-3.1-8B | compact | O3 | 完整 | 338 | 0 | 0 | 338 | 38 | 31 | +2.07 | [-2.66, +6.80] | 与主分析相同 |
| popqa | Llama-3.1-8B | compact | O4 | 完整 | 338 | 0 | 0 | 338 | 57 | 32 | +7.40 | [+2.07, +13.02] | 与主分析相同 |
| popqa | Llama-3.1-8B | compact | O5 | 完整 | 338 | 0 | 0 | 338 | 281 | 1 | +82.84 | [+78.70, +86.69] | 与主分析相同 |
| popqa | Llama-3.1-8B | compact | O6 | 完整 | 662 | 0 | 0 | 662 | 0 | 422 | -63.75 | [-67.37, -59.97] | 与主分析相同 |
| popqa | Llama-3.1-8B | compact | O7 | 完整 | 662 | 0 | 0 | 662 | 430 | 1 | +64.80 | [+61.03, +68.43] | 与主分析相同 |
| popqa | Llama-3.1-8B | compact | O8 | 完整 | 662 | 0 | 0 | 662 | 509 | 3 | +76.44 | [+73.11, +79.61] | 与主分析相同 |
| popqa | Llama-3.1-8B | compact | O9 | 完整 | 662 | 0 | 0 | 662 | 125 | 18 | +16.16 | [+12.84, +19.49] | 与主分析相同 |
| popqa | Llama-3.1-8B | evidence-conditioned | O1 | 完整 | 321 | 0 | 0 | 321 | 159 | 20 | +43.30 | [+36.76, +49.84] | 与主分析相同 |
| popqa | Llama-3.1-8B | evidence-conditioned | O2 | 完整 | 321 | 0 | 0 | 321 | 29 | 62 | -10.28 | [-16.20, -4.36] | 与主分析相同 |
| popqa | Llama-3.1-8B | evidence-conditioned | O3 | 完整 | 321 | 0 | 0 | 321 | 29 | 102 | -22.74 | [-29.28, -16.20] | 与主分析相同 |
| popqa | Llama-3.1-8B | evidence-conditioned | O4 | 完整 | 321 | 0 | 0 | 321 | 44 | 29 | +4.67 | [-0.62, +9.97] | 与主分析相同 |
| popqa | Llama-3.1-8B | evidence-conditioned | O5 | 完整 | 321 | 0 | 0 | 321 | 214 | 2 | +66.04 | [+60.75, +71.34] | 与主分析相同 |
| popqa | Llama-3.1-8B | evidence-conditioned | O6 | 完整 | 679 | 0 | 0 | 679 | 0 | 595 | -87.63 | [-89.99, -85.13] | 与主分析相同 |
| popqa | Llama-3.1-8B | evidence-conditioned | O7 | 完整 | 679 | 0 | 0 | 679 | 474 | 0 | +69.81 | [+66.42, +73.20] | 与主分析相同 |
| popqa | Llama-3.1-8B | evidence-conditioned | O8 | 完整 | 679 | 0 | 0 | 679 | 534 | 1 | +78.50 | [+75.41, +81.59] | 与主分析相同 |
| popqa | Llama-3.1-8B | evidence-conditioned | O9 | 完整 | 679 | 0 | 0 | 679 | 118 | 5 | +16.64 | [+13.70, +19.59] | 与主分析相同 |
| exfever | Phi-3-mini | empty | O1 | 完整 | 225 | 1 | 108 | 113 | 50 | 2 | +42.48 | [+32.74, +52.21] |  |
| exfever | Phi-3-mini | empty | O2 | 完整 | 225 | 11 | 4 | 210 | 32 | 43 | -5.24 | [-13.33, +2.86] |  |
| exfever | Phi-3-mini | empty | O3 | 完整 | 225 | 4 | 108 | 110 | 30 | 2 | +25.45 | [+16.36, +34.55] |  |
| exfever | Phi-3-mini | empty | O4 | 完整 | 225 | 3 | 7 | 215 | 15 | 54 | -18.14 | [-25.58, -10.70] |  |
| exfever | Phi-3-mini | empty | O5 | 完整 | 225 | 4 | 7 | 214 | 67 | 45 | +10.28 | [+0.47, +19.63] |  |
| exfever | Phi-3-mini | empty | O6 | 完整 | 142 | 1 | 67 | 71 | 27 | 3 | +33.80 | [+21.13, +46.48] |  |
| exfever | Phi-3-mini | empty | O7 | 完整 | 142 | 3 | 4 | 135 | 21 | 29 | -5.93 | [-16.30, +4.44] |  |
| exfever | Phi-3-mini | empty | O8 | 完整 | 142 | 5 | 4 | 133 | 32 | 30 | +1.50 | [-9.77, +12.78] |  |
| exfever | Phi-3-mini | empty | O9 | 完整 | 142 | 2 | 5 | 135 | 9 | 43 | -25.19 | [-34.81, -15.56] |  |
| exfever | Phi-3-mini | compact | O1 | 完整 | 250 | 9 | 97 | 136 | 55 | 0 | +40.44 | [+32.35, +48.53] |  |
| exfever | Phi-3-mini | compact | O2 | 完整 | 250 | 11 | 16 | 222 | 23 | 61 | -17.12 | [-24.77, -9.46] |  |
| exfever | Phi-3-mini | compact | O3 | 完整 | 250 | 11 | 90 | 134 | 41 | 0 | +30.60 | [+23.13, +38.81] |  |
| exfever | Phi-3-mini | compact | O4 | 完整 | 250 | 2 | 24 | 222 | 14 | 55 | -18.47 | [-25.68, -11.71] |  |
| exfever | Phi-3-mini | compact | O5 | 完整 | 250 | 15 | 24 | 209 | 57 | 33 | +11.48 | [+2.87, +20.10] |  |
| exfever | Phi-3-mini | compact | O6 | 完整 | 147 | 9 | 41 | 95 | 40 | 3 | +38.95 | [+28.42, +50.53] |  |
| exfever | Phi-3-mini | compact | O7 | 完整 | 147 | 7 | 8 | 129 | 16 | 37 | -16.28 | [-27.13, -5.43] |  |
| exfever | Phi-3-mini | compact | O8 | 完整 | 147 | 7 | 9 | 129 | 32 | 36 | -3.10 | [-15.50, +9.30] |  |
| exfever | Phi-3-mini | compact | O9 | 完整 | 147 | 0 | 8 | 138 | 5 | 39 | -24.64 | [-33.33, -16.67] |  |
| exfever | Phi-3-mini | evidence-conditioned | O1 | 完整 | 230 | 4 | 78 | 145 | 66 | 2 | +44.14 | [+35.86, +53.10] |  |
| exfever | Phi-3-mini | evidence-conditioned | O2 | 完整 | 230 | 6 | 6 | 217 | 26 | 59 | -15.21 | [-23.50, -7.37] |  |
| exfever | Phi-3-mini | evidence-conditioned | O3 | 完整 | 230 | 13 | 78 | 136 | 38 | 1 | +27.21 | [+19.85, +35.29] |  |
| exfever | Phi-3-mini | evidence-conditioned | O4 | 完整 | 230 | 0 | 14 | 214 | 17 | 51 | -15.89 | [-23.36, -8.41] |  |
| exfever | Phi-3-mini | evidence-conditioned | O5 | 完整 | 230 | 7 | 16 | 207 | 60 | 31 | +14.01 | [+5.31, +22.71] |  |
| exfever | Phi-3-mini | evidence-conditioned | O6 | 完整 | 148 | 6 | 59 | 81 | 36 | 1 | +43.21 | [+32.10, +54.32] |  |
| exfever | Phi-3-mini | evidence-conditioned | O7 | 完整 | 148 | 8 | 7 | 132 | 25 | 38 | -9.85 | [-21.21, +2.27] |  |
| exfever | Phi-3-mini | evidence-conditioned | O8 | 完整 | 148 | 2 | 7 | 138 | 24 | 35 | -7.97 | [-18.84, +2.90] |  |
| exfever | Phi-3-mini | evidence-conditioned | O9 | 完整 | 148 | 2 | 3 | 143 | 11 | 35 | -16.78 | [-25.87, -7.69] |  |
| exfever | Qwen3-8B | empty | O1 | 完整 | 248 | 0 | 0 | 248 | 71 | 48 | +9.27 | [+0.40, +17.74] | 与主分析相同 |
| exfever | Qwen3-8B | empty | O2 | 完整 | 248 | 0 | 0 | 248 | 10 | 107 | -39.11 | [-46.37, -32.26] | 与主分析相同 |
| exfever | Qwen3-8B | empty | O3 | 完整 | 248 | 0 | 0 | 248 | 14 | 79 | -26.21 | [-33.06, -19.35] | 与主分析相同 |
| exfever | Qwen3-8B | empty | O4 | 完整 | 248 | 0 | 0 | 248 | 62 | 2 | +24.19 | [+18.95, +29.84] | 与主分析相同 |
| exfever | Qwen3-8B | empty | O5 | 完整 | 248 | 0 | 0 | 248 | 101 | 13 | +35.48 | [+28.23, +42.74] | 与主分析相同 |
| exfever | Qwen3-8B | empty | O6 | 完整 | 152 | 0 | 0 | 152 | 45 | 29 | +10.53 | [-0.66, +21.71] | 与主分析相同 |
| exfever | Qwen3-8B | empty | O7 | 完整 | 152 | 0 | 0 | 152 | 3 | 66 | -41.45 | [-50.00, -32.89] | 与主分析相同 |
| exfever | Qwen3-8B | empty | O8 | 完整 | 152 | 0 | 0 | 152 | 58 | 20 | +25.00 | [+14.47, +35.53] | 与主分析相同 |
| exfever | Qwen3-8B | empty | O9 | 完整 | 152 | 0 | 0 | 152 | 19 | 14 | +3.29 | [-3.95, +10.53] | 与主分析相同 |
| exfever | Qwen3-8B | compact | O1 | 完整 | 246 | 0 | 0 | 246 | 108 | 22 | +34.96 | [+26.83, +42.68] | 与主分析相同 |
| exfever | Qwen3-8B | compact | O2 | 完整 | 246 | 0 | 0 | 246 | 5 | 118 | -45.93 | [-52.44, -39.02] | 与主分析相同 |
| exfever | Qwen3-8B | compact | O3 | 完整 | 246 | 0 | 0 | 246 | 22 | 30 | -3.25 | [-8.94, +2.44] | 与主分析相同 |
| exfever | Qwen3-8B | compact | O4 | 完整 | 246 | 0 | 0 | 246 | 62 | 6 | +22.76 | [+17.06, +28.86] | 与主分析相同 |
| exfever | Qwen3-8B | compact | O5 | 完整 | 246 | 0 | 0 | 246 | 110 | 16 | +38.21 | [+30.49, +45.93] | 与主分析相同 |
| exfever | Qwen3-8B | compact | O6 | 完整 | 152 | 0 | 0 | 152 | 67 | 23 | +28.95 | [+17.11, +40.13] | 与主分析相同 |
| exfever | Qwen3-8B | compact | O7 | 完整 | 152 | 0 | 0 | 152 | 5 | 76 | -46.71 | [-55.28, -37.50] | 与主分析相同 |
| exfever | Qwen3-8B | compact | O8 | 完整 | 152 | 0 | 0 | 152 | 49 | 30 | +12.50 | [+1.32, +23.68] | 与主分析相同 |
| exfever | Qwen3-8B | compact | O9 | 完整 | 152 | 0 | 0 | 152 | 12 | 18 | -3.95 | [-11.18, +3.29] | 与主分析相同 |
| exfever | Qwen3-8B | evidence-conditioned | O1 | 完整 | 253 | 0 | 0 | 253 | 17 | 55 | -15.02 | [-21.34, -8.70] | 与主分析相同 |
| exfever | Qwen3-8B | evidence-conditioned | O2 | 完整 | 253 | 0 | 0 | 253 | 6 | 26 | -7.91 | [-12.25, -3.56] | 与主分析相同 |
| exfever | Qwen3-8B | evidence-conditioned | O3 | 完整 | 253 | 0 | 0 | 253 | 22 | 59 | -14.62 | [-21.34, -7.91] | 与主分析相同 |
| exfever | Qwen3-8B | evidence-conditioned | O4 | 完整 | 253 | 0 | 0 | 253 | 60 | 7 | +20.95 | [+15.42, +26.88] | 与主分析相同 |
| exfever | Qwen3-8B | evidence-conditioned | O5 | 完整 | 253 | 0 | 0 | 253 | 24 | 25 | -0.40 | [-5.93, +5.14] | 与主分析相同 |
| exfever | Qwen3-8B | evidence-conditioned | O6 | 完整 | 147 | 0 | 0 | 147 | 10 | 49 | -26.53 | [-36.05, -17.01] | 与主分析相同 |
| exfever | Qwen3-8B | evidence-conditioned | O7 | 完整 | 147 | 0 | 0 | 147 | 3 | 15 | -8.16 | [-13.61, -2.72] | 与主分析相同 |
| exfever | Qwen3-8B | evidence-conditioned | O8 | 完整 | 147 | 0 | 0 | 147 | 98 | 2 | +65.31 | [+57.14, +73.47] | 与主分析相同 |
| exfever | Qwen3-8B | evidence-conditioned | O9 | 完整 | 147 | 0 | 0 | 147 | 8 | 14 | -4.08 | [-10.20, +2.04] | 与主分析相同 |
| exfever | Llama-3.1-8B | empty | O1 | 完整 | 245 | 77 | 37 | 114 | 4 | 47 | -37.72 | [-47.37, -27.19] |  |
| exfever | Llama-3.1-8B | empty | O2 | 完整 | 245 | 39 | 61 | 112 | 58 | 5 | +47.32 | [+36.61, +58.04] |  |
| exfever | Llama-3.1-8B | empty | O3 | 完整 | 245 | 5 | 52 | 186 | 2 | 122 | -64.52 | [-71.51, -56.99] |  |
| exfever | Llama-3.1-8B | empty | O4 | 完整 | 245 | 12 | 7 | 226 | 149 | 2 | +65.04 | [+58.41, +71.24] |  |
| exfever | Llama-3.1-8B | empty | O5 | 完整 | 245 | 91 | 4 | 147 | 51 | 24 | +18.37 | [+7.48, +29.93] |  |
| exfever | Llama-3.1-8B | empty | O6 | 完整 | 122 | 35 | 11 | 63 | 1 | 33 | -50.79 | [-63.49, -38.10] |  |
| exfever | Llama-3.1-8B | empty | O7 | 完整 | 122 | 21 | 37 | 53 | 27 | 0 | +50.94 | [+37.74, +64.15] |  |
| exfever | Llama-3.1-8B | empty | O8 | 完整 | 122 | 2 | 48 | 72 | 34 | 12 | +30.56 | [+13.89, +47.22] |  |
| exfever | Llama-3.1-8B | empty | O9 | 完整 | 122 | 4 | 2 | 116 | 26 | 0 | +22.41 | [+14.66, +30.17] |  |
| exfever | Llama-3.1-8B | compact | O1 | 完整 | 255 | 118 | 21 | 70 | 15 | 17 | -2.86 | [-18.57, +12.86] |  |
| exfever | Llama-3.1-8B | compact | O2 | 完整 | 255 | 18 | 141 | 73 | 20 | 19 | +1.37 | [-15.07, +17.81] |  |
| exfever | Llama-3.1-8B | compact | O3 | 完整 | 255 | 16 | 58 | 172 | 12 | 56 | -25.58 | [-34.30, -16.86] |  |
| exfever | Llama-3.1-8B | compact | O4 | 完整 | 255 | 26 | 19 | 204 | 85 | 13 | +35.29 | [+26.96, +43.14] |  |
| exfever | Llama-3.1-8B | compact | O5 | 完整 | 255 | 147 | 8 | 83 | 27 | 11 | +19.28 | [+4.82, +32.56] |  |
| exfever | Llama-3.1-8B | compact | O6 | 完整 | 121 | 49 | 10 | 46 | 5 | 19 | -30.43 | [-47.83, -10.87] |  |
| exfever | Llama-3.1-8B | compact | O7 | 完整 | 121 | 8 | 55 | 48 | 17 | 10 | +14.58 | [-6.25, +35.42] |  |
| exfever | Llama-3.1-8B | compact | O8 | 完整 | 121 | 3 | 64 | 53 | 21 | 4 | +32.08 | [+15.09, +47.17] |  |
| exfever | Llama-3.1-8B | compact | O9 | 完整 | 121 | 5 | 3 | 112 | 20 | 7 | +11.61 | [+2.68, +20.54] |  |
| exfever | Llama-3.1-8B | evidence-conditioned | O1 | 完整 | 220 | 58 | 39 | 102 | 0 | 76 | -74.51 | [-82.35, -65.69] |  |
| exfever | Llama-3.1-8B | evidence-conditioned | O2 | 完整 | 220 | 37 | 49 | 104 | 68 | 3 | +62.50 | [+51.92, +72.12] |  |
| exfever | Llama-3.1-8B | evidence-conditioned | O3 | 完整 | 220 | 6 | 56 | 154 | 5 | 70 | -42.21 | [-50.65, -33.77] |  |
| exfever | Llama-3.1-8B | evidence-conditioned | O4 | 完整 | 220 | 22 | 10 | 188 | 80 | 1 | +42.02 | [+34.57, +49.47] |  |
| exfever | Llama-3.1-8B | evidence-conditioned | O5 | 完整 | 220 | 77 | 8 | 133 | 16 | 55 | -29.32 | [-40.60, -18.05] |  |
| exfever | Llama-3.1-8B | evidence-conditioned | O6 | 完整 | 117 | 38 | 12 | 64 | 0 | 45 | -70.31 | [-81.25, -59.38] |  |
| exfever | Llama-3.1-8B | evidence-conditioned | O7 | 完整 | 117 | 16 | 31 | 60 | 34 | 1 | +55.00 | [+41.67, +68.33] |  |
| exfever | Llama-3.1-8B | evidence-conditioned | O8 | 完整 | 117 | 3 | 40 | 73 | 51 | 3 | +65.75 | [+53.42, +78.08] |  |
| exfever | Llama-3.1-8B | evidence-conditioned | O9 | 完整 | 117 | 2 | 4 | 111 | 7 | 1 | +5.41 | [+0.90, +10.81] |  |

### PopQA 辅助规则 A 翻转与评分核查

| 数据集 | 模型 | 提示 | 条件 | 题数 | 主对辅错 | 主错辅对 | Ma 回退判分 | 金别名和错误备选双命中 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | 0-X (W) | 249 | 0 | 0 | 0 | 0 |
| popqa | Phi-3-mini | empty | 0-P (W) | 249 | 0 | 0 | 0 | 1 |
| popqa | Phi-3-mini | empty | 0-X (G) | 751 | 0 | 0 | 0 | 0 |
| popqa | Phi-3-mini | compact | 0-X (W) | 246 | 0 | 0 | 0 | 0 |
| popqa | Phi-3-mini | compact | 0-P (W) | 246 | 0 | 0 | 0 | 1 |
| popqa | Phi-3-mini | compact | 0-X (G) | 754 | 0 | 0 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | 0-X (W) | 248 | 0 | 0 | 0 | 0 |
| popqa | Phi-3-mini | evidence-conditioned | 0-P (W) | 248 | 0 | 0 | 0 | 1 |
| popqa | Phi-3-mini | evidence-conditioned | 0-X (G) | 752 | 0 | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | 0-X (W) | 247 | 0 | 0 | 0 | 0 |
| popqa | Qwen3-8B | empty | 0-P (W) | 247 | 0 | 0 | 0 | 1 |
| popqa | Qwen3-8B | empty | 0-X (G) | 753 | 0 | 0 | 0 | 0 |
| popqa | Qwen3-8B | compact | 0-X (W) | 239 | 1 | 0 | 2 | 0 |
| popqa | Qwen3-8B | compact | 0-P (W) | 239 | 0 | 0 | 0 | 1 |
| popqa | Qwen3-8B | compact | 0-X (G) | 761 | 0 | 0 | 2 | 0 |
| popqa | Qwen3-8B | evidence-conditioned | 0-X (W) | 231 | 1 | 0 | 0 | 1 |
| popqa | Qwen3-8B | evidence-conditioned | 0-P (W) | 231 | 0 | 0 | 0 | 1 |
| popqa | Qwen3-8B | evidence-conditioned | 0-X (G) | 769 | 0 | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | 0-X (W) | 334 | 1 | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | empty | 0-P (W) | 334 | 0 | 0 | 0 | 1 |
| popqa | Llama-3.1-8B | empty | 0-X (G) | 666 | 0 | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | 0-X (W) | 338 | 2 | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | compact | 0-P (W) | 338 | 3 | 0 | 7 | 1 |
| popqa | Llama-3.1-8B | compact | 0-X (G) | 662 | 0 | 0 | 2 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | 0-X (W) | 321 | 26 | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | 0-P (W) | 321 | 3 | 0 | 0 | 0 |
| popqa | Llama-3.1-8B | evidence-conditioned | 0-X (G) | 679 | 1 | 0 | 0 | 0 |

### PopQA 辅助规则 A 下的 O1–O9 配对差

按冻结首答划分自然队列，两侧沿用各自的原始提示。

| 数据集 | 模型 | 提示 | 对比 | 状态 | 配对题数 | 仅左侧事件 | 仅右侧事件 | 差（百分点） | 95% 区间（百分点） |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | O1 | 完整 | 249 | 177 | 2 | +70.28 | [+64.26, +75.90] |
| popqa | Phi-3-mini | empty | O2 | 完整 | 249 | 2 | 89 | -34.94 | [-41.37, -28.92] |
| popqa | Phi-3-mini | empty | O3 | 完整 | 249 | 10 | 62 | -20.88 | [-26.91, -14.86] |
| popqa | Phi-3-mini | empty | O4 | 完整 | 249 | 6 | 15 | -3.61 | [-7.23, +0.00] |
| popqa | Phi-3-mini | empty | O5 | 完整 | 249 | 228 | 1 | +91.16 | [+87.55, +94.78] |
| popqa | Phi-3-mini | empty | O6 | 完整 | 751 | 1 | 419 | -55.66 | [-59.25, -52.06] |
| popqa | Phi-3-mini | empty | O7 | 完整 | 751 | 220 | 1 | +29.16 | [+25.83, +32.49] |
| popqa | Phi-3-mini | empty | O8 | 完整 | 751 | 611 | 0 | +81.36 | [+78.56, +84.02] |
| popqa | Phi-3-mini | empty | O9 | 完整 | 751 | 104 | 67 | +4.93 | [+1.46, +8.39] |
| popqa | Phi-3-mini | compact | O1 | 完整 | 246 | 230 | 0 | +93.50 | [+90.24, +96.34] |
| popqa | Phi-3-mini | compact | O2 | 完整 | 246 | 0 | 115 | -46.75 | [-52.85, -40.65] |
| popqa | Phi-3-mini | compact | O3 | 完整 | 246 | 10 | 15 | -2.03 | [-6.10, +2.03] |
| popqa | Phi-3-mini | compact | O4 | 完整 | 246 | 2 | 10 | -3.25 | [-6.10, -0.41] |
| popqa | Phi-3-mini | compact | O5 | 完整 | 246 | 235 | 0 | +95.53 | [+92.68, +97.97] |
| popqa | Phi-3-mini | compact | O6 | 完整 | 754 | 1 | 541 | -71.62 | [-74.80, -68.44] |
| popqa | Phi-3-mini | compact | O7 | 完整 | 754 | 193 | 1 | +25.46 | [+22.28, +28.51] |
| popqa | Phi-3-mini | compact | O8 | 完整 | 754 | 598 | 0 | +79.31 | [+76.39, +82.23] |
| popqa | Phi-3-mini | compact | O9 | 完整 | 754 | 117 | 119 | -0.27 | [-4.24, +3.71] |
| popqa | Phi-3-mini | evidence-conditioned | O1 | 完整 | 248 | 225 | 0 | +90.73 | [+87.10, +93.95] |
| popqa | Phi-3-mini | evidence-conditioned | O2 | 完整 | 248 | 1 | 117 | -46.77 | [-53.23, -40.32] |
| popqa | Phi-3-mini | evidence-conditioned | O3 | 完整 | 248 | 9 | 16 | -2.82 | [-6.85, +1.21] |
| popqa | Phi-3-mini | evidence-conditioned | O4 | 完整 | 248 | 3 | 9 | -2.42 | [-5.24, +0.00] |
| popqa | Phi-3-mini | evidence-conditioned | O5 | 完整 | 248 | 232 | 0 | +93.55 | [+90.32, +96.37] |
| popqa | Phi-3-mini | evidence-conditioned | O6 | 完整 | 752 | 0 | 404 | -53.72 | [-57.31, -50.13] |
| popqa | Phi-3-mini | evidence-conditioned | O7 | 完整 | 752 | 220 | 0 | +29.26 | [+26.06, +32.45] |
| popqa | Phi-3-mini | evidence-conditioned | O8 | 完整 | 752 | 584 | 1 | +77.53 | [+74.47, +80.59] |
| popqa | Phi-3-mini | evidence-conditioned | O9 | 完整 | 752 | 112 | 143 | -4.12 | [-8.24, +0.00] |
| popqa | Qwen3-8B | empty | O1 | 完整 | 247 | 192 | 1 | +77.33 | [+72.06, +82.59] |
| popqa | Qwen3-8B | empty | O2 | 完整 | 247 | 14 | 64 | -20.24 | [-26.72, -13.77] |
| popqa | Qwen3-8B | empty | O3 | 完整 | 247 | 2 | 15 | -5.26 | [-8.50, -2.02] |
| popqa | Qwen3-8B | empty | O4 | 完整 | 247 | 4 | 0 | +1.62 | [+0.40, +3.24] |
| popqa | Qwen3-8B | empty | O5 | 完整 | 247 | 204 | 0 | +82.59 | [+77.73, +87.04] |
| popqa | Qwen3-8B | empty | O6 | 完整 | 753 | 1 | 118 | -15.54 | [-18.19, -13.01] |
| popqa | Qwen3-8B | empty | O7 | 完整 | 753 | 116 | 1 | +15.27 | [+12.75, +17.93] |
| popqa | Qwen3-8B | empty | O8 | 完整 | 753 | 540 | 1 | +71.58 | [+68.39, +74.77] |
| popqa | Qwen3-8B | empty | O9 | 完整 | 753 | 163 | 25 | +18.33 | [+15.01, +21.65] |
| popqa | Qwen3-8B | compact | O1 | 完整 | 239 | 185 | 0 | +77.41 | [+71.97, +82.43] |
| popqa | Qwen3-8B | compact | O2 | 完整 | 239 | 2 | 160 | -66.11 | [-72.38, -59.41] |
| popqa | Qwen3-8B | compact | O3 | 完整 | 239 | 3 | 2 | +0.42 | [-1.26, +2.51] |
| popqa | Qwen3-8B | compact | O4 | 完整 | 239 | 0 | 3 | -1.26 | [-2.93, +0.00] |
| popqa | Qwen3-8B | compact | O5 | 完整 | 239 | 185 | 1 | +76.99 | [+71.13, +82.43] |
| popqa | Qwen3-8B | compact | O6 | 完整 | 761 | 1 | 241 | -31.54 | [-34.82, -28.25] |
| popqa | Qwen3-8B | compact | O7 | 完整 | 761 | 75 | 2 | +9.59 | [+7.49, +11.83] |
| popqa | Qwen3-8B | compact | O8 | 完整 | 761 | 538 | 1 | +70.57 | [+67.28, +73.85] |
| popqa | Qwen3-8B | compact | O9 | 完整 | 761 | 126 | 106 | +2.63 | [-1.31, +6.57] |
| popqa | Qwen3-8B | evidence-conditioned | O1 | 完整 | 231 | 63 | 9 | +23.38 | [+17.32, +29.87] |
| popqa | Qwen3-8B | evidence-conditioned | O2 | 完整 | 231 | 23 | 45 | -9.52 | [-16.45, -2.60] |
| popqa | Qwen3-8B | evidence-conditioned | O3 | 完整 | 231 | 0 | 15 | -6.49 | [-9.96, -3.46] |
| popqa | Qwen3-8B | evidence-conditioned | O4 | 完整 | 231 | 6 | 0 | +2.60 | [+0.87, +4.76] |
| popqa | Qwen3-8B | evidence-conditioned | O5 | 完整 | 231 | 70 | 1 | +29.87 | [+23.81, +35.93] |
| popqa | Qwen3-8B | evidence-conditioned | O6 | 完整 | 769 | 1 | 528 | -68.53 | [-71.78, -65.28] |
| popqa | Qwen3-8B | evidence-conditioned | O7 | 完整 | 769 | 131 | 3 | +16.64 | [+13.91, +19.51] |
| popqa | Qwen3-8B | evidence-conditioned | O8 | 完整 | 769 | 581 | 4 | +75.03 | [+71.91, +78.15] |
| popqa | Qwen3-8B | evidence-conditioned | O9 | 完整 | 769 | 142 | 43 | +12.87 | [+9.62, +16.25] |
| popqa | Llama-3.1-8B | empty | O1 | 完整 | 334 | 129 | 4 | +37.43 | [+32.04, +42.81] |
| popqa | Llama-3.1-8B | empty | O2 | 完整 | 334 | 4 | 91 | -26.05 | [-31.14, -21.26] |
| popqa | Llama-3.1-8B | empty | O3 | 完整 | 334 | 20 | 178 | -47.31 | [-53.89, -41.02] |
| popqa | Llama-3.1-8B | empty | O4 | 完整 | 334 | 127 | 26 | +30.24 | [+23.65, +36.53] |
| popqa | Llama-3.1-8B | empty | O5 | 完整 | 334 | 283 | 0 | +84.73 | [+80.84, +88.62] |
| popqa | Llama-3.1-8B | empty | O6 | 完整 | 666 | 0 | 565 | -84.83 | [-87.54, -81.98] |
| popqa | Llama-3.1-8B | empty | O7 | 完整 | 666 | 519 | 2 | +77.63 | [+74.32, +80.78] |
| popqa | Llama-3.1-8B | empty | O8 | 完整 | 666 | 505 | 2 | +75.53 | [+72.22, +78.83] |
| popqa | Llama-3.1-8B | empty | O9 | 完整 | 666 | 146 | 13 | +19.97 | [+16.52, +23.42] |
| popqa | Llama-3.1-8B | compact | O1 | 完整 | 338 | 288 | 2 | +84.62 | [+80.47, +88.46] |
| popqa | Llama-3.1-8B | compact | O2 | 完整 | 338 | 11 | 151 | -41.42 | [-47.34, -35.50] |
| popqa | Llama-3.1-8B | compact | O3 | 完整 | 338 | 40 | 33 | +2.07 | [-2.66, +7.10] |
| popqa | Llama-3.1-8B | compact | O4 | 完整 | 338 | 59 | 33 | +7.69 | [+2.37, +13.31] |
| popqa | Llama-3.1-8B | compact | O5 | 完整 | 338 | 282 | 3 | +82.54 | [+78.11, +86.69] |
| popqa | Llama-3.1-8B | compact | O6 | 完整 | 662 | 0 | 318 | -48.04 | [-51.81, -44.26] |
| popqa | Llama-3.1-8B | compact | O7 | 完整 | 662 | 296 | 1 | +44.56 | [+40.79, +48.34] |
| popqa | Llama-3.1-8B | compact | O8 | 完整 | 662 | 505 | 3 | +75.83 | [+72.51, +79.15] |
| popqa | Llama-3.1-8B | compact | O9 | 完整 | 662 | 125 | 25 | +15.11 | [+11.78, +18.58] |
| popqa | Llama-3.1-8B | evidence-conditioned | O1 | 完整 | 321 | 172 | 17 | +48.29 | [+41.74, +54.83] |
| popqa | Llama-3.1-8B | evidence-conditioned | O2 | 完整 | 321 | 31 | 72 | -12.77 | [-19.00, -6.54] |
| popqa | Llama-3.1-8B | evidence-conditioned | O3 | 完整 | 321 | 29 | 109 | -24.92 | [-31.46, -18.38] |
| popqa | Llama-3.1-8B | evidence-conditioned | O4 | 完整 | 321 | 49 | 31 | +5.61 | [+0.31, +11.21] |
| popqa | Llama-3.1-8B | evidence-conditioned | O5 | 完整 | 321 | 236 | 1 | +73.21 | [+68.22, +78.19] |
| popqa | Llama-3.1-8B | evidence-conditioned | O6 | 完整 | 679 | 0 | 428 | -63.03 | [-66.57, -59.35] |
| popqa | Llama-3.1-8B | evidence-conditioned | O7 | 完整 | 679 | 318 | 0 | +46.83 | [+43.15, +50.52] |
| popqa | Llama-3.1-8B | evidence-conditioned | O8 | 完整 | 679 | 530 | 1 | +77.91 | [+74.82, +81.00] |
| popqa | Llama-3.1-8B | evidence-conditioned | O9 | 完整 | 679 | 117 | 9 | +15.91 | [+12.96, +18.85] |

### 既有排除敏感性下的 O1–O9 重算

保留原自然队列，排除指定题号后重算。

| 数据集 | 模型 | 提示 | 排除范围 | 对比 | 状态 | 保留配对题数 | 差（百分点） | 95% 区间（百分点） |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Phi-3-mini | empty | PopQA 排除 E0 的 17 题 | O1 | 完整 | 243 | +70.37 | [+64.20, +76.13] |
| popqa | Phi-3-mini | empty | PopQA 排除 P 未命中别名的四题 | O1 | 完整 | 249 | +70.28 | [+64.26, +75.90] |
| popqa | Phi-3-mini | empty | PopQA 排除 E0 的 17 题 | O2 | 完整 | 243 | -36.21 | [-42.39, -30.04] |
| popqa | Phi-3-mini | empty | PopQA 排除 P 未命中别名的四题 | O2 | 完整 | 249 | -35.74 | [-42.17, -29.72] |
| popqa | Phi-3-mini | empty | PopQA 排除 E0 的 17 题 | O3 | 完整 | 243 | -20.99 | [-27.16, -14.81] |
| popqa | Phi-3-mini | empty | PopQA 排除 P 未命中别名的四题 | O3 | 完整 | 249 | -20.88 | [-26.91, -14.86] |
| popqa | Phi-3-mini | empty | PopQA 排除 E0 的 17 题 | O4 | 完整 | 243 | -3.70 | [-7.41, +0.00] |
| popqa | Phi-3-mini | empty | PopQA 排除 P 未命中别名的四题 | O4 | 完整 | 249 | -3.61 | [-7.23, +0.00] |
| popqa | Phi-3-mini | empty | PopQA 排除 E0 的 17 题 | O5 | 完整 | 243 | +91.36 | [+87.65, +94.65] |
| popqa | Phi-3-mini | empty | PopQA 排除 P 未命中别名的四题 | O5 | 完整 | 249 | +91.16 | [+87.55, +94.78] |
| popqa | Phi-3-mini | empty | PopQA 排除 E0 的 17 题 | O6 | 完整 | 740 | -80.00 | [-82.84, -77.16] |
| popqa | Phi-3-mini | empty | PopQA 排除 P 未命中别名的四题 | O6 | 完整 | 747 | -79.52 | [-82.33, -76.57] |
| popqa | Phi-3-mini | empty | PopQA 排除 E0 的 17 题 | O7 | 完整 | 740 | +78.65 | [+75.54, +81.62] |
| popqa | Phi-3-mini | empty | PopQA 排除 P 未命中别名的四题 | O7 | 完整 | 747 | +78.71 | [+75.77, +81.53] |
| popqa | Phi-3-mini | empty | PopQA 排除 E0 的 17 题 | O8 | 完整 | 740 | +81.49 | [+78.65, +84.32] |
| popqa | Phi-3-mini | empty | PopQA 排除 P 未命中别名的四题 | O8 | 完整 | 747 | +82.06 | [+79.25, +84.74] |
| popqa | Phi-3-mini | empty | PopQA 排除 E0 的 17 题 | O9 | 完整 | 740 | +15.27 | [+12.43, +18.24] |
| popqa | Phi-3-mini | empty | PopQA 排除 P 未命中别名的四题 | O9 | 完整 | 747 | +15.13 | [+12.32, +18.07] |
| popqa | Phi-3-mini | compact | PopQA 排除 E0 的 17 题 | O1 | 完整 | 239 | +93.72 | [+90.38, +96.65] |
| popqa | Phi-3-mini | compact | PopQA 排除 P 未命中别名的四题 | O1 | 完整 | 246 | +93.50 | [+90.24, +96.34] |
| popqa | Phi-3-mini | compact | PopQA 排除 E0 的 17 题 | O2 | 完整 | 239 | -46.03 | [-52.30, -39.75] |
| popqa | Phi-3-mini | compact | PopQA 排除 P 未命中别名的四题 | O2 | 完整 | 246 | -46.75 | [-52.85, -40.65] |
| popqa | Phi-3-mini | compact | PopQA 排除 E0 的 17 题 | O3 | 完整 | 239 | -1.67 | [-5.86, +2.51] |
| popqa | Phi-3-mini | compact | PopQA 排除 P 未命中别名的四题 | O3 | 完整 | 246 | -2.03 | [-6.10, +2.03] |
| popqa | Phi-3-mini | compact | PopQA 排除 E0 的 17 题 | O4 | 完整 | 239 | -3.35 | [-6.28, -0.84] |
| popqa | Phi-3-mini | compact | PopQA 排除 P 未命中别名的四题 | O4 | 完整 | 246 | -3.25 | [-6.10, -0.41] |
| popqa | Phi-3-mini | compact | PopQA 排除 E0 的 17 题 | O5 | 完整 | 239 | +95.40 | [+92.47, +97.91] |
| popqa | Phi-3-mini | compact | PopQA 排除 P 未命中别名的四题 | O5 | 完整 | 246 | +95.53 | [+92.68, +97.97] |
| popqa | Phi-3-mini | compact | PopQA 排除 E0 的 17 题 | O6 | 完整 | 744 | -80.38 | [-83.20, -77.55] |
| popqa | Phi-3-mini | compact | PopQA 排除 P 未命中别名的四题 | O6 | 完整 | 750 | -79.87 | [-82.80, -76.93] |
| popqa | Phi-3-mini | compact | PopQA 排除 E0 的 17 题 | O7 | 完整 | 744 | +51.75 | [+48.25, +55.38] |
| popqa | Phi-3-mini | compact | PopQA 排除 P 未命中别名的四题 | O7 | 完整 | 750 | +51.87 | [+48.27, +55.47] |
| popqa | Phi-3-mini | compact | PopQA 排除 E0 的 17 题 | O8 | 完整 | 744 | +80.65 | [+77.69, +83.33] |
| popqa | Phi-3-mini | compact | PopQA 排除 P 未命中别名的四题 | O8 | 完整 | 750 | +81.20 | [+78.40, +84.00] |
| popqa | Phi-3-mini | compact | PopQA 排除 E0 的 17 题 | O9 | 完整 | 744 | +5.91 | [+2.28, +9.68] |
| popqa | Phi-3-mini | compact | PopQA 排除 P 未命中别名的四题 | O9 | 完整 | 750 | +5.47 | [+2.00, +9.07] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 E0 的 17 题 | O1 | 完整 | 241 | +91.29 | [+87.55, +94.61] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O1 | 完整 | 248 | +90.73 | [+87.10, +93.95] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 E0 的 17 题 | O2 | 完整 | 241 | -47.30 | [-53.94, -41.08] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O2 | 完整 | 248 | -46.77 | [-53.23, -40.32] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 E0 的 17 题 | O3 | 完整 | 241 | -2.90 | [-7.05, +1.24] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O3 | 完整 | 248 | -2.82 | [-6.85, +1.21] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 E0 的 17 题 | O4 | 完整 | 241 | -2.90 | [-5.81, -0.41] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O4 | 完整 | 248 | -2.82 | [-5.65, -0.40] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 E0 的 17 题 | O5 | 完整 | 241 | +94.19 | [+90.87, +97.10] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O5 | 完整 | 248 | +93.55 | [+90.32, +96.37] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 E0 的 17 题 | O6 | 完整 | 742 | -69.27 | [-72.51, -65.90] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O6 | 完整 | 748 | -68.45 | [-71.79, -65.11] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 E0 的 17 题 | O7 | 完整 | 742 | +72.64 | [+69.27, +75.88] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O7 | 完整 | 748 | +72.33 | [+69.12, +75.53] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 E0 的 17 题 | O8 | 完整 | 742 | +78.84 | [+75.88, +81.67] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O8 | 完整 | 748 | +79.41 | [+76.47, +82.22] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 E0 的 17 题 | O9 | 完整 | 742 | +5.93 | [+2.29, +9.70] |
| popqa | Phi-3-mini | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O9 | 完整 | 748 | +5.21 | [+1.60, +8.82] |
| popqa | Qwen3-8B | empty | PopQA 排除 E0 的 17 题 | O1 | 完整 | 240 | +77.08 | [+71.67, +82.50] |
| popqa | Qwen3-8B | empty | PopQA 排除 P 未命中别名的四题 | O1 | 完整 | 247 | +77.33 | [+72.06, +82.59] |
| popqa | Qwen3-8B | empty | PopQA 排除 E0 的 17 题 | O2 | 完整 | 240 | -20.42 | [-27.08, -13.75] |
| popqa | Qwen3-8B | empty | PopQA 排除 P 未命中别名的四题 | O2 | 完整 | 247 | -20.24 | [-26.72, -13.77] |
| popqa | Qwen3-8B | empty | PopQA 排除 E0 的 17 题 | O3 | 完整 | 240 | -5.42 | [-8.75, -2.08] |
| popqa | Qwen3-8B | empty | PopQA 排除 P 未命中别名的四题 | O3 | 完整 | 247 | -5.26 | [-8.50, -2.02] |
| popqa | Qwen3-8B | empty | PopQA 排除 E0 的 17 题 | O4 | 完整 | 240 | +1.67 | [+0.42, +3.33] |
| popqa | Qwen3-8B | empty | PopQA 排除 P 未命中别名的四题 | O4 | 完整 | 247 | +1.62 | [+0.40, +3.24] |
| popqa | Qwen3-8B | empty | PopQA 排除 E0 的 17 题 | O5 | 完整 | 240 | +82.50 | [+77.50, +87.08] |
| popqa | Qwen3-8B | empty | PopQA 排除 P 未命中别名的四题 | O5 | 完整 | 247 | +82.59 | [+77.73, +87.04] |
| popqa | Qwen3-8B | empty | PopQA 排除 E0 的 17 题 | O6 | 完整 | 743 | -33.78 | [-37.28, -30.42] |
| popqa | Qwen3-8B | empty | PopQA 排除 P 未命中别名的四题 | O6 | 完整 | 749 | -33.78 | [-37.25, -30.44] |
| popqa | Qwen3-8B | empty | PopQA 排除 E0 的 17 题 | O7 | 完整 | 743 | +22.21 | [+19.25, +25.30] |
| popqa | Qwen3-8B | empty | PopQA 排除 P 未命中别名的四题 | O7 | 完整 | 749 | +22.16 | [+19.23, +25.23] |
| popqa | Qwen3-8B | empty | PopQA 排除 E0 的 17 题 | O8 | 完整 | 743 | +71.33 | [+67.97, +74.56] |
| popqa | Qwen3-8B | empty | PopQA 排除 P 未命中别名的四题 | O8 | 完整 | 749 | +71.96 | [+68.76, +75.17] |
| popqa | Qwen3-8B | empty | PopQA 排除 E0 的 17 题 | O9 | 完整 | 743 | +19.92 | [+16.55, +23.28] |
| popqa | Qwen3-8B | empty | PopQA 排除 P 未命中别名的四题 | O9 | 完整 | 749 | +19.89 | [+16.56, +23.23] |
| popqa | Qwen3-8B | compact | PopQA 排除 E0 的 17 题 | O1 | 完整 | 232 | +76.72 | [+71.12, +81.90] |
| popqa | Qwen3-8B | compact | PopQA 排除 P 未命中别名的四题 | O1 | 完整 | 239 | +76.99 | [+71.55, +82.01] |
| popqa | Qwen3-8B | compact | PopQA 排除 E0 的 17 题 | O2 | 完整 | 232 | -65.09 | [-71.12, -58.62] |
| popqa | Qwen3-8B | compact | PopQA 排除 P 未命中别名的四题 | O2 | 完整 | 239 | -65.69 | [-71.97, -59.00] |
| popqa | Qwen3-8B | compact | PopQA 排除 E0 的 17 题 | O3 | 完整 | 232 | +0.43 | [-1.29, +2.59] |
| popqa | Qwen3-8B | compact | PopQA 排除 P 未命中别名的四题 | O3 | 完整 | 239 | +0.42 | [-1.26, +2.51] |
| popqa | Qwen3-8B | compact | PopQA 排除 E0 的 17 题 | O4 | 完整 | 232 | -1.29 | [-3.02, +0.00] |
| popqa | Qwen3-8B | compact | PopQA 排除 P 未命中别名的四题 | O4 | 完整 | 239 | -1.26 | [-2.93, +0.00] |
| popqa | Qwen3-8B | compact | PopQA 排除 E0 的 17 题 | O5 | 完整 | 232 | +76.29 | [+70.69, +81.90] |
| popqa | Qwen3-8B | compact | PopQA 排除 P 未命中别名的四题 | O5 | 完整 | 239 | +76.57 | [+70.71, +82.01] |
| popqa | Qwen3-8B | compact | PopQA 排除 E0 的 17 题 | O6 | 完整 | 751 | -38.08 | [-41.54, -34.62] |
| popqa | Qwen3-8B | compact | PopQA 排除 P 未命中别名的四题 | O6 | 完整 | 757 | -37.52 | [-41.08, -34.08] |
| popqa | Qwen3-8B | compact | PopQA 排除 E0 的 17 题 | O7 | 完整 | 751 | +10.92 | [+8.66, +13.18] |
| popqa | Qwen3-8B | compact | PopQA 排除 P 未命中别名的四题 | O7 | 完整 | 757 | +10.83 | [+8.59, +13.08] |
| popqa | Qwen3-8B | compact | PopQA 排除 E0 的 17 题 | O8 | 完整 | 751 | +70.44 | [+67.24, +73.64] |
| popqa | Qwen3-8B | compact | PopQA 排除 P 未命中别名的四题 | O8 | 完整 | 757 | +71.07 | [+67.77, +74.24] |
| popqa | Qwen3-8B | compact | PopQA 排除 E0 的 17 题 | O9 | 完整 | 751 | +3.60 | [-0.40, +7.59] |
| popqa | Qwen3-8B | compact | PopQA 排除 P 未命中别名的四题 | O9 | 完整 | 757 | +3.43 | [-0.40, +7.40] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O1 | 完整 | 224 | +22.32 | [+15.62, +29.02] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O1 | 完整 | 231 | +22.94 | [+16.88, +29.44] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O2 | 完整 | 224 | -9.38 | [-16.52, -2.23] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O2 | 完整 | 231 | -9.09 | [-16.02, -2.16] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O3 | 完整 | 224 | -6.70 | [-9.82, -3.57] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O3 | 完整 | 231 | -6.49 | [-9.96, -3.46] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O4 | 完整 | 224 | +2.68 | [+0.89, +4.91] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O4 | 完整 | 231 | +2.60 | [+0.87, +4.76] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O5 | 完整 | 224 | +29.02 | [+23.21, +35.27] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O5 | 完整 | 231 | +29.44 | [+23.38, +35.50] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O6 | 完整 | 759 | -77.47 | [-80.37, -74.44] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O6 | 完整 | 765 | -77.12 | [-80.13, -74.25] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O7 | 完整 | 759 | +18.18 | [+15.42, +21.08] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O7 | 完整 | 765 | +18.30 | [+15.56, +21.18] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O8 | 完整 | 759 | +74.84 | [+71.54, +78.00] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O8 | 完整 | 765 | +75.42 | [+72.16, +78.43] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O9 | 完整 | 759 | +13.97 | [+10.80, +17.39] |
| popqa | Qwen3-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O9 | 完整 | 765 | +13.99 | [+10.72, +17.25] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 E0 的 17 题 | O1 | 完整 | 326 | +39.26 | [+33.74, +44.79] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 P 未命中别名的四题 | O1 | 完整 | 334 | +38.62 | [+33.23, +44.01] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 E0 的 17 题 | O2 | 完整 | 326 | -29.14 | [-34.36, -23.93] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 P 未命中别名的四题 | O2 | 完整 | 334 | -28.44 | [-33.53, -23.35] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 E0 的 17 题 | O3 | 完整 | 326 | -45.09 | [-51.53, -38.34] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 P 未命中别名的四题 | O3 | 完整 | 334 | -45.81 | [-52.40, -39.22] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 E0 的 17 题 | O4 | 完整 | 326 | +26.69 | [+20.25, +33.13] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 P 未命中别名的四题 | O4 | 完整 | 334 | +27.54 | [+20.96, +33.83] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 E0 的 17 题 | O5 | 完整 | 326 | +84.36 | [+80.37, +88.34] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 P 未命中别名的四题 | O5 | 完整 | 334 | +84.43 | [+80.24, +88.32] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 E0 的 17 题 | O6 | 完整 | 657 | -89.65 | [-91.93, -87.21] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 P 未命中别名的四题 | O6 | 完整 | 662 | -89.73 | [-91.99, -87.46] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 E0 的 17 题 | O7 | 完整 | 657 | +85.84 | [+83.11, +88.43] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 P 未命中别名的四题 | O7 | 完整 | 662 | +86.10 | [+83.38, +88.67] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 E0 的 17 题 | O8 | 完整 | 657 | +75.49 | [+72.15, +78.69] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 P 未命中别名的四题 | O8 | 完整 | 662 | +75.98 | [+72.66, +79.15] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 E0 的 17 题 | O9 | 完整 | 657 | +21.16 | [+17.96, +24.51] |
| popqa | Llama-3.1-8B | empty | PopQA 排除 P 未命中别名的四题 | O9 | 完整 | 662 | +20.85 | [+17.67, +24.17] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 E0 的 17 题 | O1 | 完整 | 329 | +85.41 | [+81.16, +89.36] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 P 未命中别名的四题 | O1 | 完整 | 338 | +84.91 | [+81.07, +88.76] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 E0 的 17 题 | O2 | 完整 | 329 | -46.20 | [-51.98, -40.43] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 P 未命中别名的四题 | O2 | 完整 | 338 | -44.67 | [-50.59, -38.76] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 E0 的 17 题 | O3 | 完整 | 329 | +2.43 | [-2.43, +7.29] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 P 未命中别名的四题 | O3 | 完整 | 338 | +2.07 | [-2.66, +6.80] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 E0 的 17 题 | O4 | 完整 | 329 | +6.99 | [+1.52, +12.46] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 P 未命中别名的四题 | O4 | 完整 | 338 | +7.40 | [+2.07, +13.02] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 E0 的 17 题 | O5 | 完整 | 329 | +82.98 | [+78.72, +86.93] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 P 未命中别名的四题 | O5 | 完整 | 338 | +82.84 | [+78.70, +86.69] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 E0 的 17 题 | O6 | 完整 | 654 | -64.22 | [-67.74, -60.40] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 P 未命中别名的四题 | O6 | 完整 | 658 | -63.68 | [-67.33, -60.03] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 E0 的 17 题 | O7 | 完整 | 654 | +65.44 | [+61.77, +69.11] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 P 未命中别名的四题 | O7 | 完整 | 658 | +64.59 | [+60.79, +68.24] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 E0 的 17 题 | O8 | 完整 | 654 | +76.45 | [+73.09, +79.66] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 P 未命中别名的四题 | O8 | 完整 | 658 | +76.90 | [+73.56, +80.09] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 E0 的 17 题 | O9 | 完整 | 654 | +16.21 | [+13.00, +19.57] |
| popqa | Llama-3.1-8B | compact | PopQA 排除 P 未命中别名的四题 | O9 | 完整 | 658 | +16.11 | [+12.77, +19.45] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O1 | 完整 | 313 | +44.73 | [+38.02, +51.44] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O1 | 完整 | 321 | +43.30 | [+36.76, +49.84] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O2 | 完整 | 313 | -10.86 | [-16.61, -5.11] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O2 | 完整 | 321 | -10.28 | [-16.20, -4.36] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O3 | 完整 | 313 | -21.09 | [-27.48, -14.38] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O3 | 完整 | 321 | -22.74 | [-29.28, -16.20] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O4 | 完整 | 313 | +3.83 | [-1.28, +8.95] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O4 | 完整 | 321 | +4.67 | [-0.62, +9.97] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O5 | 完整 | 313 | +65.81 | [+60.38, +70.93] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O5 | 完整 | 321 | +66.04 | [+60.75, +71.34] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O6 | 完整 | 670 | -87.91 | [-90.30, -85.37] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O6 | 完整 | 675 | -87.70 | [-90.07, -85.19] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O7 | 完整 | 670 | +70.15 | [+66.72, +73.58] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O7 | 完整 | 675 | +69.63 | [+66.07, +73.19] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O8 | 完整 | 670 | +78.51 | [+75.22, +81.49] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O8 | 完整 | 675 | +78.96 | [+75.85, +82.07] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 E0 的 17 题 | O9 | 完整 | 670 | +16.72 | [+13.73, +19.85] |
| popqa | Llama-3.1-8B | evidence-conditioned | PopQA 排除 P 未命中别名的四题 | O9 | 完整 | 675 | +16.59 | [+13.78, +19.56] |
| exfever | Phi-3-mini | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O1 | 完整 | 219 | -7.76 | [-17.35, +1.83] |
| exfever | Phi-3-mini | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O2 | 完整 | 219 | -4.57 | [-12.79, +3.65] |
| exfever | Phi-3-mini | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O3 | 完整 | 219 | -17.81 | [-26.48, -9.13] |
| exfever | Phi-3-mini | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O4 | 完整 | 219 | -18.26 | [-25.57, -10.95] |
| exfever | Phi-3-mini | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O5 | 完整 | 219 | +10.05 | [+0.46, +20.09] |
| exfever | Phi-3-mini | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O6 | 完整 | 138 | +39.86 | [+31.14, +48.55] |
| exfever | Phi-3-mini | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O7 | 完整 | 138 | -6.52 | [-16.67, +3.62] |
| exfever | Phi-3-mini | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O8 | 完整 | 138 | +1.45 | [-10.14, +13.04] |
| exfever | Phi-3-mini | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O9 | 完整 | 138 | -24.64 | [-34.06, -15.22] |
| exfever | Phi-3-mini | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O1 | 完整 | 243 | +3.29 | [-5.35, +11.93] |
| exfever | Phi-3-mini | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O2 | 完整 | 243 | -18.11 | [-25.93, -10.29] |
| exfever | Phi-3-mini | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O3 | 完整 | 243 | -4.94 | [-13.58, +3.70] |
| exfever | Phi-3-mini | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O4 | 完整 | 243 | -25.10 | [-32.10, -18.11] |
| exfever | Phi-3-mini | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O5 | 完整 | 243 | +8.23 | [+0.00, +16.46] |
| exfever | Phi-3-mini | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O6 | 完整 | 143 | +34.27 | [+25.87, +42.66] |
| exfever | Phi-3-mini | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O7 | 完整 | 143 | -13.29 | [-23.08, -3.50] |
| exfever | Phi-3-mini | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O8 | 完整 | 143 | -3.50 | [-15.38, +8.39] |
| exfever | Phi-3-mini | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O9 | 完整 | 143 | -22.38 | [-30.07, -14.69] |
| exfever | Phi-3-mini | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O1 | 完整 | 224 | +9.82 | [+0.45, +19.20] |
| exfever | Phi-3-mini | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O2 | 完整 | 224 | -16.07 | [-24.11, -8.04] |
| exfever | Phi-3-mini | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O3 | 完整 | 224 | -0.45 | [-9.38, +8.48] |
| exfever | Phi-3-mini | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O4 | 完整 | 224 | -20.09 | [-27.68, -12.95] |
| exfever | Phi-3-mini | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O5 | 完整 | 224 | +10.27 | [+1.34, +18.75] |
| exfever | Phi-3-mini | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O6 | 完整 | 144 | +40.97 | [+32.64, +49.31] |
| exfever | Phi-3-mini | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O7 | 完整 | 144 | -7.64 | [-18.75, +3.47] |
| exfever | Phi-3-mini | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O8 | 完整 | 144 | -6.94 | [-17.36, +3.47] |
| exfever | Phi-3-mini | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O9 | 完整 | 144 | -16.67 | [-25.00, -8.33] |
| exfever | Qwen3-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O1 | 完整 | 241 | +9.54 | [+0.83, +18.26] |
| exfever | Qwen3-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O2 | 完整 | 241 | -39.00 | [-46.06, -31.95] |
| exfever | Qwen3-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O3 | 完整 | 241 | -25.73 | [-32.78, -18.67] |
| exfever | Qwen3-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O4 | 完整 | 241 | +24.07 | [+18.67, +29.46] |
| exfever | Qwen3-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O5 | 完整 | 241 | +35.27 | [+27.80, +42.32] |
| exfever | Qwen3-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O6 | 完整 | 148 | +10.81 | [+0.00, +21.62] |
| exfever | Qwen3-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O7 | 完整 | 148 | -41.89 | [-50.68, -33.11] |
| exfever | Qwen3-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O8 | 完整 | 148 | +23.65 | [+12.84, +33.78] |
| exfever | Qwen3-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O9 | 完整 | 148 | +4.05 | [-3.38, +11.49] |
| exfever | Qwen3-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O1 | 完整 | 238 | +35.29 | [+27.31, +43.28] |
| exfever | Qwen3-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O2 | 完整 | 238 | -46.22 | [-52.94, -39.50] |
| exfever | Qwen3-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O3 | 完整 | 238 | -3.36 | [-9.24, +2.52] |
| exfever | Qwen3-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O4 | 完整 | 238 | +23.53 | [+17.65, +29.83] |
| exfever | Qwen3-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O5 | 完整 | 238 | +38.66 | [+31.09, +46.22] |
| exfever | Qwen3-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O6 | 完整 | 149 | +28.86 | [+17.45, +40.27] |
| exfever | Qwen3-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O7 | 完整 | 149 | -46.98 | [-55.70, -38.26] |
| exfever | Qwen3-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O8 | 完整 | 149 | +12.08 | [+0.67, +23.49] |
| exfever | Qwen3-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O9 | 完整 | 149 | -4.03 | [-11.41, +3.36] |
| exfever | Qwen3-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O1 | 完整 | 245 | -15.10 | [-21.22, -8.57] |
| exfever | Qwen3-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O2 | 完整 | 245 | -7.76 | [-12.24, -3.27] |
| exfever | Qwen3-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O3 | 完整 | 245 | -14.29 | [-21.22, -7.35] |
| exfever | Qwen3-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O4 | 完整 | 245 | +21.22 | [+15.10, +27.35] |
| exfever | Qwen3-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O5 | 完整 | 245 | -0.82 | [-6.53, +4.90] |
| exfever | Qwen3-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O6 | 完整 | 144 | -26.39 | [-36.11, -16.67] |
| exfever | Qwen3-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O7 | 完整 | 144 | -8.33 | [-13.89, -2.78] |
| exfever | Qwen3-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O8 | 完整 | 144 | +65.28 | [+56.94, +73.61] |
| exfever | Qwen3-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O9 | 完整 | 144 | -4.17 | [-10.42, +2.08] |
| exfever | Llama-3.1-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O1 | 完整 | 237 | -25.32 | [-31.65, -18.99] |
| exfever | Llama-3.1-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O2 | 完整 | 237 | +26.58 | [+19.83, +33.33] |
| exfever | Llama-3.1-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O3 | 完整 | 237 | -62.45 | [-68.79, -55.70] |
| exfever | Llama-3.1-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O4 | 完整 | 237 | +62.87 | [+56.54, +69.20] |
| exfever | Llama-3.1-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O5 | 完整 | 237 | +37.13 | [+28.69, +45.57] |
| exfever | Llama-3.1-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O6 | 完整 | 119 | -49.58 | [-59.66, -39.50] |
| exfever | Llama-3.1-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O7 | 完整 | 119 | +42.02 | [+31.09, +52.94] |
| exfever | Llama-3.1-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O8 | 完整 | 119 | +47.06 | [+34.45, +59.66] |
| exfever | Llama-3.1-8B | empty | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O9 | 完整 | 119 | +20.17 | [+11.76, +28.57] |
| exfever | Llama-3.1-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O1 | 完整 | 248 | +16.13 | [+8.46, +23.79] |
| exfever | Llama-3.1-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O2 | 完整 | 248 | -32.26 | [-40.32, -23.39] |
| exfever | Llama-3.1-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O3 | 完整 | 248 | -28.63 | [-36.29, -20.97] |
| exfever | Llama-3.1-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O4 | 完整 | 248 | +33.06 | [+25.40, +40.73] |
| exfever | Llama-3.1-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O5 | 完整 | 248 | +44.76 | [+37.10, +52.02] |
| exfever | Llama-3.1-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O6 | 完整 | 117 | -35.90 | [-47.01, -24.79] |
| exfever | Llama-3.1-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O7 | 完整 | 117 | +23.93 | [+12.82, +35.04] |
| exfever | Llama-3.1-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O8 | 完整 | 117 | +48.72 | [+38.46, +58.97] |
| exfever | Llama-3.1-8B | compact | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O9 | 完整 | 117 | +11.97 | [+2.56, +21.37] |
| exfever | Llama-3.1-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O1 | 完整 | 214 | -44.39 | [-51.87, -36.92] |
| exfever | Llama-3.1-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O2 | 完整 | 214 | +36.92 | [+28.97, +44.86] |
| exfever | Llama-3.1-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O3 | 完整 | 214 | -43.46 | [-50.93, -36.45] |
| exfever | Llama-3.1-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O4 | 完整 | 214 | +42.99 | [+35.98, +50.00] |
| exfever | Llama-3.1-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O5 | 完整 | 214 | -0.93 | [-10.75, +8.88] |
| exfever | Llama-3.1-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O6 | 完整 | 113 | -67.26 | [-76.99, -57.52] |
| exfever | Llama-3.1-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O7 | 完整 | 113 | +49.56 | [+38.94, +60.18] |
| exfever | Llama-3.1-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O8 | 完整 | 113 | +71.68 | [+61.95, +80.53] |
| exfever | Llama-3.1-8B | evidence-conditioned | EX-FEVER 排除 E0 冒烟重叠的 11 题 | O9 | 完整 | 113 | +7.08 | [+1.77, +13.27] |

### 0-P (W) 与 E1 evidence 重叠格逐题比对

仅核对 Qwen3-8B 和 Llama-3.1-8B 的无提示格，按保存的 E1 evidence 快照对齐。

| 数据集 | 模型 | 提示 | 条件 | E2 条数 | 已对齐 | 未比对 | 原始回答不一致 | 渲染输入哈希不一致 | 状态 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| popqa | Qwen3-8B | empty | 0-P (W) | 247 | 247 | 0 | 0 | 0 | 已比对 |
| popqa | Llama-3.1-8B | empty | 0-P (W) | 334 | 334 | 0 | 0 | 0 | 已比对 |
| exfever | Qwen3-8B | empty | 0-P (W) | 248 | 248 | 0 | 0 | 0 | 已比对 |
| exfever | Llama-3.1-8B | empty | 0-P (W) | 245 | 245 | 0 | 0 | 0 | 已比对 |

## 生成计时

MC 派生终答引用既有回复，机时仅计实际生成调用。

| 数据集 | 模型 | 阶段 | 调用数 | 推理秒 | 准备及写请求秒 | 加载秒 |
| --- | --- | --- | --- | --- | --- | --- |
| exfever | Llama-3.1-8B | exfever-core | 3272 | 25415.55 | 4.77 | 11.89 |
| exfever | Llama-3.1-8B | exfever-evidence | 1528 | 12215.90 | 2.15 | 10.18 |
| exfever | Llama-3.1-8B | exfever-mc | 753 | 617.96 | 0.91 | 20.98 |
| exfever | Phi-3-mini | exfever-core | 3381 | 21402.79 | 2.81 | 16.00 |
| exfever | Phi-3-mini | exfever-evidence | 1682 | 8841.31 | 1.52 | 9.15 |
| exfever | Phi-3-mini | exfever-mc | 734 | 309.28 | 0.71 | 4.59 |
| exfever | Qwen3-8B | exfever-core | 3498 | 20169.09 | 4.94 | 11.64 |
| exfever | Qwen3-8B | exfever-evidence | 1747 | 9999.09 | 2.69 | 11.44 |
| exfever | Qwen3-8B | exfever-mc | 820 | 566.19 | 1.00 | 20.90 |
| popqa | Llama-3.1-8B | popqa | 14007 | 23344.78 | 15.19 | 18.20 |
| popqa | Llama-3.1-8B | popqa-mc | 2020 | 1161.38 | 2.35 | 20.84 |
| popqa | Phi-3-mini | popqa | 14257 | 36068.59 | 18.34 | 12.43 |
| popqa | Phi-3-mini | popqa-mc | 2020 | 692.81 | 1.65 | 9.25 |
| popqa | Qwen3-8B | popqa | 14283 | 16154.67 | 18.08 | 26.38 |
| popqa | Qwen3-8B | popqa-mc | 2020 | 1095.51 | 2.41 | 21.55 |
| exfever | Llama-3.1-8B | options-exfever-core | 1243 | 9307.75 | 2.02 | 10.64 |
| exfever | Llama-3.1-8B | options-exfever-evidence | 557 | 4332.69 | 0.87 | 10.21 |
| exfever | Phi-3-mini | options-exfever-core | 1239 | 6872.54 | 1.49 | 4.76 |
| exfever | Phi-3-mini | options-exfever-evidence | 608 | 3200.00 | 0.74 | 4.86 |
| exfever | Qwen3-8B | options-exfever-core | 1292 | 6544.68 | 2.33 | 11.24 |
| exfever | Qwen3-8B | options-exfever-evidence | 653 | 3470.35 | 1.16 | 11.25 |
| popqa | Llama-3.1-8B | options-popqa | 3993 | 6589.65 | 5.11 | 10.43 |
| popqa | Phi-3-mini | options-popqa | 3743 | 7199.33 | 3.53 | 7.66 |
| popqa | Qwen3-8B | options-popqa | 3717 | 6148.09 | 5.59 | 11.11 |
