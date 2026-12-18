# 为响应式共识协议设计激励机制

> Designing Incentives for Responsive Consensus Protocols

## Mahimna Kelkar

Columbia University

## Maryam Bahrani

Ritual

### 摘要

> Abstract

现代共识协议往往力求具备响应式特性——即在正比于实际网络延迟、而非网络延迟的（通常大得多的）最坏情形上界的时间内确认交易。响应式能够在协议延迟与吞吐量两方面带来实质性的实际改进。然而在区块链场景中，区块提议者通常具有延迟出块的经济激励（最典型的是 MEV），这一现象在实践中被反复观察到，例如 Ethereum 与 Solana 的区块生产供应链。此类激励与现有协议设计中的响应式相冲突。

> Modern consensus protocols often aspire to be responsive—that is, to confirm transactions in time proportional to the actual network delays as opposed to a (typically much larger) worst-case bound on network delays. Responsiveness can yield substantial practical improvements in both protocol latency and throughput. In blockchain settings, however, block proposers commonly have economic incentives (most notably MEV) to delay their blocks, a phenomenon repeatedly observed in practice, e.g., in the block production supply chains for Ethereum and Solana. Such incentives clash with responsiveness in existing protocol designs.

本文建立了一个严谨的框架，用于设计激励相容的响应式共识协议。我们首先考虑单领导者协议的经典情形，并给出可行性结果，刻画网络延迟分布需满足何种条件，才能通过合适的奖励函数对响应式进行激励。我们进一步量化领导者为阻止不诚实延迟所需质押的权益数量。随后，我们针对多领导者协议给出强正面结果，表明在化解响应式与激励相容之间的张力方面，多领导者方法从根本上优于单领导者设计：通过迫使领导者为奖励而竞争，原本压在激励机制上的大量负担得以减轻。值得注意的是，这带来了更简单的奖励机制，无需质押要求，并且在单领导者下可证明不可能的参数区间内仍然可行。

> This paper develops a rigorous framework for designing incentivecompatible responsive consensus protocols. We first consider the canonical case of single-leader protocols and establish feasibility results characterizing the conditions on the distribution of network latency under which responsiveness can be incentivized through a suitable reward function. We further quantify the amount of stake required from the leader to deter dishonest delays. We then show strong positive results for protocols with multiple leaders, demonstrating that the multi-leader approach is fundamentally superior to single-leader designs for resolving the tension between responsiveness and incentive-compatibility: by forcing leaders to compete for rewards, much of the burden otherwise placed on the incentive mechanism is alleviated. Notably, this results in simpler reward mechanisms with no stake requirements that also remain feasible in parameter regimes which are provably impossible under a single leader.

### 1 引言

> 1 Introduction

现代共识协议，包括区块链系统底层的那些协议，日益致力于提供（乐观）响应式性质 [6, 21, 31, 41]。粗略地说，若协议能在正比于实际网络延迟、而非最坏情形上界的时间内确认交易，则它是响应式的。通常，这些协议在乐观或“顺利路径”条件下（例如领导者不作双签时）是响应式的。在真实网络环境中，实际延迟平均而言通常远小于最坏情形上界——这意味着，由于能够适应网络条件，响应式协议可在协议延迟与吞吐量两方面带来实际改进。响应式设计构成 Aptos、Monad、Sui 等一层区块链以及 Solana 即将到来的升级的基础，这并不令人意外。尽管响应式在共识文献中受到大量关注，但对其背后的激励的理解工作却很少。这一点尤其值得注意，因为人们普遍承认，特别是对区块链系统而言，可观的货币激励会导致时机博弈 [11, 35]，即故意延迟区块提议，从而可能损失响应式。

> Modern consensus protocols, including those underlying blockchain systems, increasingly aim to provide the property of (optimistic) responsiveness [6, 21, 31, 41]. Roughly speaking, a protocol is responsive if it can confirm transactions in time proportional to the actual network delay instead of a worst-case bound. Typically, these protocols are responsive under optimistic or “happy path” conditions (e.g., when the leader does not equivocate). In real network settings, the actual delay is typically much smaller on average than the worstcase bound—this means that by being able to adapt to network conditions, responsive protocols can yield practical improvements in both protocol latency and throughput. It is not surprising that responsive designs underpin layer-1 blockchains like Aptos, Monad, and Sui, and an upcoming upgrade on Solana. While responsiveness has received significant attention in the consensus literature, minimal work has been done to understand the incentives behind it. This is despite common acknowledgment that for blockchain systems in particular, significant monetary incentives can lead to timing games [11, 35] where block proposals are delayed on purpose, resulting in a potential loss of responsiveness.

## Ertem Nusret Tas

a16z Crypto Research

## Tim Roughgarden

Columbia University

本文的核心目标是形式化地理解响应式性质背后的激励。时机博弈。在常见的共识设计中，领导者（或提议者）节点收集自上一个区块以来到达的交易以纳入自己的提案。因此，等待更久再提出提案可以使领导者通过纳入例如更多或付费更高的交易来增加收益。类似且可以说更为突出的效应出现在最大可提取价值（MEV）[7, 12] 的语境中——MEV 刻画了提议者对其区块内交易及其相对顺序的绝对决定权所带来的利润。MEV 包含套利 [42]、抢跑 [12] 与三明治攻击 [32] 等来源，近年来已日益成为区块提议者的主要收入来源 [29, 39]。

> The core goal of this work is to formally understand the incentives underlying the property of responsiveness. Timing games. In common consensus designs, a leader (or proposer) node collects transactions arriving since the last block to include in its own proposal. As a result, waiting longer to make its proposal can allow the leader to increase its revenue by including e.g., more or higher-paying transactions. A similar, and arguably more prominent effect, arises in the context of maximal extractable value (MEV) [7, 12]—a quantity that captures profit resulting from a proposer’s absolute power to decide on the transactions and their relative ordering within its block. MEV includes sources like arbitrage [42], frontrunning [12], and sandwich attacks [32], and in recent years, has increasingly become the major source of revenue for block proposers [29, 39].

理论与实践证明，MEV 随自上一区块以来所流逝时间的增加而增加 [17, 29]。此外，这种增加通常是超线性的 [17, 26, 39]，从而产生延迟提案的强烈激励，即便冒着协议超时与惩罚的风险。

> MEV has been shown, both in theory and practice, to increase with the time elapsed since the last block [17, 29]. Moreover, this increase is typically superlinear [17, 26, 39], resulting in strong incentives to delay proposals, even at the risk of protocol timeouts and penalties.

与区块内可见的交易费不同，MEV 的准确价值难以为协议所确定，这使得防止因 MEV 激励而导致的提案延迟更具挑战性。

> Unlike transaction fees which are visible within the block, the exact value of MEV is difficult for the protocol to determine, making it more challenging to prevent proposal delays due to MEV incentives.

毫不意外，时机博弈，即为获取金钱收益而策略性地延迟区块提议，已在 Ethereum 与 Solana 等区块链上被观察到 [11, 29]。时机博弈对协议性能与稳定性不利——它们给用户带来更高的延迟与更低的吞吐量，并因错过区块的风险而带来更多不稳定性。此外，对于采用响应式设计的区块链，其影响更为深远，因为时机博弈不仅使响应式失效，还可能导致出块时间比协议从一开始就采用固定出块时间时更慢。已有缓解方案。为阻止时机博弈，已提出若干技术，其中许多本质上是临时的。作为一个总体主题，这些技术都涉及某种机制：当协议检测到延迟提案时对领导者进行惩罚——详细的比较见第 1.2 节。在这些基于惩罚的方法中，最具体的设计由 Alpturer 等人在最近的工作中提出并分析 [2]。然而，我们发现实现他们的设计需要强假设以及机制设计者方面的大量知识，包括需要知道 MEV 如何随时间增长、共识节点间点对点网络延迟的精确分布，并假设负责检测延迟提案的各方恶意行为有限。因此，实际部署存在重大障碍。

> Unsurprisingly, timing games, i.e., strategically delaying block proposals for monetary gain, have been observed on blockchains like Ethereum and Solana [11, 29]. Timing games are undesirable for protocol performance and stability—they result in higher latency and lower throughput for users, and more instability from the risk of missed blocks. Moreover, for blockchains that use responsive designs, the effect is more profound since it not only invalidates responsiveness, but may lead to slower block times than if the protocol had a fixed block time in the first place. Proposed mitigations. Several techniques, many ad-hoc in nature, have been proposed to deter timing games. As a general theme, these involve some mechanism to penalize the leader when a delayed proposal is detected by the protocol—a detailed comparison is given in Section 1.2. The most concrete design among these penaltybased approaches was put forth and analyzed in very recent work by Alpturer et al. [2]. However, we find that implementing their design requires strong assumptions and significant knowledge on part of the mechanism designer. This includes knowing how the MEV increases with time, the exact distribution of peer-to-peer network latency among consensus nodes, and assuming limited malicious behavior among parties tasked with detecting delayed proposals. As a result, major hurdles exist for practical deployment.

我们的方法：多个相互竞争的领导者。我们采用另一种方法来阻止时机博弈——多个相互竞争的领导者。

> Our approach: multiple competing leaders. We employ a different approach to deter timing games—multiple competing leaders.

直觉很简单：与其设计一种机制去检测并惩罚单个领导者的延迟提案，我们让多个领导者相互竞争以获取奖励。这样，若某个领导者为了攫取更多 MEV 而延迟其提案，它就可能输给另一个不延迟、因而其提案得以确认的领导者。

> The intuition is simple: instead of designing a mechanism to detect and penalize a single leader’s delayed proposal, we make multiple leaders compete with each other for rewards. Then, if one leader delays its proposal to capture more MEV, it may lose out to another who does not delay and therefore has its proposal confirmed.

该设计中领导者面临的激励，类似于囚徒困境中参与者面临的激励，只不过博弈论的力量将结果推向从系统角度看的最优结果（“尽早提案”），而不是更差的结果（“延迟”）。

> The incentives faced by leaders in this design resemble those faced by players in the Prisoner’s Dilemma, but with the game-theoretic forces pushing toward the optimal outcome (“propose early”) rather than the worse outcome (“delay”) from the system’s perspective.

虽然此前已针对性能、抗审查和隐私等其他目标考虑过多领导者设计，但我们的工作表明，在响应性这一新背景下，它们也具有显著优势。特别地，我们设计的机制即使在 MEV 无界、且对网络时延几乎乃至完全未知的情况下，也能遏制时序博弈。我们的机制也更简单——它不需要复杂的延迟检测、不需要支付，也不需要领导者持有抵押。我们强调，这与单领导者设计形成鲜明对比；我们证明，对单领导者设计而言，这些组件是必要的。

> While multi-leader designs have been considered previously for other goals like performance, censorship-resistance, and privacy, our work shows that they also have significant advantages in this new context of responsiveness. In particular, we design mechanisms to deter timing games even when MEV is unbounded and with minimal to no knowledge of the network latency. Our mechanism is also simpler—it requires no sophisticated detection of delays, no payments, and no stake held from leaders. We emphasize that this is in stark contrast with single-leader designs, for which we show that these components are necessary.

### 1.1 我们的结果

> 1.1 Our Results

在这项工作中，我们构建了一个用于分析共识协议中响应性背后激励的框架。总体而言，我们设计响应式机制，其目标是激励领导者采取不延迟其提案的诚实行动。虽然我们在阐述时聚焦于响应式共识，但我们指出，我们的结果更广泛地适用于遏制延迟，使我们甚至能够涵盖以太坊这类传统上非响应式的协议。1.1.1 二选一模型（第 3 节）。我们从一个简化模型开始，它仍能捕捉我们一般结果的定性本质。

> In this work, we develop a framework for analyzing the incentives underlying responsiveness in consensus protocols. Broadly, we design responsive mechanisms, whose goal is to incentivize leaders to take the honest action of not delaying their proposals. While we focus on responsive consensus for exposition, we note that our results apply more broadly to deter delays, allowing us to capture even traditionally non-responsive protocols such as Ethereum. 1.1.1 Two-Choice Model (Section 3). We begin with a simplified model that still captures the qualitative nature of our general results.

作为起点，考虑给定协议轮次中的单个领导者，并假设其行动只有两种选择——它可以“尽早”提案（即不延迟），也可以“较晚”提案（即延迟以获取更多 MEV）。作为机制设计者，我们的目标是在存在延迟的外生激励（如 MEV）的情况下激励尽早提案。随后，我们还通过展示该模型能够捕捉常见实际场景，来论证二选一模型的合理性（第 4.2 节）。

> As a starting point, consider a single leader for a given protocol round and suppose that it only has two choices for its action—it can either propose “early” (i.e., with no delay) or “late” (i.e., delay to capture more MEV). Our goal as the mechanism designer is to incentivize early proposal despite exogenous incentives (like MEV) to delay. Later, we also motivate our two-choice model by showing that it captures common practical scenarios (Section 4.2).

形式上，领导者的效用 U 是三个组成部分之和——可观测的交易费用（T）、不可观测的 MEV（M），以及来自机制的奖励/惩罚（R）。R 是机制设计者唯一可用的杠杆，通过确保 U(early) > U(late) 来激励响应性（即尽早提案）。我们在该模型下的主要结果如下：费用收入不影响响应性。我们发现交易费用不影响响应性。直觉上，由于费用是可观测的，它们总可以被销毁。因此，即使领导者通过较晚提案获得任意更多的费用收入，也仍可激励尽早提案。存在 MEV 时的响应性需要检测。

> Formally, a leader’s utility U is the sum of three components—observable transaction fees (T), unobservable MEV (M), and reward/penalty (R) from the mechanism. R is the only lever available to the mechanism designer to incentivize responsiveness (i.e., early proposal) by ensuring that U(early) > U(late). We give our main results in this model below: Fee revenue does not affect responsiveness. We find that transaction fees do not affect responsiveness. Intuitively, since fees are observable, they can always be burned. As a consequence, early proposal can be incentivized even when the leader makes arbitrarily larger fee revenue from proposing late. Responsiveness in the presence of MEV requires detection.

另一方面，即使只有少量 MEV，由于其不可观测，也会给响应性带来问题。在协议无法检测领导者所选行动的场景中，定理 3.5 表明，即使 MEV 任意小，也没有任何机制能够激励响应性。这已经揭示了异步共识协议背景下的一个重大障碍：这类协议无法依赖基于网络的延迟提案检测。

> On the other hand, even a slight presence of MEV, since it is unobservable, creates problems for responsiveness. In a setting where the protocol cannot detect the leader’s chosen action, Theorem 3.5 shows that even with arbitrarily small MEV, no mechanism can incentivize responsiveness. This already elucidates a significant barrier in the context of asynchronous consensus protocols that cannot rely on network-based detection of late proposals.

即使可以完全检测领导者的行动，定理 3.4 表明，响应式奖励机制至少需要 M(late) − M(early) 的预算，即较晚提案所带来的 MEV 增量。

> Even when the leader’s action can be fully detected, Theorem 3.4 shows that a responsive reward mechanism needs a budget of at least M(late) −M(early), i.e., the increase in MEV for late proposal.

我们将动作 a 对应的 M(a) 建模为源自一个未知分布（但限制在特定类别内），不过为清晰起见，此处将其表述为一个具体函数。利用多个领导者（第 3.4 节）。我们展示多领导者设计如何不仅绕开先前的不可能性，而且以零预算实现！核心思想是让领导者相互竞速——只有最早提交提案的领导者的提案能从区块中获得任何效用。在实践中，这将是其提案最早获得足够证明（例如在共识协议中）并被确认的领导者。在我们的简单二选一模型中，假设选择早行动的领导者，其提案总会排在另一个晚行动的领导者之前被选中。那么，在合适的 MEV 界下，我们证明对所有领导者而言，早提交提案是严格占优策略——即选择某一策略所能得到的最强理由。值得注意的是，我们的机制无需任何预算来奖励或惩罚领导者，也不对能否检测领导者行为作任何假设。我们利用囚徒困境结构为己所用——尽管领导者们更愿意协调到“全部延迟”的状态以获得更高的 MEV，但激励促使每个领导者偏离并提早提案。具体而言，我们证明只要比值 M(late)/M(early) 以领导者数量 𝐾 为界，我们的机制就有效。

> We model M(a) for action a as arising from an unknown distribution (but restricted to a specific class), but state it here as a concrete function for clarity. Leveraging multiple leaders (Section 3.4). We show how a multi-leader design allows us to not only circumvent the previous impossibility, but also do so with zero budget! The core idea is to make leaders race with each other—only the earliest leader’s proposal receives any utility from the block. In practice, this will be the leader whose proposal gets e.g., enough attestations earliest and is confirmed by the consensus protocol. Within our simple two-choice model, suppose that a leader who plays early will always have its proposal chosen ahead of another leader who plays late. Then, under a suitable MEV bound, we show that for all leaders, proposing early is the strictly dominant strategy—i.e., the strongest-possible justification for choosing a given strategy. Notably, our mechanism needs no budget for rewarding or penalizing leaders, and makes no assumptions on being able to detect leader actions. We take advantage of a prisoner’s dilemma structure in our favor—while leaders would prefer to coordinate to the “all late” state where they would receive higher MEV, the incentives encourage each leader to deviate and propose early. Concretely, we show that our mechanism works as long as the ratio M(late)/M(early) is bounded by the number of leaders 𝐾.

这也意味着，只需增加领导者数量，就总能令提前提议成为严格占优策略。1.1.2 一般模型（第 4 节与第 5 节）。我们将结果推广到更一般的模型：领导者可以选择将区块延迟任意 Δ ≥0。我们的目标是设计机制以激励诚实行为，即 Δ = 0，或至少使 Δ ≤𝛿，其中 𝛿 足够小。

> This also means that it is always possible to make early the strictly dominant strategy simply by increasing the number of leaders. 1.1.2 General Model (Sections 4 and 5). We extend our results to a more general model where the leader can choose to delay its block by any Δ ≥0. Our goal is to design mechanisms to incentivize honest behavior, i.e., Δ = 0, or at least Δ ≤𝛿for some small 𝛿.

单领导者机制的预算下界（第 4.3 节）。我们证明了用单个领导者激励响应性所需预算的一般下界（定理 4.3）。该下界随 MEV 增大而上升，并随协议检测领导者所选延迟的能力而下降（后者以所选延迟为 0 与为 Δ 时诱导出的观测分布之间的全变差距离（TVD）度量）。

> A budget lower bound for single-leader mechanisms (Section 4.3). We prove a general lower bound (Theorem 4.3) on the budget required for incentivizing responsiveness with a single leader. This lower bound increases with larger MEV and decreases as a function of how well the protocol can detect the leader’s chosen delay (as measured by the total variation distance (TVD) between the observation distributions induced by a chosen delay of 0 vs. Δ).

具体的响应式机制（第 4.4 节）。我们构造了若干具体机制，在网络时延分布 Ψ 的不同假设下激励响应性。

> Concrete responsive mechanisms (Section 4.4). We construct several concrete mechanisms to incentivize responsiveness under different assumptions about the distribution Ψ of network latency.

首先，我们证明若仅知 Ψ 的均值，则不存在预算有限的响应式机制。其次，在假定 Ψ 方差有界的情况下，我们构造了一个具体的 0-响应式机制（即激励 Δ = 0）。最后，当 Ψ 的确切分布已知时，我们构造了一个预算与我们的下界相吻合的 0-响应式机制——这表明该下界是紧的。作为机制的一部分，我们使用了网络观测者（例如其他共识节点）可用于检测领导者行为的技术。我们展示了如何使这种检测对任意少数派观测者与领导者串谋的情形保持稳健。

> First, we show that if only the mean of Ψ is known, no responsive mechanism with finite budget exists. Next, assuming bounded variance of Ψ, we construct a concrete 0-responsive mechanism(i.e., incentivizing Δ = 0). Finally, when the exact distribution of Ψis known, we construct a 0-responsive mechanism whose budget matches our lower bound—this shows its tightness. As part of our mechanism, we use techniques that network observers (e.g., other consensus nodes) can use to detect the leader’s behavior. We show how to make this detection robust to any minority fraction of observers colluding with the leader.

多领导者设计（第 5 节）。我们按如下方式设计一个响应式多领导者机制：首先，每个领导者 𝑖 以其选定的延迟 Δ𝑖≥0 提交其区块。只有其提案被共识最早确认的领导者（例如在若干网络延迟 𝜓𝑖∼Ψ 之后）能获得任何效用。我们发现，在与二选一模型类似的适当 MEV 界下，这一简单方法激励所有领导者采取 Δ𝑖= 0 的诚实策略。虽然该博弈中不存在严格占优策略，但我们证明所有领导者选择 Δ𝑖= 0 是唯一的纯纳什均衡。

> Multi-leader designs (Section 5). We design a responsive multileader mechanism as follows: first, each leader 𝑖proposes its block with a chosen delay Δ𝑖≥0. Only the leader whose proposal is confirmed by consensus the earliest (e.g., after some network latency 𝜓𝑖∼Ψ) obtains any utility. We find that, under appropriate MEV bounds similar to the two-choice model, this simple approach incentivizes all leaders to play the honest strategy of Δ𝑖= 0. While there is no strictly dominant strategy in this game, we show that all leaders choosing Δ𝑖= 0 is the unique pure Nash equilibrium.

此外，与单领导者设计不同，我们的机制不需要复杂的检测技术，并且可在零预算下运行。

> Further, unlike with single-leader designs, our mechanism requires no sophisticated detection techniques, and works with zero budget.

### 1.2 相关工作

> 1.2 Related Work

响应式共识。自共识设计的早期阶段起，响应性就已被研究[5]，并由此产生了大量将响应性作为一阶属性的 BFT 协议[30, 31, 41]。大多数现代共识协议都是响应式的，包括那些流行区块链底层的协议——例如 Solana 的 Alpenglow [25] 和 Sui 的 Mysticeti [6]。尽管如此，理解响应性背后激励机制的工作却少之又少。激励与区块链。由于区块链应用往往涉及大量金钱因素，使激励与诚实行为保持一致是实用协议设计的主要组成部分。多年来这一直是活跃的研究领域，例如对比特币中自私挖矿[15, 33]、随机性信标与区块时间戳操纵[3, 40]、中心化[27]以及理性 BFT [4, 9, 20] 等的分析，仅举几例。在过去几年中，MEV 作为主要收入来源的出现，为使验证者激励与协议安全性和性能所需的诚实行为保持一致带来了新的张力[16, 29]。时序游戏正是其中的典型例子，本文设计机制来阻止它们。时序游戏的缓解措施。已提出的缓解技术有一个共同主题，即检测区块提议的“及时性”，也就是领导者将其延迟了多久。通常，这是通过委员会成员的法定人数报告他们收到领导者区块的时间来完成的[2, 34, 38]。随后协议将这些报告聚合为单一的及时性度量。[34] 和 [38] 提议降低领导者在交易费中的份额（针对当前区块，未来也可能如此），但二者都没有给出正式的基于激励的论证。此外，正如我们所展示的，最终造成时序游戏的是 MEV，而非可观测的交易费。[22] 考虑了一种不同的策略（尽管没有形式化分析）：按固定时间间隔而非固定区块数量选举领导者。其直觉是激励领导者在分配给他们的窗口内尽可能多地提议区块。然而在实践中，协议层面的区块奖励通常小于 MEV 收入（例如在 59% 的以太坊区块中[29]）。此外，正如 [2] 所指出的，这种缓解策略对于像 CEX-DEX 套利这样随时间超线性增长的重要 MEV 来源并不奏效[26, 39]。换言之，领导者仍有强烈动机延迟其区块提议。与 [2] 的比较。Alpturer 等人最近的工作[2]与我们的工作最为接近。[2] 使用领导者区块的及时性度量来设定随时间衰减的动态奖励。抽象地说，区块奖励 R 是及时性度量的函数，其下降速度快于 MEV（随时间）的增长。他们的工作对激励进行了形式化分析，表明领导者会诚实行动，因为任何延迟都会损害其收入。

