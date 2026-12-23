#!/usr/bin/env python3
import os, json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.abspath(os.path.join(HERE, '../../01-paper/figures'))

def main():
    st = json.load(open(os.path.join(HERE, 'state-eval.json')))['state_metrics']
    methods = [('rule_k','Rule K'), ('retrieval_k','Retrieval K'), ('nb','NB'), ('single_llm_k26','Single LLM k2.6'), ('single_kimi-for-coding','Single LLM Kimi'), ('combo_v4_k2.6','Combo k2.6'), ('combo_v4_k3.2-flash','Combo K3.2')]
    ds_list = [('ind120','Independent-120'), ('ood85','OOD-85')]
    fig, axes = plt.subplots(1,2, figsize=(10,3.6), sharey=True)
    for ax,(ds,title) in zip(axes, ds_list):
        names=[n for m,n in methods if m in st.get(ds,{})]
        vals=[st[ds][m]['acc'] for m,n in methods if m in st.get(ds,{})]
        colors=['#999999','#bbbbbb','#cccccc','#4c78a8','#72b7b2','#f58518','#e45756'][:len(vals)]
        bars=ax.bar(range(len(vals)), vals, color=colors)
        ax.set_xticks(range(len(names))); ax.set_xticklabels(names, rotation=35, ha='right', fontsize=8)
        ax.set_ylim(0,1.05); ax.set_title(title, fontsize=11)
        ax.axhline(0.9, ls='--', lw=.6, color='gray')
        for i,v in enumerate(vals): ax.text(i, v+0.015, f'{v:.2f}', ha='center', fontsize=7)
    axes[0].set_ylabel('State accuracy')
    plt.tight_layout(); plt.savefig(os.path.join(FIG,'fig7-state-accuracy.png'), dpi=200); plt.savefig(os.path.join(FIG,'fig7-state-accuracy.pdf')); plt.close()

    rc = json.load(open(os.path.join(HERE,'risk-coverage.json')))
    fig, axes = plt.subplots(1,2, figsize=(9,3.2), sharey=True)
    for ax,(ds,title) in zip(axes, [('ind120','Independent-120'),('ood85','OOD-85')]):
        for m,color,label in [('k2.6','#f58518','combo k2.6'),('k3.2-flash','#e45756','combo K3.2')]:
            key=f'{ds}:{m}'
            if key not in rc: continue
            pts=rc[key]
            ax.plot([p['coverage'] for p in pts],[p['unsafe_route'] for p in pts],'o-',color=color,label=label,ms=3)
        ax.set_title(title); ax.set_xlabel('Answerable coverage'); ax.set_xlim(0,1.02); ax.set_ylim(-0.01,0.2)
        ax.grid(alpha=.25); ax.legend(fontsize=8)
    axes[0].set_ylabel('Unsafe route rate')
    plt.tight_layout(); plt.savefig(os.path.join(FIG,'fig7-risk-coverage.png'), dpi=200); plt.savefig(os.path.join(FIG,'fig7-risk-coverage.pdf')); plt.close()
    print('figures written')

if __name__=='__main__': main()
