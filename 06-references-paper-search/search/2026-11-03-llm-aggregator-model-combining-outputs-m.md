# 检索：LLM aggregator model combining outputs multiple models

- 检索时间：2026-11-03
- 检索源：arxiv, openalex
- 命中：12 篇（按相关性降序）

| # | 相关性 | 标题 | venue | 年份 | 被引 | 源 |
|---|---|---|---|---|---|---|
| 1 | 0.124 | [DiscoUQ: Structured Disagreement Analysis for Uncertainty Quantification in LLM Agent Ensembles](http://arxiv.org/abs/2603.20975v1) | cs.CL cs.LG | 2026 | 0 | arxiv:2603.20975 |
| 2 | 0.107 | [Integrating Heterogeneous Echocardiography AI Outputs in Language Space: Learnable Late Fusion with a Supervised LLM](http://arxiv.org/abs/2610.39464v1) | cs.CL cs.AI | 2026 | 0 | arxiv:2610.39464 |
| 3 | 0.098 | [MOSAIC: Efficient Mixture-of-Agent Scheduling via Adaptive Aggregation and Inference Concurrency](http://arxiv.org/abs/2606.03014v1) | cs.LG cs.AR | 2026 | 0 | arxiv:2606.03014 |
| 4 | 0.090 | [Ask Me Anything: A simple strategy for prompting language models](http://arxiv.org/abs/2210.02441v3) | cs.CL | 2022 | 0 | arxiv:2210.02441 |
| 5 | 0.075 | [Harnessing Multiple Large Language Models: A Survey on LLM Ensemble](https://doi.org/10.24963/ijcai.2026/867) | International Joint Conference on Artificial Intelligence | 2026 | 7 | openalex:W4415201218 |
| 6 | 0.070 | [Offline Energy-Optimal LLM Serving: Workload-Based Energy Models for LLM Inference on Heterogeneous Systems](https://doi.org/10.1145/3727200.3727217) | ACM SIGEnergy Energy Informatics Review | 2024 | 33 | openalex:W4409537475 |
| 7 | 0.070 | [Is there a future for models in the LLM era?](https://doi.org/10.48550/arxiv.2609.35281) | arXiv (Cornell University) | 2026 | 0 | openalex:W7214718130 |
| 8 | 0.061 | [EMAFusion: A Self-Optimizing System for Seamless LLM Selection and Integration](http://arxiv.org/abs/2504.10681v1) | cs.CL | 2025 | 0 | arxiv:2504.10681 |
| 9 | 0.059 | [A Survey of Resource-efficient LLM and Multimodal Foundation Models](https://doi.org/10.48550/arxiv.2401.08092) | arXiv (Cornell University) | 2024 | 44 | openalex:W4390962670 |
| 10 | 0.057 | [CodeAssay: A Multi-Metric Benchmark with Audited Ground Truth for LLM Code Generation](http://arxiv.org/abs/2608.03535v2) | cs.SE | 2026 | 0 | arxiv:2608.03535 |
| 11 | 0.054 | [LLM-Pruner: On the Structural Pruning of Large Language Models](https://doi.org/10.52202/075280-0950) | neural information processing systems | 2023 | 224 | openalex:W7133245307 |
| 12 | 0.053 | [Prompt Attack Detection with LLM-as-a-Judge and Mixture-of-Models](http://arxiv.org/abs/2603.25176v1) | cs.CL | 2026 | 0 | arxiv:2603.25176 |

## 1. DiscoUQ: Structured Disagreement Analysis for Uncertainty Quantification in LLM Agent Ensembles

Multi-agent LLM systems, where multiple prompted instances of a language model independently answer questions, are increasingly used for complex reasoning tasks. However, existing methods for quantifying the uncertainty of their collective outputs rely on shallow voting statistics that discard the rich semantic information in agents' reasoning. We introduce DiscoUQ, a framework that extracts and l…

## 2. Integrating Heterogeneous Echocardiography AI Outputs in Language Space: Learnable Late Fusion with a Supervised LLM

View- and target-specific echocardiography AI models capture useful but complementary information and may not achieve sufficient predictive performance in isolation. A learned ensemble is a natural way to combine these outputs, but heterogeneous models typically require each output to be converted into a binary decision, probability, confidence score, or fixed-length feature vector. We developed a…

## 3. MOSAIC: Efficient Mixture-of-Agent Scheduling via Adaptive Aggregation and Inference Concurrency

Mixture-of-Agents (MoA) systems improve reasoning accuracy by routing each query to multiple expert LLMs and aggregating their outputs. Efficiently executing this workload on limited GPU resources has bottlenecks. Skill-based routing creates skewed expert demand, and combining instruction-tuned LLMs with long-reasoning models results in extreme variability in generation lengths. Consequently, trad…

## 4. Ask Me Anything: A simple strategy for prompting language models

Large language models (LLMs) transfer well to new tasks out-of-the-box simply given a natural language prompt that demonstrates how to perform the task and no additional training. Prompting is a brittle process wherein small modifications to the prompt can cause large variations in the model predictions, and therefore significant effort is dedicated towards designing a painstakingly "perfect promp…

## 5. Harnessing Multiple Large Language Models: A Survey on LLM Ensemble

LLM Ensemble---which involves the comprehensive use of multiple large language models (LLMs), each aimed at handling user queries during downstream inference, to benefit from their individual strengths---has gained substantial attention recently. The widespread availability of LLMs, coupled with their varying strengths and out-of-the-box usability, has profoundly advanced the field of LLM Ensemble…

## 6. Offline Energy-Optimal LLM Serving: Workload-Based Energy Models for LLM Inference on Heterogeneous Systems

The rapid adoption of large language models (LLMs) has led to significant advances in natural language processing and text generation. However, the energy consumed through LLM model inference remains a major challenge for sustainable AI deployment. To address this problem, we model the workload-dependent energy consumption and runtime of LLM inference tasks on heterogeneous GPU-CPU systems. By con…

## 7. Is there a future for models in the LLM era?

In an era where software development is deeply tied with Large Language Models, does Model Driven Engineering (MDE) still make sense? This raises the question of the extent to which MDE can be successfully combined with an LLM approach to address the downsides of each approach separately. In this paper, we try to answer that question by investigating a central Research Question: Can Agents powered…

## 8. EMAFusion: A Self-Optimizing System for Seamless LLM Selection and Integration

While recent advances in large language models (LLMs) have significantly enhanced performance across diverse natural language tasks, the high computational and financial costs associated with their deployment remain substantial barriers. Existing routing strategies partially alleviate this challenge by assigning queries to cheaper or specialized models, but they frequently rely on extensive labele…

## 9. A Survey of Resource-efficient LLM and Multimodal Foundation Models

Large foundation models, including large language models (LLMs), vision transformers (ViTs), diffusion, and LLM-based multimodal models, are revolutionizing the entire machine learning lifecycle, from training to deployment. However, the substantial advancements in versatility and performance these models offer come at a significant cost in terms of hardware resources. To support the growth of the…

## 10. CodeAssay: A Multi-Metric Benchmark with Audited Ground Truth for LLM Code Generation

Large Language Models are increasingly evaluated for code generation using test-based benchmarks. The validity of such evaluations depends on the reliability of their references and tests, while test-based correctness captures only part of the observable properties of generated code. We present CodeAssay, a taxonomy-first benchmark of 185 Python tasks across ten software-engineering categories. It…

## 11. LLM-Pruner: On the Structural Pruning of Large Language Models

Large language models (LLMs) have shown remarkable capabilities in language understanding and generation. However, such impressive capability typically comes with a substantial model size, which presents significant challenges in both the deployment, inference, and training stages. With LLM being a general-purpose task solver, we explore its compression in a task-agnostic manner, which aims to pre…

## 12. Prompt Attack Detection with LLM-as-a-Judge and Mixture-of-Models

Prompt attacks, including jailbreaks and prompt injections, pose a critical security risk to Large Language Model (LLM) systems. In production, guardrails must mitigate these attacks under strict low-latency constraints, resulting in a deployment gap in which lightweight classifiers and rule-based systems struggle to generalize under distribution shift, while high-capacity LLM-based judges remain …