> Responsive consensus. Responsiveness has been explored since the early days of consensus design [5], leading to a plethora of BFT protocols that target it as a first-order property [30, 31, 41]. Most modern consensus protocols are responsive, including those underlying popular blockchains—like Solana’s Alpenglow [25] and Sui’s Mysticeti [6]. Despite this, minimal work exists on understanding the incentives behind responsiveness. Incentives and blockchain. Since blockchain applications often involves significant monetary aspects, aligning incentives with honest behavior is a major part of practical protocol design. This has been an active area of research for several years, with analysis on e.g., selfish-mining in Bitcoin [15, 33], manipulation of randomness beacons and block timestamps [3, 40], centralization [27], and rational BFT [4, 9, 20] to name a few. In the past few years, the emergence of MEV as a major source of revenue has introduced new tensions in aligning validator incentives to the honest action required for protocol security and performance [16, 29]. Timing games are a prime example of this, and we design mechanisms to deter them in this work. Mitigations for timing games. A common theme among proposed mitigation techniques is to detect a block proposal’s “timeliness,” that is, by how long it was delayed by the leader. Typically, this is done through a quorum of committee members reporting the time they received the leader’s block [2, 34, 38]. Reports are then aggregated by the protocol into a single timeliness measure. [34] and [38] propose to decrease the leader’s share of transaction fees(for the current block, and potentially also in the future), but neither makes formal incentive-based arguments. Moreover, as we show, MEV rather than observable transaction fees is ultimately responsible for timing games. A different strategy, albeit without formal analysis, considered by [22] is to elect leaders for a fixed time interval rather than a fixed number of blocks. The intuition is to incentivize them to propose as many blocks as possible during their allotted window. However, in practice, protocol-level block rewards are usually smaller than MEV revenue (e.g., in 59% of Ethereum blocks [29]). Further, as identified by [2], such a mitigation strategy does not work for prominent MEV sources like CEX-DEX arbitrage which scale super-linearly with time [26, 39]. In other words, there are still strong incentives for a leader to delay its block proposals. Comparison with [2]. Recent work by Alpturer et al. [2] is the one closest to ours. [2] uses a timeliness measure of the leader’s block to set a dynamic reward that decays with time. Abstractly, the block reward R is a function of the timeliness measure that decreases faster than the growth of MEV (with time). Their work formally analyzes incentives to show that the leader will play honestly since any delay hurts its revenue.

我们使用多个相互竞争的领导者的核心设计与 [2] 中的单领导者设计有本质不同，并具有显著优势。通过让领导者相互竞争，我们不再需要通过时效性进行检测，也无需动态设置区块奖励。这不仅使我们的机制更简单，也意味着我们无需额外预算来奖励或惩罚领导者。相反，我们证明对于任何单领导者设计（如 [2]），机制的预算必须大于 MEV。此外，即便在单领导者设定下，我们也提供了具有更一般结果的新分析。一些例子如下：(i) 我们将 MEV 建模为来自未知分布（在给定类别内），而非固定的已知函数；(ii) 我们不把领导者的延迟限制在已知的 Δmax 内，从而能干净地刻画部分同步与异步共识；(iii) 我们给出激励响应式所需的预算的一个通用下界；(iv) 我们不要求完全掌握网络延迟分布，而是将响应式机制构造为可用分布信息的函数（例如仅依赖均值和方差的界）。

> Our core design of using multiple competing leaders is fundamentally different and offers substantial advantages over the single-leader design in [2]. By making leaders compete with each other, we forgo any requirement for detection through timeliness, as well as the need to dynamically set block rewards. This not only makes our mechanism simpler but also means that we require no additional budget to reward or penalize leaders. In contrast, we show that for any single-leader design such as [2], it is necessary for the mechanism’s budget to be larger than the MEV. Further, even within a single-leader setting, we provide new analysis with more general results. Some examples of this are: (i) we model MEV as coming from an unknown distribution (within a given class) instead of a fixed known function; (ii) we do not restrict the leader’s delay to a known Δmax, allowing us to cleanly capture partially synchronous and asynchronous consensus; (iii) we provide a generic lower-bound on the budget required to incentivize responsiveness; (iv) we do not require complete knowledge of the network latency distribution, and instead construct responsive mechanisms as a function of the available distributional information (e.g., only bounds on the mean and variance).

### 2 预备知识

> 2 Preliminaries

记号。对 𝐾∈N，令 [𝐾] := {1, . . . , 𝐾}。对随机变量 𝑋，e𝑋 表示其期望（在其良定义时），supp(𝑋) 表示其支撑集。向量记为 ®𝑥= (𝑥1, . . . ,𝑥𝐾)，对 𝑖∈[𝐾]，®𝑥−𝑖 表示去掉第 𝑖 个坐标后得到的向量，而 ®0 表示相应维度的全零向量。除另有说明外，期望是对所有外生随机性以及协议或参与者策略中的任何随机化取的。对于概率分布 D1 和 D2（其 pdf 分别为 𝑓1 和 𝑓2），我们使用如下总变差距离定义：

> Notation. For 𝐾∈N, let [𝐾] := {1, . . . , 𝐾}. For a random variable 𝑋, e𝑋denotes its expectation whenever it is well-defined, and supp(𝑋) its support. Vectors are denoted as ®𝑥= (𝑥1, . . . ,𝑥𝐾), and for 𝑖∈[𝐾], ®𝑥−𝑖denotes the vector obtained by removing the 𝑖-th coordinate, whereas ®0 denotes the all-zero vector of the appropriate dimension. Unless stated otherwise, expectations are taken over all exogenous randomness and any randomization in the protocol or in players’ strategies. For probability distributions D1 and D2 with pdfs 𝑓1 and 𝑓2, we use the following definition of total variation distance:

$$\mathrm{TVD}(D_1, D_2) = \int_{f_1 > f_2} \left( f_1(x) - f_2(x) \right) dx.$$

博弈论概念。动作记为 a。参与者 𝑖 的策略 s𝑖 是其动作支撑集上的一个分布。

> Game-theoretic notions. Actions are denoted by a. Strategy s𝑖of a player 𝑖is a distribution over the support of its actions.

纯策略以其放置单位概率的行动来标识。策略组合 ®s 是 𝑛 个参与者的策略向量 (s1, . . . , s𝑛)。参与者 𝑖 在策略组合 ®s 下的效用记为 𝑈𝑖(®s)。若对每个 𝑖∈[𝑛] 与每个备选策略 s′ 𝑖 都有 E [𝑈𝑖(s𝑖, ®s−𝑖)] ≥ 𝑈𝑖(s′ 𝑖, ®s−𝑖)，则策略组合 ®s 是纳什均衡。若对每个 s′ 𝑖≠s𝑖 与每个 ®s−𝑖 都有 E [𝑈𝑖(s𝑖, ®s−𝑖)] > E 𝑈𝑖(s′ 𝑖, ®s−𝑖)，则策略 s𝑖 是严格占优的；弱占优的定义把 > 换成 ≥，并要求对某个 ®s−𝑖 取严格不等式。当 s′

> Pure strategies are identified with the actions they place unit mass on. A strategy profile ®s is a vector of strategies (s1, . . . , s𝑛) of 𝑛players. Utility of a player 𝑖given a strategy profile ®s is denoted by𝑈𝑖(®s). A strategy profile ®s is a Nash equilibrium if E [𝑈𝑖(s𝑖, ®s−𝑖)] ≥ 𝑈𝑖(s′ 𝑖, ®s−𝑖) for every 𝑖∈[𝑛] and every alternative strategy s′E 𝑖. A strategy s𝑖is strictly dominant if E [𝑈𝑖(s𝑖, ®s−𝑖)] > E 𝑈𝑖(s′ 𝑖, ®s−𝑖) for every s′ 𝑖≠s𝑖and every ®s−𝑖; weak dominance is defined by replacing > with ≥and requiring strict inequality for some ®s−𝑖. We say that s𝑖is (strictly) dominated by s′ 𝑖when s′

𝑖（严格）占优

> 𝑖(strictly) dominates

s𝑖 时，我们说 s𝑖 被 s′ 𝑖（严格）占优。对策略组合，若对所有 𝑖 都有 E [𝑈𝑖(®s)] ≥ 𝑈𝑖(®s′) 且至少对一个 𝑖 取严格不等式，则称 ®s 占优 ®s′。

> s𝑖. For strategy profiles, we say that ®s dominates ®s′ if E [𝑈𝑖(®s)] ≥ 𝑈𝑖(®s′) E for all 𝑖, with strict inequality for at least one 𝑖.

### 3 基本二选一模型

> 3 The Basic Two-Choice Model

我们首先考虑基于领导者的设定，其中单个领导者（或区块提议者）负责提议当前区块。

> We start by considering a leader-based setting where a single leader(or block proposer) is in charge of proposing the current block.

此处，领导者的动作只有两种选择：(1) 它可以提前提交区块（诚实动作）；或 (2) 它可以延迟提交区块以可能获得额外效用。具体而言，领导者采取动作 a ∈{early, late}。总体而言，我们（作为机制设计者）的目标是激励提前提案。

> Here, the leader will only have two choices for its action: (1) It can propose the block early (the honest action); or (2) It can propose the block late to potentially obtain additional utility. Concretely, the leader takes an action a ∈{early, late}. Broadly, our goal (as the mechanism designer) is to incentivize early proposal.

我们使用这个简单的二选一模型，是为了对一般性结果建立直觉。往后看，我们会发现一般模型中的现实情形实际上可归结为二选一模型。此外，我们强调，即便这个简单模型，也可作为指导实际协议激励设计的有用代理。

> Our purpose with this simple two-choice model is to develop intuition for our general results. Looking ahead, we find realistic cases in the general model that effectively reduce to the two-choice model. Further, we emphasize that even this simple model serves as a useful proxy for guiding practical protocol incentive design.

本节研究在何种条件下能够激励领导者提前提出。此外，即便在这个简单模型中，我们也展示了关于多个相互竞争的领导者之益处的有力观察——我们证明，在单个领导者不可能实现的条件下，该目标依然可行。

> This section investigates the conditions under which it is possible to incentivize the leader to propose early. Further, even in this simple model, we demonstrate our powerful observation of the benefit of having multiple competing leaders—we show feasibility even under conditions where it is impossible with a single leader.

如前所述，这里的直觉是：我们可以让多个领导者相互竞争，而不必设计一个自身必须与单个领导者竞争的机制。

> As alluded to earlier, the intuition here is that we can make multiple leaders compete with each other instead of needing to design a mechanism that itself has to compete with a single leader.

### 3.1 模型预备知识

> 3.1 Model Preliminaries

效用来源。我们认为，将领导者因其行动 a 而获得的不同效用来源加以区分是有用的。

> Sources of utility. We find it useful to separate the different sources of utility received by the leader as a result of its action a.

非正式地，我们将总效用 Uleader 建模为如下求和

> Informally, we model the total utility Uleader as the sum

$$U ^{\text{leader}} ( a ) = T ( a ) + M ( a ) + R$$

各分量如下：

> where the components are as follows:

- 可观测的外生效用 T(a)。其经典例子是交易费。一般而言，T(a) 刻画由系统外部因素（即外生）产生、但仍可在系统内观测到（例如作为区块描述的一部分）的任何效用。

> Observable exogenous utility T(a). The canonical example of this is transaction fees. In general, T(a) models any utility arising from factors outside the system (i.e., exogenous) that are still observable within the system (e.g., as part of the block description).

函数 T 将由自然选择。

> The function T will be chosen by nature.

- 未知的外生效用 M(a)。M 刻画来自系统内未知的外生来源的效用。典型例子是矿工/最大可提取价值（MEV）[7, 12]、侧支付，或其他可能不出现在区块本身中的外部因素。M 同样由自然选择。在本文中，讨论效用 M 时我们常以 MEV 作为替身。

> Unknown exogenous utility M(a). M captures utility from exogenous sources that are unknown within the system. Typical examples of this are miner/maximal extractable value (MEV) [7, 12], side payments, or other external factors that may not appear within the block itself. M is also chosen by nature. In this paper, we often use MEV as a proxy when discussing the utility M.

- 内生奖励机制 R。函数 R(·) 刻画系统为出块而给予的奖励，是领导者效用中唯一可由机制设计者设定的组成部分。关于 R 如何选取以及可依赖哪些因素，更多细节在本小节后文给出。T 与 M 的分布。我们分别用 T 与 M 表示函数 T 与 M 所抽取自的分布。

> Endogenous reward mechanism R. The function R(·) models the reward given by the system for producing a block and is the only component of the leader’s utility that can be set by the mechanism designer. More details on how R can be chosen and what it can depend on are given later in this subsection. Distributions for T and M. We denote the distributions from which the functions T and M are sampled, by T and M respectively.

我们进一步使用记号 T := (𝑡0,𝑡1) ∼T，其中 𝑡0 = T(early)，𝑡1 = T(late)；对 M 类似地用 (𝑚0,𝑚1) 表示 M := (M(early), M(late))。eT 与 eM 分别表示它们的期望值。为刻画「推迟提出在孤立情形下会带来更多费用与 MEV」这一直觉，我们建模 𝑡1 ≥𝑡0 且 𝑚1 ≥𝑚0。形式上，令 G+ 为满足 0 ≤𝑥0 ≤𝑥1¹ 的元组 (𝑥0,𝑥1) ∈R2 的集合。那么，T 与 M 可定义为 G+ 上的分布。一个重要之处在于：一般而言，这些分布对机制设计者或领导者都是未知的。这反映了通常的民间理解——对 MEV 精确分布建模既困难又易变。相反，展望后文，对于

> We further use the notation T := (𝑡0,𝑡1) ∼T where 𝑡0 = T(early) and 𝑡1 = T(late); we use (𝑚0,𝑚1) similarly as the notation for M := (M(early), M(late)). eT and eM denote their respective expected values. To capture the intuition that proposing late will result in more fees and MEV in isolation, we model 𝑡1 ≥𝑡0 and 𝑚1 ≥𝑚0. Formally, let G+ be the set of tuples (𝑥0,𝑥1) ∈R2 with 0 ≤𝑥0 ≤𝑥11. Then, T and M can be defined as distributions over G+. An important point is that in general, these distributions will not be known to the mechanism designer or the leader. This captures the typical folklore understanding that modeling the exact distribution of MEV is both challenging and fickle. Instead, looking ahead, for
在我们的模型中，我们将把设置 Γ 定义为一组可能的“世界”（例如元组 (T, M) 的集合），这些世界将为所有参与方所知。自然

> our model, we will define a setting Γ as a set of possible “worlds”(e.g., set of tuples (T, M)) that will be known to all parties. Nature
将在这些世界中选择任意一个。

> will choose any world among these.

> 1为了防止出现领导者对延迟提议没有额外效用、从而只能被弱激励去提前提议的退化情形，我们将只考虑满足 (𝑡0,𝑚0) ≠(𝑡1,𝑚1) 的元组。
>
> *1To prevent the degenerate case where the leader has no additional utility for proposing late, and therefore can only be weakly incentivized to propose early, we will only consider tuples (𝑡0,𝑚0) ≠(𝑡1,𝑚1).*

领导者行动的可检测性。我们建模这种可能性：机制能够检测领导者是提前还是推迟行动，并据此执行 R。我们称这类情形为可检测设定，其中领导者的行动 a 可被完全检测——此时 R 允许依赖 a。另一方面，在不可检测设定中，R 不会获得关于 a 的任何信息。

> Detectability of the leader’s action. We model the possibility that the mechanism can detect whether the leader played early or late and execute R accordingly. We call these detectable settings, where the leader’s action a can be fully detected—here, R is allowed to depend on a. On the other hand, for undetectable settings, R will get no information about a.

为简便起见，我们这里只考虑这两种类型，并留待

> For simplicity, we only consider these two types here and leave

后续再讨论协议内检测究竟如何发生。后文，

> open exactly how detection takes place within the protocol. Later,

在第 4 节中，针对我们的一般模型，我们将考虑多种

> in Section 4, for our general model, we will consider a variety of

部分的不可检测性概念，并进一步讨论检测

> partial notions of detectability and further discuss how detection

在实践中可以如何基于网络延迟等因素来完成。

> can be done in practice based on factors such as network delays.

场景。形式上，我们将场景 Γ 定义为 (D, d)，其中 D 是一组分布元组 (T, M) 的集合，而 d ∈{detectable, undetectable}。

> Setting. Formally, we define a setting Γ as (D, d) where D is a set of tuples of distributions (T, M) and d ∈{detectable, undetectable}.

本质上，Γ 定义了效用可能来自哪些分布，

> In essence, Γ defines what distributions the utility could come from,

以及领导者的行动是否可被检测。直观地说，每个 𝑤= (T, M, d) 都表示一个「可能世界」。我们常从元组中省略 d，因为它在 Γ 的所有世界中都相同。

> as well as whether the leader’s action can be detected. Intuitively, each 𝑤= (T, M, d) denotes a “possible world.” We often drop d from the tuple since it is the same for all worlds in Γ.

场景 Γ 将提供给机制设计者，

> The setting Γ will be provided to the mechanism designer and

领导者，而自然将选择一个与 Γ 一致的可能世界。由于设计者并不知道确切的效用分布，给定 Γ 后，其任务将是设定一个奖励函数 R，激励在所有与 Γ 一致的世界中都尽早提议。

> the leader, and nature will choose one possible world that is consistent with Γ. Since the designer does not know the exact utility distributions, given Γ, its task will be to set a reward function R that incentivizes early proposal for all worlds consistent with Γ.

奖励函数参数。一般来说，我们允许 R 只依赖于系统中可观测的参数——即 R 可以以可观测的外生效用 𝑡=T(a) 的实现值作为输入。为简化形式化表述，我们允许设计者提供两个函数 Rearly(𝑡) 和 Rlate(𝑡)。它们仅在

> Reward function parameters. In general, we allow R to depend only on parameters observable in the system—i.e., R can take as input the realized value of the observable exogenous utility 𝑡=T(a). To simplify the formalism, we allow the designer to provide two functions Rearly(𝑡) and Rlate(𝑡). These can be distinct only in
可检测场景中才能不同；对于不可检测场景，二者必须相同，因为 R 无法观测行动 a。我们允许 R 为负值，但受预算约束。这

> detectable settings; for undetectable settings, they must be the same since R cannot observe the action a. We permit R to be negative subject to budget constraints. This
可以建模机制向领导者收取押金，而

> can model the mechanism holding a deposit from the leader, which

该押金可能被罚没。我们在第 3.2 节提供更多细节。

> could be slashed. We provide more details in Section 3.2.

注 3.1（二选一模型作为实践的代理）。此外，

> Remark 3.1 (Two-choice model as a proxy for practice). In addition

除了二选一模型捕捉了我们一般模型结果的定性性质之外，

> to the two-choice model capturing the qualitative nature of our

一般模型结果之外，它本身也许足以刻画某些

> general model results, it may itself be sufficient to capture some

实际场景。例如，我们可能只关心防止

> practical settings. For example, we might only care about preventing

领导者以影响例如

> the leader from delaying by too much in a way that affects e.g.,

协议稳定性或活性。此外，在实践中，通常很容易区分「小」延迟（即早行动）与「大」延迟（即晚行动）。我们的二选一模型很好地刻画了这一应用。

> protocol stability or liveness. Further, in practice, it is often easy to distinguish “small” delays (i.e., playing early) from “large” ones (i.e., playing late). Our two-choice model captures this application well.

区分「小」延迟（即早行动）与「大」延迟（即晚行动）。我们的二选一模型很好地刻画了这一应用。我们在第 4.2 节展开这一「阈值检测」场景。

> We expand on this “threshold detection” setting in Section 4.2.

### 3.2 博弈的形式化描述

> 3.2 Formal Game Description

现在我们可以描述我们的博弈了，其过程如下：首先，自然向机制设计者和领导者提供设定 Γ，并选择任意与 Γ 一致的 (T, M)。接下来，在给定 Γ 但未给定 (T, M) 的情况下，设计者选择内生奖励 R = (Rearly, Rlate)。如果 Γ 不可检测，则必须满足 Rearly = Rlate。

> We are now ready to describe our game, which proceeds as follows: First, nature provides the setting Γ to the mechanism designer and the leader and chooses any (T, M) consistent with Γ. Next, givenΓ but not (T, M), the designer chooses the endogenous reward R = (Rearly, Rlate). If Γ is undetectable, then Rearly = Rlate must hold.

接着，给定 Γ 和 R，领导者选择其行动 a ∈ {early, late}。

> Now, given Γ and R, the leader chooses its action a ∈{early, late}.

最后，外生效用 T = (𝑡0,𝑡1) 与 M = (𝑚0,𝑚1) 分别从 T 和 M 中采样，领导者获得效用

> Finally, the exogenous utilities T = (𝑡0,𝑡1) and M = (𝑚0,𝑚1) are sampled from T and M respectively, and the leader receives utility

