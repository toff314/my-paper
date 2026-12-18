# 检索：mixture of agents error correlation audit

- 检索时间：2026-11-03
- 检索源：arxiv, openalex
- 命中：8 篇（按相关性降序）

| # | 相关性 | 标题 | venue | 年份 | 被引 | 源 |
|---|---|---|---|---|---|---|
| 1 | 0.190 | [Beyond Consensus: Trace-Level Synthesis in Mixture of Agents](https://doi.org/10.48550/arxiv.2605.29116) | arXiv (Cornell University) | 2026 | 0 | openalex:W7162749298 |
| 2 | 0.091 | [One Human, $N$ Agents: Audit-Budget Allocation for LLM Agent Fleets under Miscalibrated, Correlated Confidence](https://doi.org/10.48550/arxiv.2607.28317) | arXiv (Cornell University) | 2026 | 0 | openalex:W7171983756 |
| 3 | 0.068 | [Perspectives Without Independence: Multi-Agent and Multi-Persona Reasoning Under Compute-Normalised Comparison, Why the Gains That Survive Are Not the Ones Diversity Predicts, and the Controls That Would Tell Them Apart](https://doi.org/10.5281/zenodo.23072847) | Zenodo (CERN European Organization for Nuclear Research) | 2026 | 0 | openalex:W7215081569 |
| 4 | 0.066 | [Audit Tenure, Audit Independence, Audit Committee Independence, Board Independence, and Audit Quality in the Listed Deposit Money Banks in Nigeria: The Moderating Effect of Institutional Ownership](https://doi.org/10.24815/jdab.v9i1.23618) | Jurnal Dinamika Akuntansi dan Bisnis | 2022 | 3 | openalex:W4293425172 |
| 5 | 0.060 | [Better Policies, Worse Verifier Audits](https://doi.org/10.48550/arxiv.2610.29029) | arXiv (Cornell University) | 2026 | 0 | openalex:W7223220750 |
| 6 | 0.054 | [Do Abnormal IPO Audit Fees Signal IPO Audit Quality and Post-IPO Performance? A Principal-Agent Analysis Based on Evidence from China](https://doi.org/10.2308/jiar-2020-054) | Journal of International Accounting Research | 2020 | 9 | openalex:W3107760433 |
| 7 | 0.048 | [The Verification Tax: Fundamental Limits of AI Auditing in the Rare-Error Regime](https://doi.org/10.48550/arxiv.2604.12951) | arXiv (Cornell University) | 2026 | 0 | openalex:W7154507511 |
| 8 | 0.047 | [Agent Error Dataset: Scaling 50,000 Error--Diagnosis Pairs for Failure Analysis and Error-Aware Post-Training](https://doi.org/10.48550/arxiv.2609.40111) | arXiv (Cornell University) | 2026 | 0 | openalex:W7215062659 |

## 1. Beyond Consensus: Trace-Level Synthesis in Mixture of Agents

When multiple LLM agents solve the same problem, standard practice compresses each agent's reasoning into a majority vote or layered synthesis, treating agreement as the finish line. We show this is unnecessarily lossy: an LLM aggregator that reads complete reasoning traces recovers correct solutions even when agents unanimously agree, with beneficial corrections consistently outweighing harmful o…

## 2. One Human, $N$ Agents: Audit-Budget Allocation for LLM Agent Fleets under Miscalibrated, Correlated Confidence

A single human must audit $N$ LLM agents under a budget of $B \ll N$ audits per round, guided by self-reported confidence that may be adversarially miscalibrated and by correlated errors. We model this as budgeted noisy inspection over a two-level Gaussian copula and locate the miscalibration threshold $δ^*$ past which confidence-ranked auditing is \emph{worse} than random. Two a-priori expectatio…

## 3. Perspectives Without Independence: Multi-Agent and Multi-Persona Reasoning Under Compute-Normalised Comparison, Why the Gains That Survive Are Not the Ones Diversity Predicts, and the Controls That Would Tell Them Apart

Life of Research (c) 2026 Pranay Mahendrakar. Licensed under CC BY 4.0. Multi-agent debate, multi-persona prompting and related schemes are usually justified by diversity of viewpoint: several perspectives err differently, so their combination is more reliable than any one of them. That justification is a claim about independent errors, and a scheme that samples all of its perspectives from one mo…

## 4. Audit Tenure, Audit Independence, Audit Committee Independence, Board Independence, and Audit Quality in the Listed Deposit Money Banks in Nigeria: The Moderating Effect of Institutional Ownership

The study examined the moderating effect of institutional ownership on relationship between audit tenure, audit independence, board independence and audit quality of listed deposit money banks (LDMBs) in Nigeria. The study population comprises 14 LDMBs on the Nigerian Stock Exchange as at 31st December, 2020. 13 LDMBs were used as sample of the study. Logit regression technique was used as a tool …

## 5. Better Policies, Worse Verifier Audits

Verifier stacks increasingly sit inside post-training and test-time compute loops. We study a specific control loop: a component verifier is evaluated on fresh policy outputs against the full success label and refreshed when that aggregate score falls. For a conjunctive target $y = F \wedge M$, its on-policy AUC is $(1-q)A_{\mathrm{own}} + qA_{\mathrm{cross}}$, where $q = \Pr[F=1 \mid y=0]$. As th…

## 6. Do Abnormal IPO Audit Fees Signal IPO Audit Quality and Post-IPO Performance? A Principal-Agent Analysis Based on Evidence from China

ABSTRACT We assess the unexplained information content of abnormal audit fees using a sample of initial public offering (IPO) audits in China. We find that abnormal IPO audit fees are positively associated with manipulation of pre-IPO real activities, suggesting lower audit quality for IPO financial statements. We further find that abnormal IPO audit fees are negatively associated with post-IPO fi…

## 7. The Verification Tax: Fundamental Limits of AI Auditing in the Rare-Error Regime

The most cited calibration result in deep learning -- post-temperature-scaling ECE of 0.012 on CIFAR-100 (Guo et al., 2017) -- is below the statistical noise floor. We prove this is not a failure of the experiment but a law: the minimax rate for estimating calibration error with model error rate epsilon is Theta((Lepsilon/m)^{1/3}), and no estimator can beat it. This "verification tax" implies tha…

## 8. Agent Error Dataset: Scaling 50,000 Error--Diagnosis Pairs for Failure Analysis and Error-Aware Post-Training

An unsuccessful LLM agent rollout contains more information than its final reward: the observations available to the agent, the actions it chose, and the environment's responses. Reusing this experience for learning requires identifying a decision to revise and testing a concrete alternative. We introduce the Agent Error Dataset (AED), comprising 50,228 error-diagnosis pairs from 9,961 source task…
