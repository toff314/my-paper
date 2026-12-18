# 05-verify-engineering — 验证计划与工程落地

> 来源：`vecd/verify/` + `vecd/engineering/`

| 文件 | 内容 |
|---|---|
| `timeline-4weeks.md` | 4 周数据重建时间表（2026-10-30 起）：把论文从「预演数据」换成「合规人工数据 + 双人标注」，写明每周任务/产出/验收 |
| `next-steps.md` | 明天的验证计划（华为配额恢复后执行） |
| `quota-plan.md` | 华为云配额分配：每日上限观测、保守按 50 次/天安排、自动刹车脚本 |
| `engineering/answerability-routing.md` | 可答性判档与四路路由（工程落地稿） |

## 关键背景（摘自 quota-plan.md）

- 华为云助手每日提问有上限，超限后统一返回「次数已超上限」，与「域外静默拒答」在程序侧同形（都是 0 字返回）；
- 2026-10-29 新账号 61 次触发超限 → 保守按 50 次/天 安排；
- 自动刹车：`python3 quota.py` 看今日用量、`python3 quota.py --plan` 看四天分配。