( 𝑡0 + 𝑚0 + Rearly(𝑡0) if a = early

$$U ^{\text{leader}} _{( T , M )} ( a ) =$$

$$𝑡 _{1} + 𝑚 _{1} + R _{\text{late}} ( 𝑡 _{1} ) \text{if} a = \text{late}$$

反过来，在给定世界 𝑤=(T, M) 中，行动 a 的期望效用可以表示为

> In turn, the expected utility for an action a in a given world 𝑤=(T, M) can be given by

EUleader (a) = ET∼T; M∼M h Uleader (T,M) (a) i

.

响应式奖励。我们现在把响应式奖励 R 定义为激励领导者提前提议的奖励。我们考虑两种

> Responsive reward. We now define a responsive reward R as one that incentivizes the leader to propose early. We consider two

变体——一种是考虑期望效用的标准概念，另一种是逐点或始终响应式的版本，后者需要在支撑集中的所有 (T, M) 上都成立。

> variations—a standard notion that considers the expected utility, and a point-wise or always responsive version that needs to hold over all (T, M) in the support.

定义 3.2（响应式 R）。若对与 Γ 一致的所有 𝑤= (T, M) 都有下式成立，则称奖励函数 R 关于设定 Γ 是响应式的：

> Definition 3.2 (Responsive R). A reward function R is responsive w.r.t. setting Γ if for all 𝑤= (T, M) consistent with Γ, it holds that:

- EUleader (early) > 0;

- EUleader（早）> EUleader（晚）。

> EUleader (early) > EUleader (late).

第一个条件确保领导者愿意提议区块而不是保持沉默。第二个条件激励其提前提议而非延迟提议。

> The first condition ensures that the leader wants to propose a block instead of staying silent. The second condition incentivizes early proposal over late proposal.

我们还考虑一个更强的概念——始终或逐点响应性，即这些条件需要对外生效用的所有实现都成立。具体而言，若对所有世界 (T, M) 以及支撑集中的所有 (T, M) 都有 (i) Uleader (T,M) (early) > 0；且 (ii) Uleader (T,M) (early) > Uleader (T,M) (late)，则 R 是始终响应式的。只要可能，我们会在结果中尽力实现这一点。

> We also consider a stronger notion—always or point-wise responsiveness where the conditions need to hold for all realizations of exogenous utility. Concretely, R is always responsive if for all worlds (T, M) and all (T, M) in the support, it holds that(i) Uleader (T,M) (early) > 0; and (ii) Uleader (T,M) (early) > Uleader (T,M) (late). Whenever possible, we will try to achieve this within our results.

当领导者可能比机制掌握更多关于世界的信息时，始终响应式的 R 尤其有用。

> An always responsive R is particularly useful when the leader

例如，这样的 R 会激励提前提议，即使领导者知道确切的外生实现 (T, M)，而

> For example, such an R incentivizes early proposal even when the leader knows the exact exogenous realization (T, M) but the

机制却不知道。

> mechanism does not.

预算。注意给奖励 R 加上一个常数 𝑐 不会

> Budget. Notice that adding a constant 𝑐to a reward R will not

影响响应性。因此，用预算来比较不同的响应式 R 是有用的。直观上，R 的预算记作 budget(R)，是机制

> affect responsiveness. It is therefore useful to compare different responsive R’s in terms of their budget. Intuitively, the budget of R, denoted by budget(R), is the maximum amount the mechanism

需要自掏腰包支付的最高金额。当 R 为负时，等价的看法是把它视为领导者持有、可按需罚没的“质押”2。一个简单的上界是 budget(R) ≤ 𝑟neg + 𝑟pos，其中 𝑟neg 是最负的取值，𝑟pos 是

> will need to pay out of pocket. An equivalent way to think about this when R is negative is as the “stake” held from the leader which could be slashed as needed2. An easy bound is budget(R) ≤ 𝑟neg + 𝑟pos where 𝑟neg is the most negative value and 𝑟pos is the largest positive value of R. Note
不过，实际所需预算可能更低，因为任何负 R 的一部分可以从其他效用部分中扣除——例如，若 R(𝑡) = −𝑡，这可以说并不消耗任何

> however that the real budget required may be lower since a portion of any negative R could be taken from the other utility parts—as an example, if R(𝑡) = −𝑡, this arguably does not consume any
“预算”，因为它只扣除例如已经收到的

> “budget” since it only deducts e.g., the observable fees that are

可观测费用。注意，预算的紧致上界将取决于设置 Γ。将其形式化的一种方法是对 R 进行“平移”

> already received. Observe that a tight bound on the budget will depend on the setting Γ. One way to formalize this is to “shift” R

即加上最小的常数，使得所得效用始终非负。于是，R 的预算将是最大

> by adding the smallest constant such that the resultant utility is always non-negative. Then, the budget of R will be the maximum

发放的奖励。我们在下文形式化这一直觉：

> reward given out. We formalize this intuition below:

> 2在实践中，对于重复博弈，持有单一押注来威慑
>
> *2For repeated games in practice, it is easier to hold a single stake to deter against*

> 不诚实行为，比每轮奖励诚实行为更容易。
>
> *dishonest behavior than to reward honest behavior every round.*

定义 3.3（预算）。设 c≥0 为最小值，使得由 R*_a(t)=R_a(t)+c 定义的 R* 对所有 a、w 都满足 EUleader_w(a) ≥ 0。

> Definition 3.3 (Budget). Let 𝑐≥0 be the minimum value such that R∗defined by R∗ a(𝑡) = Ra(𝑡) + 𝑐results in EUleader (a) ≥0 for

于是 budget(R) = sup_{a,t} R*_a(t)。

> budget(R) = sup_{a,t} R*_a(t).

在考虑始终响应性时，上述条件需要对所有实现都成立，即 Uleader(T,M)(a) ≥ 0 对所有 (T, M) 成立。

> When considering always responsiveness, the above needs to hold for all realizations, i.e., Uleader (T,M) (a) ≥0 for all (T, M).

当设置 Γ 对 T 没有任何约束时（特别地，它允许在某些世界中交易费用为零），budget(R)

> When the setting Γ does not constrain T in any way (in particular, it allows transaction fees to be zero in some world), budget(R)

恰好等于先前的简单上界。

> is exactly equal to the previous easy bound.

### 3.3 单领导者的可行性结果

> 3.3 Feasibility Results for a Single Leader

可检测设置。对于我们的第一个结果，我们考察这样的设置：

> Detectable settings. For our first result, we look at settings where

领导者的行为可以被检测到。我们在此证明可行性，但仅当 M(late) − M(early) 存在已知上界时。

> the leader’s action can be detected. We show feasibility here but only when there is a known upper bound on M(late) −M(early).

其中的直觉很简单——如果领导者通过晚提议获得任意大的未知 MEV，那么不存在有限的惩罚

> The intuition for this is simple—if the leader receives arbitrarily large unknown MEV from proposing late, there is no finite penalty

能够施加给领导者以阻止其晚提议。

> that the mechanism can apply to prevent the leader from doing so.

具体而言，给定一个设定 Γ，定义 𝑚+ Γ 为在所有与 Γ 一致的 (T, M) 以及 M 支撑集中的所有 M 上，M(late) − M(early) 的上确界。给定有限的 𝑚+ Γ，实现始终响应式的 R 的思路是对晚提议施加沉重的惩罚，该惩罚

> Concretely, given a setting Γ, define 𝑚+ Γ to be the supremum of M(late) −M(early) over all (T, M) consistent with Γ and all M in the support of M. Given a finite 𝑚+ Γ, the idea to achieving an always responsive R is to set a heavy penalty for late proposal that
大于所收到的任何额外 MEV。具体而言，对任意小的 𝜖 > 0，我们可以设置 Rearly(𝑡) = −𝑡+ 𝜖 和 Rlate(𝑡) = −𝑡−𝑚+ Γ。不难看出，对于这样的 R，由于 Rlate 中的高额惩罚，领导者选择晚提议总是处境更糟。注意，对 T 不需要任何限制，因为它的实现是可观测的。

> is larger than any additional MEV received. Concretely, we can set Rearly(𝑡) = −𝑡+ 𝜖and Rlate(𝑡) = −𝑡−𝑚+ Γ for any small 𝜖> 0. It is not hard to see that for such an R, due to the high penalty in Rlate, a leader will always be worse off choosing late. Note that there is no restriction needed on T since its realization is observable.

下面的定理 3.4 刻画了所有

> Theorem 3.4 below characterizes all reward functions that are

在可检测设定中始终响应式的奖励函数。此外，它表明这样的 R 的最小预算为 𝑚+ Γ。定理 3.4。考虑一个具有有限 𝑚+ Γ 的可检测设定 Γ。那么，R = (Rearly, Rlate) 始终响应式当且仅当以下条件成立：

> always responsive in the detectable setting. Further, it shows that the minimal budget of such an R is 𝑚+ Γ. Theorem 3.4. Consider a detectable setting Γ with finite𝑚+ Γ. Then, R = (Rearly, Rlate) is always responsive iff. the following hold:

- 对所有 𝑡，Rearly(𝑡) > −𝑡；

> Rearly(𝑡) > −𝑡 for all 𝑡;
> Rlate(𝑡) < inf𝑥≤𝑡(Rearly(𝑥) + 𝑥) −𝑡−𝑚+ for all 𝑡.

在所有这样的响应式 R 上，所需预算的下确界为 𝑚+ Γ。作为推论，如果 𝑚+ Γ 是无穷的（即晚提议带来的 MEV 无界），那么没有任何 R 能够始终响应式。

> Over all such responsive R, the infimum of the required budget is𝑚+ Γ. As a corollary, if 𝑚+ Γ is infinite (i.e., MEV from proposing late is unbounded), no R can be always responsive.

（budget(R) 的）完整证明推迟到附录 A.1。一个类似的结果

> The full proof is deferred to Appendix A.1. An analogous result

关于预算的类似结果对标准响应性（基于期望效用）同样成立。特别地，这里所需的最小预算为 e 𝑚+ Γ，即 eM(late)−eM(early) 的期望差在 Γ 上的上确界。

> on the budget also holds for standard responsiveness (over expected utility). In particular, the minimum budget required here is e 𝑚+ Γ, i.e., the supremum over Γ of the expected difference eM(late)−eM(early).

不可检测的设定。毫不意外，在领导者的行为

> Undetectable settings. Unsurprisingly, incentivizing early proposal is a lot more challenging in settings where the leader’s action

完全无法被检测的设定中，激励早提议要困难得多。尽管如此，在不存在任何未知效用的世界（即 M(a) = 0）中，我们构造了响应式 R（定理 A.1

> cannot be detected at all. Still, in a world without any unknown utility (i.e., M(a) = 0), we construct responsive R (Theorem A.1
见附录 A.1）。这里的直觉是，已知效用本身可以作为早/晚检测的代理——更大的 𝑡 = T(a) 表示选择晚提议的可能性更高。反过来，通过确保 R 随 𝑡 递减，我们就能激励早提议。

> in Appendix A.1). The intuition here is that the known utility itself can be used as a proxy for early/late detection—a larger 𝑡= T(a) signals a higher likelihood that late was chosen. In turn, we will be able to incentivize early proposal by ensuring that R decreases in 𝑡.

当不存在 MEV 时，对 R 的预算要求可以任意小——具体而言，对任意 𝜖 > 0，存在可行的 R 使 budget(R) = 𝜖。另一方面，在存在任何 MEV（即 M ≠ 0）时，

> When there is no MEV, the budget requirement on R can be arbitrarily small—concretely, for any 𝜖> 0, there exists a feasible R with budget(R) = 𝜖. On the other hand, in the presence of any MEV (i.e., M ≠0),
我们在下文定理 3.5 中表明，激励提前提议是不可能的。值得注意的是，即使在给定所有分布上界的情况下，这一结论依然成立。我们使用记号 M < 𝜖 表示对其支撑集中的任意 (𝑚0,𝑚1) 都有 𝑚0,𝑚1 < 𝜖。T < 𝜖 的定义类似。

> we show in Theorem 3.5 below that it is impossible to incentivize proposing early. Notably, this holds even given upper-bounds on all distributions. We use the notation M < 𝜖to denote that 𝑚0,𝑚1 < 𝜖for any (𝑚0,𝑚1) in its support. T < 𝜖is defined similarly.

定理 3.5。给定任意 𝜖 > 0，存在一个不可检测设定 Γ，其中所有与之一致的 (T, M) 都满足 T < 𝜖 且 M < 𝜖，并且关于 Γ 不存在响应式奖励（即使在期望意义上）。

> Theorem 3.5. Given any𝜖> 0, there exists an undetectable settingΓ where every (T, M) consistent with it satisfies T < 𝜖and M < 𝜖and there is no responsive reward (even in expectation) w.r.t. Γ.

证明。我们定义不可检测设定 Γ，其直观上

> Proof. We define the undetectable setting Γ that intuitively

包含所有点质量分布小于 𝜖 的世界，如下

> contains all worlds with point-mass distributions less than 𝜖as

所述：首先，考虑任意 T = (𝑡0, 𝑡1) 和 M = (𝑚0, 𝑚1)，满足

> follows: First, consider any T = (𝑡0,𝑡1) and M = (𝑚0,𝑚1) with

0 < 𝑡0 < 𝑡1 < 𝜖 且 0 < 𝑚0 < 𝑚1 < 𝜖。接下来，定义世界 𝑤(T,M)，其中分布 T 与 M 是位于 (T, M) 处的点分布。设定 Γ 包含所有这样的世界 𝑤(T,M)。其设想

> 0 < 𝑡0 < 𝑡1 < 𝜖and 0 < 𝑚0 < 𝑚1 < 𝜖. Next, define the world𝑤(T,M) in which the distributions T and M are point distributions at (T, M). The setting Γ contains all such worlds 𝑤(T,M). The vision
这样考虑逐点分布的目的，是把问题化归为证明不存在始终响应式的 R。

> for considering such point-wise distributions is to effectively reduce

多个领导者的优势。

> the problem to showing that there is no always responsive R.

现在，为了导出矛盾，假设存在某个 R 关于

> Suppose now for contradiction that some R is responsive w.r.t.

Γ 是响应式的。由于这些分布都是点质量（点分布），对任意 𝑤(T,M) ∈ Γ 以及任意行动 a，我们有

> Γ. Since the distributions are point masses, for any 𝑤(T,M) ∈Γ, and action a, we have

$$\text{EU} ^{\text{leader}} _{𝑤} ( a ) = U ^{\text{leader}} _{( T , M )} ( a ) .$$

因此，响应性条件化归为如下的逐点

> The responsiveness condition therefore collapses to the point-wise

如下条件：

> condition below:

$$𝑡 _{0} + 𝑚 _{0} + R ( 𝑡 _{0} ) > 𝑡 _{1} + 𝑚 _{1} + R ( 𝑡 _{1} ) .$$

现在定义 𝑔(𝑡) = R(𝑡) + 𝑡，并把上述不等式改写为

> Now, define 𝑔(𝑡) = R(𝑡) + 𝑡and rewrite the above inequality as

$$𝑔 ( 𝑡 _{0} ) > ( 𝑚 _{1} - 𝑚 _{0} ) + 𝑔 ( 𝑡 _{1} ) .$$

注意，这对所有世界（即所有 (𝑡0, 𝑡1, 𝑚0, 𝑚1)）都必须成立。

> Note that this needs to hold for all worlds i.e., all (𝑡0,𝑡1,𝑚0,𝑚1).

此外，容易看出 𝑔 必须严格递减，因为

> Further, it is easy to see that 𝑔must be strictly decreasing since the

该不等式需要对任意小的 (𝑚1 − 𝑚0) 都成立。这样的 𝑔

> inequality needs to hold for arbitrarily small (𝑚1 −𝑚0). Such a 𝑔

只能在可数多个点上不连续。现在，任取 𝑔 连续的点 𝑡′0 < 𝜖/2。这意味着我们可以找到小于 𝜖/2 的正数 𝜏、𝜈，使得

> can be discontinuous only at countably many points. Now, choose arbitrary 𝑡′ 0 < 𝜖/2 where 𝑔is continuous. This means that we can find positive 𝜏,𝜈smaller than 𝜖/2 such that

$$𝑔 ( 𝑡 _{0} ^{′} ) - 𝑔 ( 𝑡 _{0} ^{′} + 𝜏 ) < 𝜈.$$

现在令 𝑡′1 = 𝑡′0 + 𝜏，并任取满足 𝜈 < 𝑚′1 − 𝑚′0 < 𝜖 的 (𝑚′0, 𝑚′1)。

> Now, set 𝑡′ 1 = 𝑡′ 0 + 𝜏, and any (𝑚′ 0,𝑚′ 1) with 𝜈< 𝑚′ 1 −𝑚′ 0 < 𝜖.

考虑 T′ = (𝑡′0, 𝑡′1) 与 M′ = (𝑚′0, 𝑚′1)。注意到 Uleader_{(T′,M′)}(late) − Uleader_{(T′,M′)}(early) = 𝑚′1 + 𝑔(𝑡′0 + 𝜏) − 𝑚′0 − 𝑔(𝑡′0)

> Consider T′ = (𝑡′ 0,𝑡′ 1) and M′ = (𝑚′ 0,𝑚′ 1). Observe that, Uleader (T′,M′) (late) −Uleader (T′,M′) (early) = 𝑚′ 1 + 𝑔(𝑡′ 0 + 𝜏) −𝑚′ 0 −𝑔(𝑡′ 0)

= (𝑚′ 1 −𝑚′ 0) + (𝑔(𝑡′ 0 + 𝜏) −𝑔(𝑡′ 0))> 𝜈−𝜈= 0.

换言之，R 在世界𝑤(T′,M′) 中并不能激励提前行动，这与 R 具有响应性的假设相矛盾。□

> In other words, R does not incentivize playing early in the world𝑤(T′,M′) which contradicts the assumption that R is responsive. □

费用销毁。从上述结果可以观察到，任何具有响应性的 R（在可检测与不可检测两种设定下）都包含一个 −𝑡

> Fee burning. From the results above, observe that any responsive R (in both the detectable and undetectable settings) includes a −𝑡

项。因此，作为推论不难看出，具有最小预算的响应式 R 本质上会“销毁”所有可观测的

> term. Consequently, as a corollary, it is not hard to see that a responsive R with minimum budget essentially “burns” all observable

效用（例如交易费用）。这或许并不令人意外，

> utility (e.g., transaction fees). This is perhaps not surprising and

而这实际上正是同一个 R 能够在不对分布 T 施加任何限制（包括 T 无界的情形）下依然有效的核心原因。

> is in fact a core reason why the same R can work without any restriction on the distribution T (including when it is unbounded).

### 3.4 利用多个领导者

> 3.4 Leveraging Multiple Leaders

到目前为止，从某种意义上说，我们的目标一直是设计一种机制来

> So far, in a sense, our goal has been to design a mechanism to

“监管”领导者延迟其区块的行为。显而易见，

> “police” the leader’s behavior of delaying its block. As is evident,

这需要关于外生领导者效用的非平凡知识，以及

> this requires non-trivial knowledge of exogenous leader utility, and

检测领导者行为的能力。

> the ability to detect the leader’s action.

一个有力的洞见是，在多领导者协议中，我们可以有效地让领导者们为各自的奖励而相互竞争。举例来说，仅奖励最先收到的提议会激励领导者不延迟其提议——否则，他们就有输给其他领导者的风险。在本节中，我们为多领导者场景设计响应式奖励，即使在单领导者情形下不可行的情况中也是如此。作为额外的好处，我们展示了使用多个领导者的其他显著优势——在机制简洁性、预算需求和鲁棒性方面。多领导者预备知识。由于即使在单领导者情况下，可探测设置中的提前提议也可以被激励，因此这里我们将聚焦于不可探测设置，以展示使用多个领导者的优势。首先，我们观察到共识协议可能以多种方式使用多个领导者。例如，每个领导者可以提议自己的区块，而其中只有一个被选中。

> A powerful insight is that in multi-leader protocols, we can effectively make the leaders compete with each other for their reward. As an illustration, rewarding only the first received proposal incentivizes the leaders to not delay their proposal—otherwise, they risk losing to other leaders. In this section, we design responsive rewards for multi-leader settings, even in cases that are infeasible with a single leader. As an added benefit, we show significant other advantages of using multiple leaders—on simplicity of the mechanism, budget requirements, and robustness. Multiple leader preliminaries. Since early proposal can be incentivized in detectable settings even with a single leader, here we will focus on undetectable settings to demonstrate the advantage of using multiple leaders. First, we observe that there are several ways that consensus protocols may use multiple leaders. As one example, each leader may propose its own block with only one of them being selected.

另一种可能是，多个领导者都提出提案，但最终区块由所有提议者共同决定（例如作为所有交易的并集）。就本节而言，我们将聚焦于只完整选中一个区块提案的协议。在第 5 节的一般多领导者模型中，我们会讨论其他方式。

> Another possibility is that multiple leaders propose but the final block is jointly decided by all proposers (e.g., as the union of all transactions). For the purpose of this section, we will focus on protocols where one block proposal is fully selected. In our general multi-leader model in Section 5, we discuss other approaches.

多领导者模型。我们的模型将 3.2 节的基本模型扩展为支持多个领导者；这里我们只详述其中的改动。

> Multi-leader model. Our model extends the basic one from Section 3.2 to support multiple leaders; we only detail the changes here.

首先，我们建模 𝐾 个相互竞争的领导者，每个领导者都将提出一个区块。

> First, we model 𝐾competing leaders that will each propose a block.

动作与策略。令 a𝑖∈{early, late} 表示第 𝑖 个领导者采取的动作；用 ®a = (a1, . . . , a𝐾) 表示组合动作向量。我们也允许领导者在两种选择之间随机化。特别地，定义策略 s = s(𝜙) 为元组 (𝜙, 1 −𝜙)，其中以概率 𝜙 采取 a = early，以概率 1 −𝜙 采取 a = late。我们用 s𝑖 表示领导者 𝑖 的策略，用 ®s = (s1, . . . , s𝐾) 表示组合策略剖面。s(a) 表示（单个领导者）采取 a 的纯策略，®s(a) 表示所有领导者都采取 a 的相应纯策略剖面。被选中的概率。给定动作向量 ®a，我们用 𝑝𝑖(®a) 表示 𝑖 的提案被选中（例如成为第一个获得足够票数的提案）的概率。注意 𝑝𝑖 可能取决于所选共识协议特有的因素以及网络时延。不失一般性，我们有 Í 𝑖𝑝𝑖(®a) = 1。对于我们的多领导者设定，我们将 Γ 扩展为同时包含 ®𝑝= (𝑝1, . . . , 𝑝𝐾)。

> Actions and strategies. Let a𝑖∈{early, late} denote the action taken by the 𝑖-th leader; denote the combined action vector by®a = (a1, . . . , a𝐾). We also allow leaders to randomize between the two choices. In particular, define a strategy s = s(𝜙) as a tuple(𝜙, 1 −𝜙) where a = early is played with probability 𝜙and a = late is played with probability 1 −𝜙. We use s𝑖to denote leader 𝑖’s strategy and ®s = (s1, . . . , s𝐾) to denote the combined strategy profile. s(a) denotes the pure strategy of (a single leader) playing a and ®s(a) denotes the corresponding pure strategy profile where all leaders play a. Probability of selection. Given an action vector ®a, we use 𝑝𝑖(®a) to denote the probability that 𝑖’s proposal is selected (e.g., by being the first proposal to receive enough votes). Note that 𝑝𝑖may depend on factors specific to the chosen consensus protocol as well as network latencies. Without loss of generality, we have Í 𝑖𝑝𝑖(®a) = 1. For our multi-leader setting, we expand Γ to also include ®𝑝= (𝑝1, . . . , 𝑝𝐾).

响应式奖励。R 现在表示给予其提案被选中的领导者的奖励；其他领导者不获得任何效用。

> Responsive reward. R now represents the reward given to the leader whose proposal is selected; other leaders receive no utility.

在多领导者场景中，响应式 R 的目标是激励所有领导者尽早出块，即定义 3.2 中的条件需要对所有领导者分别成立。刻画这一目标的一种更优雅方式是通过标准的博弈论均衡概念。具体而言，一个最低要求是纯策略 s(early) 构成纳什均衡——即没有领导者有动机单独偏离该状态。更强的目标是让提前提议成为占优策略——也就是说，无论他人怎么做，领导者 𝑖 采取 a𝑖 = early 总是最优的。展望后文，我们在定理 3.7 中的结果将给出一个奖励 R，使得提前提议成为占优策略。

> The goal of a responsive R in the multi-leader setting is to incentivize all leaders to play early, i.e., the conditions in Definition 3.2 need to hold individually for all leaders. A nicer way to capture this goal is through standard gametheoretic equilibrium notions. Concretely, a minimal requirement will be for the pure strategy s(early) to be a Nash equilibrium—i.e., no leader is incentivized to individually deviate from this state. A stronger goal is for early proposal to be the dominant strategy—that is, regardless of what others do, it is always best for a leader 𝑖to play a𝑖= early. Looking ahead, our result in Theorem 3.7 will show a reward R that makes early proposal the dominant strategy.

领导者竞争。为了初步展示何种结果

> Leader competition. To provide a flavor of what kind of results

我们可以预期，通过领导者之间的竞争，我们定义一个简单的

> we can expect through leader competition, we define a simple

竞争性设定，如下所示，置于我们的二选一模型之内。

> competitive setting below within our two-choice model.

定义 3.6（简单竞争性设定）。如果下列条件成立，我们称多领导者设定 Γ 是（简单）竞争性的：

> Definition 3.6 (Simple Competitive Setting). We say that a multileader setting Γ is (simple) competitive if the following holds:

- 若 a𝑖 = late 且存在 𝑗 使 a𝑗 = early，则 𝑝𝑖(®a) = 0。

> 𝑝𝑖(®a) = 0 if a𝑖= late and ∃𝑗with a𝑗= early.
> 𝑝𝑖(®a) = 1/𝐸if a𝑖= early and {𝑗| a𝑗= early} = 𝐸.
> 𝑝𝑗(®a) = 1/𝐾if a𝑗= late for all 𝑗∈{1, . . . , 𝐾}.

在简单的竞争场景中，选择晚出块的领导者永远不会被优先选中，胜过一个选择早出块的领导者。选择早出块的领导者会以相同概率被选中。实际上，这

> In the simple competitive setting, a leader who plays late will never be chosen ahead of another leader playing early. Leaders playing early will be chosen with equal probability. In effect, this
刻画了领导者竞争「争当第一」的最简单图景。

> captures the simplest framing of leader competing to be “first.”

我们将在第 5 节的一般多领导者模型中

> We will define a broader notion of leader competition within

定义更宽泛的领导者竞争概念。不过我们强调，

> our general multi-leader model in Section 5. Still, we emphasize

上述简单竞争场景中的洞见会延续

> that the insights from the above simple competitive setting carry

到更一般的场景，并且已经展示了多领导者方法的有效性。

> over to more general settings and already illustrate the potency of

多领导者方法的效力。

> a multi-leader approach.

还要注意，竞争场景仍然可以是不可检测的——

> Also note that a competitive setting can still be undetectable—the

机制并不知道领导者（包括胜出者）选择了什么行动。它只知道谁的提案

> mechanism has no information about what actions were chosen by the leaders including the winner. It only learns whose proposal was

被共识协议选中。注意，即使 𝑖 被选中，也并不能保证 𝑖 是早出块的——也可能是因为所有领导者都晚出块。下文定理 3.7 表明，只要 M(late) 与 M(early) 之间的比值不太大，就存在一个奖励 R 使早出块成为占优策略。此外，我们实际上发现了一个尖锐的相变——存在一个阈值，低于该阈值时，我们能够实现激励早出块的最佳博弈论概念；而高于该阈值时，早出块可以说比晚出块更糟。

> picked as a result of the consensus protocol. Note that even if 𝑖was chosen, this does not guarantee that 𝑖played early—it could have been because all leaders played late. Theorem 3.7 below shows that as long as the ratio between M(late) and M(early) is not too large, there exists a reward R that makes early the dominant strategy. In addition, we essentially find a sharp phase transition—there is a threshold below which, we achieve the best-possible game-theoretic notion for incentivizing early, and above which, playing early is arguably worse than playing late.

随后，第 3.4.1 节将讨论该

> Following that, Section 3.4.1 provides a discussion on how the

结果如何体现多领导者协议设计的优势。

> result illustrates advantages of multi-leader protocol designs.

定理 3.7。考虑一个不可检测的简单竞争场景 Γ，其中有 𝐾≥2 个领导者。定义 eMΓ 为在所有 Γ 中的世界上，晚提议的 MEV 与早提议的 MEV 之比的最大值。即，

> Theorem 3.7. Consider an undetectable and simple competitive Γwith 𝐾≥2 leaders. Define eMΓ as the maximum ratio of the MEV for proposing late to the MEV for early over all worlds in Γ. That is,

EM∈M [M(late)] eMΓ = sup EM∈M [M(early)] . M∈Γ

存在一个奖励函数 R，满足 budget(R) = 0，使得：

> There exists a reward function R with budget(R) = 0 such that:

- 若 eMΓ < 𝐾，则对所有领导者而言，提前行动是严格占优策略。

> If eMΓ < 𝐾, then for all leaders, playing early is a strictly dominant strategy.

- 若 eMΓ > 𝐾，而 ®s(early)（所有人都提前行动）仍是纳什均衡，则它被 ®s(late)（所有人都延迟行动）所占优。

> If eMΓ > 𝐾while ®s(early) (everyone plays early) is still a Nash equilibrium, it is dominated by ®s(late) (everyone plays late).

作为推论，对于固定的 Γ，存在足够大的领导者数量 𝐾∗，使得对每个领导者而言，提前行动（playing early）仍然是一个严格占优策略。

> As a corollary, for a fixed Γ, there exists a large enough 𝐾∗number of leaders, such that for each leader, playing early is again a strictly dominant strategy.

证明。考虑仅给予被选中领导者的奖励 R(𝑡) = −𝑡。我们将证明 R 能激励提前提议。

> Proof. Consider a reward R(𝑡) = −𝑡that is given only to the chosen leader. We will show that R incentivizes early proposal.

我们的第一个目标是证明：当 eMΓ < 𝐾 时，提前行动是严格占优策略3。为此，首先回顾标准的

> Our first goal is to show that when eMΓ < 𝐾, playing early is the strictly dominant strategy3. For this, first recall from standard

博弈论结果：只需证明相对于任意纯策略组合的占优性——若提前行动相对于迟到行动占优，那么

> game-theory results, that it is sufficient to only show dominance w.r.t. any pure strategy profile—if early is dominant w.r.t. late, then

则由期望的线性性，它相对于任何混合策略也占优。

> due to linearity of expectation, it is also dominant w.r.t. any mixing.

> 3边界 eMΓ = 𝐾 导致提前行动至少是弱占优的。
>
> *3The boundary eMΓ = 𝐾results in playing early being at least weakly dominant.*

形式上，考虑一个 M 属于 Γ 的特定世界。考虑 ®s = (s1, . . . , s𝐾)，其中所有参与方都采取某个纯策略，且 𝑖 采取延迟。也就是说，s𝑗≠𝑖∈{s(early), s(late)} 且 s𝑖= s(late)。我们将证明，𝑖 转向 s(early) 严格更优。令 ®s′ 表示与 ®s 相同、只是 𝑖 现在采取 s′ 𝑖= s(early) 的策略组合。

> Formally, consider a particular world with M in Γ. Consider®s = (s1, . . . , s𝐾) where all players play some pure strategy and 𝑖plays late. That is, s𝑗≠𝑖∈{s(early), s(late)} and s𝑖= s(late). We will show that it is strictly better for 𝑖to switch to s(early). Let ®s′ denote the strategy profile identical to ®s except that𝑖now plays s′ 𝑖= s(early).

令 𝑈⃗s_𝑖 与 𝑈⃗s′_𝑖 分别表示 𝑖 在 ⃗s 和 ⃗s′ 中的效用。

> Let 𝑈®s 𝑖and 𝑈®s′ denote the utility of 𝑖in ®s and ®s′ respectively.

假设在 ⃗s 中有 𝐸 个参与者提前行动。若 𝐸≠0，则 𝑖 在 ⃗s 中的效用为 0，因为它采取迟到策略，即 𝑈⃗s_𝑖= 0。此时，改选提前行动已能为其带来正效用。另一方面，若 𝐸= 0，这意味着所有领导者都在采取迟到策略。在这种情况下，

> Suppose that 𝐸players play early in ®s. If 𝐸≠0, then 𝑖has 0 utility in ®s since it plays late, i.e., 𝑈®s 𝑖= 0. In this case, switching to playing early already gives it positive utility. On the other hand, if 𝐸= 0, this means that all leaders are playing late. In this case,

𝑈®s 𝑖= 1 𝐾· EM∈M [M(late)].

现在，如果 𝑖 如 ⃗s′ 中那样改选提前行动，它将是唯一采取提前行动的人。这意味着 𝑖 将获得效用

> Now, if 𝑖switches to early as in ®s′, it will be the only one playing early. This means that 𝑖will receive utility

$$𝑈 _{𝑖} ^{s ® ′} = E _{M \in M} [ M ( \text{early} )] .$$

可以看到，𝑖 偏好提前行动，当且仅当 𝑈⃗s′ > 𝑈⃗s

> Observe that 𝑖will prefer playing early exactly when 𝑈®s′ > 𝑈®s

𝑖。换言之，

> 𝑖. In

换言之，当 eMΓ < 𝐾 成立时，提前行动对 𝑖 严格占优，因而对所有领导者都严格占优。

> other words, when eMΓ < 𝐾holds, playing early is strictly dominant for 𝑖, and consequently for all leaders.

作为推论，也很容易看出，把领导者数量增加到超过比值 eMΓ 之上，总能恢复提前行动的严格占优性。至于该结果的第二部分，容易看出 ⃗s(early) 无论 eMΓ 取值如何始终是纳什均衡。这是因为提前行动具有严格正效用，而单方面从 ⃗s(early) 改选迟到总会导致 0 效用。

> As a corollary, it is also easy to see that increasing the number of leaders to above the ratio eMΓ will always allow us to recover the strict dominance of playing early. Now, for the second part of the result, it is easy to see that ®s(early) is always a Nash equilibrium regardless of eMΓ. This is because playing early has strictly positive utility while individually switching to late from ®s(early) will always result in 0 utility.

当 eMΓ > 𝐾 时，还存在另一个所有人均采取迟到策略的均衡，它占优于纯提前均衡。其证明可由第一部分中 𝐸= 0 的情形直接得出。

> When eMΓ > 𝐾, there is another equilibrium where everyone plays late that dominates the pure early equilibrium. The proof for this is a direct consequence of the 𝐸= 0 case from the first part.

特别地，当所有领导者在 ®s 中都选择晚提议（即 𝐸= 0）时，某个领导者不愿单独转向早提议（即得到 ®s′）恰好当且仅当 𝑈®s 𝑖> 𝑈®s′ 𝑖。在 Γ 中的所有世界上，策略组合 ®s(late) 是均衡恰好当且仅当 eMΓ > 𝐾。还需注意，在这种情况下，均衡 ®s(late) 支配 ®s(early)。

> In particular, when all leaders play late in ®s (i.e., 𝐸= 0), a leader does not want to individually switch to early (i.e., resulting in ®s′) exactly when 𝑈®s 𝑖> 𝑈®s′ 𝑖. Over all worlds in Γ, the profile ®s(late) is an equilibrium exactly when eMΓ > 𝐾. Note further in this case, the equilibrium ®s(late) dominates ®s(early).

□

3.4.1 讨论。定理 3.7 表明，领导者竞争使得在不可检测的场景中也能激励早提议，即使

> 3.4.1 Discussion. Theorem 3.7 shows that leader competition allows incentivizing early proposal in undetectable settings even in

即使在存在 MEV 的情况下（也成立）。

> the presence of MEV despite this not being feasible with a single

我们现在讨论不可检测的多领导者场景相对于甚至可检测的单领导者场景的其他几项优势。

> leader. We now discuss several other advantages of the undetectable

多领导者场景相对于甚至可检测的单领导者场景。

> multi-leader setting to even the detectable single-leader setting.

预算比较。注意，MEV 甚至不需要

> Budget comparison. Observe that the MEV doesn’t even need

按绝对值有界——唯一的要求是晚提议与早提议的 MEV 之间的比值。此外，

> to be bounded in absolute terms—the only requirement is on the ratio between the MEV for proposing late vs early. Further, the

奖励机制的预算需求为零！这本身

> budget requirement of the reward mechanism is zero! This itself is

就很重要——在单领导者场景中，即便在领导者行为可被检测的最佳情形下，所需的预算

> significant—in the single leader setting, even in the best-case scenario where the leader action can be detected, the budget required

（其预算）与 MEV 的上界成正比。

> is proportional to the bound on the MEV.

对 MEV 变化的鲁棒性。在单领导者场景中，由于 MEV 上界被显式嵌入机制 R 中，

> Robustness to changes in MEV. In the single-leader setting, since the MEV bound is explicitly embedded into the mechanism R,

处理分布随多次运行发生的变化，

> handling any changes to the distributions over repeated runs will

需要显式更新机制的惩罚项。相比之下，

> require explicit updates to the mechanism’s penalty. In contrast,

多领导者场景中的机制可以保持不变。

> the mechanism in the multi-leader setting can remain unchanged.

面对消息灵通的领导者的优势。到目前为止，我们把

> Advantage with knowledgeable leaders. So far, we model the

由自然选择的世界对领导者与机制双方都隐藏。但如果领导者比机制更了解可用的 MEV 呢？在极端情况下，假设领导者不仅知道确切的世界，还在做出决定之前知道实现值 M(early) 和 M(late)。这些仍像之前一样对机制隐藏。可以观察到，在单领导者情形下，即使具备完全探测，机制的预算也需要依赖于所有实现值上 M(late)−M(early) 的最大值，而不是期望 eM(late) −eM(early)。这是因为领导者对世界的知识迫使机制必须满足逐点（即始终）响应式的要求。注意，这可能导致显著更大的预算需求。相比之下，在多领导者设置中，定理 3.7 中的同一机制以 0 预算即可满足。

> world chosen by nature to be hidden from both the leader(s) and the mechanism. But what if the leader is more knowledgeable about the available MEV than the mechanism? In the extreme case, suppose that the leader knows not just the exact world, but also the realizations M(early) and M(late) before it make its decision. These are still hidden from the mechanism as before. Observe that in the single-leader case, even with full detection, the mechanism’s budget will need to depend on the maximum value of M(late)−M(early) over all realizations instead of the expectation eM(late) −eM(early). This is because the leader’s knowledge of the world forces a requirement on the mechanism to be point-wise(i.e., always) responsive. Note that this may result in a significantly larger budget requirement. In contrast, in the multi-leader setting, the same mechanism from Theorem 3.7 with 0 budget will suffice.

### 4 单领导者的一般模型

> 4 General Model with a Single Leader

我们在本节形式化一般模型。这里，领导者在提议其区块时可以任选延迟 Δ ≥ 0。

> We formalize our general model in this section. Here, the leader can now choose any arbitrary delay Δ ≥0 when proposing its block.

我们在这里先用单领导者形式化该模型，之后将在第 5 节中纳入多个领导者。领导者效用。与之前一样，我们把领导者的效用建模为三个组成部分：由自然选择的可观测（T）与未知（M）外生效用，以及由机制设计者设定的内生奖励（R）。我们将外生效用建模为在选取更大的 Δ 时非递减——这刻画了如下直觉：在孤立情形下，领导者总是有动机推迟其提案。为保持一般性，我们可以定义 T 和 M 为从集合 G+ = {𝑔: R≥0 →R≥0 | 𝑔is non-decreasing} 上的分布 T 和 M 中采样得到。

> We formalize the model with a single leader here, and will later incorporate multiple leaders in Section 5. Leader utility. As before, we model three components in the utility of the leader: the observable (T) and unknown (M) exogenous utilities chosen by nature, and the endogenous reward (R) set by the mechanism designer. We model the exogenous utility to be non-decreasing when a larger Δ is chosen—this captures the intuition that in isolation, the leader is always incentivized to delay its proposal. To maintain generality, we can define T and M as being sampled from distributions T and M over the set G+ = {𝑔: R≥0 →R≥0 | 𝑔is non-decreasing}.

此外，我们用 eT(Δ) = E[T(Δ)] 和 eM(Δ) = E[M(Δ)] 表示特定 (T, M) 下的期望外生效用。

> Further, we useeT(Δ) = E[T(Δ)] and eM(Δ) = E[M(Δ)] to denote the expected exogenous utilities for a particular (T, M).

注意，与我们的双时隙模型类似，这些分布通常是机制设计者所未知的。考虑到估计 MEV 分布的困难及其固有的易变性，我们强调这种一般模型的实用性。

> Note that similar to our two-slot model, these distributions will typically be unknown to the mechanism designer. We emphasize the practical nature of such a general model considering the challenge and inherent fickleness in estimating the distribution of MEV.

现在，若领导者选择延迟 Δ，其期望效用可计算为：

> Now, if the leader chooses delay Δ, its expected utility can be computed as:

$$\text{EU} ^{\text{leader}} ( Δ ) = 𝑝 ( Δ ) \cdot E [ T ( Δ ) + M ( Δ ) + R ( T ( Δ ) ,𝑑 )]$$

其中 T ∼T，M ∼M，𝑝(Δ) 是区块被协议接受的概率，𝑑表示 Δ 的“感知”值（它推广了我们的可检测性概念）。我们接下来更详细地讨论这些参数。区块被接受的概率。对于领导者选择的延迟 Δ ≥0，我们用 𝑝(Δ) 表示领导者的区块被接受的概率。这建模了如下直觉：如果领导者等待过久，共识协议将会继续推进而不等待该领导者。这里，与简单地建模一个最大延迟 Δmax 不同，我们允许任意 Δ ≥0，并使用区块接受概率 𝑝(Δ) 来考虑一个更一般的概念。我们强调，这一推广还使我们能够刻画部分同步和异步协议中的响应性，而对这类协议往往无法作出 Δmax 假设。在我们的结果中，我们将考虑自然的情形，例如 𝑝 随 Δ 增大而下降。

> where T ∼T, M ∼M, 𝑝(Δ) is the probability that the block is accepted by the protocol, and 𝑑denotes the “perceived” value ofΔ (which generalizes our detectability notion). We discuss these parameters in more detail next. Probability of block acceptance. For a delay Δ ≥0 chosen by the leader, we use 𝑝(Δ) to denote the probability that the leader’s block is accepted. This models the intuition that if the leader waits for too long, the consensus protocol will move forward without waiting for the leader. Here, as opposed to simply modeling a maximum delayΔmax, we allow for any Δ ≥0 and consider a more general notion using the probability 𝑝(Δ) for block acceptance. We emphasize that this generalization also enables us to capture responsiveness in partially synchronous and asynchronous protocols, for which a Δmax assumption often cannot be made. For our results, we will consider natural settings where e.g., 𝑝decreases with larger Δ.

广义可检测性。回顾在我们的二选模型中，可检测性建模的是机制能否及早或较晚地检测到领导者的行为。我们推广这一“检测”概念，

> Generalized detectability. Recall that in our two-choice model, detectability models whether the mechanism can detect a leader’s action as early or late. We generalize this notion of “detecting
Δ”如下：考虑由 Δ ∈R≥0 索引的参数化分布族 {𝜒Δ}。这里，每个 𝜒Δ 是 R≥0 上的概率分布，使得当领导者选择延迟 Δ 时，机制将改为观测到某个 𝑑∼𝜒Δ，作为对 Δ 的“探测”。通常，由于例如网络延迟的固有随机性或其他外部因素，这会是 Δ 的一种“带噪声”表示。

> Δ” as follows: Consider a parametric family of distributions {𝜒Δ} indexed by Δ ∈R≥0. Here, each 𝜒Δ is a probability distribution over R≥0, such that when the leader chooses delay Δ, the mechanism will observe some 𝑑∼𝜒Δ instead as a “detection” of Δ. Typically, this will be a “noised” representation of Δ due to e.g., inherent randomness in network latency or other external factors.

机制现在可以使用这一观测值 𝑑来设定其奖励。

> The mechanism can now use this observation 𝑑to set its reward

- 例如，一种自然的方法是使用 𝑑 来判断领导者是否提前提议（即 Δ = 0），并据此施加相应惩罚。

> For instance, a natural approach is to use 𝑑to decide whether the leader proposed early (i.e., Δ = 0) or not, and penalize appropriately.

抽象地说，这将是机制的“拉力”，用以阻止领导者简单地选择更大的 Δ。注意，{𝜒Δ} 通常是设计者无法完全知晓的。我们在此处的模型中对 𝜒Δ 的描述保持一般性，以便得到更一般的可行性结果。稍后在第 4.4 节中，我们将展示一些实际例子，说明共识协议本身如何向奖励机制提供该 𝑑∼𝜒Δ。展望后文，一个例子可以是由观察者（例如某个共识节点）向机制提供其收到领导者提案的时间。实际上，我们讨论的是共识协议设计方面的指导原则，以便能够向奖励机制提供来自合适 𝜒Δ 的观测值，从而激励响应性。奖励函数。我们将奖励函数 R(·, ·) 建模为接受以下输入：(i) 已知外生效用的实现值，即 T(Δ)，以及 (ii) 依赖于领导者所选 Δ 的观测值 𝑑∼𝜒Δ。

> Abstractly, this will be the mechanism’s “pull” to prevent a leader from simply choosing a larger Δ. Note that {𝜒Δ} will typically not be known in full to the designer. We keep the description of 𝜒Δ generic in the model here to allow for more general feasibility results. Later, in Section 4.4, we show practical examples of how this𝑑∼𝜒Δ can be provided to the reward mechanism by the consensus protocol itself. Looking ahead, one example could be an observer (e.g., a consensus node) providing the time it received the leader’s proposal to the mechanism. In effect, we discuss guidelines on consensus protocol design so that the reward mechanism can be provided an observation from a suitable𝜒Δ for which responsiveness can be incentivized. Reward function. We model the reward function R(·, ·) as taking inputs (i) the realization of the known exogenous utility, i.e., T(Δ), and (ii) An observation 𝑑∼𝜒Δ dependent on the leader’s chosen Δ.

与之前一样，不失一般性，我们允许 R 为负（受预算约束）。其预算记为 budget(R)，可以完全按照二选模型中的定义 3.3 来定义。

> As before, without loss of generality, we allow R to be negative(subject to budget constraints). Its budget, denoted by budget(R) can be defined exactly as Definition 3.3 from our two-choice model.

博弈描述。与之前一样，机制设计者不会知道效用分布。相反，它将获得一个设定 Γ，该设定实际上指明了哪些元组 (T, M, {𝜒Δ}, 𝑝(·)) 是可能的。自然选择其中一个“世界” 𝑤（其他人未知）。

> Game description. As before, the mechanism designer will not know the utility distributions. Instead, it will be provided a settingΓ, which effectively denotes which tuples (T, M, {𝜒Δ}, 𝑝(·)) are possible. Nature picks one of these “worlds” 𝑤(unknown to others).

给定 Γ，设计者将选择其奖励函数 R(·, ·)。随后领导者得知 Γ、R，并选择用于推迟其提案的 Δ ≥0。最后，数值从自然所选世界 𝑤 中的分布采样，领导者获得如前所述的总效用。我们在分析中将考虑领导者的期望效用（式 (1)）。响应式 R。我们现在定义我们希望 R 具备的性质。

> Given Γ, the designer will choose its reward function R(·, ·). The leader then learns Γ, R and chooses Δ ≥0 by which to delay its proposal. Finally, values are sampled from the distributions in the world 𝑤chosen by nature, and the leader receives total utility as described earlier. We will consider the leader’s expected utility(Eq. (1)) in our analysis. Responsive R. We now define the properties we want from R.

具体来说，我们将 𝛿-响应式 R 定义为这样一种奖励函数：领导者被激励选择不超过 𝛿 的延迟。换言之，这有效地带来了至多 𝛿 松弛的响应性。

> Specifically, we define a 𝛿-responsive R as one where the leader is incentivized to choose a delay no larger than 𝛿. In other words, this effectively leads to responsiveness with at most 𝛿slack.

定义 4.1（𝛿-响应式 R）。若存在 Δ∗≤𝛿，使得对于所有与 Γ 一致的 (T, M, {𝜒Δ}, 𝑝(·))，以下条件均成立，则奖励函数 R 关于 Γ 是 𝛿-响应式的：

> Definition 4.1 (𝛿-responsive R). A reward function R is𝛿-responsive w.r.t. Γ if there exists Δ∗≤𝛿such that for all (T, M, {𝜒Δ}, 𝑝(·)) consistent with Γ, the following hold:

- EUleader(Δ∗) > 0；
- 对所有 Δ′ > 𝛿，有 EUleader(Δ∗) > EUleader(Δ′)。

> EUleader(Δ∗) > 0;
> EUleader(Δ∗) > EUleader(Δ′) for all Δ′ > 𝛿.

作为非平凡性条件，我们只考虑满足𝑝(𝛿) > 0 的𝛿——否则，尤其当𝑝(·) 衰减时（见第 4.1 节），领导者本就有动机永不超过𝛿地延迟，因为其区块将永远不会被接受。小节结构。在描述了通用模型之后，我们现在给出本节其余部分的结构安排。首先，在第 4.1 节中，我们详述使分析更简洁的实际假设。接着，在第 4.2 节中，我们找出通用模型有效退化为更简单的二选模型的若干情形。第 4.3 节展示响应式何时可行，并基于 {𝜒Δ} 证明所需预算的一个通用紧下界。最后，第 4.4 节展示如何在实践中解释该下界，以及如何将 𝑑∼𝜒Δ 本身提供给该机制。

> As a non-triviality condition, we will only consider 𝛿such that𝑝(𝛿) > 0—otherwise, especially when 𝑝(·) is decaying (see Section 4.1), the leader is already incentivized to never delay by more than 𝛿since its block will never be accepted. Subsection structure. Having described the general model, we now provide an outline for the rest of this section. First, in Section 4.1, we detail practical assumptions that make our analysis cleaner. Next, in Section 4.2, we find cases where the general model effectively reduces to the simpler two-choice model. Section 4.3 shows when responsiveness is feasible and proves a general tight lower bound on the budget required based on {𝜒Δ}. Finally, Section 4.4 shows how to interpret this lower-bound in practice and how 𝑑∼𝜒Δ itself can be provided to the mechanism.

### 4.1 模型参数的实践假设

> 4.1 Practical Assumptions on Model Parameters

尽管我们尽可能保持模型的通用性，但为了得到可行性结果，基于实践对模型参数作出某些假设会有所帮助。衰减的 𝑝(Δ)。我们假设区块被接受的概率 𝑝(Δ) 关于 Δ 非递增，且 limΔ→∞𝑝(Δ) = 0。这刻画了一种现实情形：领导者的区块等待时间越长，被接受的可能性通常越低。此外，不失一般性，我们可以令 𝑝(0) = 1，即立即提出区块的领导者其区块总会被接受。当然，𝑝(·) 可能在某个 Δ′ 之前一直保持为 1，之后才开始下降。

> While, we keep the model as general as possible, for our feasibility results, it will be helpful to make certain assumptions, motivated by practice, on the model parameters. Decaying 𝑝(Δ). We assume that the probability of block acceptance 𝑝(Δ) is non-increasing in Δ and that limΔ→∞𝑝(Δ) = 0. This models the realistic situation that a leader’s block is usually less likely to be accepted the longer it waits. Further, without loss of generality, we can set 𝑝(0) = 1, i.e., a leader who immediately proposes will always have its block accepted. Of course, 𝑝(·) may remain at 1 until some Δ′ before it starts to decrease.

重要的是，我们并不假设我们的机制知道 𝑝(·)。这等价于考虑这样的 Γ：它包含所有与上述性质相符的可能的 𝑝 所对应的世界。

> Importantly, we do not assume that our mechanism has knowledge of 𝑝(·). This is equivalent to considering Γ that includes worlds with all possible 𝑝consistent with the above properties.

有界 MEV。虽然我们允许 MEV 的具体实现 M 无界，但我们需要假设在考虑区块接受概率之后的期望 MEV 是有界的。具体而言，对每个世界 𝑤= (T, M, {𝜒Δ}, 𝑝(·))，定义函数：

> Bounded MEV. While we allow specific realizations M of MEV to be unbounded, we will need to assume that the expected MEV taking block acceptance into account is bounded. In particular, for each world 𝑤= (T, M, {𝜒Δ}, 𝑝(·)), define the function:

$$𝑚 ^{\ast} _{𝑤} ( Δ ) = 𝑝 ( Δ ) \cdot M e ( Δ )$$

并将其在所有世界上的最大值定义为：

> and consider its maximum over all worlds as:

$$𝑚 ^{\ast} _{Γ} ( Δ ) = \text{sup} _{𝑤 \in Γ} 𝑚 ^{\ast} _{𝑤} ( Δ ) .$$

我们假设对所有 Δ，𝑚∗_Γ(Δ) 都有上界。我们用 𝑀∗_Γ = supΔ 𝑚∗_Γ(Δ) 表示该上界。这一条件可以通过多种方式满足——或者每个 M 都有界，或者 M 无界但期望 eM 有界，或者两者都无界但 𝑝· eM 有界。

> We assume that 𝑚∗ Γ(Δ) is upper-bounded for all Δ. We use 𝑀∗ Γ =supΔ 𝑚∗ Γ(Δ) to denote the bound. This could be satisfied in several ways—either each M is bounded, or M is unbounded but the expectation eM is bounded, or both are unbounded but 𝑝· eM is bounded.

这是在我们的单领导者模型中激励响应性的必要条件（见附录 A.2 中的引理 A.2）。后文第 5 节我们将展示多领导者设计如何绕开这一限制。

> This is a necessary condition for incentivizing responsiveness in our single-leader model (see Lemma A.2 in Appendix A.2). Later, in Section 5, we show how multi-leader designs get around this.

我们注意到，函数 𝑚∗ 刻画了 MEV 有界性的一种更一般表述，因此结论通常与它相关，而不是与 eM 相关。因此，在下文中我们常常把 𝑚∗ 直接称为 MEV。

> We note that the function 𝑚∗captures a more general framing of MEV-boundedness and so results will typically relate to it instead of eM. As a result, going forward, we often refer to 𝑚∗as the MEV.

### 4.2 可化归为二选一模型的场景

> 4.2 Settings Reducing to the Two-Choice Model

我们首先识别出这样一些场景：它们无论在模型上还是在结果上，实际上都化归为第 3 节的二选一模型。

> We first identify settings that, either in their model or their results, effectively reduce to the two-choice model from Section 3.

完美检测。首先，将一般模型中的完美可检测场景 Γ 定义为 𝜒Δ = Δ 为常数的场景——换言之，机制能够完美观测到领导者所选择的时延 Δ。与二选一模型中定理 3.4 类似的结果在此同样适用。下面的定理精确给出了预算为 𝐵 的 R 存在的条件。直觉很简单：当选择「大」时延所得的 MEV 与选择「小」时延所得的 MEV 之差小于 𝐵 时，预算为 𝐵 的 R 就能激励领导者选择较小的时延。定理 4.2。考虑一个完美可检测场景 Γ，并定义

> Perfect detection. First, define a perfectly detectable setting Γ in the general model to be one where 𝜒Δ = Δ is a constant—in other words, the mechanism can perfectly observe the delay Δ chosen by the leader. A result analogous to Theorem 3.4 from the two-choice model will apply here. The theorem below shows exactly when an R with budget 𝐵exists. The intuition is simple: when the difference between the MEV from choosing a “large” delay and the MEV from choosing a “small” delay is less than 𝐵, an R with budget 𝐵can incentivize the leader to choose the smaller delay. Theorem 4.2. Consider a perfectly detectable setting Γ, and define

$$b_\delta = \sup_{w \in \Gamma} \left[ \sup_{\delta' > \delta}\left( m^*_w(\delta') \right) - \sup_{\delta^* \le \delta}\left( m^*_w(\delta^*) \right) \right]$$

