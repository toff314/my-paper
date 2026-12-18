# 04 · `tools/cloud-ai-cli` 在论文线的起源、使用与改动

> 工具位置：`/home/yuanwu/cspm/tools/cloud-ai-cli/`（多云 AI 助手命令行客户端：阿里云 AI 助理 / 腾讯云 KiKi / 华为云盘古 Doer）
> 作用：论文里「黑盒教师」的采集工具（`03-experiments/REPORT.md` 写明「工具：tools/cloud-ai-cli」）

## 时间线（来自会话与 git 记录）

| 时间 | 位置 | 事件 |
|---|---|---|
| 10-28 03:43–09:25 UTC | 会话 `436e475c-c8b3-4524-8950-69495bf84225` | 通过逆向技能模拟阿里云/腾讯云/华为云 AI 助理请求，做成客户端（auth/ask/session/引用链接）；提交 `dd1edbb08` 等一批 `feat(tools): cloud-ai-cli ...` |
| 10-28 | 会话 `59af330a-cdf8-484a-8569-618412c3e09e` | 「3711验证可以利用我刚写好的cloud-ai-cli自助创建么？」→ 用于资源创建/验证 |
| 10-29 11:54 | 会话 `0e98d21f` | 「你可以用我的cloud-ai-cli。」（Gold Set 标注） |
| 11-03 11:01 | 会话 `d4338914` | 「完成这个任务，使用cloud-ai-cli。」（独立命题 120 条第 3 位标注员） |
| 11-04 10:38 | 会话 `91caf45a` | 「要改就改cloud-ai-cli，逆向技能也有。」→ 当天修改 `cloud_ai_cli.py`：华为 SmartAdvisor 请求补 `portal-csrf` 头 |
| 11-10 16:25 | 提交 `e7f2da92b`（会话 `949135cd`） | `fix: cloud-ai-cli 华为 SmartAdvisor 请求补 portal-csrf 头` |

## 与论文有关的注意点

- 华为云助手有每日提问上限（约 60 次/天，超限统一返回「次数已超上限」），会与「域外静默拒答」在程序侧同形 → 见 `05-verify-engineering/quota-plan.md`；
- 华为云需要 `portal-csrf`（从 cookie `portal_csrf` 取），11/04 的改动就是补这个头；
- 阿里云批量提问会触发风控（「检测到此消息暂未完成回复」），需要新建会话或慢速重跑（`d4338914` 会话 13:45–13:51、`03-experiments/脚本/rerun_silent.py`）。
