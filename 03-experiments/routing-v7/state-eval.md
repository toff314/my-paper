# 组合状态与判定器结果（routing-v7）

## dev60 状态分类

| 方法 | acc | macro-F1 | 可答 R | 条件不足 R | 不可比 R | 不可观测 R |
|---|---:|---:|---:|---:|---:|---:|
| rule_k | 100.0% | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| retrieval_k | 100.0% | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| nb | 100.0% | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| single_llm_k26 | 96.7% | 0.941 | 1.000 | 1.000 | 0.714 | 1.000 |
| combo_v4_k2.6 | 100.0% | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| combo_v4_k2.6@0.9 | 100.0% | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| combo_v4_kimi-for-coding | 100.0% | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| combo_v4_kimi-for-coding@0.9 | 100.0% | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| combo_v4_k3.2-flash | 98.3% | 0.978 | 1.000 | 1.000 | 0.857 | 1.000 |
| combo_v4_k3.2-flash@0.9 | 98.3% | 0.981 | 1.000 | 1.000 | 0.857 | 1.000 |

## ind120 状态分类

| 方法 | acc | macro-F1 | 可答 R | 条件不足 R | 不可比 R | 不可观测 R |
|---|---:|---:|---:|---:|---:|---:|
| rule_k | 68.3% | 0.592 | 0.692 | 1.000 | 0.800 | 0.067 |
| retrieval_k | 69.2% | 0.648 | 0.785 | 0.400 | 0.800 | 0.533 |
| nb | 60.0% | 0.598 | 0.400 | 1.000 | 0.900 | 0.533 |
| single_llm_k26 | 90.8% | 0.866 | 0.985 | 1.000 | 0.850 | 0.533 |
| single_kimi-for-coding | 90.8% | 0.874 | 0.985 | 0.950 | 0.850 | 0.600 |
| single_k3.2-flash | 90.8% | 0.893 | 0.954 | 1.000 | 0.800 | 0.733 |
| combo_v4_k2.6 | 97.5% | 0.970 | 1.000 | 1.000 | 0.950 | 0.867 |
| combo_v4_k2.6@0.9 | 97.5% | 0.972 | 1.000 | 1.000 | 0.950 | 0.867 |
| combo_v4_kimi-for-coding | 97.5% | 0.967 | 1.000 | 1.000 | 1.000 | 0.800 |
| combo_v4_kimi-for-coding@0.9 | 97.5% | 0.969 | 1.000 | 1.000 | 1.000 | 0.800 |
| combo_v4_k3.2-flash | 98.3% | 0.979 | 1.000 | 1.000 | 1.000 | 0.867 |
| combo_v4_k3.2-flash@0.9 | 98.3% | 0.980 | 1.000 | 1.000 | 1.000 | 0.867 |

## ood85 状态分类

| 方法 | acc | macro-F1 | 可答 R | 条件不足 R | 不可比 R | 不可观测 R |
|---|---:|---:|---:|---:|---:|---:|
| rule_k | 60.0% | 0.474 | 0.000 | 0.040 | 0.850 | 0.868 |
| retrieval_k | 52.9% | 0.520 | 0.500 | 0.680 | 0.850 | 0.263 |
| nb | 89.4% | 0.676 | 0.000 | 0.880 | 0.950 | 0.921 |
| single_llm_k26 | 87.1% | 0.785 | 1.000 | 1.000 | 0.750 | 0.842 |
| single_kimi-for-coding | 91.8% | 0.883 | 1.000 | 1.000 | 0.800 | 0.921 |
| single_k3.2-flash | 94.1% | 0.829 | 0.500 | 1.000 | 0.800 | 1.000 |
| combo_v4_k2.6 | 90.6% | 0.928 | 1.000 | 1.000 | 1.000 | 0.789 |
| combo_v4_k2.6@0.9 | 90.6% | 0.928 | 1.000 | 1.000 | 1.000 | 0.789 |
| combo_v4_kimi-for-coding | 94.1% | 0.955 | 1.000 | 1.000 | 1.000 | 0.868 |
| combo_v4_kimi-for-coding@0.9 | 94.1% | 0.955 | 1.000 | 1.000 | 1.000 | 0.868 |
| combo_v4_k3.2-flash | 98.8% | 0.947 | 1.000 | 1.000 | 1.000 | 0.974 |
| combo_v4_k3.2-flash@0.9 | 98.8% | 0.997 | 1.000 | 1.000 | 1.000 | 0.974 |