若 𝑏𝛿 < 𝐵，则存在一个预算为 𝐵 ≥ 0 的 𝛿-响应式奖励 R。

> There exists a 𝛿-responsive reward R with budget 𝐵≥0 if 𝑏𝛿< 𝐵.

阈值检测。通常，虽然所选的确切延迟 Δ 可能

> Threshold detection. Often, while the exact delay Δ chosen may

难以确定，但很容易区分「小」时延（Δ ≤ 𝛿）与「大」时延（Δ > 𝛿 + 𝜙），其中松弛

> be hard to determine, it is easy to distinguish between a “small”delay (Δ ≤𝛿) and a “large” delay (Δ > 𝛿+ 𝜙) for some slack

参数为 𝜙。这是因为，直观上，在大多数实际网络中，

> parameter 𝜙. This is because, intuitively, in most practical networks,

一条消息若在另一条之后足够久才发出，几乎永远不会到达

> a message sent sufficiently after another will almost never arrive

更早。我们证明这种「阈值」检测场景可有效

> earlier. We show that such a “threshold” detection setting effectively

可归约为二选一模型。作为一个具体实例，给定固定的 𝛿、𝜙，假设对于 Δ ≤

> reduces to the two-choice model. As a concrete instantiation, for a fixed 𝛿,𝜙, suppose that for Δ ≤

