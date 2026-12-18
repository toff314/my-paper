# 查重候选池（概念覆盖 ≥4，共 23/875 篇）

## [7] FinAbstain: Uncertainty-Calibrated Multimodal RAG for Selective Financial Forecasting
- venue: arXiv (Cornell University)｜year: 2026｜citations: 0｜source: openalex:W7171744901
- url: https://doi.org/10.48550/arxiv.2607.24875
- concepts: 证据约束, 版本/时间, 冲突, 可靠性路由, 融合/集成, 拒答, RAG
- query: risk coverage selective prediction evaluation protocol

Large language models (LLMs) can synthesize financial narratives but may express high confidence when evidence is sparse, stale, or contradictory. This failure is especially consequential in forecasting, where filings, news, prices, volume, and technical signals can disagree. We present FinAbstain, a research framework for uncertainty-calibrated multimodal retrieval-augmented generation (RAG) with selective prediction. A point-in-time retriever admits only information public at the forecast timestamp and supplies modality-specific evidence to fundamental, news, technical, risk, and verification agents. Their probabilistic assessments are aggregated with retrieval relevance, evidence contradi…

## [5] HALT-RAG: A Task-Adaptable Framework for Hallucination Detection with Calibrated NLI Ensembles and Abstention
- venue: cs.CL cs.AI｜year: 2025｜citations: 0｜source: arxiv:2509.07475
- url: http://arxiv.org/abs/2509.07475v1
- concepts: 冲突, 可靠性路由, 融合/集成, 拒答, RAG
- query: source reliability estimation retrieval augmented generation

Detecting content that contradicts or is unsupported by a given source text is a critical challenge for the safe deployment of generative language models. We introduce HALT-RAG, a post-hoc verification system designed to identify hallucinations in the outputs of Retrieval-Augmented Generation (RAG) pipelines. Our flexible and task-adaptable framework uses a universal feature set derived from an ensemble of two frozen, off-the-shelf Natural Language Inference (NLI) models and lightweight lexical signals. These features are used to train a simple, calibrated, and task-adapted meta-classifier. Using a rigorous 5-fold out-of-fold (OOF) training protocol to prevent data leakage and produce unbias…

## [4] AVQACL++: Toward a Robust Framework and Benchmark for Audio-Visual Question Answering Continual Learning
- venue: IEEE Transactions on Circuits and Systems for Video Technology｜year: 2026｜citations: 2｜source: openalex:W7128526745
- url: https://doi.org/10.1109/tcsvt.2026.3662386
- concepts: 蒸馏, 版本/时间, 可靠性路由, 融合/集成
- query: evolving knowledge benchmark question answering temporal

This paper presents a unified framework for continual learning in Audio-Visual Question Answering (AVQACL), designed to enhance fine-grained scene understanding and spatio-temporal reasoning in dynamic multimodal task environments. To simulate realistic incremental learning scenarios, we construct two large-scale benchmark datasets, Split-AVQA and Split-MUSIC-AVQA, by reorganizing existing AVQA corpora into sequential tasks. Empirical results show that conventional models suffer from severe performance degradation and catastrophic forgetting when learning across audio, visual, and textual modalities in a continual setup. To address these challenges, we propose a novel approach that integrate…

## [4] Quantifying Truthfulness: A Probabilistic Framework for Atomic Claim-Based Misinformation Detection
- venue: Mathematics｜year: 2025｜citations: 1｜source: openalex:W4410776821
- url: https://doi.org/10.3390/math13111778
- concepts: 声明级, 冲突, 可靠性路由, 融合/集成
- query: atomic claim extraction evidence verification

The increasing sophistication and volume of misinformation on digital platforms necessitate scalable, explainable, and semantically granular fact-checking systems. Existing approaches typically treat claims as indivisible units, overlooking internal contradictions and partial truths, thereby limiting their interpretability and trustworthiness. This paper addresses this gap by proposing a novel probabilistic framework that decomposes complex assertions into semantically atomic claims and computes their veracity through a structured evaluation of source credibility and evidence frequency. Each atomic unit is matched against a curated corpus of 11,928 cyber-related news entries using a binary a…

## [4] MeSD: Multi-Evidence Self-Distillation for VideoLLM
- venue: arXiv (Cornell University)｜year: 2026｜citations: 0｜source: openalex:W7220742813
- url: https://doi.org/10.48550/arxiv.2610.06342
- concepts: 蒸馏, 版本/时间, 冲突, 融合/集成
- query: answer verified multi teacher distillation

