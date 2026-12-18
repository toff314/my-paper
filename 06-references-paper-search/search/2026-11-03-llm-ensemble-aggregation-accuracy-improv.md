# 检索：LLM ensemble aggregation accuracy improvement

- 检索时间：2026-11-03
- 检索源：arxiv, openalex
- 命中：12 篇（按相关性降序）

| # | 相关性 | 标题 | venue | 年份 | 被引 | 源 |
|---|---|---|---|---|---|---|
| 1 | 0.200 | [A Large-Scale Empirical Study of LLM Orchestration and Ensemble Strategies for Sentiment Analysis in Recommender Systems](https://doi.org/10.3390/fi18020112) | Future Internet | 2026 | 3 | openalex:W7130654222 |
| 2 | 0.124 | [Majority Rules: LLM Ensemble is a Winning Approach for Content Categorization](http://arxiv.org/abs/2511.15714v1) | cs.AI | 2025 | 0 | arxiv:2511.15714 |
| 3 | 0.113 | [On Cost-Effective LLM-as-a-Judge Improvement Techniques](http://arxiv.org/abs/2604.13717v3) | cs.CL | 2026 | 0 | arxiv:2604.13717 |
| 4 | 0.107 | [Dynamic Optimizations of LLM Ensembles with Two-Stage Reinforcement Learning Agents](https://doi.org/10.48550/arxiv.2502.04492) | arXiv (Cornell University) | 2025 | 0 | openalex:W4407308796 |
| 5 | 0.104 | [CARE: Confounder-Aware Aggregation for Reliable LLM Evaluation](http://arxiv.org/abs/2603.00039v2) | cs.LG cs.AI | 2026 | 0 | arxiv:2603.00039 |
| 6 | 0.103 | [Enhancing LLM Code Generation with Ensembles: A Similarity-Based Selection Approach](http://arxiv.org/abs/2503.15838v2) | cs.SE | 2025 | 0 | arxiv:2503.15838 |
| 7 | 0.095 | [Stable LLM Ensemble: Interaction Between Example Representativeness and Diversity](https://doi.org/10.1007/978-3-032-20897-2_46) | Lecture notes in networks and systems | 2026 | 0 | openalex:W4415274580 |
| 8 | 0.089 | [RLAE: Reinforcement Learning-Assisted Ensemble for LLMs](https://doi.org/10.18653/v1/2025.emnlp-main.680) | Conference on Empirical Methods in Natural Language Processing (EMNLP) | 2025 | 2 | openalex:W4416036322 |
| 9 | 0.089 | [Design and Evaluation of Multi-Agent AI Oracle Systems for Prediction Market Resolution](http://arxiv.org/abs/2605.30802v1) | cs.MA cs.AI | 2026 | 0 | arxiv:2605.30802 |
| 10 | 0.084 | [Ensemble Bayesian Inference: Leveraging Small Language Models to Achieve Llm-Level Accuracy in Profile Matching Tasks](https://doi.org/10.54364/aaiml.2025.53232) | Advances in Artificial Intelligence and Machine Learning | 2025 | 0 | openalex:W4415308099 |
| 11 | 0.081 | [Wisdom of the silicon crowd: LLM ensemble prediction capabilities rival human crowd accuracy](https://doi.org/10.1126/sciadv.adp1528) | Science Advances | 2024 | 55 | openalex:W4404166124 |
| 12 | 0.080 | [Harnessing Multiple Large Language Models: A Survey on LLM Ensemble](https://doi.org/10.24963/ijcai.2026/867) | International Joint Conference on Artificial Intelligence | 2026 | 7 | openalex:W4415201218 |

## 1. A Large-Scale Empirical Study of LLM Orchestration and Ensemble Strategies for Sentiment Analysis in Recommender Systems

This paper presents a comprehensive empirical evaluation comparing meta-model aggregation strategies with traditional ensemble methods and standalone models for sentiment analysis in recommender systems beyond standalone large language model (LLM) performance. We investigate whether aggregating multiple LLMs through a reasoning-based meta-model provides measurable performance advantages over indiv…

## 2. Majority Rules: LLM Ensemble is a Winning Approach for Content Categorization

This study introduces an ensemble framework for unstructured text categorization using large language models (LLMs). By integrating multiple models, the ensemble large language model (eLLM) framework addresses common weaknesses of individual systems, including inconsistency, hallucination, category inflation, and misclassification. The eLLM approach yields a substantial performance improvement of …

## 3. On Cost-Effective LLM-as-a-Judge Improvement Techniques

Using a language model to score or rank candidate responses has become a scalable alternative to human evaluation in reinforcement learning from human feedback (RLHF) pipelines, benchmarking, and application layer evaluations. However, output reliability depends heavily on prompting and aggregation strategy. We present an empirical investigation of four drop-in techniques -- ensemble scoring, task…

## 4. Dynamic Optimizations of LLM Ensembles with Two-Stage Reinforcement Learning Agents

The advancement of LLMs and their accessibility have triggered renewed interest in multi-agent reinforcement learning as robust and adaptive frameworks for dynamically changing environments. This paper introduces \texttt{RL-Focal}, a two-stage RL agent framework that routes and ensembles LLMs. \textit{First}, we develop the Decider RL-agent, which learns to dynamically select an ensemble of small …

## 5. CARE: Confounder-Aware Aggregation for Reliable LLM Evaluation

LLM-as-a-judge ensembles are the standard paradigm for scalable evaluation, but their aggregation mechanisms suffer from a fundamental flaw: they implicitly assume that judges provide independent estimates of true quality. However, in practice, LLM judges exhibit correlated errors caused by shared latent confounders -- such as verbosity, stylistic preferences, or training artifacts -- causing stan…

## 6. Enhancing LLM Code Generation with Ensembles: A Similarity-Based Selection Approach

Ensemble learning has been widely used in machine learning to improve model robustness, accuracy, and generalization, but has not yet been applied to code generation tasks with large language models (LLMs). We propose an ensemble approach for LLMs in code generation. Instead of relying on the output of a single model, we generate multiple candidate programs from different LLMs and apply a structur…

## 7. Stable LLM Ensemble: Interaction Between Example Representativeness and Diversity

（该源未提供摘要）

## 8. RLAE: Reinforcement Learning-Assisted Ensemble for LLMs

Ensembling large language models (LLMs) can effectively combine diverse strengths of different models, offering a promising approach to enhance performance across various tasks.However, existing methods typically rely on fixed weighting strategies that fail to adapt to the dynamic, context-dependent characteristics of LLM capabilities.In this work, we propose Reinforcement Learning-Assisted Ensemb…

## 9. Design and Evaluation of Multi-Agent AI Oracle Systems for Prediction Market Resolution

Prediction markets aggregate collective intelligence to forecast uncertain events, but their utility depends on reliable outcome resolution. Existing oracle systems tradeoff fast but brittle automation against accurate but costly human arbitration. Single-LLM oracles achieve meaningful accuracy but inherit all failure modes of their underlying model with no self-correction mechanism. We evaluate w…

## 10. Ensemble Bayesian Inference: Leveraging Small Language Models to Achieve Llm-Level Accuracy in Profile Matching Tasks

This study explores the potential of small language model (SLM) ensembles to achieve accuracy comparable to proprietary large language models (LLMs). We propose Ensemble Bayesian Inference (EBI), a novel approach that applies Bayesian estimation to combine judgments from multiple SLMs, allowing them to exceed the performance limitations of individual models. Our experiments on diverse tasks—aptitu…

## 11. Wisdom of the silicon crowd: LLM ensemble prediction capabilities rival human crowd accuracy

Human forecasting accuracy improves through the "wisdom of the crowd" effect, in which aggregated predictions tend to outperform individual ones. Past research suggests that individual large language models (LLMs) tend to underperform compared to human crowd aggregates. We simulate a wisdom of the crowd effect with LLMs. Specifically, we use an ensemble of 12 LLMs to make probabilistic predictions…

## 12. Harnessing Multiple Large Language Models: A Survey on LLM Ensemble

LLM Ensemble---which involves the comprehensive use of multiple large language models (LLMs), each aimed at handling user queries during downstream inference, to benefit from their individual strengths---has gained substantial attention recently. The widespread availability of LLMs, coupled with their varying strengths and out-of-the-box usability, has profoundly advanced the field of LLM Ensemble…