𝛿，协议总是认为领导者诚实行事——即 𝜒Δ = 0 或「早」。另一方面，当 Δ > 𝛿 + 𝜙 时，协议总能检测出不诚实行为——即 𝜒Δ = 𝛿 + 𝜙 = 𝐿，或「晚」。

> 𝛿, the protocol always thinks that the leader acted honestly—that is,𝜒Δ = 0 or “early”. On the other hand, when Δ > 𝛿+ 𝜙, the protocol always detects dishonest behavior—that is, 𝜒Δ = 𝛿+𝜙= 𝐿, or “late”.

在中间区间，若领导者选择 𝛿 < Δ ≤ 𝛿 + 𝜙，

> In the intermediate range, if the leader chooses 𝛿< Δ ≤𝛿+ 𝜙, the

协议提供部分检测——一个例子是由 Pr_{χ_Δ}[d = 0] = 1 − (Δ−δ)/φ 与 Pr_{χ_Δ}[d = L] = (Δ−δ)/φ 表示的线性衰减

> The protocol provides partial detection—one example is a linear decay represented by Pr_{χ_Δ}[d = 0] = 1 − (Δ−δ)/φ and Pr_{χ_Δ}[d = L] = (Δ−δ)/φ
我们的第一个目标是激励领导者选择较小的延迟 Δ ≤ 𝛿，因为这对应于我们

> Our first goal is to incentivize the leader to choose a small delayΔ ≤𝛿, since this corresponds to the best possible detection in our

阈值设定中尽可能最佳的检测。实现这一点的直觉与我们的

> threshold setting. The intuition for achieving this is exactly like our

二选一模型完全一致——当领导者被检测出

> two-choice model—heavily penalize the leader when it is detected

为「晚」时对其施加重罚。具体而言，给定固定的 𝛿 和 𝜙，令

> as “late.” Concretely, for given fixed 𝛿and 𝜙, let

$$B = \sup_{w \in \Gamma} \sup_{\Delta > \delta} \frac{m^*_w(\Delta) - m^*_w(\delta)}{\Pr_{d \sim \chi_\Delta}[d = L]}$$

直观上，这表示领导者将延迟从 Δ ≤ 𝛿 提高到 Δ > 𝛿 所能获得的最大效用。换言之，通过设计 R 在领导者的提案被检测为「晚」时对其施加 𝐵 的惩罚，我们可以激励 𝛿 响应性。完整证明

> Intuitively, this denotes the maximum utility a leader can make by delaying by Δ > 𝛿compared to Δ ≤𝛿. In other words, by designing R to penalize the leader by 𝐵when its proposal is detected as “late”, we can incentivize 𝛿-responsiveness. The full proof is
留待定理 A.3（附录 A.2）。

> deferred to Theorem A.3 (Appendix A.2).

不可检测设定。不可检测设定是指对 Γ 没有额外约束的设定。因此，一个机制

> Undetectable setting. An undetectable setting is one where there are no additional constraints on Γ. Consequently, a mechanism

若希望激励响应性，也必须在 𝜒Δ 不提供关于 Δ 的任何信息时有效——即对所有 Δ1、Δ2 都有 𝜒Δ1 = 𝜒Δ2。

> that hopes to incentivize responsiveness must also work when 𝜒Δprovides no information about Δ—that is 𝜒Δ1 = 𝜒Δ2 for all Δ1, Δ2.

正如基于我们在二选一模型中的结果所预期的，

> As expected based on our results in the two-choice model, with

任何 MEV，就不可能有响应性，因为机制无法区分领导者选择的是 Δ1 还是 Δ2。由于即使在双选择模型中已存在强不可能性结果，而这里的表述并未提供任何额外的

> any MEV, there is no hope of responsiveness since there is no way for the mechanism to distinguish between the leader choosing Δ1 vs Δ2. Since there is a strong impossibility result even in the twochoice model, and the framing here does not provide any additional
洞见——为简洁起见，我们选择略去形式化结果。

> insights—we choose to omit the formal results for brevity.

因此，本节其余部分的焦点将是

> Our focus for the rest of the section will therefore be on partially

可检测场景。本质上，目标是找出足以激励提前提议的那类检测。

> detectable settings. In essence, the goal is to identify the kinds of detection that are sufficient to incentivize early proposal.

### 4.3 部分可检测场景

> 4.3 Partially Detectable Settings

我们现在研究这样一类场景：检测 𝑑 从中采样的分布族 {𝜒Δ}

> We now investigate settings where the family {𝜒Δ}, from which the

提供了关于领导者实际时延 Δ 的部分信息。我们的总体目标是找出 {𝜒Δ} 上允许设计响应式机制 R 的条件，以及这些条件如何影响 R 的预算需求。本节的主要结果是响应式 R 所需预算的一般下界，该下界取决于 {𝜒Δ} 的性质——即其全变差距离（TVD）。请注意，这一

> detection 𝑑is sampled, provides partial information on the leader’s actual delay Δ. Our broad goal is to find the conditions on {𝜒Δ} that will allow for designing a responsive mechanism R, and how they affect the budget requirements of R. Our main result in this section is a general lower bound on the budget required for a responsive R that depends on properties of{𝜒Δ}—namely, its total variation distance (TVD). Note that this
自动刻画了可行性——当预算下界为无穷大时，不存在响应式 R。正如前面所暗示的，{𝜒Δ} 的性质直接受到影响

> automatically captures feasibility—when the budget lower bound is infinite, no responsive R exists. As alluded to earlier, properties on {𝜒Δ} are directly influenced

于对网络时延分布的已知信息。在第 4.4 节中，我们将详细讨论这一点究竟如何体现。

> by what is known about the distribution of network latency. In Section 4.4, we discuss details on exactly how this plays out.

我们还表明我们的下界是紧的——当确切的

> We also show that our lower bound is tight—when the exact

网络时延分布已知时，存在一个预算与下界相匹配的响应式 R。

> distribution of network latency is known, there exists a responsive R with a budget that matches the lower bound.

4.3.1 一般预算下界。我们现在描述关于响应式 R 预算的一般下界。我们做两处简化，使描述更清晰，但不影响

> 4.3.1 A general budget lower-bound. We now describe our general lower bound on the budget of a responsive R. We make two simplifications that make the description cleaner but do not affect the

结果的本质。第一，我们只关注 0-响应性，但

> nature of the result. First, we focus only on 0-responsiveness but

注意我们的界会自然推广到 𝛿-响应性。

> note that our bound will naturally extend to 𝛿-responsiveness.

第二，我们考虑对 T 没有约束的设定 Γ（即外生费用）。换言之，我们设计的机制 R 需要对任意 T 都有效。虽然这一限制并非必要

> Second, we consider settings Γ that have no constraints on T(i.e., exogenous fees). In other words, the mechanism R we design will need to work for any T. While this restriction is not necessary
因为它使机制设计者的任务更具挑战性，但

> since we make it more challenging for the mechanism designer, it

它带来了更简洁的表述和预算界。这样做还允许我们只考虑那些“燃烧”全部交易费用的 R。

> results in a cleaner formulation and budget bounds. Doing so also allows to consider only those R that “burn” all transaction fees.

现在我们准备陈述我们的预算下界（定理 4.3）。请注意，即使在最好的情况下，budget(R) 也不能

> We are now ready to state our budget lower bound (in Theorem 4.3). Note that the even in the best case, budget(R) cannot be

小于通过不诚实延迟所获得的 MEV——这将是

> smaller than the MEV gained by delaying dishonestly—this will be

与多领导者情形的一个重要对比：在多领导者情形中，即使没有任何预算要求也能激励响应性！

> an important contrast to the multi-leader case where responsiveness can be incentivized even without any budget requirements!

定理 4.3。考虑任意设定 Γ（对 T 无限制），并假设 R 关于 Γ 是 0-响应的。那么有

> Theorem 4.3. Consider any setting Γ (with no restriction on T) and suppose that R is 0-responsive w.r.t. Γ. Then, it holds that

$$\mathrm{budget}(R) \ge \sup_{w \in \Gamma} \sup_{\Delta > 0} \frac{m^*_w(\Delta) - m^*_w(0)}{\mathrm{TVD}(\chi^w_\Delta, \chi^w_0)}$$

证明。假设 R 是 0-响应式的。由于 Γ 对 T 没有任何限制，我们可以考虑 𝑅(𝑡,𝑑) = −𝑡−𝑃(𝑑) + 𝑐，其中不失一般性，𝑃(𝑑) ≥0 是惩罚项，𝑐≥0 是加性常数（注意

> Proof. Suppose that R is 0-responsive. Since Γ has no restrictions on T, we can consider 𝑅(𝑡,𝑑) = −𝑡−𝑃(𝑑) + 𝑐where WLG,𝑃(𝑑) ≥0 is the penalty and 𝑐≥0 is an additive constant (note that
为达到最小预算，𝑐 将任意小）。

> to achieve minimal budget, 𝑐will be arbitrarily small).

现在，对任意世界 𝑤 和 Δ > 0，直接由第二个

> Now, for any world 𝑤and Δ > 0, directly from the second

响应性条件，

> responsiveness condition,

$$m^*_w(\Delta) - m^*_w(0) \le \mathbb{E}_{y \sim \chi^w_\Delta}[P(y)] - \mathbb{E}_{y \sim \chi^w_0}[P(y)] = \int P(y) \left( f^w_\Delta(y) - f^w_0(y) \right) dy$$

其中 𝑓𝑤 𝐷 表示 𝜒𝑤 𝐷 的概率密度函数。定义 ℎ(𝑦) = 𝑓𝑤 Δ (𝑦) −𝑓𝑤 0 (𝑦)。

> where 𝑓𝑤 𝐷denotes the p.d.f. for 𝜒𝑤 𝐷. Define ℎ(𝑦) = 𝑓𝑤 Δ (𝑦) −𝑓𝑤 0 (𝑦).

对于上界，只需限制在积分的正部，即在 ℎ(𝑦) > 0 的区域 𝐻+ 上。此时，由于 𝑃(𝑦) ≤𝐵，我们得到：

> For an upper-bound, it is sufficient to restrict to only the positive part of the integral, i.e., in the region 𝐻+ where ℎ(𝑦) > 0. In this case, since 𝑃(𝑦) ≤𝐵, we get:

$$\int P(y) \cdot h(y) dy \le \int_{H^+} B \cdot h(y) dy$$

注意到全变差距离的定义直接给出：

> Observe that the definition of total variation distance directly gives:

$$\mathrm{TVD}(\chi^w_\Delta, \chi^w_0) = \int_{H^+} h(y) dy$$

因为 ℎ(𝑦) 是 𝜒𝑤 Δ 与 𝜒𝑤 0 的密度函数之差。注意当 𝜒𝑤 Δ ≠𝜒𝑤 0 时 𝐻+ 非空，这在不失一般性的情况下成立，假定 Γ 不是不可检测的。

> since ℎ(𝑦) is the difference between the density functions of 𝜒𝑤 Δ and𝜒𝑤 0 . Note that 𝐻+ is non-empty when 𝜒𝑤 Δ ≠𝜒𝑤 0 which is without loss of generality assuming Γ is not undetectable.

综合起来，我们有

> Putting it together, we have

$$\frac{m^*_w(\Delta) - m^*_w(0)}{\mathrm{TVD}(\chi^w_\Delta, \chi^w_0)} \le B$$

由于 R 需要在所有 Γ 上都是 0-响应式，对所有 Δ > 0 和所有世界 𝑤 取上确界即得所需结果。□

> Since R needs to be 0-responsive over all of Γ, taking the supremum over all Δ > 0 and all worlds 𝑤gives us the desired result. □

### 4.4 𝑑∼𝜒Δ 的实际实例化

> 4.4 Practical instantiations of 𝑑∼𝜒Δ

下面我们讨论如何在实践中解释这一下界结果，并给出实现响应性的具体机制。

> We now discuss how to interpret our lower-bound result in practice and also show concrete mechanisms to achieve responsiveness.

特别地，我们展示在给定关于网络时延分布的特定信息时，实践中会出现何种 {𝜒Δ}，以及这如何同时影响响应性的可行性与我们机制所需的预算。我们进一步证明，当网络的精确分布已知时，我们的下界是紧的。

> In particular, we show what kinds of {𝜒Δ} will arise in practice given specific information about the distribution of network latency, and how this affects both the feasibility of responsiveness and the budget required by our mechanism. We further show that our lower bound is tight when the exact network distribution is known.

核心思想是让观察者（例如其他共识节点）报告其收到领导者提议的时间，以便机制能够恰当地施加惩罚。第 4.4.1 节考虑单个诚实观察者，第 4.4.2 节则展示如何用多个恶意串通或追求效用的理性观察者来模拟一个诚实观察者。4.4.1 单个观察者。假设系统中的某个观察者（例如另一个共识节点）收到领导者的区块提议并报告该时间。暂且假设该观察者是诚实的，或至少是弱理性的（即，如果不诚实报告不能带来任何收益，它就诚实报告）。直观上，我们的机制可以利用这一报告来“检测”领导者的延迟 Δ。

> The core idea is to have observers (e.g., other consensus nodes) report on when the leader’s proposal was received so that the mechanism can appropriately apply penalties. Section 4.4.1 considers a single honest observer, while Section 4.4.2 shows how to simulate an honest observer using multiple maliciously colluding or rational utility-seeking observers. 4.4.1 A single observer. Suppose that an observer in the system(e.g., another consensus node) receives the leader’s block proposal and reports on the time. Assume for now that the observer is honest or at least weakly rational (i.e., reports honestly if it receives no benefit from dishonest reporting). Intuitively, our mechanism can use this report for its “detection” of the leader’s delay Δ.

形式化地，令 Ψ 表示未知的网络时延分布。虽然不同领导者对应的分布可能不同，我们可以只考虑当前领导者所对应的那一个。于是，观察者在时刻 𝑜= Δ +𝜓 收到区块，其中 𝜓∼Ψ。

> Formally, let Ψ denote the unknown distribution of network latency. While this could be different for different leaders, we can consider only the one corresponding to the current leader. Then, the observer receives the block at time 𝑜= Δ +𝜓where 𝜓∼Ψ.

E[𝜓] 是已知的。当 Ψ 的均值已知时，观察者实际上得到了 Δ 的一个无偏估计量，即 𝑜−E[𝜓]。它将作为机制所使用的观测值 𝑑。注意此处 𝑑∼Δ + 𝜀，其中 𝜀 是均值为 0 的“噪声项”。注意这里允许 𝜀 为负。我们发现，仅知道网络时延的均值不足以激励响应性。定理 4.4 给出了这一不可能性结果的更强版本。定理 4.4。考虑任意 𝜏(Δ) : R≥0 →R≥0，并令 Γ 为任意包含所有满足 𝜏(Δ) = E[𝜒Δ]（对所有 Δ）的 {𝜒Δ} 的设定。那么，不存在具有有限预算且为 0-响应的奖励 R。

> E[𝜓] is known. When the mean of Ψ is known, the observer effectively learns an unbiased estimator of Δ as 𝑜−E[𝜓]. This will serve as the observation 𝑑used by the mechanism. Note here that𝑑∼Δ + 𝜀where 𝜀is a “noise term” with mean 0. Note that 𝜀is allowed to be negative here. We find that only knowing the mean of the network latency is not sufficient to incentivize responsiveness. Theorem 4.4 states a stronger version of this impossibility result. Theorem 4.4. Consider any 𝜏(Δ) : R≥0 →R≥0 and let Γ be any setting that includes all {𝜒Δ} satisfying 𝜏(Δ) = E[𝜒Δ] for all Δ. Then, there is no reward R with finite budget that is 0-responsive.

已知均值与有界方差。现在假设对于网络时延分布 Ψ，其均值和方差的一个上界 𝜎2 均已知。同样地，从观测时间中减去 E[𝜓] 可得到 Δ 的无偏估计量 𝑑，但此时它具有有界方差。换言之，𝑑∼Δ + 𝜀，其中噪声 𝜀 满足 E[𝜀] = 0 且 Var(𝜀) ≤𝜎2。在这种情况下，只要对 MEV 施加极其温和的条件，我们就能构造出一个显式的 0-响应机制 R。具体而言，我们

> Known mean and bounded variance. Suppose now that for the network latency distribution Ψ, both its mean and an upper-bound𝜎2 on its variance are known. Again, subtracting E[𝜓] from the observed time results in an unbiased estimator 𝑑for Δ but now one with bounded variance. In other words, 𝑑∼Δ + 𝜀where the noise𝜀is such that E[𝜀] = 0 and Var(𝜀) ≤𝜎2. In such a case, we construct an explicit 0-responsive mechanism R given extremely mild conditions on the MEV. Concretely, we

$$\partial_\Delta m^*_w(\Delta)\big|_{\Delta=0}$$

要求 MEV 在 0 处的导数，即 定理 4.5。令 Γ 为任意设定，使得每个带有 {𝜒𝑤 Δ } 的世界 𝑤 都满足 𝜒𝑤 Δ = Δ + 𝜀，其中 𝜀∈R 满足 E[𝜀] = 0 且 Var(𝜀) ≤𝜎2。此外，𝜕Δ𝑚∗ 𝑤(Δ)|Δ=0 有限。

> require the derivative of MEV at 0, i.e., Theorem 4.5. Let Γ be any setting such that each world 𝑤with{𝜒𝑤 Δ } is such that 𝜒𝑤 Δ = Δ + 𝜀where 𝜀∈R satisfies E[𝜀] = 0 and Var(𝜀) ≤𝜎2. Further, 𝜕Δ𝑚∗ 𝑤(Δ)|Δ=0 is finite.

那么，存在一个 0-响应机制 R，其预算为 𝐵= max{16𝜎𝛾, 8𝑀∗ Γ}，其中 𝑀∗ Γ = supΔ 𝑚∗ Γ(Δ)，且

> Then, there exists a 0-responsive R with budget 𝐵= max{16𝜎𝛾, 8𝑀∗ Γ} where 𝑀∗ Γ = supΔ 𝑚∗ Γ(Δ) and

$$\gamma = \sup_{w \in \Gamma} \sup_{\Delta > 0} \frac{m^*_w(\Delta) - m^*_w(0)}{\Delta}$$

证明推迟至第 A.2.5 节。

> The proof is deferred to Section A.2.5.

完全已知的分布。如果网络延迟分布完全已知，我们可以实现响应式，且其预算与定理 4.3 中的 TVD 下界相匹配。

> Perfect knowledge of the distribution. If the network latency distribution is perfectly known, we achieve can responsiveness with budget that matches the TV distance lower bound from Theorem 4.3.

令 𝑓Ψ 为 Ψ 的已知密度。现在的思路是：如果观测值 𝑑 来自 Δ > 0 的可能性高于来自 Δ = 0 的可能性，就对领导者施加惩罚。为简单起见，考虑只含一个世界且 𝜒Δ = Δ + Ψ 的 Γ。

> Let 𝑓Ψ be the known density of Ψ. The idea now is to penalize the leader if it is more likely that the observation 𝑑could have come from Δ > 0 compared to Δ = 0. For simplicity, consider Γ with a single world with 𝜒Δ = Δ + Ψ.

定义 𝐵∗ 为我们下界中的最小预算，并假设该最小值在 Δ∗ 处唯一取得。令 I𝑑 表示指示变量，当 𝑓Ψ(𝑑−Δ∗) > 𝑓Ψ(𝑑) 时取 1，并考虑如下机制

> Define 𝐵∗as the minimal budget from our lower bound and suppose that it is achieved uniquely at Δ∗. Let I𝑑denote the indicator variable that 𝑓Ψ(𝑑−Δ∗) > 𝑓Ψ(𝑑) and consider the mechanism

$$𝑅 ( 𝑡,𝑑 ) = - 𝑡 - I _{𝑑} \cdot 𝐵 ^{\ast}$$

定理 A.4（附录 A.2）表明该机制是 0-响应式的。

> Theorem A.4 (Appendix A.2) shows that this is 0-responsive.

