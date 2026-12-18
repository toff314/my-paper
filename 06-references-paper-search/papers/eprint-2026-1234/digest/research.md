# research.md — 原文事实层（D1）

## 0. 论文标识（以 PDF 首页 + eprint.html 为准）

- **标题**：Designing Incentives for Responsive Consensus Protocols
- **作者**：Mahimna Kelkar（Columbia University）、Ertem Nusret Tas（a16z Crypto Research）、Maryam Bahrani（Ritual）、Tim Roughgarden（Columbia University）
- **venue**：Cryptology ePrint Archive, Paper 2026/1234（预印本，未注明会议接收）
- **时间**：received 2026-06-10，approved 2026-06-11（eprint.html History）
- **许可**：CC BY 4.0；关键词：Responsive consensus / Timing games / Incentives；分类 APPLICATIONS
- **URL**：https://eprint.iacr.org/2026/1234
- **注意**：目录内 `paper.json` 题录（"Eve Smith" 等）为旧演示数据，已废弃，本解读一律使用上述真实题录。

## 1. 一句话在做什么

为「响应式共识」（responsive consensus，确认延迟 ∝ 实际网络延迟而非最坏情况上界）设计**激励相容**的奖励机制，阻止出块者为了多榨 MEV 而故意延迟出块（timing games）。核心发现：单领导者场景下激励响应式需要与 MEV 同量级的预算/质押且依赖延迟检测；而**多领导者竞争**设计可以用零预算、无需检测、无需质押实现同样的目标。

## 2. 精读笔记（逐节，自己的话重述）

### §1 Introduction
- 动机：现代 L1（Aptos、Monad、Sui、Solana 即将升级）都追求 optimistic responsiveness；但 MEV 随时间超线性增长（引用 [17,26,29,39]），使 leader 有动机拖块，timing games 已在 Ethereum/Solana 实测存在（[11,29,35]）。对响应式协议伤害更大——不但失去响应性，可能比固定出块还慢。
- 与 [2]（Alpturer et al.，最接近的前作）的差异：[2] 需要机制设计者知道 MEV 增长函数、精确知道 P2P 延迟分布、且依赖检测延迟的委员会诚实多数；本文用多领导者竞争绕开全部三点。
- 关键主张：多领导者不是「又一个 mitigation」，而是**根本性更优**——单领导者下被证明不可能的参数区间，多领导者可行。

### §3 Two-Choice 模型（单/多领导者的最小模型）
- 模型（§3.1-3.2）：leader 动作 a ∈ {early, late}；效用三分解 **U(a) = T(a) + M(a) + R(a)**：
  - T：可观察外部效用（典型=交易费），机制可烧掉；
  - M：不可观察外部效用（典型=MEV），自然选择，设计者不知分布；
  - R：机制可设的奖励，可依赖可观察的 t=T(a) 的实现值；可检测时 R 可依赖动作 a 本身。
  - setting Γ = (𝔇, d)：一族可能世界（T,M 的分布）+ 检测性 d ∈ {detectable, undetectable}；机制要对 Γ 内**所有**世界都成立。
- 关键定义：
  - **Definition 3.2（responsive R）**：对所有世界，EU(early)>0 且 EU(early)>EU(late)；更强版 always responsive 要求逐实现成立（防 leader 比机制更懂世界）。
  - **Definition 3.3（budget(R)）**：把 R 平移使所有效用非负后，机制最多要掏的钱；R 为负时可理解为质押（stake/slash）。
- 定理：
  - **Theorem 3.4**（detectable，P5 / App A.1.1）：finite m⁺_Γ（M(late)−M(early) 的上确界）时，always responsive R 存在且**刻画了全部** such R（两个不等式条件）；最小 budget = m⁺_Γ；m⁺_Γ 无限则不可能。推论：responsive R 基本都含 −t 项，即「烧掉全部可观察费用」。
  - **Theorem 3.5**（undetectable，P5-6）：**任何 ε>0 的 MEV 都使 responsiveness 不可能**——即使 T、M 都被 ε 上界住。证明技巧：点质量世界把期望响应退化为逐点响应，g(t)=R(t)+t 必须严格递减，再利用连续性取 t′₀ 构造反例世界。含义：异步协议（无法做网络检测）没戏。
  - 无 MEV 的 undetectable 设定（**Theorem A.1**，App A.1.2）：responsive R 存在 ⟺ R(t)=−t+g(t)，g 严格递减；budget 可任意小。
