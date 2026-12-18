# 云知识标注作业说明（子任务执行规范）

工作目录：`/home/yuanwu/cspm/.agents/runs/0e98d21f-f979-47f5-8570-44461fb0e8db/work`

## 目标

为分配的 25 条题目，各产出 1 条「问题 + 唯一答案 + 官方逐字原文」记录，写入
`annotated/<provider>.jsonl`（UTF-8，每行一个 JSON 对象，不要包数组）。

## 已有材料

| 文件 | 说明 |
|---|---|
| `questions.jsonl` | 100 条选题（id/vendor/product/domain/q/a）。**预期答案 a 仅供参考，必须以官方文档为准** |
| `results/<provider>.jsonl` | 云厂商 AI 助手给出的答案摘要 + 官方文档 URL 候选（`refs`）。候选**可能不准**，甚至混入别家域名，必须自己抓页面确认 |
| `fetch_many.py` | 并发抓官网正文：`python3 fetch_many.py urls.txt pages_<provider> 4`，urls.txt 每行 `ID URL`；华为云页面自动用 playwright 渲染绕过 WAF |
| `fetch_page.py` | 单页抓取：`python3 fetch_page.py pages_<provider> <url>`（输出 hash 文件名，不推荐） |
| `extract.py` | 关键词定位：`python3 extract.py pages_<provider> K-051 "默认端口" "8635"`，输出命中行，便于快速定位原句 |
| `pages_aws/K-0xx.txt` | AWS 25 页已抓好，可直接读 |
| `lint.py` | 机械校验：`python3 lint.py annotated pages_aws`（pages 目录可多次/合并传，见脚本 glob） |

## 每条记录字段（20 个 key，全部必填，缺失写「无」）

```json
{"id":"K-051","vendor":"华为云","product":"IAM","security_domain":"身份与权限",
 "question":"...？","answer":"...","conditions":"...",
 "evidence_url":"https://support.huaweicloud.com/...",
 "evidence_quote":"逐字原文","common_wrong_answer":"...",
 "conflict_type":"无","evidence_accessed_at":"2026-10-29",
 "wrong_answer_origin":"常识推断","difficulty":"中","fact_stability":"静态事实",
 "annotator":"fabric","reviewer":"无","review_status":"linted",
 "pilot_error_rate":"无（待试点）","conflict_with":"无"}
```

- `vendor`：固定为 `阿里云` / `腾讯云` / `华为云` / `AWS`
- `security_domain`：只能取 `身份与权限` `对象存储公共访问` `日志与审计` `加密与密钥` `网络与端口`
- `conflict_type` ∈ {事实互斥, 条件不同, 产品映射错误, 版本不同, 粒度不同, 证据不足, 问题重解释, 无}
- `wrong_answer_origin` ∈ {检查项, 盲答, 他云做法, 常识推断}
- `difficulty` ∈ {易, 中, 难}；`fact_stability` ∈ {静态事实, 控制台路径, 可变默认值}
- 工作流字段固定：`annotator=fabric`，`reviewer=无`，`review_status=linted`，`pilot_error_rate=无（待试点）`，`evidence_accessed_at=2026-10-29`

## 硬性规则（不满足会被 lint 打回）

1. `evidence_url` 必须是该厂商自己的域名：阿里云 `help.aliyun.com`、腾讯云 `cloud.tencent.com`、华为云 `support.huaweicloud.com`、AWS `docs.aws.amazon.com`；必须免登录可访问。
2. `evidence_quote` 必须从该 URL 的抓取正文里**逐字摘抄**连续原文 10–300 字符（中文按字符算）。**禁止改写、拼接、翻译、加省略号**。lint 会把 quote 与抓取正文去掉空白后做子串比对，对不上即 ERROR。
3. `answer` 一句话，必须含具体值/名称/条件，**不得含**：取决于 / 视情况 / 一般情况下 / 可能。
4. `question` 一个问句只问一件事，以「？」结尾，且不得包含 answer 全文。
5. `conditions` 只写答案成立的前提（地域/版本/时间/API 类型）；没有写 `无`。
6. 每条必须真实抓页面。**不允许凭记忆填 quote**。抓不到正文就换 URL。
7. 事实级去重：同 vendor+product+answer 不得重复。
8. 若文档与预期答案不符（很常见）：**以文档为准改写 answer**；若原问题答案不唯一（如"STS 最长有效期"取决于 API），**改写 question 使其有唯一答案**（限定 API/场景），保持同产品同安全域，并在 `work/notes-<provider>.md` 里记录改了什么、为什么。

## 质量要求（区分度）

- 目标：懂云但不懂这家云的人答错概率 > 50%。优先选「默认值 / 默认权限 / 归属关系 / 默认开关状态 / 匹配顺序」这类反直觉事实。
- `common_wrong_answer` 必须可信、有出处感（他云做法 / 通用默认值 / 检查项写法），并让 `wrong_answer_origin` 与之匹配。
- `conflict_type`：确实与他云事实互斥/条件不同才标，否则写 `无`；不要硬凑。`问题重解释` 意味着本条写歪了，必须重写。

## 交付前自检

```bash
python3 lint.py annotated pages_aws    # 需把所有云的页面目录都纳入，见 lint.py glob 规则
```

把所属云 25 条全部写完后跑一次，ERROR 必须为 0；WARN（缺正文无法校验 quote）必须逐条补充抓取解决。

## 输出与回报

- 写 `annotated/<provider>.jsonl`
- 写 `notes-<provider>.md`：记录与预期答案不符而改写的条目、替换的选题、以及每条实际使用的证据 URL 与抓取状态
- 回报：完成条数、lint ERROR/WARN 数量、改写过的 id 列表