While reinforcement learning with verifiable rewards provides reliable outcome supervision for VideoLLMs, sequence-level rewards offer limited token-level guidance. On-policy self-distillation addresses this limitation by conditioning a self-teacher on privileged information to provide dense token-level supervision. However, aggregating heterogeneous evidence within a single teacher context obscures cross-evidence agreement and conflict. A further challenge lies in determining whether teacher guidance should refine reward-based updates or provide corrective supervision for failed trajectories. To address these issues, we propose MeSD, a multi-evidence self-distillation framework for VideoLLM…

## [4] MOPD-Router: Rethinking Teacher Routing in Multi-Teacher On-Policy Distillation
- venue: arXiv (Cornell University)｜year: 2026｜citations: 0｜source: openalex:W7214617925
- url: https://doi.org/10.48550/arxiv.2609.30837
- concepts: MT多教师, 蒸馏, 可靠性路由, 融合/集成
- query: answer verified multi teacher distillation

Multi-teacher on-policy distillation (MOPD) integrates specialized capabilities into a single student, but existing practice typically hard-routes each prompt to a domain-matched teacher for the entire rollout. This dependence on prompt-level domain labels restricts using unlabeled training mixtures and leaves complementary signals from other teachers unused. We introduce MOPD-Router, a framework that routes supervision over the full teacher pool at each token, without domain labels or training a separate routing model. Its plug-in interface supports different metrics for selecting and weighting teacher-specific OPD signals. Within this interface, we propose ExpertAlign, which scores each te…

## [4] Exploring Knowledge Purification in Multi-Teacher Knowledge Distillation for LLMs
- venue: arXiv (Cornell University)｜year: 2026｜citations: 0｜source: openalex:W7127413762
- url: https://doi.org/10.48550/arxiv.2602.01064
- concepts: MT多教师, 蒸馏, 冲突, 可靠性路由
- query: answer verified multi teacher distillation

Knowledge distillation has emerged as a pivotal technique for transferring knowledge from stronger large language models (LLMs) to smaller, more efficient models. However, traditional distillation approaches face challenges related to knowledge conflicts and high resource demands, particularly when leveraging multiple teacher models. In this paper, we introduce the concept of \textbf{Knowledge Purification}, which consolidates the rationales from multiple teacher LLMs into a single rationale, thereby mitigating conflicts and enhancing efficiency. To investigate the effectiveness of knowledge purification, we further propose five purification methods from various perspectives. Our experiments…

## [4] Beyond Domain-Routed Supervision: Cross-Teacher Guarding for Multi-Teacher On-Policy Distillation
- venue: arXiv (Cornell University)｜year: 2026｜citations: 0｜source: openalex:W7221507979
- url: https://doi.org/10.48550/arxiv.2610.13521
- concepts: MT多教师, 蒸馏, 冲突, 可靠性路由
- query: answer verified multi teacher distillation

Multi-teacher on-policy distillation (MOPD) extends on-policy distillation (OPD) by routing domain-specific data to specialized teachers, integrating their capabilities through dense token-level supervision on student-generated trajectories. However, domain routing only distinguishes the supervision sources for different domains; updates from all domains still act on shared parameters. When teachers differ substantially in response style and domain expertise, supervision that is effective in isolation may still lead to persistent gradient conflicts and capability degradation during joint optimization. To address this challenge, we propose Cross-Teacher Guarding for MOPD (Road MOPD), which in…

## [4] Video-MOPD: Multi-Teacher On-Policy Distillation for Video Understanding
- venue: arXiv (Cornell University)｜year: 2026｜citations: 0｜source: openalex:W7212149089
- url: https://doi.org/10.48550/arxiv.2609.09300
- concepts: MT多教师, 蒸馏, 版本/时间, 可靠性路由
- query: answer verified multi teacher distillation

Video understanding demands a convergence of complementary capabilities across perception, temporal understanding, and complex reasoning, which are difficult to jointly optimize within a single model. We introduce Video-MOPD-8B, an open-weight model dedicated to video understanding tasks. To fundamentally enhance its capabilities, we conduct targeted reinforcement learning (RL) optimization across three core domains: video temporal grounding (VTG), general video comprehension, and video STEM reasoning. We then unify their complementary capabilities via Multi-Teacher On-Policy Distillation (MOPD), which consolidates expert knowledge by supervising student-generated trajectories with routed te…