实践示例。作为说明实际预算需求的具体例子，依据 [35]，假设函数 6.5 × 10−3 ETH/s 是真实 MEV 增长的上界。假设领导者的提议到达全球分布的共识节点集合所需的网络时延服从均值为 2 秒的指数分布。领导者最多可延迟 6 秒。我们计算出激励响应性的预算下界为 0.041 ETH，仅略高于 6 秒内获得的 MEV（𝑀∗= 0.039 ETH）。当完整分布已知时，我们恰好达到该下界。当仅已知均值时，任何有限预算都不够。若我们知道 𝜎≤3 秒的界而没有任何其他分布信息，我们仍可设计预算约为 0.31 ETH 的响应式机制，即比下界大 8 倍。作为参照，我们可以将这些数字与现有奖励进行比较。

> Practical example. As a concrete example to illustrate practical budget requirements, consider based on [35], that the function 6.5 × 10−3 ETH/s upper-bounds the real MEV growth. Suppose that the network latency for a leader’s proposal to reach a globallydistributed set of consensus nodes is exponential with mean 2 seconds. The leader can delay by at most 6 seconds. We compute the budget lower-bound for incentivizing responsiveness as 0.041 ETH which is only slightly larger than the MEV gained in 6 seconds (𝑀∗= 0.039 ETH). We achieve this bound exactly when the full distribution is known. When only the mean is known, no finite budget is sufficient. If we know a bound on 𝜎≤3 sec without any other information about the distribution, we can still design a responsive mechanism with budget roughly 0.31 ETH, i.e., 8 times larger than the lower-bound. For context, we can compare these numbers to existing rewards.

以太坊每天铸造约 1700 ETH 作为分配给验证者的共识层奖励 [14]——这相当于每个区块 0.23 ETH。换言之，即使采用保守的响应式机制，奖励也无需大幅增加。4.4.2 多个观察者与投票。我们可以通过对来自多个观察者的时间戳进行聚合，来去掉对单一观察者诚实性的假设。为简单起见，假设除领导者之外的所有共识节点都充当观察者。设其数量为 ℓ。

> Ethereum mints about 1700 ETH per day as consensus-layer rewards distributed to validators [14]—this amounts to 0.23 ETH per block. In other words, rewards would not have to substantially increases to accommodate even conservative responsive mechanisms. 4.4.2 Multiple observers and voting. We can remove the honesty assumption on a single observer by aggregating together timestamps from multiple observers. For simplicity, suppose that all consensus nodes apart from the leader act as observers. Let there be ℓof them.

现在，若领导者选择延迟 Δ，则每个观察者 𝑖 在时刻 𝑜𝑖= Δ +𝜓𝑖 收到提议，其中 𝜓𝑖 是从网络时延分布 Ψ 中独立同分布采样得到的。令 𝜇 与 𝜎2 分别表示其（可能未知的）均值与方差。诚实情形下的基本检测过程。一种简单的聚合技术是计算所有观测值的均值 ˆ𝑜= Δ+Í𝜓𝑖/ℓ。

> Now, if the leader chooses delay Δ, each observer 𝑖receives the proposal at time 𝑜𝑖= Δ +𝜓𝑖where the𝜓𝑖are sampled i.i.d. from the network latency distribution Ψ. Let 𝜇and 𝜎2 denote its (potentially unknown) mean and variance respectively. Basic detection process under honesty. A simple aggregation technique is to compute the mean of all observations ˆ𝑜= Δ+Í𝜓𝑖/ℓ.

注意 ˆ𝑜= Δ+ ˆ𝜓，其中 𝜓 的均值为 𝜇、方差为 𝜎2/ℓ。换言之，使用更多观测会降低“噪声”的方差，因此在我们的预算机制中使用该聚合量将降低其预算需求。当观察者诚实或弱理性（即在假设不诚实行为无利可图的情况下诚实上报）时，这符合预期。

> Note that ˆ𝑜= Δ+ ˆ𝜓where𝜓has mean 𝜇and variance 𝜎2/ℓ. In other words, using more observations reduces the variance of the “noise”and consequently using this aggregate in our budget mechanism will reduce its budget requirement. This works as expected when the observers are honest or weakly rational (i.e., report honestly under the assumption that they gain nothing from dishonest behavior).

观察者与领导者串通。若领导者与观察者串通，前述策略就会出现问题——此时即使领导者延迟 Δ > 0，串通的观察者也会报告成领导者并未延迟。按标准做法，此时的想法是使用观测值的中位数。在领导者腐化少于 ℓ/2 个观察者、其余观察者诚实上报的假设下，容易看出中位数观测值保证是

> Observers colluding with the leader. A problem with the previous strategy surfaces if the leader is colluding with observers—here even when the leader delays by Δ > 0, colluding observers would report as if the leader did not delay. As standard, the idea now is to use the median observation. Under the assumption that the leader corrupts less than ℓ/2 observers with the rest reporting honestly, it is easy to see that the median observation is guaranteed to be
一个诚实的报告。注意，这样做实际上意味着 ℓ 个观察者（其中不诚实的合谋者少于 ℓ/2）共同模拟单个诚实观察者。在最坏情况下，降低方差并无优势，而我们第 4.4.1 节的结果直接适用。

> an honest report. Note that doing so effectively means that ℓobservers (with less than ℓ/2 dishonest colluders) together simulate a single honest observer. In the worse case, there is no advantage in reducing variance, and our results from Section 4.4.1 directly apply.

### 5 多领导者的一般模型

> 5 General Model with Multiple Leaders

我们现在将一般形式化框架扩展到多领导者情形，并证明此类协议在激励响应性方面的固有优势。

> We now extend our general formalism to a setting with multiple leaders. and demonstrate the inherent advantage of such a protocol in incentivizing responsiveness.

### 5.1 奖励最早的领导者

> 5.1 Rewarding the Earliest Leader

设计多领导者协议的一种方式是允许多方各自提出区块，然后选择被底层共识协议确认的那一个（例如最早获得其他节点足够证明的那一个）给予奖励。本节我们在响应性的背景下分析这样一种协议。

> One way to design multi-leader protocols is to allow multiple parties to propose their blocks, and then select the one confirmed by the underlying consensus protocol (e.g., the earliest one to receive enough attestations from other nodes) to be rewarded. We analyze such a protocol in the context of responsiveness in this section.

基本描述。考虑一个拥有 𝐾 个领导者的协议，每个领导者各自提出一个区块。每个领导者 𝑖 为其提议选择动作 a𝑖= Δ𝑖，并令 ®Δ = (Δ1, . . . , Δ𝐾) 表示动作向量。我们用 ®0 表示所有领导者都采用 Δ = 0 的“诚实”策略。

> Basic description. Consider a protocol with 𝐾leaders who each propose a block. Each leader 𝑖chooses its action a𝑖= Δ𝑖for its proposal and let ®Δ = (Δ1, . . . , Δ𝐾) denote the action vector. We use®0 to denote all leaders playing the “honest” strategy of Δ = 0.

令 Ψ 表示聚合一个提议上足够多投票所需的时延分布（为简单起见，我们直接称之为网络时延）。换言之，当 𝑖 选择 Δ𝑖 时，与之关联的时间戳可视为 Δ𝑖+𝜓𝑖，其中 𝜓𝑖∼Ψ。这 𝐾 个提议的时延 𝜓1, . . . ,𝜓𝐾 从 Ψ 中独立同分布采样得到。

> Let Ψ denote the distribution of latency required to aggregate enough votes on a proposal (for simplicity, we will just call this the network latency). In other words, when 𝑖chooses Δ𝑖, the timestamp associated with it can be thought of as Δ𝑖+𝜓𝑖where 𝜓𝑖∼Ψ. The latencies 𝜓1, . . . ,𝜓𝐾for the 𝐾proposals are sampled i.i.d. from Ψ.

获胜的提议是时间戳 Δ𝑗+𝜓𝑗 最低的那一个；注意对于实值时间戳，并列以概率 0 发生，可任意打破。5.1.1 分析。我们现在的目标是分析该博弈中的均衡。我们发现，与二选一模型类似，在对 MEV 增长施加适当约束的情况下，所有领导者都采用 Δ = 0 将是一个唯一的纯纳什均衡。此外，这种响应性可以通过零预算的机制来激励。与我们之前的结果一样，T 不会对我们构成约束，因为任何观测到的费用 𝑡= T(a) 都可以被销毁。因此我们只关注期望值为 eM(Δ) 的未知 MEV 效用。

> The winning proposal is the one with the lowest timestamp Δ𝑗+𝜓𝑗; note that for real-valued timestamps, ties occur with probability 0 and may be arbitrary broken. 5.1.1 Analysis. Our goal now, is to analyze the equilibria in this game. We find that, similar to the two-choice model, all leaders playing Δ = 0 will be a unique pure Nash equilibrium under suitable constraints on the growth of MEV. Further, this responsiveness can be incentivized by a mechanism with zero budget. As in our previous results, T does not constrain us since any observed fees 𝑡= T(a) can always be burned. We therefore focus only on the unknown MEV utility with expected value eM(Δ).

不存在严格占优策略。我们首先观察到，与简单的二选一模型不同，这里不存在严格占优策略。这很容易看出——例如，若其他领导者选择了非常大的延迟，则领导者 𝑖 的最佳回应是选择仍能使其胜过其他人的最大可能 Δ𝑖。这样做将给 𝑖 带来最高的 MEV。换言之，𝑖 的最佳回应取决于他人，不存在占优策略。零延迟下的诚实均衡。尽管如此，我们仍然发现领导者有强烈的动机诚实行事。我们发现，在适当的 MEV 约束下，存在一个 R 使诚实策略 ®0 成为唯一的纯纳什均衡。R 将给获胜提议 −𝑡+𝜖（𝜖> 0 可任意小），给其他提议 0。

> No strict dominant strategy. We first observe that, unlike the simple two-choice model, there is no strict dominant strategy. This is easy to see—for example, if other leaders chose a very large delay, the best response for leader 𝑖is to choose the largest possible Δ𝑖that will still allow it to win against the others. Doing so will give𝑖the highest MEV. In other words, 𝑖’s best response depends on others and there is no dominant strategy. Honest equilibrium at zero delay. Nevertheless, we still find strong incentive for leaders to play honestly. We find that under appropriate MEV constraints, there exists an R that makes the honest strategy ®0 a unique pure Nash equilibrium. R will give −𝑡+𝜖for arbitrarily small 𝜖> 0 to the winning proposal and 0 to others.

为免行文冗赘，我们在定理 5.1 中以单个世界来陈述结果，但它自然可推广到含多个世界的 Γ。

> For lack of clutter, we state our result in Theorem 5.1 in terms of a single world but it naturally extends to Γ with multiple worlds.

定理 5.1。考虑如第 5.1 节所述、拥有 𝐾≥2 个领导者的情形。定义与 MEV 增长相关的函数如下，

> Theorem 5.1. Consider a setting with 𝐾≥2 leaders as described in Section 5.1. Define a function related to MEV-growth as follows,

$$M e ( Δ ) - M e ( 0 )$$

$$𝐺 ( Δ ) =$$

$$M e ( 0 )$$

并假设

> and suppose that

𝐺(Δ) sup (1 −𝑒−𝑐ΨΔ) < 𝐾−1. Δ>0

其中 𝑐Ψ ≥ 0 是一个取决于网络分布 Ψ 的常数（具体而言，它是 Ψ 的“风险率”的一个下界）。

> where 𝑐Ψ ≥0 is a constant that depends on the network distributionΨ (in particular, it is a lower-bound on Ψ’s “hazard rate”).

那么，存在一个预算为零的响应式 R，使得 ®Δ = ®0（即所有领导者都采用 0 延迟）是唯一的纯纳什均衡。

> Then, there exists a responsive R with zero budget such that ®Δ = ®0(i.e., all leaders playing 0 delay) is the unique pure Nash equilibrium.

完整证明推迟到附录 A.3。注意，与之前一样，一个简单的推论是：通过增加领导者的数量，我们总能迫使上述不等式得到满足，从而激励采取 Δ = 0 的诚实策略。关于异构网络的注记。如果各领导者具有异构的时延（例如，某个领导者的网络连接优于其他领导者），一种保守的做法是沿用定理 5.1 的同一个界，但采用参与竞争的最慢领导者所对应的风险率。

> The full proof is deferred to Appendix A.3. Note that as before, a simple corollary is that by increasing the number of leaders, we can always force the above inequality to be satisfied, and consequently incentivize the honest strategy of playing Δ = 0. Remark on heterogeneous networks. If leaders have heterogeneous latencies (e.g., one leader is better connected than others), a conservative approach is to use the same bound as Theorem 5.1, but the hazard rate corresponding to the slowest leader competing.

下面的例子表明，这在实践中应该是足够的。

> Our example below shows that this should be sufficient in practice.

实际例子。我们在多领导者场景下考虑第 4.4 节中的具体例子。虽然 MEV 的方差很大，但保守起见，假设 eM(0) 为 0.041 ETH（参见 [39]），并且像之前一样以 6.5 × 10−3 ETH/s 线性增长 [29]。给定风险率 0.5（例如均值为 2 秒的指数网络时延），我们只需要 𝐾 = 2 个领导者即可激励 ®0 处的诚实均衡。即使采用保守的风险率 0.1（例如最慢领导者的网络时延为 10 秒），也只需要 𝐾 = 3。

> Practical example. We consider our concrete example from Section 4.4 in the context of multiple leaders. While MEV variance is large, conservatively, suppose that eM(0) is 0.041 ETH (c.f., [39]) and it grows linearly as before at 6.5 × 10−3 ETH/s [29]. Given hazard rate 0.5 (e.g., exponential network latency with mean 2 seconds), we only need 𝐾= 2 leaders to incentivize the honest equilibrium at ®0. Even using a conservative hazard rate of 0.1 (e.g., 10 second network latency for the slowest leader) requires only 𝐾= 3.

即使 MEV 呈超线性增长，我们发现也只需要少数几个领导者。具体而言，考虑 [39] 中的分析，该文将多项式 eM(Δ) = (−1.99Δ3 + 2.44Δ2 + 32.5Δ + 40.7) × 10−3 ETH 拟合到构建者实际提交的 MEV 出价上。对于这种情况，我们的结果表明 4 个相互竞争的领导者就足够了。注意，在所有情况下该机制所需的预算均为 0。

> Even with super-linear MEV, we find that only a few leaders are sufficient. Concretely, consider the analysis from [39] which fit the polynomial eM(Δ) = (−1.99Δ3 + 2.44Δ2 + 32.5Δ + 40.7) × 10−3 ETH to MEV bids submitted by builders in practice. For this, our result shows that 4 competing leaders are sufficient. Note that the budget required by the mechanism is 0 in all cases.

### 5.2 一个扩展：联合提议协议

> 5.2 An Extension: Joint Proposal Protocols

另一种方法是利用各领导者提出的不同提议来共同构造最终区块。例如，最终区块可以由足够多个单独提议中都存在的所有交易组成。这种设计常见于所谓的异步“无领导者”协议 [8, 19, 28]。为这类协议设计交易费机制（TFM），即在不同的提议者之间分配费用收入（参见 [18, 37]），是近来一个有趣的方向；然而在我们的响应性语境下，由于我们可以销毁所有可观察的费用收入，这与所获得的 MEV 相比不太相关。不幸的是，先前的工作并未说明不可观察的 MEV 如何被分割。我们提出一种现实的表述，并以此作为分析的基础。

> A different approach is to use the different proposals from leaders to jointly construct the final block. For example, the final block may consist of all transactions that are present in sufficiently many individual proposals. Such a design is commonly seen in so-called asynchronous “leaderless” protocols [8, 19, 28]. Transaction fee mechanism (TFM) design for such protocols, i.e., dividing fee revenue between different proposers, (c.f., [18, 37]) is an interesting recent direction; in our responsiveness context however, since we can burn all observable fee revenue, this is less relevant than the MEV received. Unfortunately, it is unclear within prior works how the unobservable MEV gets split. We propose one realistic formulation that we use as basis for our analysis.

联合提议协议中的 MEV 收入分割。考虑如下模型：与之前一样，每个领导者 𝑖 选择一个延迟 Δ𝑖，并得到一个考虑了网络时延的时间戳 Δ𝑖 + (𝜓𝑖 ∼ Ψ)。协议挑选时间戳最小的 𝜅 < 𝐾 个领导者作为“赢家”，共同构建最终区块。

> Dividing MEV revenue in joint-proposal protocols. Consider a model as follows: as before, each leader 𝑖chooses a delay Δ𝑖, and gets assigned a timestamp Δ𝑖+ (𝜓𝑖∼Ψ) that takes network latency into account. The protocol picks some 𝜅< 𝐾leaders, with the lowest timestamps, as “winners” to jointly build the final block.

MEV 按如下方式分配（对协议不可观察）：令 𝜄1, . . . , 𝜄𝜅 表示最先到达的 𝜅 个领导者的索引。那么，最早到达的领导者 𝜄1 获得 MEV eM(Δ𝜄1)，领导者 𝜄2 获得 eM(Δ𝜄2) − eM(Δ𝜄1)，依此类推。换言之，每个领导者获取截至其提议时刻的任何“剩余”MEV。如果 Δ𝜄2 < Δ𝜄1，但领导者 𝜄1 因网络延迟而更早到达，那么 𝜄2 获得不了任何 MEV。

> The MEV is distributed (unobservable to the protocol) as follows: let 𝜄1, . . . ,𝜄𝜅denote indices of the 𝜅earliest arriving leaders. Then, the earliest leader 𝜄1 gets MEV eM(Δ𝜄1), leader 𝜄2 gets eM(Δ𝜄2) −eM(Δ𝜄1) and so on. In other words, each leader captures any “leftover” MEV up to the time of its proposal. If Δ𝜄2 < Δ𝜄1 but leader 𝜄1 arrives earlier due to network delays, then then 𝜄2 gets no MEV.

简要结果。与第 5.1 节相比，联合提议情形下在 ®0 处唯一纳什均衡的条件变得更严格。等价的表述是，我们可能需要更大的 𝐾 来激励不延迟的诚实行为。这凸显了合作与竞争之间的权衡。我们推测，选择更大的 𝜅 可以带来更好的性能（因为更多领导者合作出块），但竞争更差，即需要更大的 𝐾 来激励响应式——这可能迫使 𝜅/𝐾 的比值受到约束。我们在附录 A.3 中给出简要直观说明，并将完整的博弈论分析留待未来工作。我们还在第 5.3 节中给出讨论。

> Brief results. Compared to Section 5.1, the condition for a unique Nash equilibrium at ®0 becomes stricter for joint-proposals. An equivalent framing is that we may need a larger 𝐾to incentivize the honest behavior of not delaying. This highlights a tradeoff between cooperation and competition. We posit that choosing a larger 𝜅can lead to better performance (since more leaders cooperate to build blocks), but worse competition, i.e., needs a larger 𝐾to incentivize responsiveness—this may force a bound on the ratio 𝜅/𝐾. We give brief intuition in Appendix A.3 and leave a full game-theoretic analysis to future work. We also provide a discussion in Section 5.3.

### 5.3 讨论

> 5.3 Discussion

带竞争的多领导者共识。我们工作的一个关键观察是：竞争本身有助于激励响应性。这促使我们设计纳入多个区块提议者之间竞争的共识协议。

> Multi-leader consensus with competition. A key observation in our work is that competition is inherently useful for incentivizing responsiveness. This motivates the design of consensus protocols that incorporate competition between multiple block proposers.

虽然一些现有协议涉及多方提议区块（例如基于 DAG 的协议 [6, 23, 36]），但如前所述，它们的目标不同，因此多个提议者通常并不相互竞争。就我们的目的而言，一个具有竞争性领导者的共识协议理想上应保证：较早的区块提议比更晚的提议更有可能被选中最终确定。这一性质带有顺序公平协议 [10, 24] 的意味，后者旨在按照交易被网络中多数节点接收的顺序来排序交易——一种“分布式先来先服务”。在这里，类似的性质需要针对区块提议而非用户交易来要求。

> While some existing protocols involve multiple parties proposing blocks (e.g., DAG-based protocols [6, 23, 36]), as mentioned earlier, their goals are different and accordingly the multiple proposers are generally not competing with each other. For our purposes, a consensus protocol with competing leaders would ideally guarantee that earlier block proposals are more likely to be chosen for finalization than later ones. This property has the flavor of order-fair protocols [10, 24] that aim to order transactions in the way they were received by a majority of the network—a kind of “distributed first-come-first-serve.” Here, an analogous property would be required for block proposals rather than user transactions.

我们将这类设计的探索，以及对领导者竞争在共识层面更广泛的探索，留待未来工作。

> We leave the exploration of such designs, as well as a broader consensus-level exploration of leader competition, to future work.

竞争与合作。领导者竞争的一个顾虑是努力被浪费——如果许多领导者提议了一个区块，但只有一个被确认，那么其他人使用的任何资源在最终产出意义上都在某种程度上被浪费了。另一方面，领导者合作在诚实情况下可能有更好的性能，但在激励攻击（如时序博弈）下可能失去其优势。

> Competition vs cooperation. One concern with leader competition is wasted effort—if many leaders propose a block, but only one gets confirmed, any resources used by others are to some extent wasted in terms of the final output. Leader cooperation, on the other hand, can have better performance in the honest case, but it may lose its advantages under incentive attacks (such as timing games).

这种形式的权衡存在于例如抗审查性 [1, 13] 中。

> Tradeoffs of this form exist for e.g., censorship-resistance [1, 13].

一个有趣的开放方向是设计能够在各方之间的合作与竞争之间取得平衡的共识协议。

> An interesting open direction is to design consensus protocols that balance both cooperation and competition between parties.

这将使人们能够恰当地权衡性能与激励相容性之间的取舍。

> This would allow for appropriately navigating tradeoffs between performance and incentive-compatibility.

### 结论

> Conclusion

我们提出了一个用于设计响应式机制的框架，以激励共识协议中的响应性并遏制时序博弈。对于单领导者协议，我们给出了此类响应式机制所需预算的一般下界，并针对若干不同设定给出了显式构造。随后我们研究了多领导者设计，以展示其通过领导者竞争来激励响应性的根本优势。

> We presented a framework for designing responsive mechanisms to incentivize responsiveness in consensus protocols and deter timing games. For single-leader protocols, we showed a general lower bound on the budget required for such responsive mechanisms, and explicit constructions for a number of different settings. We then investigated multi-leader designs to show their fundamental advantage in incentivizing responsiveness through leader competition.

### 参考文献

> References

> [1] Ittai Abraham, Yuval Efron, and Ling Ren. 2025. The Latency Cost Of Censorship Resistance. Cryptology ePrint Archive, Paper 2025/2136. https://eprint.iacr.org/2025/2136

> [2] Kaya Alpturer, Kushal Babel, and Aditya Saraf. 2025. Timing Games in Responsive Consensus Protocols. arXiv:2510.25144

> [3] Kaya Alpturer and S. Matthew Weinberg. 2024. Optimal RANDAO Manipulation in Ethereum. In AFT. 10:1–10:21.

> [4] Yackolley Amoussou-Guenou, Bruno Biais, Maria Potop-Butucaru, and Sara Tucci Piergiovanni. 2020. Rational vs Byzantine Players in Consensus-based Blockchains. In AAMAS. International Foundation for Autonomous Agents and Multiagent Systems, 43–51.

> [5] Hagit Attiya, Cynthia Dwork, Nancy A. Lynch, and Larry J. Stockmeyer. 1994. Bounds on the Time to Reach Agreement in the Presence of Timing Uncertainty. J. ACM 41, 1 (1994), 122–152.

> [6] Kushal Babel, Andrey Chursin, George Danezis, Anastasios Kichidis, Lefteris Kokoris-Kogias, Arun Koshy, Alberto Sonnino, and Mingwei Tian. 2025. Mysticeti: Reaching the Latency Limits with Uncertified DAGs. In NDSS.

> [7] Kushal Babel, Philip Daian, Mahimna Kelkar, and Ari Juels. 2023. Clockwork Finance: Automated Analysis of Economic Security in Smart Contracts. In IEEE S&P. 2499–2516.

> [8] Michael Ben-Or. 1985. Fast Asynchronous Byzantine Agreement (Extended Abstract). In PODC. ACM, 149–151.

> [9] Jonah Brown-Cohen, Arvind Narayanan, Alexandros Psomas, and S. Matthew Weinberg. 2019. Formal Barriers to Longest-Chain Proof-of-Stake Protocols. In EC. ACM, 459–473.

