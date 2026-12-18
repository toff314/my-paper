"""补全标注的云厂商识别：从规则路径/文案/产品名反推。

为什么需要：summary 里很多单子不含厂商名（"资产中心-云防火墙详情显示异常"），
但评论里的规则文件路径（configs/rego/cspm_rules/<cloud>/...）或文案自带厂商信号。

信号优先级（高→低）：
    1. 规则/文件名路径    cspm_rules/aws/…  ciem_rules/tencent/…
    2. 协议字段名         cloud.type='alibaba_cloud'
    3. 全文厂商名         阿里云 / 腾讯云 / 华为云 / AWS
    4. 独占产品名         OSS/COS/OBS(对象存储)  DCS/DDS(华为)  S3/CloudTrail(AWS)
"""

import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "jira-qa-all.jsonl")
OUT = os.path.join(HERE, "jira-qa-all-vendor.jsonl")

# 1) 路径/协议字段（最可靠）
PATH_SIGNALS = [
    (r"cspm_rules/(aws|aliyun|ali|tencent|huawei|azure|gcp|oci)/", None),
    (r"ciem_rules/(aws|aliyun|ali|tencent|huawei|azure|gcp|oci)/", None),
    (r"cloud\.type\s*=\s*['\"]?(\w+)", None),
]
CLOUD_ALIAS = {
    "aws": "AWS", "aliyun": "阿里云", "ali": "阿里云", "alibaba": "阿里云",
    "tencent": "腾讯云", "huawei": "华为云", "azure": "Azure",
    "gcp": "GCP", "oci": "OCI", "alibaba_cloud": "阿里云",
}

# 2) 全文厂商名
NAME_SIGNALS = [
    (r"阿里云|阿里\s*云|Alibaba\s*Cloud", "阿里云"),
    (r"腾讯云|Tencent\s*Cloud", "腾讯云"),
    (r"华为云|Huawei\s*Cloud", "华为云"),
    (r"\bAWS\b|Amazon\s*Web\s*Services", "AWS"),
    (r"\bAzure\b|微软云", "Azure"),
    (r"\bGCP\b|Google\s*Cloud", "GCP"),
    (r"\bOCI\b|Oracle\s*Cloud", "OCI"),
    (r"天翼云", "天翼云"),
]

# 3) 独占产品名（只有该云才有的叫法）
PRODUCT_SIGNALS = [
    (r"\bOSS\b(?!\s*存储桶的?!?AWS)|\bRAM\b|ActionTrail|云效|百炼|灵骏", "阿里云"),
    (r"\bCOS\b|\bCAM\b|CloudAudit|云镜|T-Sec", "腾讯云"),
    (r"\bOBS\b|盘古|\bDCS\b(?!.*Redis\s*for)|\bDDS\b|\bHSS\b|委托管理", "华为云"),
    (r"CloudTrail|\bS3\b(?!\s*兼容)|\bEBS\b|GuardDuty|Config\s*Rule", "AWS"),
    (r"\bNSG\b|Azure\s*Policy", "Azure"),
]


def infer(text: str) -> tuple[str, str]:
    """返回 (厂商, 命中信号类型)。"""
    for pattern, _ in PATH_SIGNALS:
        for m in re.finditer(pattern, text, re.I):
            alias = m.group(1).lower()
            if alias in CLOUD_ALIAS:
                return CLOUD_ALIAS[alias], "路径/协议字段"
    for pattern, vendor in NAME_SIGNALS:
        if re.search(pattern, text, re.I):
            return vendor, "厂商名"
    for pattern, vendor in PRODUCT_SIGNALS:
        if re.search(pattern, text, re.I):
            return vendor, "独占产品名"
    return "", ""


def main() -> int:
    rows = [json.loads(l) for l in open(SRC, encoding="utf-8") if l.strip()]
    filled, stats = [], Counter()
    for r in rows:
        if r.get("vendor"):
            stats["原有"] += 1
            filled.append(r)
            continue
        text = " ".join([
            r.get("raw_summary", ""), r.get("answer_root_cause", ""),
            r.get("answer_fix", ""), r.get("answer_verify", ""),
            " ".join(r.get("evidence", {}).get("files", [])),
        ])
        vendor, how = infer(text)
        if vendor:
            r["vendor"] = vendor
            r["vendor_source"] = how
            stats[how] += 1
        else:
            stats["仍无法识别"] += 1
        filled.append(r)

    with open(OUT, "w", encoding="utf-8") as f:
        for r in filled:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"总 {len(rows)} 条")
    for k, v in stats.most_common():
        print(f"  {k}: {v}")
    print("\n补全后厂商分布:")
    for v, c in Counter(r.get("vendor") or "未识别" for r in filled).most_common():
        print(f"  {v}: {c}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
