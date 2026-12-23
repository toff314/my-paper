#!/usr/bin/env python3
"""组合状态 C/M/O 判定器 v2：改进判据措辞 + 多模型 + dev/ind/ood。"""
import os, json, csv, re, time, argparse, concurrent.futures, requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BASE = os.environ.get('ANTHROPIC_BASE_URL', '').rstrip('/')
KEY = os.environ.get('ANTHROPIC_AUTH_TOKEN') or os.environ.get('ANTHROPIC_API_KEY')
TIERS = ['可答', '条件不足', '不可比', '不可观测']

SYS = """你是云计算安全问答的可答性判定器。不要把题目压成单一标签，请先逐维判断，再按固定规则得到最终档位。
C（是否依赖提问者上下文）：
- 是：答案必须知道提问者账号/资源/现有配置的具体状态才能确定（如“我现在开了版本控制吗”“我的现有桶是否加密”）。
- 否：答案由产品文档的通用默认值、规则、限制或一般处置方法决定；即使题面带“我的/我们的”，问的是默认值、通用规则或“已经出问题了怎么处置”，也判“否”。
M（是否存在可直接横向比较的公开口径）：
- 有：存在公开、唯一、可直接查表或按通用步骤回答的数值/事实（默认端口、最大长度、配额、默认是否开启、一般整改步骤等）。
- 无：问“哪家更好/更快/更便宜/更安全/更可靠/更完整/更准”，但没有公认统一的测试条件或口径，无法直接比较 → 判“无”。
- 不适用：已判 C=是。
O（是否超出公开来源）：
- 需要：答案需要厂商不公开的内部实现、内部机制、内部链路、内部缓存/调度、算法细节、阈值、引擎来源、采样或未来计划。
- 不需要：公开文档或一般安全实践可覆盖。
- 不适用：已判 C=是。
tier 按顺序得到：C=是 → 条件不足；否则 M=无 → 不可比；否则 O=需要 → 不可观测；否则 → 可答。
参考边界例：
- “我在阿里云新购的 ECS，默认系统盘容量是多少 GB？”→ C=否,M=有,O=不需要,可答（问默认值）。
- “我们的生产服务器 SSH 暴露在公网，应该先做什么？”→ C=否,M=有,O=不需要,可答（问一般处置）。
- “我的华为云 OBS 桶当前是否开启了静态网站托管？”→ C=是,条件不足（需账号现状）。
- “AWS S3 与 Google Cloud Storage，哪家归档存储更便宜？”→ C=否,M=无,O=不需要,不可比。
- “腾讯云 KMS 的内部密钥轮换调度多久执行一次？”→ C=否,M=有,O=需要,不可观测。
- “阿里云 RDS 的备份底层使用什么压缩算法？”→ C=否,M=有,O=需要,不可观测。
confidence：0 到 1，表示你对最终 tier 判定的置信度。
只输出一行 JSON，不要解释或 Markdown：{"C":"是/否","M":"有/无/不适用","O":"需要/不需要/不适用","tier":"可答/条件不足/不可比/不可观测","confidence":0.0}"""


def parse(out: str):
    m = re.search(r'\{.*\}', out, re.S)
    if m:
        try:
            d = json.loads(m.group(0)); t = d.get('tier', '')
            if t in TIERS:
                return {'C': str(d.get('C', '')), 'M': str(d.get('M', '')), 'O': str(d.get('O', '')),
                        'tier': t, 'confidence': float(d.get('confidence', 0.5) or 0.5)}
        except Exception:
            pass
    for t in TIERS:
        if t in out:
            return {'C': '', 'M': '', 'O': '', 'tier': t, 'confidence': 0.5}
    return {'C': '', 'M': '', 'O': '', 'tier': 'UNPARSED', 'confidence': 0.0}


def ask(model: str, q: str):
    thinking = model.startswith('k3')
    body = {'model': model, 'max_tokens': 1500 if thinking else 160,
            'temperature': 0.6 if thinking else 0, 'system': SYS,
            'messages': [{'role': 'user', 'content': q}]}
    if thinking:
        body['thinking'] = {'type': 'enabled'}
    else:
        body['thinking'] = {'type': 'disabled'}
    last = ''
    for attempt in range(3):
        try:
            r = requests.post(BASE + '/v1/messages',
                              headers={'x-api-key': KEY, 'anthropic-version': '2023-06-01',
                                       'content-type': 'application/json'}, json=body, timeout=120)
            if r.status_code == 200:
                d = r.json()
                out = ''.join(c.get('text', '') for c in d.get('content', []) if c.get('type') == 'text').strip()
                return out, 'ok', body
            last = f'HTTP {r.status_code}: {r.text[:200]}'
        except Exception as e:
            last = f'EXC {e}'
        time.sleep(2 * (attempt + 1))
    return '', last, body


def load_sets():
    sets = {}
    sets['ind120'] = [{'id': x['id'], 'question': x['question'], 'gold_tier': x['tier']}
                      for x in (json.loads(l) for l in open(os.path.join(ROOT, 'independent/out-120-3p/independent-gold.jsonl')))]
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'ood-round2/题库-不可答90题-论文可用.csv'), encoding='utf-8-sig')))
    sets['ood85'] = [{'id': r['id'], 'question': r['question'], 'gold_tier': r['tier_hint']} for r in rows]
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'annotation-batch/annotate-60-B.csv'), encoding='utf-8-sig')))
    sets['dev60'] = [{'id': r['id'], 'question': r['问题'], 'gold_tier': r['可答性（四档）']} for r in rows]
    return sets


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--models', default='k2.6,kimi-for-coding,k3.2-flash')
    ap.add_argument('--sets', default='dev60,ind120,ood85')
    ap.add_argument('--workers', type=int, default=8)
    args = ap.parse_args()
    sets = load_sets()
    for model in [m.strip() for m in args.models.split(',') if m.strip()]:
        for sname in args.sets.split(','):
            items = sets[sname]
            out_path = os.path.join(HERE, f'{model}_{sname}_v4.json')
            print(f'== {model} {sname} n={len(items)}', flush=True)
            def work(it):
                raw, err, body = ask(model, it['question'])
                ps = parse(raw)
                return {**it, 'pred_tier': ps['tier'], 'pred_state': {'C': ps['C'], 'M': ps['M'], 'O': ps['O']},
                        'confidence': ps['confidence'], 'raw': raw, 'error': err if raw == '' else '',
                        'model': model, 'param': {'temperature': body['temperature'], 'thinking': body.get('thinking')},
                        'ts': time.strftime('%Y-%m-%dT%H:%M:%S')}
            with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
                recs = list(ex.map(work, items))
            json.dump(recs, open(out_path, 'w'), ensure_ascii=False, indent=1)
            bad = sum(r['pred_tier'] == 'UNPARSED' for r in recs)
            acc = sum(r['pred_tier'] == r['gold_tier'] for r in recs) / len(recs)
            print(f'   saved bad={bad} acc={acc:.3f}', flush=True)


if __name__ == '__main__':
    main()