- **§3.4 多领导者**（K≥2，undetectable，simple competitive setting，Def 3.6：late 永远赢不了 early；全 early 均分 1/E；全 late 均分 1/K）：
  - **Theorem 3.7**（P7）：令 ρ̄_Γ = sup E[M(late)]/E[M(early)]。存在 **budget(R)=0** 的 R（R(t)=−t 只给被选中的 leader）使得：
    - ρ̄_Γ < K ⇒ early 是**严格占优策略**（最强解概念）；
    - ρ̄_Γ > K ⇒ 全 late 均衡 Pareto 占优于全 early 均衡（相位跃迁，阈值锐利）；
    - 推论：K 足够大总能恢复占优。
  - 机制本质：把囚徒困境的力反过来用——leader 们想协调到全 late（MEV 更高），但各自有动机背叛去 early。
  - 优点（§3.4.1）：MEV 只需**比值**有界（绝对值可无限）；零预算；MEV 分布漂移时机制不用改；leader 比机制更知情时单领导者 budget 要从期望值升级为最大值，多领导者机制不变。

### §4 一般模型（单领导者，连续延迟 Δ≥0）
- 模型（§4）：EU(Δ) = p(Δ)·E[T(Δ)+M(Δ)+R(T(Δ),d)]（Eq. 1）。p(Δ)：块被接受概率，衰减、lim=0；用 p 而非 Δ_max 从而能刻画部分同步/异步协议。检测泛化为分布族 {χ_Δ}：选 Δ 时机制观察到 d∼χ_Δ（网络的噪声化呈现）。
- **Definition 4.1（δ-responsive）**：存在 Δ*≤δ，EU(Δ*)>0 且优于所有 Δ′>δ。
- §4.1 实用假设：p 非增、p(0)=1；m*_w(Δ)=p(Δ)·E[M(Δ)]，M*_Γ=sup_Δ m*_Γ(Δ) 有界（必要，Lemma A.2：m* 无界 ⇒ 无 responsive R）。
- §4.2 归约到 two-choice：perfect detection（**Theorem 4.2**：budget B 可行 ⟺ b_δ < B）；threshold detection（**Theorem A.3**：budget = sup_Δ [m*_w(Δ)−m*_w(δ)] / Pr[d=L]）；undetectable 直接不可能（略）。
- **§4.3 Theorem 4.3（核心下界，P10）**：任何 0-responsive R（对 T 无限制的 Γ）：
  **budget(R) ≥ sup_w sup_Δ>0 [m*_w(Δ) − m*_w(0)] / TVD(χ_Δ^w, χ_0^w)**
  证明只用了一步：m* 差 ≤ E_χΔ[P]−E_χ0[P] ≤ B·TVD。含义：**检测越糊（TVD 越小），所需预算越大**；预算至少覆盖「被检测加权后的 MEV 增量」。这就是「可行性⟺下界有限」的统一判据。
- §4.4 实例化（观察者报告收到时间 o=Δ+ψ, ψ∼Ψ）：
  - 只知 E[Ψ]（**Theorem 4.4**）：不可能——构造两支分布 TVD≤1/C→0 但均值任意指定。
  - 知均值+方差上界 σ²（**Theorem 4.5**）：0-responsive 存在，budget = max{16σγ, 8M*_Γ}，γ = sup [m*_w(Δ)−m*_w(0)]/Δ（MEV 在 0 处导数有限即可）。机制 R(t,d)=−t−α·c(d)+ν，c 是把 d+4σ 截断到 [0,8σ] 的 clip 函数，α=max{2γ, M*_Γ/σ}；证明用 Chebyshev + union bound（尾概率 5/16）。
  - 知 Ψ 全分布（**Theorem A.4**）：似然比罚没 R(t,d)=−t−1{f_Ψ(d−Δ*)>f_Ψ(d)}·B*，budget 恰好匹配 Theorem 4.3 下界——**紧**。
  - **数值实例（P11）**：MEV 增长上界 6.5×10⁻³ ETH/s（引 [35]）；延迟上界 6s ⇒ M*=0.039 ETH；Ψ=指数分布均值 2s（率 λ=0.5）。下界 **0.041 ETH**（≈M*，在 Δ=6 处取到）；只知均值则不可能；只知 σ≤3s 则 budget≈**0.31 ETH**（8 倍于下界）。对比：Ethereum 共识层奖励 ≈0.23 ETH/块（1700 ETH/天，[14]），「不需要大幅增发」。
  - §4.4.2 多观察者投票：平均可降低有效方差（ℓ 个诚实观察者 ⇒ 方差 σ²/ℓ）；防串谋用**中位数**（<ℓ/2 被买通时中位数必诚实），最坏情况退回单观察者结果。