## [4] The Alignment Bottleneck in Decomposition-Based Claim Verification
- venue: International Joint Conference on Artificial Intelligence｜year: 2026｜citations: 0｜source: openalex:W7128704386
- url: https://doi.org/10.24963/ijcai.2026/608
- concepts: 声明级, 版本/时间, 可靠性路由, 拒答
- query: atomic claim extraction evidence verification

Structured claim decomposition is often proposed as a solution for verifying complex, multi-faceted claims, yet empirical results have been inconsistent. We argue that these inconsistencies stem from two overlooked bottlenecks: evidence alignment and sub-claim error profiles. To better understand these factors, we introduce a new dataset of real-world complex claims, featuring temporally bounded evidence and human-annotated sub-claim evidence spans. We evaluate decomposition under two evidence alignment setups: Sub-claim Aligned Evidence (SAE) and Repeated Claim-level Evidence (SRE). Our results reveal that decomposition brings significant performance improvement only when evidence is granul…

## [4] Coverage-Controlled Preference Mining from Noisy Claim Verification for Evidence-Grounded Generation
- venue: arXiv (Cornell University)｜year: 2026｜citations: 0｜source: openalex:W7135044158
- url: https://doi.org/10.48550/arxiv.2603.10494
- concepts: 蒸馏, 声明级, 证据约束, 融合/集成
- query: atomic claim extraction evidence verification

Evidence-grounded generation produces summaries whose claims should be supported by supplied evidence, but claim-level verifiers provide noisy feedback and can reward models that simply say less. We study this problem in clinical Brief Hospital Course summarization, where outputs must remain grounded in patient-specific EHR evidence. We introduce VERI-DPO, a preference-mining framework that converts noisy claim verification into coverage-controlled summary-level preferences. For each evidence-window prompt, VERI-DPO samples multiple candidate summaries, decomposes them into claims, verifies each claim against patient evidence, and forms a preference pair only when the chosen summary has bett…

## [4] Taming Object Hallucinations with Verified Atomic Confidence Estimation
- venue: Conference of the European Chapter of the Association for Computational Linguistics｜year: 2026｜citations: 0｜source: openalex:W7140132634
- url: https://doi.org/10.18653/v1/2026.eacl-long.252
- concepts: 黑盒, 版本/时间, 可靠性路由, 融合/集成
- query: atomic claim extraction evidence verification

