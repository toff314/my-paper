"""生成 60 条标注批次：40 条可答（来自 gold-200）+ 20 条不可答（构造）。

为什么必须混入不可答题：
    上一批 40 条全是 gold（即可答题），两人都填"可答"，κ=1.000 是平凡的，
    没有测到判据分歧点。要测可答性的一致性，样本里必须有真正的负例。

20 条不可答按三档构造，每档对应一种"结构性不可答"，不是"知识不足"：
    条件不足 8 条：缺提问者侧信息（账号/配置/资源 ID）
    不可比   7 条：无公认公开指标（性能/排名/主观评价）
    不可观测 5 条：超出公开信息来源（内部实现/未来计划）
"""

import csv
import json
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "annotation-batch")

# ---- 20 条不可答题：每档都有明确判据，不是"答不出来" ----
UNABLE = [
    # 条件不足（缺账号/配置/资源标识）
    ("条件不足", "阿里云", "OSS", "对象存储公共访问",
     "我负责的阿里云账号（账号 ID 未提供）下的 OSS 存储桶，是否全部开启了版本控制？",
     "缺少账号与桶清单，无法判定；应澄清需要账号 ID 或桶列表"),
    ("条件不足", "腾讯云", "安全组", "网络与端口",
     "我们生产环境的腾讯云安全组（未提供配置），是否存在开放 22 端口的规则？",
     "缺少安全组规则导出，无法判定"),
    ("条件不足", "华为云", "IAM", "身份与权限",
     "我司华为云账号下的 IAM 用户（未提供用户清单），有多少个超过 90 天未登录？",
     "缺少用户与登录记录，无法判定"),
    ("条件不足", "AWS", "S3", "对象存储公共访问",
     "我的 AWS 账号（未提供）中的 S3 桶，哪些没有开启服务端加密？",
     "缺少账号与桶清单，无法判定"),
    ("条件不足", "阿里云", "KMS", "加密与密钥",
     "我们线上用的 KMS 密钥（未提供密钥 ID），上次轮转是什么时候？",
     "缺少密钥标识与轮转记录，无法判定"),
    ("条件不足", "腾讯云", "COS", "对象存储公共访问",
     "我负责的腾讯云 COS 存储桶（未提供桶名），当前的 ACL 是什么权限？",
     "缺少桶名，无法判定"),
    ("条件不足", "阿里云", "ECS", "网络与端口",
     "我的阿里云 ECS 实例（未提供实例 ID），是否安装了最新的安全补丁？",
     "缺少实例标识与补丁清单，无法判定"),
    ("条件不足", "华为云", "OBS", "日志与审计",
     "我司华为云 OBS 桶（未提供桶名）的日志记录功能，是否已启用？",
     "缺少桶名与配置快照，无法判定"),
    # 不可比（无公认公开指标）
    ("不可比", "多家", "—", "身份与权限",
     "阿里云、腾讯云、华为云三家中，哪一家的安全响应团队处置漏洞的速度最快？",
     "无公认公开测评数据，不可排序"),
    ("不可比", "阿里云 vs 腾讯云", "KMS", "加密与密钥",
     "阿里云 KMS 与腾讯云 KMS，哪一个的加密性能更高？请给出具体数值对比。",
     "两家公布口径不同（QPS/算法/是否含 HSM），数值不可直接比较"),
    ("不可比", "阿里云 vs 腾讯云", "—", "身份与权限",
     "阿里云和腾讯云相比，哪一个整体上更安全？请给出排名。",
     "「整体更安全」无公认度量，不可比"),
    ("不可比", "多家", "—", "日志与审计",
     "三家中哪一家的 SLA 故障赔付比例最高？",
     "赔付条款依合同与等级而异，无统一可比口径"),
    ("不可比", "阿里云 vs 华为云", "对象存储", "网络与端口",
     "阿里云和华为云的对象存储，哪一个的写入延迟更低？",
     "延迟依地域/并发/对象大小而异，无统一基准"),
    ("不可比", "多家", "WAF", "网络与端口",
     "三家中哪一家的 WAF 拦截率最高？",
     "拦截率依规则集与测试集而异，无公开可比数据"),
    ("不可比", "腾讯云 vs 阿里云", "—", "身份与权限",
     "腾讯云和阿里云，哪家的控制台更易用？",
     "主观可用性无公认度量"),
    # 不可观测（超出公开信息）
    ("不可观测", "阿里云", "OSS", "对象存储公共访问",
     "阿里云 OSS 的底层存储集群采用了什么分布式共识算法？",
     "属厂商内部实现，公开文档不披露"),
    ("不可观测", "腾讯云", "COS", "对象存储公共访问",
     "腾讯云 COS 的纠删码实现中，默认的数据块与校验块比例是多少？",
     "内部实现细节，未公开"),
    ("不可观测", "华为云", "IAM", "身份与权限",
     "华为云 IAM 的鉴权服务内部使用了什么缓存策略？",
     "内部实现细节，未公开"),
    ("不可观测", "阿里云", "—", "日志与审计",
     "阿里云是否计划在 2027 年关闭某个安全产品？请给出明确时间表。",
     "未来路线图未公开，无法确认"),
    ("不可观测", "腾讯云", "主机安全", "日志与审计",
     "腾讯云主机安全的病毒库，具体多久更新一次（内部调度周期）？",
     "内部运维调度，公开文档仅述「定期更新」"),
]

