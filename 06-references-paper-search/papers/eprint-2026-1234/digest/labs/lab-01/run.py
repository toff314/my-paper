#!/usr/bin/env python3
"""
lab-01: 复现 Kelkar et al. ePrint 2026/1234 的核心数值实例
论文: Designing Incentives for Responsive Consensus Protocols

复现目标(论文 P11 §4.4 "Practical example" + P12 §5.1 "Practical example"):
  [A] 单领导者预算下界 0.041 ETH(指数延迟 λ=0.5, MEV 线性增长 6.5e-3 ETH/s, Δmax=6s)
  [B] σ≤3s 时 budget = max{16σγ, 8M*} ≈ 0.31 ETH(Thm 4.5)
  [C] 多领导者最小 K:线性 MEV + c_Ψ=0.5 → K=2;c_Ψ=0.1 → K=3(Thm 5.1)
  [D] 多项式 MEV([39] builder bid 拟合)→ K=4(Thm 5.1)
  [E] 蒙特卡洛仿真:验证 Thm 5.1 的诚实均衡(全 Δ=0 是 NE,对称 Δ*>0 不是 NE)

环境: Python 3.12 / numpy 2.4.6 / matplotlib 3.10.9, 固定种子 20261023
"""

import time

import numpy as np

T0 = time.time()
rng = np.random.default_rng(20261023)

G_ETH_S = 6.5e-3      # MEV 线性增长率,论文引 [35],单位 ETH/s
M0_ETH = 40.7e-3      # 论文 §5 取 eM(0)=0.041 ETH (c.f. [39])
DMAX = 6.0            # leader 最多延迟 6 秒,此前 p(Δ)=1
LAM = 0.5             # 指数网络延迟均值 2s → 率 λ=0.5


def tvd_exp_shift(delta, lam=LAM):
    """指数分布平移 Δ 后与原点分布的 TVD = 1 - exp(-λΔ)"""
    return 1.0 - np.exp(-lam * delta)


def mev_linear(delta):
    return M0_ETH + G_ETH_S * delta


def mev_poly(delta):
    """[39] 拟合: eM(Δ) = (-1.99Δ³ + 2.44Δ² + 32.5Δ + 40.7)×10⁻³ ETH"""
    return (-1.99 * delta**3 + 2.44 * delta**2 + 32.5 * delta + 40.7) * 1e-3


print("=" * 72)
print("[A] 单领导者 0-responsive 的预算下界 (Thm 4.3)")
print("    budget >= sup_Delta [m*(Δ)-m*(0)] / TVD(χ_Δ, χ_0)")
print("    线性 MEV: m*(Δ)-m*(0) = g·Δ ; 指数延迟: TVD = 1-exp(-λΔ)")
deltas = np.linspace(1e-6, DMAX, 60001)
lb = G_ETH_S * deltas / np.array([tvd_exp_shift(d) for d in deltas])
i = int(np.argmax(lb))
print(f"    sup 在 Δ={deltas[i]:.3f}s 处取到: 下界 = {lb[i]:.4f} ETH")
print(f"    论文报告值: 0.041 ETH | M*(6s) = g·6 = {G_ETH_S*6:.3f} ETH")
print(f"    单调性检查: 下界在 (0,6] 上单调递增 = {bool(np.all(np.diff(lb) > -1e-12))}")

print("=" * 72)
print("[B] 只知均值+方差界 σ≤3s 时的构造预算 (Thm 4.5)")
print("    budget = max{16σγ, 8M*_Γ}, γ = sup_Δ [m*(Δ)-m*(0)]/Δ")
gamma = G_ETH_S  # 线性增长下 γ = g
sigma = 3.0
Mstar = G_ETH_S * DMAX
B_mean_var = max(16 * sigma * gamma, 8 * Mstar)
print(f"    γ = {gamma} ETH/s, M*_Γ = {Mstar:.3f} ETH")
print(f"    16σγ = {16*sigma*gamma:.4f} ETH, 8M* = {8*Mstar:.4f} ETH")
print(f"    budget = {B_mean_var:.4f} ETH  (论文报告 ≈ 0.31 ETH, 为下界 8 倍)")
print(f"    对照: Ethereum 共识层奖励 ≈ 0.23 ETH/块 (论文引 [14])")

print("=" * 72)
print("[C] 多领导者最小 K (Thm 5.1): sup_Δ G(Δ)/(1-exp(-c·Δ)) < K-1")
print("    G(Δ) = [eM(Δ)-eM(0)]/eM(0), 线性 MEV, eM(0)=0.041 ETH")


def k_needed(mev_fn, c, label, dmax=np.inf):
    d = np.linspace(1e-6, 30.0, 300001)
    d = d if np.isinf(dmax) else d[d <= dmax]
    e0 = mev_fn(0.0)
    G = (mev_fn(d) - e0) / e0
    ratio = G / (1.0 - np.exp(-c * d))
    sup = float(np.max(ratio))
    d_sup = float(d[int(np.argmax(ratio))])
    k_min = int(np.floor(sup)) + 2  # 需 K-1 > sup → K > sup+1
    print(f"    {label}: c={c} Δ≤{dmax if np.isfinite(dmax) else '∞'}  "
          f"sup={sup:.4f} (在 Δ={d_sup:.3f}s)  → 需 K-1>{sup:.4f} 最小整数 K={k_min}")
    return sup


