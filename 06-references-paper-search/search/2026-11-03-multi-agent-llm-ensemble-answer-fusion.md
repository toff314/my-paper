# 检索：multi-agent LLM ensemble answer fusion

- 检索时间：2026-11-03
- 检索源：arxiv, openalex
- 命中：12 篇（按相关性降序）

| # | 相关性 | 标题 | venue | 年份 | 被引 | 源 |
|---|---|---|---|---|---|---|
| 1 | 0.213 | [Candidate supply and answer selection shape the value of LLM judging in multi-agent systems](https://doi.org/10.48550/arxiv.2608.25937) | arXiv (Cornell University) | 2026 | 0 | openalex:W7204452572 |
| 2 | 0.195 | [Multi-LLM QA with Embodied Exploration](https://doi.org/10.48550/arxiv.2406.10918) | arXiv (Cornell University) | 2024 | 0 | openalex:W4399835892 |
| 3 | 0.147 | [Dynamic Optimizations of LLM Ensembles with Two-Stage Reinforcement Learning Agents](https://doi.org/10.48550/arxiv.2502.04492) | arXiv (Cornell University) | 2025 | 0 | openalex:W4407308796 |
| 4 | 0.137 | [Harnessing Consistency for Robust Test-Time LLM Ensemble](https://doi.org/10.18653/v1/2026.findings-eacl.182) | Findings of the Association for Computational Linguistics: EACL | 2026 | 0 | openalex:W7140136108 |
| 5 | 0.129 | [Multi-Agent Reasoning with Consistency Verification Improves Uncertainty Calibration in Medical MCQA](http://arxiv.org/abs/2603.24481v2) | cs.AI cs.CL | 2026 | 0 | arxiv:2603.24481 |
| 6 | 0.122 | [LLM-TOPLA: Efficient LLM Ensemble by Maximising Diversity](https://doi.org/10.18653/v1/2024.findings-emnlp.698) | Findings of the Association for Computational Linguistics: EMNLP (Findings of EMNLP) | 2024 | 14 | openalex:W4404792811 |
| 7 | 0.117 | [Efficient Dynamic Ensembling for Multiple LLM Experts](https://doi.org/10.24963/ijcai.2025/900) | International Joint Conference on Artificial Intelligence | 2025 | 2 | openalex:W4414359719 |
| 8 | 0.113 | [RLAE: Reinforcement Learning-Assisted Ensemble for LLMs](https://doi.org/10.18653/v1/2025.emnlp-main.680) | Conference on Empirical Methods in Natural Language Processing (EMNLP) | 2025 | 2 | openalex:W4416036322 |
| 9 | 0.107 | [An Inspectable LLM Council for Multi-Model Research Answer Aggregation](https://doi.org/10.48550/arxiv.2604.02923) | arXiv (Cornell University) | 2026 | 0 | openalex:W7151067131 |
| 10 | 0.107 | [MedAide: Information fusion and anatomy of medical intents via LLM-based agent collaboration](https://doi.org/10.1016/j.inffus.2025.103743) | Information Fusion | 2025 | 18 | openalex:W4414304057 |
| 11 | 0.101 | [Content Knowledge Identification with Multi-agent Large Language Models (LLMs)](https://doi.org/10.1007/978-3-031-64299-9_23) | Lecture notes in computer science | 2024 | 17 | openalex:W4400210724 |
| 12 | 0.092 | [MERGE: Multi-LLM Ensemble for Retrieval via Generative Enrichment](https://doi.org/10.48550/arxiv.2609.37574) | arXiv (Cornell University) | 2026 | 0 | openalex:W7214992185 |

## 1. Candidate supply and answer selection shape the value of LLM judging in multi-agent systems

Multi-agent systems (MAS) sometimes already have the potential to answer correctly, but still report a wrong answer. Explaining this outcome is difficult because generation, communication and final answer-selection rules usually change simultaneously. We conceptualize multi-agent reasoning as an evolutionary pipeline of candidate generation, peer communication and terminal selection, wherein conse…

## 2. Multi-LLM QA with Embodied Exploration

Large language models (LLMs) have grown in popularity due to their natural language interface and pre trained knowledge, leading to rapidly increasing success in question-answering (QA) tasks. More recently, multi-agent systems with LLM-based agents (Multi-LLM) have been utilized increasingly more for QA. In these scenarios, the models may each answer the question and reach a consensus or each mod…

## 3. Dynamic Optimizations of LLM Ensembles with Two-Stage Reinforcement Learning Agents

The advancement of LLMs and their accessibility have triggered renewed interest in multi-agent reinforcement learning as robust and adaptive frameworks for dynamically changing environments. This paper introduces \texttt{RL-Focal}, a two-stage RL agent framework that routes and ensembles LLMs. \textit{First}, we develop the Decider RL-agent, which learns to dynamically select an ensemble of small …

## 4. Harnessing Consistency for Robust Test-Time LLM Ensemble

Different large language models (LLMs) exhibit diverse strengths and weaknesses, and LLM ensemble serves as a promising approach to integrate their complementary capabilities.Despite substantial progress in improving ensemble quality, limited attention has been paid to the robustness of ensembles against potential erroneous signals, which often arise from heterogeneous tokenization schemes and var…

## 5. Multi-Agent Reasoning with Consistency Verification Improves Uncertainty Calibration in Medical MCQA

Miscalibrated confidence scores are a practical obstacle to deploying AI in clinical settings. A model that is always overconfident offers no useful signal for deferral. We present a multi-agent framework that combines domain-specific specialist agents with Two-Phase Verification (Wu et al., 2024) and S-Score Weighted Fusion to improve both calibration and discrimination in medical multiple-choice…

## 6. LLM-TOPLA: Efficient LLM Ensemble by Maximising Diversity

Combining large language models during training or at inference time has shown substantial performance gain over component LLMs.This paper presents LLM-TOPLA, a diversityoptimized LLM ensemble method with three unique properties: (i) We introduce the focal diversity metric to capture the diversityperformance correlation among component LLMs of an ensemble.(ii) We develop a diversity-optimized ense…

## 7. Efficient Dynamic Ensembling for Multiple LLM Experts

LLMs have demonstrated impressive performance across various language tasks. However, the strengths of LLMs can vary due to different architectures, model sizes, areas of training data, etc. Therefore, ensemble reasoning for the strengths of different LLM experts is critical to achieving consistent and satisfactory performance on diverse inputs across a wide range of tasks. However, existing LLM e…

## 8. RLAE: Reinforcement Learning-Assisted Ensemble for LLMs

Ensembling large language models (LLMs) can effectively combine diverse strengths of different models, offering a promising approach to enhance performance across various tasks.However, existing methods typically rely on fixed weighting strategies that fail to adapt to the dynamic, context-dependent characteristics of LLM capabilities.In this work, we propose Reinforcement Learning-Assisted Ensemb…

## 9. An Inspectable LLM Council for Multi-Model Research Answer Aggregation

Long-form research questions often require answers that combine complementary details, reconcile conflicting estimates, and retain qualifications across several large language model (LLM) outputs. We present an inspectable LLM Council with two synthesis stages: an analyst organizes three independent candidate answers into a structured textual state, and a separately invoked writer composes the fin…

## 10. MedAide: Information fusion and anatomy of medical intents via LLM-based agent collaboration

（该源未提供摘要）

## 11. Content Knowledge Identification with Multi-agent Large Language Models (LLMs)

（该源未提供摘要）

## 12. MERGE: Multi-LLM Ensemble for Retrieval via Generative Enrichment

Large Language Models (LLMs) are increasingly used to enrich user queries in information retrieval (IR) so that a standard retriever such as BM25 can bridge vocabulary gaps with the target corpus. Any single LLM, however, is limited by its training data and architectural biases, and its enrichment behavior depends on hand-crafted prompts that must be re-engineered for each new model -- an expensiv…