## 配对检验（精确 McNemar）

| 对比 | b | c | p |
|---|---:|---:|---:|
| dev60:rule_k_vs_single_llm_k26 | 2 | 0 | 0.5 |
| dev60:retrieval_k_vs_rule_k | 0 | 0 | 1 |
| dev60:retrieval_k_vs_single_llm_k26 | 2 | 0 | 0.5 |
| dev60:nb_vs_rule_k | 0 | 0 | 1 |
| dev60:nb_vs_single_llm_k26 | 2 | 0 | 0.5 |
| dev60:single_llm_k26_vs_rule_k | 0 | 2 | 0.5 |
| dev60:combo_v4_k2.6_vs_rule_k | 0 | 0 | 1 |
| dev60:combo_v4_k2.6_vs_single_llm_k26 | 2 | 0 | 0.5 |
| dev60:combo_v4_k2.6@0.9_vs_rule_k | 0 | 0 | 1 |
| dev60:combo_v4_k2.6@0.9_vs_single_llm_k26 | 2 | 0 | 0.5 |
| dev60:combo_v4_kimi-for-coding_vs_rule_k | 0 | 0 | 1 |
| dev60:combo_v4_kimi-for-coding_vs_single_llm_k26 | 2 | 0 | 0.5 |
| dev60:combo_v4_kimi-for-coding@0.9_vs_rule_k | 0 | 0 | 1 |
| dev60:combo_v4_kimi-for-coding@0.9_vs_single_llm_k26 | 2 | 0 | 0.5 |
| dev60:combo_v4_k3.2-flash_vs_rule_k | 0 | 1 | 1 |
| dev60:combo_v4_k3.2-flash_vs_single_llm_k26 | 1 | 0 | 1 |
| dev60:combo_v4_k3.2-flash@0.9_vs_rule_k | 0 | 1 | 1 |
| dev60:combo_v4_k3.2-flash@0.9_vs_single_llm_k26 | 1 | 0 | 1 |
| ind120:rule_k_vs_single_llm_k26 | 3 | 30 | 1e-06 |
| ind120:retrieval_k_vs_rule_k | 25 | 24 | 1 |
| ind120:retrieval_k_vs_single_llm_k26 | 7 | 33 | 4.2e-05 |
| ind120:nb_vs_rule_k | 13 | 23 | 0.1325 |
| ind120:nb_vs_single_llm_k26 | 8 | 45 | 0 |
| ind120:single_llm_k26_vs_rule_k | 30 | 3 | 1e-06 |
| ind120:single_kimi-for-coding_vs_rule_k | 32 | 5 | 7e-06 |
| ind120:single_kimi-for-coding_vs_single_llm_k26 | 4 | 4 | 1 |
| ind120:single_k3.2-flash_vs_rule_k | 31 | 4 | 3e-06 |
| ind120:single_k3.2-flash_vs_single_llm_k26 | 6 | 6 | 1 |
| ind120:combo_v4_k2.6_vs_rule_k | 36 | 1 | 0 |
| ind120:combo_v4_k2.6_vs_single_llm_k26 | 8 | 0 | 0.007812 |
| ind120:combo_v4_k2.6@0.9_vs_rule_k | 36 | 1 | 0 |
| ind120:combo_v4_k2.6@0.9_vs_single_llm_k26 | 8 | 0 | 0.007812 |
| ind120:combo_v4_kimi-for-coding_vs_rule_k | 35 | 0 | 0 |
| ind120:combo_v4_kimi-for-coding_vs_single_llm_k26 | 8 | 0 | 0.007812 |
| ind120:combo_v4_kimi-for-coding@0.9_vs_rule_k | 35 | 0 | 0 |
| ind120:combo_v4_kimi-for-coding@0.9_vs_single_llm_k26 | 8 | 0 | 0.007812 |
| ind120:combo_v4_k3.2-flash_vs_rule_k | 36 | 0 | 0 |
| ind120:combo_v4_k3.2-flash_vs_single_llm_k26 | 9 | 0 | 0.003906 |
| ind120:combo_v4_k3.2-flash@0.9_vs_rule_k | 36 | 0 | 0 |
| ind120:combo_v4_k3.2-flash@0.9_vs_single_llm_k26 | 9 | 0 | 0.003906 |
| ood85:rule_k_vs_single_llm_k26 | 8 | 31 | 0.000294 |
| ood85:retrieval_k_vs_rule_k | 21 | 27 | 0.4709 |
| ood85:retrieval_k_vs_single_llm_k26 | 6 | 35 | 5e-06 |
| ood85:nb_vs_rule_k | 28 | 3 | 5e-06 |
| ood85:nb_vs_single_llm_k26 | 10 | 8 | 0.8145 |
| ood85:single_llm_k26_vs_rule_k | 31 | 8 | 0.000294 |
| ood85:single_kimi-for-coding_vs_rule_k | 32 | 5 | 7e-06 |
| ood85:single_kimi-for-coding_vs_single_llm_k26 | 6 | 2 | 0.2891 |
| ood85:single_k3.2-flash_vs_rule_k | 33 | 4 | 1e-06 |
| ood85:single_k3.2-flash_vs_single_llm_k26 | 9 | 3 | 0.146 |
| ood85:combo_v4_k2.6_vs_rule_k | 32 | 6 | 2.4e-05 |
| ood85:combo_v4_k2.6_vs_single_llm_k26 | 9 | 6 | 0.6072 |
| ood85:combo_v4_k2.6@0.9_vs_rule_k | 32 | 6 | 2.4e-05 |
| ood85:combo_v4_k2.6@0.9_vs_single_llm_k26 | 9 | 6 | 0.6072 |
| ood85:combo_v4_kimi-for-coding_vs_rule_k | 32 | 3 | 0 |
| ood85:combo_v4_kimi-for-coding_vs_single_llm_k26 | 8 | 2 | 0.1094 |
| ood85:combo_v4_kimi-for-coding@0.9_vs_rule_k | 32 | 3 | 0 |
| ood85:combo_v4_kimi-for-coding@0.9_vs_single_llm_k26 | 8 | 2 | 0.1094 |
| ood85:combo_v4_k3.2-flash_vs_rule_k | 34 | 1 | 0 |
| ood85:combo_v4_k3.2-flash_vs_single_llm_k26 | 11 | 1 | 0.006348 |
| ood85:combo_v4_k3.2-flash@0.9_vs_rule_k | 34 | 1 | 0 |
| ood85:combo_v4_k3.2-flash@0.9_vs_single_llm_k26 | 11 | 1 | 0.006348 |

## 维度准确率（组合状态模型）

| 设置 | C | M | O |
|---|---:|---:|---:|
| dev60:k2.6 | 1.0 (60/60) | 0.981 (51/52) | 0.981 (51/52) |
| dev60:kimi-for-coding | 1.0 (60/60) | 1.0 (52/52) | 0.981 (51/52) |
| dev60:k3.2-flash | 1.0 (60/60) | 0.981 (51/52) | 1.0 (52/52) |
| ind120:k2.6 | 1.0 (120/120) | 0.99 (99/100) | 0.95 (95/100) |
| ind120:kimi-for-coding | 1.0 (120/120) | 1.0 (100/100) | 0.97 (97/100) |
| ind120:k3.2-flash | 1.0 (120/120) | 1.0 (100/100) | 0.98 (98/100) |
| ood85:k2.6 | 0.988 (84/85) | 0.783 (47/60) | 0.933 (56/60) |
| ood85:kimi-for-coding | 1.0 (85/85) | 0.8 (48/60) | 0.967 (58/60) |
| ood85:k3.2-flash | 1.0 (85/85) | 1.0 (60/60) | 0.983 (59/60) |