### §5 一般模型（多领导者）
- §5.1 最早到达者胜出：K 个 leader 各选 Δ_i，时间戳 Δ_i+ψ_i，ψ_i iid∼Ψ，最小者赢。奖励 R=−t+ε 给胜者，零预算。
  - 无严格占优策略（他人都选巨大 Δ 时你的最优响应是刚好赢他们的 Δ——依赖他人，§5.1.1）。
  - **Theorem 5.1**（P11-12 / App A.3.1）：设 G(Δ)=[E M(Δ)−E M(0)]/E M(0)，若
    **sup_Δ G(Δ)/(1−e^{−c_ΨΔ}) < K−1**（c_Ψ 为 Ψ 风险率下界），则全 0 是**唯一纯纳什均衡**，零预算。
    证明骨架：P(Δ)=延迟者击败 K−1 个诚实者的概率 ≤ e^{−(K−1)c_ΨΔ}/K（风险率界生存函数）；Q(Δ)=诚实者击败 K−1 个 Δ-延迟者的概率 ≥ 1−(K−1)/K·e^{−c_ΨΔ}（概率积分变换 + max of uniforms 的期望 (K−1)/K）；存在性用式(4)、唯一性用式(5)，且 φ(u)=e^{(K−1)u}−K+(K−1)e^{−u}≥0 把两条件统一。
  - 数值（P12）：线性 MEV 0.041 ETH 基数 + 6.5×10⁻³ ETH/s，c_Ψ=0.5 ⇒ **K=2 够**；保守 c_Ψ=0.1 ⇒ **K=3**；[39] 拟合的三次多项式 E M(Δ)=(−1.99Δ³+2.44Δ²+32.5Δ+40.7)×10⁻³ ETH ⇒ **K=4 够**。全部零预算。
- §5.2 联合提案（joint proposal，κ<K 个胜者共建块）：MEV 按到达序「剩饭」分配（最早者拿 E M(Δ_ι1)，次者拿差额…）。均衡条件更严（偏离只需赢 K−κ 个而非 K−1 个）⇒ 需要更大 K。竞争 vs 合作的权衡：κ 大性能好但激励弱，可能需约束 κ/K。只给直觉（App A.3.2），完整博弈分析留作 future work。
- §5.3 Discussion：多 proposer 协议（DAG 类 [6,23,36]）的多个 proposer 并不相互竞争，目标不同；需要的是「对区块提案的 order-fairness」（类比 [10,24] 对交易的 order-fairness），留作 future work。

### 关键设计取舍（为什么选 A 不选 B）
1. **用 p(Δ) 衰减概率代替 Δ_max**：代价是模型更抽象；收益是能统一刻画部分同步/异步协议，且 capture「拖太久块直接被跳过」的现实。
2. **用 TVD 作为检测质量的单一标量**：代价是只给下界、构造需要更多分布信息；收益是一个量统一表达「检测多糊就需要多少钱」，且已知全分布时证明下界紧。
3. **多领导者用「胜者为王」而非联合提案**：代价是浪费非胜者的工作（§5.3 承认）；收益是激励机制最简、零预算、均衡唯一。联合提案留了部分结果但承认更复杂。
4. **允许 R 为负（质押/slash）**：实现上比每轮奖励更现实（脚注 2：一次性押金比每轮发奖好运营）。
5. **烧掉全部可观察费用（−t 项）**：这是所有 responsive R 的必然成分（定理 3.4 刻画 + 推论），代价是放弃手续费激励对齐，收益是对 T 分布零假设。

## 3. 批判性追问（≥5）

