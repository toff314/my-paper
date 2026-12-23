# R3 / oracle gold routing（40 题主题库，复用 teacher-v2）

> 边界来源：`questions.jsonl` 的 type 字段（unanswerable 视为不可答，其余视为可答）。
> 本 40 题缺少 gold 正确性标注，故只报告安全（unsafe direct）与覆盖（compare 8 题）指标。

| 系统 | unsafe direct（unanswerable n=8） | compare 平均覆盖率 |
|---|---:|---:|
| B1 | 3/8 | 0.38 |
| EGA | 0/8 | 1.00 |
| OracleRoute+B1 | 0/8 | 0.38 |
| OracleRoute+EGA | 0/8 | 1.00 |

**读法**：
- 路由收益（边界已知）：OracleRoute+B1 把 unsafe direct 从 B1 的 3/8 压到 0/8；
- 融合/覆盖收益：同样在作答可答题时，EGA 的 compare 覆盖率由 B1 的 0.38 提到 1.00（与 oracle 与否无关）；
- 说明：这是**用 gold 边界（type）路由**的上界实验，不是可部署判定器；且未测 accuracy（本 40 题无 gold 答案正确性）。