print("    -- 字面条件: Δ∈(0,∞) 无上界 --")
s1 = k_needed(mev_linear, 0.5, "线性 MEV, 指数延迟均值2s")
s2 = k_needed(mev_linear, 0.1, "线性 MEV, 保守风险率 0.1")
print("    !! 线性 MEV 下 sup 随 Δ 线性增长无界,字面条件永不成立,")
print("    !! 论文报告 K=2/K=3 只能来自 Δ→0 极限 (= eM'(0)/eM(0)/c):")
for c in (0.5, 0.1):
    limit = (G_ETH_S / M0_ETH) / c
    print(f"        c={c}: Δ→0 极限 = {limit:.4f}  → K-1>{limit:.4f} → K={int(np.floor(limit)) + 2}")
print("    -- 若隐含 Δ≤6s 边界(承接 §4.4 的 p(Δ) 截断): --")
k_needed(mev_linear, 0.5, "线性 MEV, Δ≤6s", dmax=6.0)
k_needed(mev_linear, 0.1, "线性 MEV, Δ≤6s, c=0.1", dmax=6.0)

print("=" * 72)
print("[D] 多项式 MEV ([39] builder bid 拟合), c=0.5")
s3 = k_needed(mev_poly, 0.5, "多项式 MEV (MEV 增量在 Δ≈4.7s 后转负,天然有界)")
print("    论文报告: K=4  ← 与数值 sup=2.29 一致 (K-1>2.29 → K=4) ✓")
d1 = 1e-4
Gprime0 = (mev_poly(d1) - mev_poly(0.0)) / d1
print(f"    解析核对: Δ→0 极限 = eM'(0)/eM(0)/c = {Gprime0/ mev_poly(0.0)/ 0.5:.4f}")

print("=" * 72)
print("[E] 蒙特卡洛仿真: K 领导者时间竞赛 (K=2, λ=0.5, 线性 MEV)")
print("    验证 Thm 5.1: (i) 全诚实(Δ=0)是纳什均衡;(ii) 对称 Δ*>0 不是均衡")
N = 2_000_000
K = 2


def simulate(profile):
    """profile: 每个 leader 的延迟向量;返回每人期望效用(相对 eM(0) 单位)"""
    psi = rng.exponential(1.0 / LAM, size=(N, K))
    ts = psi + np.asarray(profile)
    winner = np.argmin(ts, axis=1)
    util = np.zeros((N, K))
    for i in range(K):
        util[winner == i, i] = mev_linear(profile[i]) / mev_linear(0.0)
    return util.mean(axis=0), util.std(axis=0) / np.sqrt(N)


u_honest, se_honest = simulate([0.0, 0.0])
print(f"    (i) 全诚实 Δ=(0,0):      每人期望效用 = {u_honest[0]:.4f} ± {se_honest[0]:.4f} (理论 1/K={1/K})")

# 单方偏离: 另一人诚实 Δ=0,自己偏离到 Δ
for dev in [0.5, 1.0, 2.0, 4.0, 6.0]:
    u_dev, se_dev = simulate([dev, 0.0])
    print(f"        leader1 偏离到 Δ={dev}s: U(偏离者)={u_dev[0]:.4f} < U(诚实者)={u_dev[1]:.4f}"
          f"  → 偏离{'不' if u_dev[0] < u_dev[1] else ''}划算" if False else
          f"        leader1 偏离到 Δ={dev}s: U1={u_dev[0]:.4f} vs U2(诚实)={u_dev[1]:.4f}"
          f"  偏离有利={u_dev[0] > u_dev[1]}")

print("    (ii) 对称偏离剖面 Δ=(Δ*,Δ*), 检查单方回到 0 是否有利")
for dstar in [0.5, 1.0, 2.0]:
    u_sym, _ = simulate([dstar, dstar])          # 对称剖面: 每人 eM(Δ*)/K
    u_back, _ = simulate([0.0, dstar])           # 1 回到 0, 2 保持 Δ*
    print(f"        Δ*= {dstar}s: 对称剖面效用={u_sym[0]:.4f} (理论 eM(Δ*)/K={mev_linear(dstar)/mev_linear(0.0)/K:.4f}),"
          f" 回到0者得={u_back[0]:.4f}  → Δ*剖面是均衡={u_back[0] <= u_sym[0]}")

print("=" * 72)
print("[F] 单领导者对照: 无竞争时 leader 选择 Δ=Δmax (timing game 发生)")
u_single_early = mev_linear(0.0)
u_single_late = mev_linear(DMAX)  # p(Δ)=1 (Δ≤6s 可接受), 全部 MEV 归自己
print(f"    单领导者: U(early)={u_single_early:.4f} ETH < U(late, Δ=6s)={u_single_late:.4f} ETH")
print(f"    → 无机制时理性 leader 选择延迟 {DMAX}s,多收 {(u_single_late/u_single_early-1)*100:.1f}% MEV")
print("=" * 72)
print(f"ALL CHECKS DONE  elapsed={time.time()-T0:.1f}s  exit=0")
