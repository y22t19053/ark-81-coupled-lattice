"""Print a Markdown audit snapshot. The scorer validates the input first."""
from pathlib import Path
import argparse
from score import from_directory

def render(o):
    a=o['original_headlines']
    col='Frozen' if o['locked'] else 'Opening entries (unlocked)'
    output=['# After Tomorrow · 2027 / 明日之后', '',
        '**'+o['record_mode']+'** · '+o['as_of'],'',
        f"Original headlines / 原 {a['total']} 条 · yes {a['yes']} · no {a['no']} · pending {a['pending']} · void {a['void']}",'',
        f"Questions {o['question_count']} · scored {o['resolved']} · void {len(o['void'])} · unresolved {len(o['unresolved'])}",'',
        'Brier ↓ · Always-50% baseline 0.25 on settled binary events. A dash means no data. Results marked as open to appeal may change.','',
        f'| Entry | Kind | {col} | Scored | Brier | Updates after lock |',
        '|---|---|---:|---:|---:|---:|']
    if not a['total']:del output[4:6]
    if any(e['status']=='provisional' for e in o['events']):
        output[4:4]=['**Provisional · 申诉期内，分数可能变化。**','']
    def fmt(v):return '—' if v is None else str(v)
    people=[*o['actors'].items(),('Median of humans',dict(o['crowd'],kind='crowd',after_freeze='—'))]
    for name,r in people:
        output.append(f"| {name} | {r['kind']} | {r['frozen'] if o['locked'] else r['opening_count']} | {r['n']} | {fmt(r['brier'])} | {r['after_freeze']} |")
    output.extend(['','## Same resolved questions / 共同结算题','',', '.join(o['common_scored_questions']) or '—',''])
    if not o['common_scored_questions']:output.append('No shared resolved items. / 暂无共同结算题，无法比较。')
    for name,r in o['common_scores'].items():output.append(f"- {name} · n={r['n']} · Brier {fmt(r['brier'])}")
    if o['resolved']:
        output.extend(['','## Per-question Brier / 逐题损失','','| Entry | Question | Brier |','|---|---|---:|'])
        for name,r in people:
            for k,v in r['by_event'].items():output.append(f"| {name} | {k} | {v} |")
    output.extend(['','## Calibration / 校准观察','','| Entry | Bucket | n | Mean probability | Observed |','|---|---|---:|---:|---:|'])
    for name,r in people:
        for b in r['bins']:
            output.append(f"| {name} | [{b['lo']}, {b['hi']}"+(']' if b['hi']==1 else ')')+f" | {b['n']} | {b['mean_p']} | {b['observed']} |")
    if not any(r['n'] for _,r in people):output.append('| No outcomes yet | — | 0 | — | — |')
    output.extend(['','## Decisions / 逐题裁决','','| Question | Status | Outcome | Humans | Median | Appeal open | Last decision |','|---|---|---|---:|---:|---|---|'])
    for r in o['events']:
        output.append(f"| {r['id']} | {r['status']} | {fmt(r['outcome'])} | {r['human_n']} | {fmt(r['human_median'])} | {r['appeal_open']} | {fmt(r['last_decision'])} |")
    output.extend(['','Check decisions.jsonl in this snapshot for evidence. Verify identity, receipts and conflicts before publication.'])
    return '\n'.join(output)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--data',type=Path,default=Path(__file__).parent/'data')
    ap.add_argument('--receipts',action='store_true')
    ap.add_argument('--as-of')
    a=ap.parse_args()
    d=a.data
    try:print(render(from_directory(d,a.as_of,a.receipts)))
    except (ValueError,KeyError,TypeError,AttributeError,OSError) as error:ap.error(str(error))