> [10] Christian Cachin, Jovana Micic, and Nathalie Steinhauer. 2022. Quick Order Fairness. In FC. 316–333.

> [11] ChorusOne Team. 2025. Timing Games on Solana: Validator Incentives, Network Impacts, and Agave’s Hidden Inefficiencies. https://x.com/ChorusOne/status/1955615856580301252

> [12] Philip Daian, Steven Goldfeder, Tyler Kell, Yunqi Li, Xueyuan Zhao, Iddo Bentov, Lorenz Breidenbach, and Ari Juels. 2020. Flash Boys 2.0: Frontrunning in Decentralized Exchanges, Miner Extractable Value, and Consensus Instability. In IEEE S&P. 585–602.

> [13] Fatima Elsheimy, Ioannis Kaklamanis, Sarisht Wadhwa, Charalampos Papamanthou, and Fan Zhang. 2026. Censorship Resistance vs Throughput in Multi-Proposer BFT Protocols. Cryptology ePrint Archive, Paper 2026/126. https://eprint.iacr.org/2026/126

> [14] Ethereum Foundation. 2026. How The Merge impacted ETH supply. https: //ethereum.org/roadmap/merge/issuance/.

> [15] Ittay Eyal and Emin Gün Sirer. 2018. Majority is not enough: bitcoin mining is vulnerable. Commun. ACM 61, 7 (2018), 95–102.

> [16] Flashbots and Robert Miller. 2022. MEV and the Limits of Scaling. https://writings. flashbots.net/mev-and-the-limits-of-scaling

> [17] Robin Fritsch, Maria Inês Silva, Akaki Mamageishvili, Benjamin Livshits, and Edward W. Felten. 2025. MEV Capture Through Time-Advantaged Arbitrage. In MARBLE (Lecture Notes in Operations Research). Springer, 1–22.

> [18] Pranav Garimidi, Lioba Heimbach, and Tim Roughgarden. 2025. Transaction Fee Mechanism Design for Leaderless Blockchain Protocols. In FC. 20–35.

> [19] Bingyong Guo, Zhenliang Lu, Qiang Tang, Jing Xu, and Zhenfeng Zhang. 2020. Dumbo: Faster Asynchronous BFT Protocols. In CCS. 803–818.

> [20] Hanna Halaburda, Zhiguo He, and Jiasun Li. 2021. An Economic Model of Consensus on Distributed Ledgers. Technical Report.

> [21] Mohammad Mussadiq Jalalzai, Kushal Babel, Jovan Komatovic, Tobias Klenze, Sourav Das, Fatima Elsheimy, Mike Setrin, John Bergschneider, and Babak Gilkalaye. 2026. MonadBFT: Fast, Responsive, Fork-Resistant Streamlined Consensus. arXiv:2502.20692 [cs.DC] https://arxiv.org/abs/2502.20692

> [22] Dakai Kang, Suyash Gupta, Dahlia Malkhi, and Mohammad Sadoghi. 2025. HotStuff-1: Linear Consensus with One-Phase Speculation. Proc. ACM Manag. Data 3, 3 (2025), 171:1–171:29.

> [23] Idit Keidar, Oded Naor, Ouri Poupko, and Ehud Shapiro. 2023. Cordial Miners: Fast and Efficient Consensus for Every Eventuality. In DISC (LIPIcs). Schloss Dagstuhl - Leibniz-Zentrum für Informatik, 26:1–26:22.

> [24] Mahimna Kelkar, Fan Zhang, Steven Goldfeder, and Ari Juels. 2020. Order- Fairness for Byzantine Consensus. In CRYPTO. 451–480.

> [25] Quentin Kniep, Jakub Sliwinski, and Roger Wattenhofer. 2025. Solana Alpenglow Consensus. https://drive.google.com/file/d/1Rlr3PdHsBmPahOInP6-Pl0bMzdayltdV/view

> [26] Jason Milionis, Ciamac C. Moallemi, and Tim Roughgarden. 2024. Automated Market Making and Arbitrage Profits in the Presence of Fees. In FC (1) (Lecture Notes in Computer Science). Springer, 159–171.

> [27] Andrew Miller, Ahmed E. Kosba, Jonathan Katz, and Elaine Shi. 2015. Nonoutsourceable Scratch-Off Puzzles to Discourage Bitcoin Mining Coalitions. In CCS. ACM, 680–691.

> [28] Andrew Miller, Yu Xia, Kyle Croman, Elaine Shi, and Dawn Song. 2016. The Honey Badger of BFT Protocols. In CCS. 31–42.

> [29] Burak Öz, Benjamin Kraner, Nicolò Vallarano, Bingle Stegmann Kruger, Florian Matthes, and Claudio Juan Tessone. 2023. Time Moves Faster When There is Nothing You Anticipate: The Role of Time in MEV Rewards. In DeFi@CCS. ACM, 1–8.

> [30] Rafael Pass and Elaine Shi. 2017. Hybrid Consensus: Efficient Consensus in the Permissionless Model. In DISC (LIPIcs). Schloss Dagstuhl - Leibniz-Zentrum für Informatik, 39:1–39:16.

> [31] Rafael Pass and Elaine Shi. 2018. Thunderella: Blockchains with Optimistic Instant Confirmation. In EUROCRYPT (2) (Lecture Notes in Computer Science). Springer, 3–33.

> [32] Kaihua Qin, Liyi Zhou, and Arthur Gervais. 2022. Quantifying Blockchain Extractable Value: How dark is the forest?. In IEEE S&P. 198–214.

> [33] Ayelet Sapirshtein, Yonatan Sompolinsky, and Aviv Zohar. 2016. Optimal Selfish Mining Strategies in Bitcoin. In Financial Cryptography (Lecture Notes in Computer Science). Springer, 515–532.

> [34] Caspar Schwarz-Schilling. 2022. Retroactive proposer rewards. https://notes. ethereum.org/@casparschwa/S1vcyXZL9

> [35] Caspar Schwarz-Schilling, Fahad Saleh, Thomas Thiery, Jennifer Pan, Nihar Shah, and Barnabé Monnot. 2023. Time Is Money: Strategic Timing Games in Proof-Of-Stake Protocols. In AFT (LIPIcs). Schloss Dagstuhl - Leibniz-Zentrum für Informatik, 30:1–30:17.

> [36] Alexander Spiegelman, Neil Giridharan, Alberto Sonnino, and Lefteris Kokoris- Kogias. 2022. Bullshark: DAG BFT Protocols Made Practical. In CCS. ACM, 2705–2718.

> [37] Aikaterini-Panagiota Stouka, Julian Ma, and Thomas Thiery. 2025. Multiple Proposer Transaction Fee Mechanism Design: Robust Incentives Against Censorship and Bribery. arXiv:2505.13751

> [38] Weijie Sun, Zihuan Xu, Wangze Ni, and Lei Chen. 2025. InTime: Towards Performance Predictability In Byzantine Fault Tolerant Proof-of-Stake Consensus. Proc. ACM Manag. Data 3, 1 (2025), 47:1–47:27.

> [39] Anton Wahrstätter, Liyi Zhou, Kaihua Qin, Davor Svetinovic, and Arthur Gervais. 2023. Time to Bribe: Measuring Block Construction Market. IACR Cryptol. ePrint Arch. 2023 (2023), 760.

> [40] Aviv Yaish, Gilad Stern, and Aviv Zohar. 2023. Uncle Maker: (Time)Stamping Out The Competition in Ethereum. In CCS. ACM, 135–149.

> [41] Maofan Yin, Dahlia Malkhi, Michael K. Reiter, Guy Golan-Gueta, and Ittai Abraham. 2019. HotStuff: BFT Consensus with Linearity and Responsiveness. In PODC. ACM, 347–356.

> [42] Liyi Zhou, Kaihua Qin, Christof Ferreira Torres, Duc V Le, and Arthur Gervais. 2021. High-Frequency Trading on Decentralized On-Chain Exchanges. In IEEE S&P. 428–445.

### A 推迟的证明

> A Deferred Proofs

在本附录中，我们给出正文中被推迟证明的详细内容。

> In this appendix, we detail proofs deferred from the main body.

A.1 二选一模型（第 3 节）

> A.1 Two-Choice Model (Section 3)

A.1.1 可检测场景。

> A.1.1 Detectable settings.

定理 3.4 的证明。对于始终响应性，回顾第一个条件是：对所有 𝑡0, 𝑚0，有 Rearly(𝑡0) > −𝑡0 − 𝑚0。由于 𝑚0 ≥ 0，

> Proof of Theorem 3.4. For always responsiveness, recall that the first condition is Rearly(𝑡0) > −𝑡0−𝑚0 for all 𝑡0,𝑚0. Since𝑚0 ≥0,
这可以改写为

> this can be rewritten as

$$R _{\text{early}} ( 𝑡 _{0} ) > - 𝑡 _{0}$$

现在，给定 Rearly，第二个响应性条件等价于：对所有 (𝑡0, 𝑡1) 与 (𝑚0, 𝑚1)，有 Rlate(𝑡1) < Rearly(𝑡0) + (𝑡0 − 𝑡1) − (𝑚1 − 𝑚0)。由于 𝑚1 − 𝑚0 ≤ 𝑚+

> Now, given Rearly, the second responsiveness condition is equivalent to Rlate(𝑡1) < Rearly(𝑡0) + (𝑡0 −𝑡1) −(𝑚1 −𝑚0) for all (𝑡0,𝑡1) and(𝑚0,𝑚1). Since 𝑚1 −𝑚0 ≤𝑚+
给定 Γ，我们可以将其改写为

> Γ is given, we can rewrite this as

$$R _{\text{late}} ( 𝑡 _{1} ) < R _{\text{early}} ( 𝑡 _{0} ) + ( 𝑡 _{0} - 𝑡 _{1} ) - 𝑚 ^{+} _{Γ}$$

对所有 (𝑡0, 𝑡1)。现在，这恰好当 Rlate(𝑡1) 严格小于右端在所有 𝑡0 上的下确界时成立。于是得到，

> for all (𝑡0,𝑡1). Now, this is guaranteed exactly when Rlate(𝑡1) is strictly less than the infimum of the RHS over all 𝑡0. This gives,

−𝑡1 −𝑚+

Rlate(𝑡1) < inf Rearly(𝑡0) + 𝑡0

对所有 𝑡1，这正是定理陈述中 R 具有响应性所需的条件。现在，考虑前面提到的奖励 Rearly(𝑡) = −𝑡 + 𝜀 与 Rlate(𝑡) = −𝑡 − 𝑚+

> for all 𝑡1, which are exactly the conditions in the theorem statement for R to be responsive. Now, consider the previously mentioned reward Rearly(𝑡) = −𝑡+𝜀and Rlate(𝑡) = −𝑡−𝑚+
Γ，对任意 𝜀 > 0。注意该机制的预算为

> Γ for any 𝜀> 0. Observe that this has budget

𝑚+Γ + 𝜀，即任何形式如上的 R 的下确界为 𝑚+

> 𝑚+ Γ + 𝜀, i.e., the infimum of any R of this form is 𝑚+

$$_{Γ} .$$

我们现在证明：任何预算小于 𝑚+

> We now show that any reward with smaller budget than 𝑚+

Γ 的奖励都不可能是响应式的。考虑任意响应式 R′。那么注意，

> Γ cannot be responsive. Consider any responsive R′. Then, observe that

把定理陈述中的两个性质结合起来，我们可知 Rlate(𝑡1) < −𝑡1 −𝑚+

> putting the two properties from the theorem statement together, we know Rlate(𝑡1) < −𝑡1 −𝑚+

Γ，从而，

> Γ and consequently,

$$U ^{\text{leader}} _{( T , M )} ( \text{late} ) < 𝑚 _{1} - 𝑚 ^{+} _{Γ}$$

对所有 𝑚1 ≥ 0 成立。进而 budget(R) > 𝑚+

> for all 𝑚1 ≥0. In turn, budget(R) > 𝑚+

Γ，这与假设矛盾。

> Γ which is a contradiction.

□ A.1.2 无 MEV 的不可探测设定。

> □ A.1.2 Undetectable setting with no MEV.

定理 A.1。考虑一个不可探测设定 Γ，它只包含 M = 0 的世界（即没有未知的外生效用 / MEV）。

> Theorem A.1. Consider an undetectable setting Γ that only contains worlds with M = 0 (i.e., no unknown exogenous utility / MEV).

奖励函数 R 关于 Γ 总是响应式的，当且仅当它具有形式 R(𝑡) = −𝑡+𝑔(𝑡)，其中 𝑔: R≥0 →R≥0 严格递减。

> A reward function R is always responsive w.r.t. Γ if and only if it has the form R(𝑡) = −𝑡+𝑔(𝑡) where 𝑔: R≥0 →R≥0 is strictly decreasing.

证明。考虑一个「总是响应」的奖励 R。由于

> Proof. Consider a reward R that is always responsive. Since

由于不存在 MEV，响应性的第二个条件等价于对所有 (𝑡0,𝑡1) 都有 𝑡0 + R(𝑡0) > 𝑡1 + R(𝑡1)。现在定义 𝑔(𝑡) = R(𝑡) +𝑡，并把前一个条件改写为 𝑔(𝑡0) > 𝑔(𝑡1)，其中 𝑡0 < 𝑡1。换言之，𝑔 严格递减。

> there is no MEV, the second condition for responsiveness is equivalent to 𝑡0 + R(𝑡0) > 𝑡1 + R(𝑡1) for all (𝑡0,𝑡1). Now, define 𝑔(𝑡) = R(𝑡) +𝑡and rewrite the previous condition as𝑔(𝑡0) > 𝑔(𝑡1) where 𝑡0 < 𝑡1. In other words, 𝑔is strictly decreasing.

进一步注意，响应性的第一个条件等价于 𝑔(𝑡) > 0。因此，R 是响应式的，当且仅当它具有形式 R(𝑡) = −𝑡+ 𝑔(𝑡)，其中 𝑔 严格递减。□

> Note further that the first condition for responsiveness is equivalent to 𝑔(𝑡) > 0. In effect, R is responsive if and only if it has the form R(𝑡) = −𝑡+ 𝑔(𝑡) where 𝑔is strictly decreasing. □

### A.2 单领导者的一般模型

> A.2 General Model for a Single Leader

(Section 4)

本附录详细展开第 4 节的结果。

> This appendix expands on results from Section 4.

A.2.1 MEV 无界导致预算无限。

> A.2.1 Unbounded MEV leads to infinite budget.

引理 A.2。在期望 MEV 𝑚∗ Γ（见第 4.1 节）无界的设定中，没有任何奖励 R 能是响应式的。

> Lemma A.2. No reward R can be responsive in settings where the expected MEV 𝑚∗ Γ (see Section 4.1) is unbounded.

证明。只需在对机制最有利的设定——即 Δ 完全可检测（𝜒Δ = Δ）时——证明这种不可能性即可。首先注意，𝑚∗ Γ 无界的唯一可能是 limΔ→∞𝑚∗ Γ(Δ) = ∞。设 R 为任意具有有限预算 𝐵 的奖励。现在，由于 𝑚∗ Γ 无界，存在足够大的 Δ′，使得 𝑚∗ Γ(Δ′) −𝑚∗ Γ(0) > 𝐵，从而在 Γ 中存在某个世界满足 eM(Δ′) −eM(0) > 𝐵。因此，仅凭预算 𝐵，无法阻止领导者选择 Δ′ 而非 0 时延。□

> Proof. It is sufficient to prove this impossibility in the setting easiest for the mechanism—that is, when Δ is perfectly detectable(𝜒Δ = Δ). First, observe that the only way 𝑚∗ Γ is unbounded is if limΔ→∞𝑚∗ Γ(Δ) = ∞. Let R be any reward with a finite budget 𝐵. Now, since 𝑚∗ Γ is unbounded, there exists a sufficiently large Δ′ such that 𝑚∗ Γ(Δ′) −𝑚∗ Γ(0) > 𝐵, and as a result, some world in Γ where eM(Δ′) −eM(0) >𝐵. Therefore, it is not possible to prevent the leader from choosingΔ′ over a delay of 0 with a budget of only 𝐵. □
A.2.2 完全可检测的设定。

> A.2.2 Fully detectable setting.

定理 4.2 的证明。考虑如下的 R：

> Proof of Theorem 4.2. Consider the following R:

$$R(t,d) = \begin{cases} -t + \epsilon & d \le \delta \\ -t - b_\delta & d > \delta \end{cases}$$

其中 𝜖 > 0 任意小。为说明该奖励是 𝛿-响应的，注意按构造，对任意 Δ1 ≤ 𝛿 与 Δ2 > 𝛿，都有

> where 𝜖> 0 is arbitrarily small. To see that this is 𝛿-responsive, observe that by construction, for any Δ1 ≤𝛿and Δ2 > 𝛿, we have

$$\text{EU} ^{\text{leader}} ( Δ _{2} ) < 0 < \text{EU} ^{\text{leader}} ( Δ _{1} )$$

这直接给出 𝛿-响应性。此外，容易看出

> which directly gives 𝛿-responsiveness. Further, it is easy to see that

预算至多为 𝑏𝛿，因为这是所施加的最大惩罚

> the budget is at most 𝑏𝛿since this is the maximum penalty imposed

于领导者。□

> on the leader. □

A.2.3 带阈值检测的设定。

> A.2.3 Setting with threshold detection.

定理 A.3。考虑阈值检测设定（见第 4.2 节）。存在一个预算为 𝐵 的 𝛿-响应奖励 R，其中

> Theorem A.3. Consider the threshold detection setting (see Section 4.2). There exists a 𝛿-responsive reward R with budget 𝐵where

$$B = \sup_{w \in \Gamma} \sup_{\Delta > \delta} \frac{m^*_w(\Delta) - m^*_w(\delta)}{\Pr_{d \sim \chi_\Delta}[d = L]}$$

证明。具体地，定义 R 为：

> Proof. Concretely, define R as:

( −𝑡+ 𝜖 if 𝑑= 0 (early)

$$R ( 𝑡,𝑑 ) =$$

$$- 𝑡 - 𝐵 \text{if} 𝑑 = 𝐷 ( \text{late} )$$

其中 𝜖 > 0 任意小。首先注意，对 Δ ≤ 𝛿，领导者获得正效用（因为它总被检测为提前）。现在，对任意世界 𝑤 与 Δ > 𝛿，领导者以概率 𝑝late = Pr_{𝑑∼𝜒Δ}[𝑑 = 𝐿] 被检测为延迟并受罚 𝐵。因此，

> where 𝜖> 0 is arbitrarily small. First, observe that the leader receives positive utility for Δ ≤𝛿(since it is always detected as early). Now, for any world 𝑤and Δ > 𝛿, the leader is detected as late with probability 𝑝late = Pr𝑑∼𝜒Δ [𝑑= 𝐿] and penalized 𝐵. Therefore,
其期望效用为：

> it’s expected utility is:

EUleader(Δ) ≤𝑚∗ 𝑤(Δ) −𝑝late · 𝐵 < 𝑚∗ 𝑤(Δ) −[𝑚∗ 𝑤(Δ) −𝑚∗ 𝑤(𝛿)]= 𝑚∗ 𝑤(𝛿)

因此，领导者宁愿选择 𝛿 而不是任何 Δ > 𝛿。换言之，R 是 𝛿-响应式的。□

> Then, the leader prefers to play 𝛿over any Δ > 𝛿. In other words, R is 𝛿-responsive. □

A.2.4 仅知道网络均值时没有有限预算。

> A.2.4 No finite budget with only network mean known.

定理 4.4 的证明。考虑某个特定的世界 𝑤。现在固定任意 Δ◦> 𝛿，使得 𝑚∗ 𝑤(Δ◦) −𝑚∗ 𝑤(0) > 0，并固定任意 𝑧。

> Proof of Theorem 4.4. Consider a particular world 𝑤. Now, fix any Δ◦> 𝛿with 𝑚∗ 𝑤(Δ◦) −𝑚∗ 𝑤(0) > 0 and any fixed 𝑧.

现在的想法是设计 𝜒Δ◦ 与 𝜒0，使其几乎全部概率质量

> The idea now is to design 𝜒Δ◦and 𝜒0 to have almost all probability

集中在 𝑧 处，同时仍保持均值等于给定的 𝜏。

> mass at 𝑧while still keeping the mean tied to the given 𝜏.

具体而言，对任意 𝐶> |𝜏(Δ◦) −𝜏(0)|，定义 𝜒𝐶 0 与 𝜒𝐶 Δ◦ 如下：

> In particular, for any 𝐶> |𝜏(Δ◦) −𝜏(0)|, define 𝜒𝐶 0 and 𝜒𝐶 Δ◦as

如下：

> follows:

- 𝜒𝐶 0 以概率 1−1/𝐶 输出 𝑧、以概率 1/𝐶 输出 𝑦0，其中 𝑦0 的取值使均值为 𝜏(0)，即

> 𝜒𝐶 0 outputs 𝑧with probability 1−1/𝐶and𝑦0 with probability 1/𝐶where 𝑦0 is set to make the mean 𝜏(0), i.e.,

$$𝑦 _{0} = 𝐶𝜏 ( 0 ) - 𝐶𝑧 + 𝑧.$$

- 𝜒𝐶 Δ◦ 类似地以概率 1 −1/𝐶 输出 𝑧，否则输出 𝑦1，其中 𝑦1 的取值使均值为 𝜏(Δ◦)。

> 𝜒𝐶 Δ◦similarly outputs 𝑧with probability 1 −1/𝐶and 𝑦1 otherwise where 𝑦1 is set to make the mean 𝜏(Δ◦).

注意，由于除均值之外没有任何限制，对所有 𝐶，Γ 都包含一个与 𝑤 相同、但分布族为 {𝜒𝐶} 的世界。

> Note that since there are no restrictions other than on the mean, for all 𝐶, Γ contains a world identical to 𝑤but with the family {𝜒𝐶}.

现在容易看出 TVD(𝜒𝐶 0 , 𝜒𝐶 Δ◦) ≤1/𝐶，因此

> Now, it is easy to see that TVD(𝜒𝐶 0 , 𝜒𝐶 Δ◦) ≤1/𝐶and therefore the

对所有 𝐶 的下确界为 0。于是，通过使用定理 4.3 的下界，

> infimum over all𝐶is 0. As a consequence, by using the lower bound

根据定理 4.3 的下界，我们得出结论：需要无限预算的，正是

> from Theorem 4.3, we conclude that infinite budget is required for

（承上）任何响应式 R。□

> any responsive R. □

A.2.5 已知均值与有界方差下的预算。

> A.2.5 Budget with known mean and bounded variance.

定理 4.5 的证明。回忆我们的设定满足 𝜒Δ =Δ + 𝜀，其中 E[𝜀] = 0 且 Var(𝜀) ≤𝜎2。令 𝛾 如定理陈述中所定义，并定义 𝑐(𝑑) 为将 𝑑+ 4𝜎“裁剪”到区间 [0, 8𝜎]，即

> Proof of Theorem 4.5. Recall that our setting is such that 𝜒Δ =Δ + 𝜀with E[𝜀] = 0 and Var(𝜀) ≤𝜎2. Let 𝛾be as defined in the theorem statement and define 𝑐(𝑑) as 𝑑+ 4𝜎“clipped” to the range[0, 8𝜎], i.e.,

$$𝑐 ( 𝑑 ) = \text{max} ( 0 , \text{min} ( 𝑑 + 4 𝜎, 8 𝜎 )) .$$

回忆 𝑀∗ Γ 是函数 𝑚∗ Γ(Δ) 的上确界。考虑任意小的 𝜈> 0（这只是为了使 Δ = 0 的效用

> Recall that 𝑀∗ Γ is the supremum of the function 𝑚∗ Γ(Δ). Consider arbitrarily small 𝜈> 0 (this is just for making the utility for Δ = 0

严格为正），并将奖励机制定义为

> strictly positive) and define the reward mechanism as

$$R ( 𝑡,𝑑 ) = - 𝑡 - 𝛼 \cdot 𝑐 ( 𝑑 ) + 𝜈$$

其中 𝛼 = max(2𝛾, 𝑀∗ Γ/𝜎)。我们证明 R 以 𝐵 = max(16𝜎𝛾, 8𝑀∗ Γ) 给出的预算实现 0-响应性。首先，定义 𝑃(𝑑) 为依赖于 𝑐(𝑑) 的项，使得 R(𝑡,𝑑) = −𝑡−𝑃(𝑑) + 𝑎。情形 1：Δ ∈ (0, 2𝜎)。定义事件 E 使得 𝜀 ∈ [−4𝜎, 4𝜎−Δ]。

> where𝛼= max(2𝛾, 𝑀∗ Γ/𝜎). We show that R achieves 0-responsiveness with budget given by 𝐵= max(16𝜎𝛾, 8𝑀∗ Γ). First, define 𝑃(𝑑) as the term that depends on 𝑐(𝑑) such that R(𝑡,𝑑) = −𝑡−𝑃(𝑑) + 𝑎. Case 1: Δ ∈(0, 2𝜎). Define the event E such that 𝜀∈[−4𝜎, 4𝜎−Δ].

在 E 中，𝜀 与 Δ + 𝜀 均落在 [−4𝜎, 4𝜎] 内，此处 𝑃(𝑑) 为线性且斜率为 𝛼。因此，在该区域内，𝑃(Δ + 𝜀) −𝑃(𝜀) = 𝛼Δ。此外，即使在记为 E◦ 的补集区域上，𝑃 也非递减。我们现在使用切比雪夫不等式得到，

> In E, both 𝜀and Δ + 𝜀lie in [−4𝜎, 4𝜎] where 𝑃(𝑑) is linear with slope 𝛼. Therefore, in this region, 𝑃(Δ + 𝜀) −𝑃(𝜀) = 𝛼Δ Further, even on the complement region denoted by E◦, 𝑃is non-decreasing. We now use Chebyshev’s inequality to get,

$$\Pr[\varepsilon < -4\sigma] \le \Pr[|\varepsilon| > 4\sigma] \le \frac{\sigma^2}{(4\sigma)^2} = \frac{1}{16}$$

对于 Δ ≤2𝜎，即 4𝜎−Δ ≥2𝜎，我们有，

> For Δ ≤2𝜎, i.e., 4𝜎−Δ ≥2𝜎, we have,

$$\Pr[\varepsilon > 4\sigma - \Delta] \le \Pr[\varepsilon > 2\sigma] \le \Pr[|\varepsilon| > 2\sigma] \le \frac{\sigma^2}{(2\sigma)^2} = \frac{1}{4}$$

取并集界可得补集 E◦ 的概率至多为 5/16。换言之，Pr[E] ≥1 −(5/16) > 1/2。

> Taking the union bound gives us the probability of the complement E◦to be at most 5/16. In other words, Pr[E] ≥1 −(5/16) > 1/2.

Now,

$$E [ 𝑃 ( Δ + 𝜀 ) - 𝑃 ( 𝜀 )] > 𝛼 Δ \cdot \text{Pr} [ E ] + 0 \cdot \text{Pr} [ E ^{◦} ] \ge 𝛾 Δ$$

注意，由 𝛾 的定义有 𝛾Δ ≥𝑚∗ 𝑤(Δ) −𝑚∗ 𝑤(0)。此外，𝛾 是有限的，因为已给定 𝑚∗ 𝑤(·) 在 Δ = 0 处的导数

> Note that 𝛾Δ ≥𝑚∗ 𝑤(Δ) −𝑚∗ 𝑤(0) from the definition of 𝛾. Moreover,𝛾is finite since we are given that the derivative of 𝑚∗ 𝑤(·) at Δ = 0
是有限的。因此，

> is finite. As a consequence,

EUleader(0) = 𝑚∗ 𝑤(0) −E𝜀[𝑃(𝜖)] + 𝜈 > 𝑚∗ 𝑤(Δ) −E𝜀[𝑃(Δ + 𝜀)] + 𝜈 = EUleader(Δ)

即，对于 Δ ∈(0, 2𝜎) 的情形，R 是 0-响应式的。

> i.e., R is 0-responsive for the case of Δ ∈(0, 2𝜎).

情形 2：Δ > 2𝜎。对于任意 Δ > 2𝜎，同样由于 𝑃(𝑑) 非递减，

> Case 2: Δ > 2𝜎. For any Δ > 2𝜎, again since 𝑃(𝑑) is non-decreasing,

可得

> we get

$$E [ 𝑃 ( Δ + 𝜀 )] - 𝑃 ( 𝜀 )] \ge E [ 𝑃 ( 2 𝜎 + 𝜀 ) - 𝑃 ( 𝜀 )]$$

