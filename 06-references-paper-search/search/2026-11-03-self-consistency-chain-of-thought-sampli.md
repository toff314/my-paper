# 检索：self-consistency chain-of-thought sampling aggregation

- 检索时间：2026-11-03
- 检索源：arxiv, openalex
- 命中：12 篇（按相关性降序）

| # | 相关性 | 标题 | venue | 年份 | 被引 | 源 |
|---|---|---|---|---|---|---|
| 1 | 0.192 | [The Wisdom of Artificial Crowds: Testing Self-Consistency Aggregation using Distributional Analysis on Output Samples](https://doi.org/10.17615/p454-bc46) | Carolina Digital Repository (University of North Carolina at Chapel Hill) | 2026 | 0 | openalex:W7164051812 |
| 2 | 0.190 | [Pause and Reflect: Conformal Aggregation for Chain-of-Thought Reasoning](http://arxiv.org/abs/2605.14098v1) | stat.ML cs.CL | 2026 | 0 | arxiv:2605.14098 |
| 3 | 0.177 | [Revisiting Self-Consistency from Dynamic Distributional Alignment Perspective on Answer Aggregation](https://doi.org/10.18653/v1/2025.findings-acl.1293) | Findings of the Association for Computational Linguistics: ACL (Findings of ACL) | 2025 | 0 | openalex:W4412944650 |
| 4 | 0.158 | [Reliability-Aware Adaptive Self-Consistency for Efficient Sampling in LLM Reasoning](https://doi.org/10.18653/v1/2026.findings-acl.1085) | Findings of the Association for Computational Linguistics: ACL (Findings of ACL) | 2026 | 1 | openalex:W7166817456 |
| 5 | 0.138 | [Microscopic view of epitaxial metal growth: Nucleation and aggregation](https://doi.org/10.1016/s0167-5729(97)00015-0) | Surface Science Reports | 1998 | 1099 | openalex:W2092488895 |
| 6 | 0.109 | [Universal Self-Consistency for Large Language Model Generation](http://arxiv.org/abs/2311.17311v1) | cs.CL cs.AI | 2023 | 0 | arxiv:2311.17311 |
| 7 | 0.102 | [Self-Consistency via Marginal Sharpening](https://doi.org/10.48550/arxiv.2605.28142) | arXiv (Cornell University) | 2026 | 0 | openalex:W7162655283 |
| 8 | 0.099 | [Less Languages, Less Tokens: An Efficient Unified Logic Cross-lingual Chain-of-Thought Reasoning Framework](http://arxiv.org/abs/2604.20090v1) | cs.CL | 2026 | 0 | arxiv:2604.20090 |
| 9 | 0.096 | [Self-Consistency from Only Two Samples: CoT-PoT Ensembling for Efficient LLM Reasoning](http://arxiv.org/abs/2604.17433v2) | cs.CL cs.AI | 2026 | 0 | arxiv:2604.17433 |
| 10 | 0.087 | [Representation Consistency for Accurate and Coherent LLM Answer Aggregation](https://doi.org/10.52202/085713-1718) | neural information processing systems | 2025 | 0 | openalex:W4416260007 |
| 11 | 0.086 | [GRACE: Discriminator-Guided Chain-of-Thought Reasoning](https://doi.org/10.18653/v1/2023.findings-emnlp.1022) | Findings of the Association for Computational Linguistics: EMNLP (Findings of EMNLP) | 2023 | 7 | openalex:W4389523991 |
| 12 | 0.085 | [Lemur: Log Parsing with Entropy Sampling and Chain-of-Thought Merging](https://doi.org/10.48550/arxiv.2402.18205) | arXiv (Cornell University) | 2024 | 3 | openalex:W4392340489 |

## 1. The Wisdom of Artificial Crowds: Testing Self-Consistency Aggregation using Distributional Analysis on Output Samples

Self-consistency applied to Large Language Models has demonstrated significant improvement in LLM reasoning. A number of techniques currently exist to expand upon the improvement of self-consistency, including variation of temperature and Top-k sampling. However, utilizing distributional patterns among samples to perform self-consistency has not yet been explored. In this work, we use a variety of…

## 2. Pause and Reflect: Conformal Aggregation for Chain-of-Thought Reasoning

Chain-of-thought (CoT) reasoning with self-consistency improves performance by aggregating multiple sampled reasoning paths. In this setting, correctness is no longer tied to a single reasoning trace but to the aggregation rule over a pool of candidate paths, making aggregation uncertainty the central challenge. This issue is critical where confidently incorrect answers are far more costly than ab…

## 3. Revisiting Self-Consistency from Dynamic Distributional Alignment Perspective on Answer Aggregation

Self-consistency improves reasoning by aggregating diverse stochastic samples, yet the dynamics behind its efficacy remain underexplored.We reframe self-consistency as a dynamic distributional alignment problem, revealing that decoding temperature not only governs sampling randomness but also actively shapes the latent answer distribution.Given that high temperatures require prohibitively large sa…

## 4. Reliability-Aware Adaptive Self-Consistency for Efficient Sampling in LLM Reasoning

Self-Consistency improves reasoning reliability through multi-sample aggregation, but incurs substantial inference cost.Adaptive selfconsistency methods mitigate this issue by adjusting the sampling budget; however, they rely on count-based stopping rules that treat all responses equally, often leading to unnecessary sampling.We propose Reliability-Aware Adaptive Self-Consistency (ReASC), which ad…

## 5. Microscopic view of epitaxial metal growth: Nucleation and aggregation

（该源未提供摘要）

## 6. Universal Self-Consistency for Large Language Model Generation

Self-consistency with chain-of-thought prompting (CoT) has demonstrated remarkable performance gains on various challenging tasks, by utilizing multiple reasoning paths sampled from large language models (LLMs). However, self-consistency relies on the answer extraction process to aggregate multiple solutions, which is not applicable to free-form answers. In this work, we propose Universal Self-Con…

## 7. Self-Consistency via Marginal Sharpening

Inference-time sampling can elicit strong reasoning abilities from language models without additional training. Existing power-sampling methods do so by sharpening the distribution over full generated outputs, favoring completions that are individually likely under the model. We argue that this is the wrong object to target for reasoning: a completion entangles a reasoning trace with a final answe…

## 8. Less Languages, Less Tokens: An Efficient Unified Logic Cross-lingual Chain-of-Thought Reasoning Framework

Cross-lingual chain-of-thought (XCoT) with self-consistency markedly enhances multilingual reasoning, yet existing methods remain costly due to extensive sampling of full trajectories across languages. Moreover, multilingual LLM representations vary strongly by language, hindering direct feature comparisons and effective pruning. Motivated by this, we introduce UL-XCoT, the first efficient unified…

## 9. Self-Consistency from Only Two Samples: CoT-PoT Ensembling for Efficient LLM Reasoning

Self-consistency (SC) is a popular technique for improving the reasoning accuracy of large language models by aggregating multiple sampled outputs, but it comes at a high computational cost due to extensive sampling. We introduce a hybrid ensembling approach that leverages the complementary strengths of two distinct modes of reasoning: Chain-of-Thought (CoT) and Program-of-Thought (PoT). We descri…

## 10. Representation Consistency for Accurate and Coherent LLM Answer Aggregation

Test-time scaling improves large language models' (LLMs) performance by allocating more compute budget during inference. To achieve this, existing methods often require intricate modifications to prompting and sampling strategies. In this work, we introduce representation consistency (RC), a test-time scaling method for aggregating answers drawn from multiple candidate responses of an LLM regardle…

## 11. GRACE: Discriminator-Guided Chain-of-Thought Reasoning

In the context of multi-step reasoning, e.g., with chain-of-thought, language models (LMs) can easily assign a high likelihood to incorrect steps.As a result, decoding strategies that optimize for solution likelihood often yield incorrect solutions.To address this issue, we propose Guiding chain-of-thought ReAsoning with a CorrectnEss Discriminator (GRACE), a stepwise decoding approach that steers…

## 12. Lemur: Log Parsing with Entropy Sampling and Chain-of-Thought Merging

Logs produced by extensive software systems are integral to monitoring system behaviors. Advanced log analysis facilitates the detection, alerting, and diagnosis of system faults. Log parsing, which entails transforming raw log messages into structured templates, constitutes a critical phase in the automation of log analytics. Existing log parsers fail to identify the correct templates due to reli…
