# 检索：mixture-of-agents LLM aggregation layered

- 检索时间：2026-11-03
- 检索源：arxiv, openalex
- 命中：12 篇（按相关性降序）

| # | 相关性 | 标题 | venue | 年份 | 被引 | 源 |
|---|---|---|---|---|---|---|
| 1 | 0.128 | [Mixture-of-Agents Enhances Large Language Model Capabilities](https://doi.org/10.48550/arxiv.2406.04692) | arXiv (Cornell University) | 2024 | 28 | openalex:W4399511904 |
| 2 | 0.117 | [A training-free mixture-of-agents framework for multi-document summarization using LLMs and knowledge graphs](https://doi.org/10.1007/s00521-026-12249-y) | Neural Computing and Applications | 2026 | 0 | openalex:W7165628269 |
| 3 | 0.111 | [Beyond Consensus: Trace-Level Synthesis in Mixture of Agents](http://arxiv.org/abs/2605.29116v1) | cs.AI | 2026 | 0 | arxiv:2605.29116 |
| 4 | 0.089 | [Bias Control and Injection for Multi-Agent Aggregation](https://doi.org/10.48550/arxiv.2610.21290) | arXiv (Cornell University) | 2026 | 0 | openalex:W7222527672 |
| 5 | 0.075 | [MOSAIC: Efficient Mixture-of-Agent Scheduling via Adaptive Aggregation and Inference Concurrency](https://doi.org/10.48550/arxiv.2606.03014) | arXiv (Cornell University) | 2026 | 0 | openalex:W7163348862 |
| 6 | 0.059 | [MMoA: An AI-Agent framework with recurrence for Memoried Mixure-of-Agent](http://arxiv.org/abs/2605.19194v1) | cs.CL | 2026 | 0 | arxiv:2605.19194 |
| 7 | 0.057 | [JudgeMoE: Distributional Aggregation for LLM-as-a-Judge](https://doi.org/10.48550/arxiv.2610.07109) | arXiv (Cornell University) | 2026 | 0 | openalex:W7221035769 |
| 8 | 0.057 | [VeriMoA: A Mixture-of-Agents Framework for Spec-to-HDL Generation](https://doi.org/10.48550/arxiv.2510.27617) | arXiv (Cornell University) | 2025 | 1 | openalex:W4415927782 |
| 9 | 0.055 | [From Drafts to Answers: Unlocking LLM Potential via Aggregation Fine-Tuning](https://doi.org/10.48550/arxiv.2501.11877) | arXiv (Cornell University) | 2025 | 0 | openalex:W4406745120 |
| 10 | 0.043 | [Efficient and Adaptable Detection of Malicious LLM Prompts via Bootstrap Aggregation](https://doi.org/10.48550/arxiv.2602.08062) | arXiv (Cornell University) | 2026 | 0 | openalex:W7128467410 |
| 11 | 0.041 | [Distributed Mixture-of-Agents for Edge Inference with Large Language Models](https://doi.org/10.1109/pimrc62392.2025.11275145) | IEEE International Symposium on Personal, Indoor and Mobile Radio Communications (PIMRC) | 2025 | 3 | openalex:W4417282850 |
| 12 | 0.039 | [Graph-of-Agents: A Graph-based Framework for Multi-Agent LLM Collaboration](https://doi.org/10.48550/arxiv.2604.17148) | PubMed | 2026 | 1 | openalex:W7155050529 |

## 1. Mixture-of-Agents Enhances Large Language Model Capabilities

Recent advances in large language models (LLMs) demonstrate substantial capabilities in natural language understanding and generation tasks. With the growing number of LLMs, how to harness the collective expertise of multiple LLMs is an exciting open direction. Toward this goal, we propose a new approach that leverages the collective strengths of multiple LLMs through a Mixture-of-Agents (MoA) met…

## 2. A training-free mixture-of-agents framework for multi-document summarization using LLMs and knowledge graphs

（该源未提供摘要）

## 3. Beyond Consensus: Trace-Level Synthesis in Mixture of Agents

When multiple LLM agents solve the same problem, standard practice compresses each agent's reasoning into a majority vote or layered synthesis, treating agreement as the finish line. We show this is unnecessarily lossy: an LLM aggregator that reads complete reasoning traces recovers correct solutions even when agents unanimously agree, with beneficial corrections consistently outweighing harmful o…

## 4. Bias Control and Injection for Multi-Agent Aggregation

Multi-agent reasoning with large language models (LLMs) raises a central question for collective decision-making: when agents disagree, whose decision should be trusted? Resolving such disagreements is difficult because agents' decisions are susceptible to non-semantic biases such as majority pressure and response-style preferences, which can obscure the quality of the underlying reasoning. Our an…

## 5. MOSAIC: Efficient Mixture-of-Agent Scheduling via Adaptive Aggregation and Inference Concurrency

Mixture-of-Agents (MoA) systems improve reasoning accuracy by routing each query to multiple expert LLMs and aggregating their outputs. Efficiently executing this workload on limited GPU resources has bottlenecks. Skill-based routing creates skewed expert demand, and combining instruction-tuned LLMs with long-reasoning models results in extreme variability in generation lengths. Consequently, trad…

## 6. MMoA: An AI-Agent framework with recurrence for Memoried Mixure-of-Agent

The Mixture-of-Agents (MoA) framework has shown promise in improving large language model (LLM) performance by aggregating outputs from multiple agents. However, existing MoA systems often rely on static routers that do not fully capture temporal and contextual dependencies across aggregation layers. To address this limitation, we propose MMoA, a recurrent MoA architecture that integrates LSTM-bas…

## 7. JudgeMoE: Distributional Aggregation for LLM-as-a-Judge

When an LLM judge scores an output, its score distribution retains uncertainty and disagreement information that is lost after scalar compression. We introduce JudgeMoE, a lightweight aggregator that assigns example-specific weights to cached judge score distributions and fuses them before computing a final score. A protocol study shows that score-range choice is unstable across judge--dataset set…

## 8. VeriMoA: A Mixture-of-Agents Framework for Spec-to-HDL Generation

Automation of Register Transfer Level (RTL) design can help developers meet increasing computational demands. Large Language Models (LLMs) show promise for Hardware Description Language (HDL) generation, but face challenges due to limited parametric knowledge and domain-specific constraints. While prompt engineering and fine-tuning have limitations in knowledge coverage and training costs, multi-a…

## 9. From Drafts to Answers: Unlocking LLM Potential via Aggregation Fine-Tuning

Scaling data and model size has been proven effective for boosting the performance of large language models. In addition to training-time scaling, recent studies have revealed that increasing test-time computational resources can further improve performance. In this work, we introduce Aggregation Fine-Tuning (AFT), a supervised finetuning paradigm where the model learns to synthesize multiple draf…

## 10. Efficient and Adaptable Detection of Malicious LLM Prompts via Bootstrap Aggregation

Large Language Models have demonstrated remarkable capabilities in natural language understanding. However, they remain susceptible to malicious prompts that induce unsafe or policy-violating behavior. Existing defenses in black-box moderation APIs offer limited transparency and adapt poorly to evolving threats, while white-box approaches using large LLM judges impose prohibitive computational cos…

## 11. Distributed Mixture-of-Agents for Edge Inference with Large Language Models

Mixture-of-Agents (MoA) has recently been proposed as a method to enhance performance of large language models (LLMs), enabling multiple individual LLMs to work together for collaborative inference. This collaborative approach results in improved responses to user prompts compared to relying on a single LLM. In this paper, we consider such an MoA architecture in a distributed setting, where LLMs o…

## 12. Graph-of-Agents: A Graph-based Framework for Multi-Agent LLM Collaboration

With an ever-growing zoo of LLMs and benchmarks, the need to orchestrate multiple models for improved task performance has never been more pressing. While frameworks like Mixture-of-Agents (MoA) attempt to coordinate LLMs, they often fall short in terms of (1) selecting relevant agents, (2) facilitating effective intra-agent communication, and (3) integrating responses efficiently. In this work, w…