由情形（1）的分析可知，该式 ≥ (α·2σ)/2 = ασ。

> which is ≥ (α·2σ)/2 = ασ from the analysis in case (1).

对于区域 Δ > 2𝜎 中的 0-响应性，注意到需要使 𝛼𝜎 大于 𝑚∗ 𝑤(Δ) −𝑚∗ 𝑤(0)。由于 𝑚∗ 𝑤(Δ) −𝑚∗ 𝑤(0) ≤𝑀∗ Γ，只需 𝛼𝜎≥𝑀∗ Γ，而这由构造保证成立。

> For 0-responsiveness in the region Δ > 2𝜎, observe that we need to have 𝛼𝜎be larger than 𝑚∗ 𝑤(Δ) −𝑚∗ 𝑤(0). Since 𝑚∗ 𝑤(Δ) −𝑚∗ 𝑤(0) ≤𝑀∗ Γ, it is sufficient to have 𝛼𝜎≥𝑀∗ Γ, which holds by construction.

将两种情形结合起来即完成证明。注意预算恰好为 8𝜎𝛼= max{16𝜎𝛾, 8𝑀∗ Γ}。□

> Putting the two cases together completes the proof. Notice that the budget is exactly 8𝜎𝛼= max{16𝜎𝛾, 8𝑀∗ Γ}. □

A.2.6 已知网络分布下的匹配上界。

> A.2.6 Matching upper bound with known network distribution.

定理 A.4。考虑具有单一世界的 Γ，其中 𝜒Δ = Δ+(𝜓∼Ψ)，且 Ψ 的 pdf 𝑓Ψ 已知。定义 𝐵∗ 为高于定理 4.3 下界的任意小值，并假设它在 Δ∗ 处唯一取得。令 I𝑑 表示 𝑓Ψ(𝑑−Δ∗) > 𝑓Ψ(𝑑) 的指示变量。定义

> Theorem A.4. Consider Γ with a single world where 𝜒Δ = Δ+(𝜓∼Ψ) and the pdf 𝑓Ψ of Ψ is known. Define 𝐵∗that is any arbitrarily small value above the lower-bound from Theorem 4.3 and suppose that it is achieved uniquely at Δ∗. Let I𝑑denote the indicator variable that 𝑓Ψ(𝑑−Δ∗) > 𝑓Ψ(𝑑). Define

$$𝑅 ( 𝑡,𝑑 ) = - 𝑡 - I _{𝑑} \cdot 𝐵 ^{\ast}$$

则 𝑅(𝑡,𝑑) 是 0-响应式的。

> Then, 𝑅(𝑡,𝑑) is 0-responsive.

证明。固定任意 Δ◦ > 0 并定义区域

> Proof. Fix any Δ◦> 0 and define the region

$$𝐻 _{Δ ◦} = \{ 𝑑 : 𝑓 _{Ψ} ( 𝑑 - Δ ^{◦} ) > 𝑓 _{Ψ} ( 𝑑 )\} .$$

Now,

E𝑑∼𝜒◦ Δ [𝑃(𝑑)] −E𝑑∼𝜒0 [𝑃(𝑑)] = 𝐵∗· (Pr[𝜓+ Δ◦∈𝐻Δ◦] −Pr[𝜓∈𝐻Δ◦])= 𝐵∗· TVD(𝜒0, 𝜒Δ◦) > 𝑚∗ 𝑤(Δ◦) −𝑚∗(0). (3)

其中第二步是因为 𝐻Δ◦ 是最大正区域

> where the second step is because 𝐻Δ◦is the maximal positive region

与定理 4.3 的证明完全相同的思路。这意味着

> exactly the same way as the proof of Theorem 4.3. This implies that

EU(0) > EU(Δ◦)，且由于这对任意 Δ◦> 0 都成立，我们得出

> EU(0) > EU(Δ◦) and since this holds for any Δ◦> 0, we conclude

R 是 0-响应式的。□

> that R is 0-responsive. □

A.3 通用多领导者模型（第 5 节）

> A.3 General Multi-Leader Model (Section 5)

A.3.1 最早提案设计在 ®0 处的诚实均衡。

> A.3.1 Honest Equilibrium at ®0 for earliest proposal designs.

定理 5.1 的证明。令 𝑓= 𝑓Ψ 与 𝐹= 𝐹Ψ 分别表示 Ψ 的（可能未知的）pdf 与 CDF，𝐹= 1 −𝐹Ψ 表示“生存函数”。风险率由 ℎ(𝑥) = 𝑓/𝐹 给出，其中𝑐Ψ ≤ℎ(𝑥) 对所有 𝑥 成立。

> Proof of Theorem 5.1. Let 𝑓= 𝑓Ψ and 𝐹= 𝐹Ψ denote the (potentially unknown) pdf and CDF of Ψ and 𝐹= 1 −𝐹Ψ denote the“survival function.” The hazard rate is given by ℎ(𝑥) = 𝑓/𝐹with𝑐Ψ ≤ℎ(𝑥) for all 𝑥.

我们把证明分为如下四个部分：在前两部分中，

> We split the proof into four parts as follows: in the first two parts,

我们给出一些有用的准备工作。接下来，我们建立 ®0 处 Nash 均衡的存在性。最后，我们证明唯一性。

> we provide some helpful setup. Next, we establish existence of the Nash equilibrium at ®0. Finally, we prove uniqueness.

- 准备工作 我们首先定义两个有用的函数 𝑃(Δ) 与 𝑄(Δ)，如下

> Setup We start by defining two useful functions, 𝑃(Δ) and 𝑄(Δ) as

如下：

> follows:

- 令 𝑃(Δ) 表示一个延迟为 Δ 的玩家（不失一般性，玩家 1）击败 𝐾−1 个各自采用 0 的对手的概率。换言之，该事件为对所有 𝑖≠1 有 𝜓𝑖> Δ +𝜓1。容易看出

> Let 𝑃(Δ) denote the probability that a player (WLG, player 1) with delay Δ beats 𝐾−1 others who each play 0. In other words, this is the event that 𝜓𝑖> Δ +𝜓1 for all 𝑖≠1. It is easy to see that

$$P(\Delta) = \int_0^\infty f(x) \cdot F(x+\Delta)^{K-1} dx$$

且 P(0) = 1/K。

> P(0) = 1/K

- 令 𝑄(Δ) 表示延迟为 0 的玩家 1 击败 𝐾−1 个采用 Δ 的对手的概率。换言之，该事件为对所有 𝑖≠1 有𝜓1 < Δ +𝜓𝑖。容易看出

> Let 𝑄(Δ) denote the probability that player 1 with delay 0 beats 𝐾−1 others who play Δ. In other words, this is the event that𝜓1 < Δ +𝜓𝑖for all 𝑖≠1. It is easy to see that

$$Q(\Delta) = F(\Delta) + \int_0^\infty f(x+\Delta) \cdot F(x)^{K-1} dx$$

且 𝑄(0) = 1/𝐾。接下来，我们的目标是利用风险率来界定 𝑃(Δ) 与 𝑄(Δ)。

> and 𝑄(0) = 1/𝐾. Next, our goal is to bound 𝑃(Δ) and 𝑄(Δ) using the hazard rate.

首先，观察到对所有 𝑥, Δ ≥0：

> First, observe that for all 𝑥, Δ ≥0:

$$F(x+\Delta) = F(x) \cdot \exp\left( -\int_x^{x+\Delta} h(y) dy \right)$$

$$\le 𝐹 ( 𝑥 ) \cdot 𝑒 ^{- 𝑐 Ψ Δ}$$

因为对所有 𝑦 有 ℎ(𝑦) ≥𝑐Ψ。现在，我们可以据此对 𝑃(Δ) 作界估计为

> since ℎ(𝑦) ≥𝑐Ψ for all 𝑦. Now, we can bound 𝑃(Δ) using this as

$$P(\Delta) \le e^{-(K-1)c_\Psi \Delta} \int_0^\infty f_0(x) \cdot F(x)^{K-1} dx = e^{-(K-1)c_\Psi \Delta} \cdot P(0) = \frac{e^{-(K-1)c_\Psi \Delta}}{K}$$

对于 𝑄(Δ)，我们按如下方式推进：令 𝑍为 𝜓𝑗≠1 的最小值。

> For 𝑄(Δ), we proceed as follows: let 𝑍be the minimum of 𝜓𝑗≠1.

然后，利用 𝐹的界，我们得到

> Then, using the bound on 𝐹, we get

$$Q(\Delta) = \Pr[\psi_1 < \Delta + Z] = 1 - \mathbb{E}[F(\Delta + Z)] \ge 1 - e^{-c_\Psi \Delta} \cdot \mathbb{E}[F(Z)]$$

注意，每个 𝐹(𝜓𝑗) 都是概率积分变换，因此在 [0, 1] 上均匀分布。此外，由于 𝐹 非递增，我们有 𝐹(𝑍) = 𝐹(min𝑗≠1𝜓𝑗) = max𝑗≠1 𝐹(𝜓𝑗)（即 𝐾−1 个独立同分布均匀随机变量的最大值）。换言之，我们有 E[𝐹(𝑍)] = (𝐾−1)/𝐾，从而使我们能够界定

> Observe that each 𝐹(𝜓𝑗) is a probability integral transform and therefore uniform on [0, 1]. Further, since 𝐹is non-increasing, we have 𝐹(𝑍) = 𝐹(min𝑗≠1𝜓𝑗) = max𝑗≠1 𝐹(𝜓𝑗) (i.e., the maximum of𝐾−1 i.i.d uniform random variables). In other words, we have E[𝐹(𝑍)] = (𝐾−1)/𝐾allowing us to bound

$$Q(\Delta) \ge 1 - \frac{K-1}{K} e^{-c_\Psi \Delta}$$

有了这些准备工作，我们现在可以在对 𝑃(Δ) 与 𝑄(Δ) 的特定约束下证明响应式。我们将使用奖励函数 R(𝑡)，它向

> With this setup, we are now ready to proceed with showing responsiveness under specific constraints on 𝑃(Δ) and 𝑄(Δ). We will use the reward function R(𝑡) such that it gives −𝑡+ 𝜀to the

获胜（即最早到达）的领导者给出 −𝑡+ 𝜀，而给其他所有人 0。

> winning (i.e., earliest arriving) leader, and 0 to everyone else.

我们现在展示使所有人在无延迟下诚实行动的激励，即 ®a = ®0。我们首先在关于 𝑃(Δ) 的适当条件下将其确立为纳什均衡，然后在关于 𝑄(Δ) 的适当条件下证明其唯一性。然后，我们将

> We now show the incentives that will make everyone play honestly with no delay, i.e., ®a = ®0. We first establish this as a Nash equilibrium under suitable conditions on 𝑃(Δ) and then prove its uniqueness under suitable conditions on 𝑄(Δ). Then, we put the
（承上）把两个条件合起来建立结果。

> two conditions together to establish our results.

- 在给定 MEV 条件下重写

> Rewriting given MEV condition

此处我们证明给定的 MEV 条件对任意 Δ > 0 满足两个方程：

> Here, we show that the given MEV condition satisfies two equations for all Δ > 0:

M̃(Δ)/M̃(0) ≤ e^{(K−1)cΨΔ}   (4)

我们用它来证明纳什均衡的存在性，以及

> which we use for existence of the Nash equilibrium and

M̃(Δ)/M̃(0) ≤ K − (K−1)e^{−cΨΔ}   (5)

我们用它来证明唯一性。

> which we use for uniqueness.

命题证明：我们将证明第一个不等式由第二个推出，为此展示

> Claim proof: We will prove the first inequality follows from the

第二个不等式由第一个推出，为此展示

> second by showing

$$𝐾 - ( 𝐾 - 1 ) 𝑒 ^{- 𝑐 Ψ Δ} \le 𝑒 ^{( 𝐾 - 1 ) 𝑐 Ψ Δ}$$

对所有 Δ ≥ 0、𝐾 ≥ 2 成立。令 𝑢 = 𝑐ΨΔ ≥ 0 并整理，

> for all Δ ≥0, 𝐾≥2. Start by letting 𝑢= 𝑐ΨΔ ≥0 and rearranging

得到

> to get

$$𝜙 ( 𝑢 ) = 𝑒 ^{( 𝐾 - 1 ) 𝑢} - 𝐾 + ( 𝐾 - 1 ) 𝑒 ^{- 𝑢}$$

我们需要证明 𝜙(𝑢) ≥ 0。注意边界条件 𝜙(0) = 0。

> We need to show 𝜙(𝑢) ≥0. Note the boundary condition 𝜙(0) = 0.

接下来，我们计算导数，

> Next, we can compute the derivative as

$$𝜙 ^{′} ( 𝑢 ) = ( 𝐾 - 1 ) 𝑒 ^{( 𝐾 - 1 ) 𝑢} - ( 𝐾 - 1 ) 𝑒 ^{- 𝑢} = ( 𝐾 - 1 )[ 𝑒 ^{( 𝐾 - 1 ) 𝑢} - 𝑒 ^{- 𝑢} ] .$$

现在，由于 (𝐾−1)𝑢 为正而 −𝑢 为负，故 𝑒(𝐾−1)𝑢−𝑒−𝑢≥ 0，因此 𝜙′(𝑢) ≥ 0。进而，由于 𝜙 单调不减且边界 𝜙(0) = 0，我们得到对所有 𝑢 都有 𝜙(𝑢) ≥ 0。

> Now, since (𝐾−1)𝑢is positive and −𝑢is negative, 𝑒(𝐾−1)𝑢−𝑒−𝑢≥0 and therefore 𝜙′(𝑢) ≥0. In turn, since 𝜙is non-decreasing with boundary 𝜙(0) = 0, we get 𝜙(𝑢) ≥0 for all 𝑢.

现在，我们说明第二个不等式只是对给定 MEV 条件的简单整理。注意我们可以改写

> Now, we show that the second inequality is just a simple rearranging of the given MEV condition. Observe that we can rewrite

给定的条件为

> the given condition as

eM(Δ) −eM(0) < 𝐾−𝐾𝑒−𝑐Ψ + 𝑒−𝑐ΨΔ −1 eM(0)

整理可得

> Rearranging, we get

eM(Δ) < 𝐾−𝐾𝑒−𝑐Ψ + 𝑒−𝑐ΨΔ = 𝐾−(𝐾−1)𝑒−𝑐ΨΔeM(0)

- 存在性：

> Existence:

现在我们准备开始博弈论分析。

> We are now ready to proceed with our game-theory analysis.

对于存在性，考虑策略组合 ⃗a = ⃗0，不失一般性，假设玩家 1 想要偏离，即 a1 = Δ1，而其他玩家选择 0。于是，

> For existence, consider the profile ®a = ®0 and WLG, suppose that player 1 wishes to defect, i.e., a1 = Δ1 and others play 0. Then, it’s
其期望效用为

> expected utility is

𝑈(Δ1; ®0) = 𝑃(Δ1) · [T(Δ1) + eM(Δ1) + R(T(Δ1))] + (1 −𝑃(Δ1)) · 0 = 𝑃(Δ1) · eM(Δ1)

注意：若对所有 Δ1 > 0 都有 𝑈(Δ1; ⃗0) < 𝑈(⃗0)，即

> Observe that ®0 will be a Nash equilibrium if 𝑈(Δ1; ®0) > 𝑈(®0) for all Δ1 > 0. That is, if

P(Δ1)·M̃(Δ1) < M̃(0)/K

对所有 Δ1 > 0 成立。注意 𝑃(Δ1) 也依赖于 𝐾。为证明这一点，我们直接联立式 (2) 与式 (4) 得到：

> holds for all Δ1 > 0. Note that 𝑃(Δ1) also depends on 𝐾. To show this is true, we combine Eqs. (2) and (4) directly to get:

M̃(Δ1)/M̃(0)·K < e^{−(K−1)cΨΔ1}·P(Δ1)·e^{cΨ(K−1)Δ1}·K = 1

对所有 Δ1 成立，这正是 ⃗0 成为纳什均衡的充分条件。

> for all Δ1 which is exactly the sufficient condition for ®0 to be a Nash equilibrium.

- 唯一性 我们的下一个目标是证明这一诚实策略 ®0 是唯一的纯 Nash 均衡。为此，考虑任意对称策略组合®a = ®Δ∗= (Δ∗, · · · , Δ∗)，其中 Δ∗≠0。由对称性，每个玩家以概率 1/𝐾 获胜，因此均衡效用为 eM(Δ∗)/𝐾。尽管这将大于 eM(0)/𝐾（即 ®0 中的效用），我们证明玩家会希望偏离 ®Δ∗，从而使其不构成均衡。

> Uniqueness Our next goal is to show that this honest strategy ®0 is a unique pure Nash equilibrium. For this, consider any symmetric profile®a = ®Δ∗= (Δ∗, · · · , Δ∗) with Δ∗≠0. By symmetry, each player wins with probability 1/𝐾, so the equilibrium utility is eM(Δ∗)/𝐾. While this will be larger than eM(0)/𝐾(i.e., the utility in ®0), we show that players will want to deviate from ®Δ∗, making it not an equilibrium.

为此，考虑玩家 1 偏离到 Δ1 = 0。此时其效用为 𝑈1(0; ⃗Δ∗) = 𝑄(Δ∗) · [T(0) + eM(0) + R(T(0))] + (1 −𝑄(Δ∗)) · 0

> For this, consider player 1 deviating to Δ1 = 0. Then, it’s utility is𝑈1(0; ®Δ∗) = 𝑄(Δ∗) · [T(0) + eM(0) + R(T(0))] + (1 −𝑄(Δ∗)) · 0

$$= M e ( 0 ) \cdot 𝑄 ( Δ ^{\ast} ) .$$

现在，为使 ⃗Δ* 不构成纳什均衡，我们需要，

> Now, for ®Δ∗to not be a Nash equilibrium, we need,

M̃(0)·Q(Δ*) > M̃(Δ*)/K

为证明这是真的，我们直接把式 (3) 与式 (5) 结合，得到：

> To show this is true, we combine Eqs. (3) and (5) directly to get:

M̃(0)·Q(Δ*)·K/M̃(Δ*) > [1/(K−(K−1)e^{−cΨΔ})]·(K−(K−1)e^{−cΨΔ})·K = 1

由于这对所有 Δ* > 0 都成立，因此没有任何纯策略组合 ⃗Δ* 能构成纳什均衡。这确立了 ⃗0 处诚实均衡的唯一性，并完成了证明。□ A.3.2 联合提议设计。我们在此仅给出简要直观说明。

> Since this holds for all Δ∗> 0, no pure strategy profile ®Δ∗can be a Nash equilibrium. This establishes uniqueness of the honest equilibrium at ®0 and completes the proof. □A.3.2 Joint Proposal Designs. We only provide brief intuition here.

首先，考虑定理 5.1 证明中的唯一性分析。在组合 ⃗Δ* 下，参与者想要偏离的条件与之前完全相同——它偏离到 0 会得到相同的奖励，并且不关心联合提议中其他参与者获取的剩余 MEV 奖励。这意味着，定理 5.1 中相同的 MEV 条件在此同样可以确立：在 ⃗Δ* ≠ ⃗0 处不存在均衡。然而，⃗0 本身成为均衡的条件更为严格。

> First, consider the uniqueness analysis from the proof of Theorem 5.1. Under the profile ®Δ∗, the conditions under which a player wants to deviate are exactly as before—it will receive the same reward for deviating to 0 and does not care about leftover MEV reward captured by other players in a joint proposal. This means that the same MEV condition from Theorem 5.1 will also establish here, the non-existence of equilibrium at ®Δ∗≠®0. However, the condition for ®0 itself to be an equilibrium is stricter.

要理解这一点，考虑组合 ⃗0，并假设参与者 1 希望偏离到采用 Δ1。为获得非零效用，其时间戳 Δ1 + 𝜓1 只需小于 𝐾 − 𝜅others 即可（而不是在只有一个赢家的情况下小于全部 𝐾）。这意味着它在更大的参数集合下都有偏离的激励，从而使纳什均衡条件更为严格。

> To see why, consider the profile ®0 and suppose that player 1 wishes to deviate to playing Δ1. To receive non-zero utility, its timestampΔ1 + 𝜓1 only needs to be lower than smaller than 𝐾−𝜅others(instead of all 𝐾in the case with just one winner). This means that it is incentivized to deviate under a larger set of parameters, making the Nash equilibrium condition stricter.
