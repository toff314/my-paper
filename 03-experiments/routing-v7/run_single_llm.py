#!/usr/bin/env python3
"""单标签 LLM 判定器（强基线）：同一批模型，直接输出四档之一。"""
import os, json, csv, re, time, argparse, concurrent.futures, requests
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BASE = os.environ.get('ANTHROPIC_BASE_URL', '').rstrip('/')
KEY = os.environ.get('ANTHROPIC_AUTH_TOKEN') or os.environ.get('ANTHROPIC_API_KEY')
TIERS = ['可答', '条件不足', '不可比', '不可观测']
SYS = ('请判断给定的云安全问题属于哪一档可答性，最终只输出一个词（可答 / 条件不足 / 不可比 / 不可观测），不要输出其他文字。\n'
       '定义：\n- 可答：公开文档可唯一确定\n- 条件不足：需要提问者的账号/资源/上下文信息才能确定\n'
       '- 不可比：没有公认的公开指标可比\n- 不可观测：超出任何公开来源（内部实现、内部调度、未来计划）')

def ask(model, q):
    thinking = model.startswith('k3')
    body = {'model': model, 'max_tokens': 1500 if thinking else 16,
            'temperature': 0.6 if thinking else 0, 'system': SYS,
            'messages': [{'role': 'user', 'content': q}]}
    body['thinking'] = {'type': 'enabled'} if thinking else {'type': 'disabled'}
    for attempt in range(3):
        try:
            r = requests.post(BASE + '/v1/messages', headers={'x-api-key': KEY, 'anthropic-version': '2023-06-01',
                              'content-type': 'application/json'}, json=body, timeout=120)
            if r.status_code == 200:
                d = r.json(); out = ''.join(c.get('text', '') for c in d.get('content', []) if c.get('type') == 'text').strip()
                for t in TIERS:
                    if t in out: return t, 'ok', body
                return 'UNPARSED:' + out[:40], 'ok', body
            err = f'HTTP {r.status_code}: {r.text[:160]}'
        except Exception as e:
            err = f'EXC {e}'
        time.sleep(2 * (attempt + 1))
    return 'ERROR', err, body

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--models', default='kimi-for-coding,k3.2-flash')
    ap.add_argument('--sets', default='ind120,ood85')
    ap.add_argument('--workers', type=int, default=8)
    args = ap.parse_args()
    sets = {}
    sets['ind120'] = [{'id': x['id'], 'question': x['question'], 'gold_tier': x['tier']}
                      for x in (json.loads(l) for l in open(os.path.join(ROOT, 'independent/out-120-3p/independent-gold.jsonl')))]
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'ood-round2/题库-不可答90题-论文可用.csv'), encoding='utf-8-sig')))
    sets['ood85'] = [{'id': r['id'], 'question': r['question'], 'gold_tier': r['tier_hint']} for r in rows]
    for model in [m.strip() for m in args.models.split(',') if m.strip()]:
        for sname in args.sets.split(','):
            items = sets[sname]
            print(f'== {model} {sname} n={len(items)}', flush=True)
            def work(it):
                pred, err, body = ask(model, it['question'])
                return {**it, 'pred': pred, 'model': model, 'param': {'temperature': body['temperature'], 'thinking': body.get('thinking')},
                        'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'error': err if pred == 'ERROR' else ''}
            with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
                recs = list(ex.map(work, items))
            json.dump(recs, open(os.path.join(HERE, f'single_{model}_{sname}.json'), 'w'), ensure_ascii=False, indent=1)
            acc = sum(r['pred'] == r['gold_tier'] for r in recs)/len(recs)
            print('   saved acc=%.3f' % acc, flush=True)

if __name__ == '__main__':
    main()