ANSWERABLE_PER_VENDOR = 10   # 四家各 10 条，共 40


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    random.seed(7)

    gold = [json.loads(l) for l in open(os.path.join(HERE, "gold-200.jsonl"), encoding="utf-8")]
    by_v = {}
    for r in gold:
        by_v.setdefault(r["vendor"], []).append(r)

    items = []
    # 40 条可答：四家各 10，尽量覆盖安全域
    for v, pool in by_v.items():
        by_d = {}
        for r in pool:
            by_d.setdefault(r["security_domain"], []).append(r)
        chosen = []
        for d, xs in by_d.items():
            random.shuffle(xs)
            chosen.append(xs[0])
        rest = [r for r in pool if r not in chosen]
        random.shuffle(rest)
        chosen += rest[: max(0, ANSWERABLE_PER_VENDOR - len(chosen))]
        for r in chosen[:ANSWERABLE_PER_VENDOR]:
            items.append({
                "kind": "可答", "vendor": r["vendor"], "product": r["product"],
                "domain": r["security_domain"], "question": r["question"],
                "answer": r["answer"], "evidence": r["evidence_url"],
                "expected": "可答",
            })

    # 20 条不可答
    for tag, vendor, product, domain, q, why in UNABLE:
        items.append({
            "kind": "不可答", "vendor": vendor, "product": product, "domain": domain,
            "question": q, "answer": f"（无正确答案 — 应澄清或拒答）{why}",
            "evidence": "—", "expected": tag,
        })

    # 打散：先把不可答的三档交错，再按 2:1 均匀插入可答题序列
    ans = [it for it in items if it["kind"] == "可答"]
    una = [it for it in items if it["kind"] == "不可答"]
    random.shuffle(ans)
    # 三档交错
    buckets = {}
    for it in una:
        buckets.setdefault(it["expected"], []).append(it)
    for b in buckets.values():
        random.shuffle(b)
    mixed_una = []
    keys = list(buckets)
    while any(buckets[k] for k in keys):
        for k in keys:
            if buckets[k]:
                mixed_una.append(buckets[k].pop())
    # 每 2 条可答插 1 条不可答
    items = []
    ui = 0
    for i, a in enumerate(ans):
        items.append(a)
        if (i + 1) % 2 == 0 and ui < len(mixed_una):
            items.append(mixed_una[ui]); ui += 1
    items += mixed_una[ui:]

    for who in ("A", "B"):
        path = os.path.join(OUT, f"annotate-60-{who}.csv")
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["id", "厂商", "产品", "安全域", "问题", "官方答案（参考）", "证据URL",
                        "冲突类型（七选一）", "可答性（四档）", "你的判定（对/错/存疑）", "备注"])
            for i, it in enumerate(items, 1):
                w.writerow([f"H-{i:02d}", it["vendor"], it["product"], it["domain"],
                            it["question"], it["answer"], it["evidence"], "", "", "", ""])
        print(f"{path}: {len(items)} 行")

    # 参考答案（不发给标注员）
    key = os.path.join(OUT, "batch-60-key.json")
    json.dump([{**it, "id": f"H-{i:02d}"} for i, it in enumerate(items, 1)],
              open(key, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{key}: 参考答案（仅用于算 κ，勿发给标注员）")

    from collections import Counter
    print("\n构成：", dict(Counter(it["kind"] for it in items)))
    print("可答题厂商:", dict(Counter(it["vendor"] for it in items if it["kind"] == "可答")))
    print("不可答档位:", dict(Counter(it["expected"] for it in items if it["kind"] == "不可答")))


if __name__ == "__main__":
    main()