1. **这个结论的成立条件是什么？** Thm 5.1 的 K 阈值依赖 c_Ψ（风险率下界）。现实中网络延迟分布重尾（P2P  gossip 有长尾），风险率可能随 x 递减→c_Ψ→0→任何有限 K 都不够。论文用「指数分布均值 2s」这种理想分布算 K=2/3/4，对真实以太坊 P2P 延迟是否过于乐观？作者只在 Remark 里提了异构网络的保守做法，没给重尾分析。
2. **作者没做什么实验？** 全文零实验、零仿真、零图。唯一的「实证」是引用的 MEV 参数（[29,35,39]）。囚徒困境机制在多轮重复博弈下的行为（合作会浮现吗？leader 串谋吗？）完全没有模拟。我的 labs 补一条蒙特卡洛仿真验证诚实均衡的存在性。
3. **「不可观察 MEV」假设在 PBS（proposer-builder separation）下是否还成立？** 模型假设 M 对协议完全不可见，但现代以太坊 PBS 中 builder 的 bid 是可观察的（[39] 正是用 bid 数据拟合 MEV）。若 M 可观察，Thm 3.5 的不可能性消失，多领导者的相对优势还在吗（零预算、无需检测仍成立，但「根本性优越」的叙事会弱化）？
4. **多领导者的成本账谁付？** K 个 leader 各出一块，K−1 块被丢弃：带宽、传播、验证成本 ×K。论文 §5.3 一句「wasted effort」带过，没有量化。若 K=4 意味着 4 倍带宽而换来零预算激励，工程上未必划算——这正是我的工程博士视角最关心的。
5. **单领导者质押方案的预算= m⁺_Γ（最大值）而非期望**：§3.4.1 指出知情 leader 迫使 point-wise 响应，budget 从 E[M(late)]−E[M(early)] 升级到 max。这个 max 在现实中可能远大于期望（MEV 尖峰），0.041 ETH 的账本是否过于乐观？论文没有给出 m⁺_Γ 与期望的差距分析。
6. **更简单替代方案存在吗？** 固定出块时间（non-responsive）天然免疫 timing games——论文引言承认响应式被拖慢后「可能比固定出块还慢」。那么「 responsiveness 的收益 vs 激励复杂度」这笔总账什么时候为正？论文没有给 decision boundary，只给了「如果要做响应式，怎么做激励」。

## 4. 相关工作地图

| 论文 | 关系 | 关键差异一句话 |
|---|---|---|
| Alpturer, Babel, Saraf 2025, *Timing Games in Responsive Consensus Protocols*, arXiv:2510.25144 [2] | **最接近的竞品/前作** | 单领导者 + timeliness 检测 + 动态衰减奖励；需精确知道 MEV 函数与延迟分布、依赖委员会诚实；本文证明其单领导者预算必然 ≥MEV，并用多领导者竞争做到零预算 |
| Schwarz-Schilling et al. 2023, *Time Is Money* [35] | 问题源头/参数来源 | 实证提出以太坊 timing games 并测 MEV 增长率；无机制设计 |
| Schwarz-Schilling 2022 (notes) [34]、Sun et al. 2025 InTime [38] | 同类缓解思路（对比基线） | 委员会时间戳聚合扣费，均无形式化激励论证；本文 Thm 3.5 说明对不可观察 MEV 这类思路有本质障碍 |
| Kang et al. 2025 HotStuff-1 [22] | 不同策略 | 按固定时间窗选举 leader 激励多出块；对 CEX-DEX 超线性 MEV 无效（[2] 已指出） |
| Kelkar et al. 2020 Order-Fairness [24] | 下游接口 | 对交易的 order-fairness；本文需要的是对「区块提案」的 order-fairness（§5.3），直接留作 future work |
| Babel et al. 2025 Mysticeti [6]、Spiegelman et al. 2022 Bullshark [36]、Keidar et al. 2023 Cordial Miners [23] | 多 proposer 先例 | 多 proposer 但非竞争关系（目标为性能/ censorship-resistance），首次从激励角度论证竞争式多领导者 |

## 5. 配套资源核验（访问日期 2026-10-23）

### 代码
- **论文无官方代码**：PDF 全文与 eprint.html 均无代码/仓库链接（PDF 内嵌图片数为 0，亦无附录代码）。这是纯理论论文，主结果是定理与证明（App A 共 16 页占全文 1/4）。
- 最接近的可运行 artifact：前作 [2]（arXiv:2510.25144）未在本环境内核验其仓库（本论文亦未引用其代码）。eprint.iacr.org 被 Cloudflare 拦截（403/JS challenge），无法在线复核版本历史，以本地 eprint.html 快照为准。
- 粗略复现成本：**无需 GPU**；机制是闭式奖励函数 + 一维数值优化，复现论文数值实例（下界、K 阈值）约需 1 个 Python 脚本、分钟级（见 digest/labs/）。

### 数据
- **无论文自有数据集**。实证参数全部引用第三方测量：[35]（MEV 增长率 6.5×10⁻³ ETH/s）、[39]（builder bid 多项式拟合 eM(Δ)=(−1.99Δ³+2.44Δ²+32.5Δ+40.7)×10⁻³ ETH、[39] 的 0.041 ETH 基数）、[14]（1700 ETH/天）、[29]（时间-MEV 关系）。原始数据可达性取决于上述文献（[39] 为 ePrint 2023/760，公开）。无数据卡/无自有 license 问题；论文本体 CC BY 4.0。

### 翻译
- `translation/` 已有全文中文译文（paper-zh.md 单语 105KB、paper-zh-dual.md 双语 207KB，pdf-translate 产出），本解读以英文原文为方法/实验章节事实源，译文仅辅助精读。
