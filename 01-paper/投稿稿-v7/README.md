# 投稿稿 v7（可答性路由单主线）

## 范围

按用户 2026-12-23 的结构决策，v7 只保留 **可答性路由** 主线：

- **保留**：组合状态 $C/M/O$、风险—覆盖路由、独立命题集（ind120）、时间分离 OOD-85、多模型强基线。
- **作为动机保留**：商业助手路由层失效观察（§2.3）、第三方非配对探测中规则门控 30%→23% 的负面结果（§5.6）。
- **移出本篇**：EGA、声明—证据图、命题 4、文档重叠/零共享引用融合实验、账号权限与字段披露实验。
- **标题**：已去掉 `Evidence Provenance`。

## 核心结果

- 状态准确率（ind120 / OOD-85）：
  - rule K：68.3% / 60.0%
  - single-label LLM k2.6：90.8% / 87.1%
  - combo-state k2.6：97.5% / 90.6%
  - combo-state K3.2：98.3% / 98.8%
- 端到端动作（ind120，τ=0.9 风险门控）：
  - single k3.2：unsafe route 4/55（7.3%），over-refusal 3/65（4.6%）
  - combo k3.2：unsafe route 1/55（1.8%），over-refusal 0/65
- OOD-85 真实回答（τ=0.9）：combo k2.6/K3.2 unsafe route 0/83，over-refusal 0/2，selected direct 0。
- 多维标注可靠性：最终档位 Fleiss κ=0.904；$C$ κ=1.000；$M/O$ 原始 κ 低（跳步约定差异），在适用单元格上条件一致率 0.91–1.00。

## 文件

- [paper-v7-acl.md](paper-v7-acl.md)
- [paper-v7-acl.pdf](paper-v7-acl.pdf)
- [paper-v7-appendix.md](paper-v7-appendix.md)
- [paper-v7-appendix.pdf](paper-v7-appendix.pdf)

## 实验产物

所有原始预测与可复现脚本位于 `03-experiments/routing-v7/`：

- `predictions-per-item.jsonl`：逐题状态/动作预测
- `state-eval.json / state-eval.md`：状态指标与 McNemar
- `e2e-ind120.json / e2e-ood85.json`：端到端动作指标
- `risk-coverage.json / risk-coverage.md`：风险—覆盖曲线
- `annotation-reliability.json / annotation-reliability.md`：多维标注可靠性
- `run_state_llm_v4.py`、`run_single_llm.py`、`eval_routing.py`、`eval_e2e.py`、`risk_coverage.py`、`make_tables.py`、`make_figures.py`