Multimodal Large Language Models (MLLMs) often suffer from hallucinations, particularly errors in object existence, attributes, or relations, which undermine their reliability.We introduce TACO (Verified Atomic Confidence Estimation), a simple framework that mitigates hallucinations through self-verification and confidence calibration without relying on external vision experts.TACO decomposes responses into atomic queries, paraphrases them to reduce sensitivity to wording, and estimates confidence using selfconsistency (black-box) or self-confidence (gray-box) aggregation, before refining answers with a language model.Experiments on five benchmarks (POPE, MME, Hallusion-Bench, AMBER, and MM-…

## [4] Claim level graph reasoning for training free LLM hallucination mitigation
- venue: Discover Computing｜year: 2026｜citations: 0｜source: openalex:W7220852664
- url: https://doi.org/10.1007/s10791-026-10667-z
- concepts: 声明级, 证据约束, 冲突, RAG
- query: claim level conflict resolution multiple llm answers

Large language models (LLMs) often generate fluent yet unsupported or contradicted claims, and such hallucinations become particularly harmful when expressed with high confidence. Existing mitigation methods typically verify responses at the answer level or rely on support-oriented retrieval, making it difficult to distinguish heterogeneous factual risks across atomic claims and to reject superficially relevant evidence. We propose FreeGuard , a training-free hallucination mitigation framework that formulates response governance as claim-level graph reasoning. FreeGuard decomposes an initial response into atomic claims, propagates hallucination risk over a typed claim graph initialized by se…

## [4] Knowledge Distillation with Ensemble Calibration
- venue: Calibration Distillation｜year: 2023｜citations: 0｜source: openalex:W4391408853
- url: https://doi.org/10.1145/3627631.3627647
- concepts: MT多教师, 蒸馏, 可靠性路由, 融合/集成
- query: evidence constrained distillation black box teacher

Knowledge Distillation is a transfer learning and compression technique that aims to transfer hidden knowledge from a teacher model to a student model. However, this transfer often leads to poor calibration in the student model. This can be problematic for high-risk applications that require well-calibrated models to capture prediction uncertainty. To address this issue, we propose a simple and novel technique that enhances the calibration of the student network by using an ensemble of well-calibrated teacher models. We train multiple teacher models using various data-augmentation techniques such as cutout, mixup, CutMix, and AugMix and use their ensemble for knowledge distillation. We evalu…

## [4] OP-Print: Tracing Membership Imprints in On-Policy Self-Distillation
- venue: arXiv (Cornell University)｜year: 2026｜citations: 0｜source: openalex:W7223391594
- url: https://doi.org/10.48550/arxiv.2610.31616
- concepts: MT多教师, 蒸馏, 黑盒, 融合/集成
- query: evidence constrained distillation black box teacher

On-policy distillation has been widely adopted for alleviating the distribution mismatch of off-policy distillation. Self-distillation further removes the need for an external teacher by using the student's own outputs, enhanced with extra context or demonstrations, as supervision. This teacher-free design makes on-policy self-distillation practical, yet its privacy risks remain largely unexplored. In particular, using two coupled views of the same training example may strengthen its memorization. Motivated by this, we present the first study of membership inference attacks against on-policy self-distillation. We investigate both gray-box and black-box threat models and propose a unified att…

## [4] Question Answering under Temporal Conflict: Evaluating and Organizing Evolving Knowledge with LLMs
- venue: cs.CL｜year: 2025｜citations: 0｜source: arxiv:2506.07270
- url: http://arxiv.org/abs/2506.07270v1
- concepts: 版本/时间, 冲突, 融合/集成, RAG
- query: evolving knowledge benchmark question answering temporal

Large language models (LLMs) exhibit remarkable capabilities in question answering and reasoning thanks to their extensive parametric memory. However, their knowledge is inherently limited by the scope of their pre-training data, while real-world information evolves continuously. Updating this knowledge typically requires costly and brittle re-training, or in-context learning (ICL), which becomes impractical at scale given the volume and volatility of modern information. Motivated by these limitations, we investigate how LLMs perform when exposed to temporal text corpora, or documents that reflect evolving knowledge over time, such as sports biographies where facts like a player's "current t…

## [4] AMMKD: Adaptive Multimodal Multi-teacher Distillation for Lightweight Vision-Language Models
- venue: cs.CV｜year: 2025｜citations: 0｜source: arxiv:2509.00039
- url: http://arxiv.org/abs/2509.00039v1
- concepts: MT多教师, 蒸馏, 冲突, 融合/集成
- query: multi teacher knowledge distillation conflict large language models

The success of large-scale visual language pretraining (VLP) models has driven widespread adoption of image-text retrieval tasks. However, their deployment on mobile devices remains limited due to large model sizes and computational complexity. We propose Adaptive Multi-Modal Multi-Teacher Knowledge Distillation (AMMKD), a novel framework that integrates multi-modal feature fusion, multi-teacher distillation, and adaptive optimization to deliver lightweight yet effective retrieval models. Specifically, our method begins with a feature fusion network that extracts and merges discriminative features from both the image and text modalities. To reduce model parameters and further improve perform…

## [4] Language-Specialized Multi-Teacher On-Policy Distillation for Multilingual LLM-Based ASR
- venue: cs.CL cs.SD｜year: 2026｜citations: 0｜source: arxiv:2608.03610
- url: http://arxiv.org/abs/2608.03610v2
- concepts: MT多教师, 蒸馏, 冲突, 可靠性路由
- query: multi teacher knowledge distillation conflict large language models

Modern LLM-based ASR systems have established multilingual capability as a standard feature, leveraging large-scale multilingual corpora and LLMs' cross-lingual knowledge to achieve competitive performance across multilingual benchmarks. However, jointly modeling languages with heterogeneous acoustic, phonological, and lexical characteristics inevitably introduces optimization conflicts, undermining language-wise specialization. To address this challenge, we propose Language-Specialized Multi-Teacher On-Policy Distillation (LS-MOPD), which decouples language-specific knowledge acquisition from multilingual capability integration: language-specialized teachers are independently optimized via …

## [4] Mitigating Visual Hallucinations in Multimodal Systems through Retrieval-Augmented Reliability-Aware Inference
- venue: cs.AI cs.CV｜year: 2026｜citations: 0｜source: arxiv:2606.15782
- url: http://arxiv.org/abs/2606.15782v2
- concepts: 可靠性路由, 融合/集成, 拒答, RAG
- query: selective prediction calibration abstain large language models

Multimodal large language models (MLLMs) have demonstrated strong capabilities in vision-language understanding and natural-language response generation. However, these systems can still produce overconfident predictions and hallucination-like outputs, particularly when the visual evidence is weak, ambiguous, or semantically inconsistent. Most existing approaches focus on improving multimodal representation alignment or retrieval-augmented generation, while providing limited mechanisms to quantify instance-level prediction reliability or identify incorrect visual outputs. This work proposes a retrieval-augmented reliability-aware inference framework for trustworthy multimodal visual understa…

## [4] ERA: Evidence-based Reliability Alignment for Honest Retrieval-Augmented Generation
- venue: cs.IR cs.AI｜year: 2026｜citations: 0｜source: arxiv:2604.20854
- url: http://arxiv.org/abs/2604.20854v1
- concepts: 冲突, 可靠性路由, 拒答, RAG
- query: source reliability estimation retrieval augmented generation

Retrieval-Augmented Generation (RAG) grounds language models in factual evidence but introduces critical challenges regarding knowledge conflicts between internalized parameters and retrieved information. However, existing reliability methods, typically relying on scalar confidence, fail to explicitly distinguish between epistemic uncertainty and inherent data ambiguity in such hybrid scenarios. In this paper, we propose a new framework called ERA (Evidence-based Reliability Alignment) to enhance abstention behavior in RAG systems by shifting confidence estimation from scalar probabilities to explicit evidence distributions. Our method consists of two main components: (1) Contextual Evidence…

## [4] Trust or Abstain? A Self-Aware RAG Approach
- venue: cs.IR cs.CL｜year: 2026｜citations: 0｜source: arxiv:2605.18792
- url: http://arxiv.org/abs/2605.18792v1
- concepts: 冲突, 可靠性路由, 拒答, RAG
- query: source reliability estimation retrieval augmented generation

Retrieval-augmented generation (RAG) improves large language models (LLMs) by incorporating external evidence, but it also introduces knowledge conflicts when retrieved contextual knowledge (CK) and parametric knowledge (PK) disagree or are both unreliable. Existing approaches mainly coordinate which source to use, without explicitly asking whether each answer path is correct. We argue that faithful RAG requires LLM self-awareness, namely the ability to recognize the limits of its own knowledge and reasoning. To ground this problem, we construct a model-specific, ground-truth-aligned knowledge-conflict benchmark by evaluating LLM backbones on PK-only and CK-conditioned answer paths over appr…

## [4] BELIEF: Structured Evidence Modeling and Uncertainty-Aware Fusion for Biomedical Question Answering
- venue: cs.CL｜year: 2026｜citations: 0｜source: arxiv:2605.17435
- url: http://arxiv.org/abs/2605.17435v1
- concepts: 冲突, 可靠性路由, 融合/集成, RAG
- query: source reliability estimation retrieval augmented generation

Biomedical question answering often requires decisions from retrieved literature whose relevance, quality, and support for candidate answers are uneven. Most retrieval-augmented large language model (LLM) methods feed this literature to the model as flat text, leaving evidence reliability and remaining uncertainty largely implicit. We propose BELIEF, a structured evidence modeling and uncertainty-aware fusion framework for closed-set biomedical question answering. Rather than treating retrieved documents as undifferentiated context, BELIEF converts them into evidence objects that record clinical attributes, source quality, question relevance, support strength, and the associated candidate hy…

## [4] Assessment of uncertainty estimation and distillation for reliable 3D dental mesh segmentation in orthodontics
- venue: Scientific Reports｜year: 2026｜citations: 0｜source: openalex:W7220905673
- url: https://doi.org/10.1038/s41598-026-73371-4
- concepts: 蒸馏, 黑盒, 可靠性路由, 融合/集成
- query: teacher reliability estimation black box ensemble

Abstract The integration of deep learning into computer-aided orthodontic treatment planning has enabled automated tasks such as tooth segmentation from 3D dental models. However, the reliability of these systems remains a concern due to their black-box nature and tendency toward overconfident predictions. In this work, we present a comprehensive evaluation of uncertainty estimation methods for tooth segmentation on 3D intraoral scans. We investigate several state-of-the-art neural network architectures combined with uncertainty estimation techniques including predictive entropy, Monte Carlo dropout, test-time augmentation, deep ensembles, and evidential deep learning. Evaluation on the Teet…
