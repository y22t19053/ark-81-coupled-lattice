"""Offline, reviewable binary forecasting benchmark. Python >=3.10, standard library."""
import argparse,json,math,re,sys
from datetime import datetime, timezone,timedelta
from collections import defaultdict,Counter
from pathlib import Path
from urllib.parse import urlsplit
from statistics import mean, median

def check(ok, msg):
    if not ok: raise ValueError(msg)

def instant(s):
    check(isinstance(s,str) and re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{1,6})?Z',s),'timestamps need UTC seconds and trailing Z')
    return datetime.fromisoformat(s[:-1]+'+00:00')

def read_lines(p):
    return [json.loads(s) for s in Path(p).read_text(encoding='utf-8').splitlines() if s.strip()]

def posterior(prior, likelihood_ratio):
    check(type(prior) in (int,float) and 0 < prior < 1,'Bayesian update needs a non-extreme prior')
    check(type(likelihood_ratio) in (int,float) and math.isfinite(likelihood_ratio) and likelihood_ratio>0,'invalid likelihood ratio')
    return prior/(prior+(1-prior)/likelihood_ratio)

def scorecard(pairs):
    groups=defaultdict(list)
    for p,y in pairs: groups[min(4,int(p*5))].append((p,y))
    return dict(n=len(pairs),brier=round(mean((p-y)**2 for p,y in pairs),6) if pairs else None,
        coin_baseline=.25 if pairs else None,
        bins=[dict(lo=i/5,hi=(i+1)/5,n=len(g),mean_p=round(mean(p for p,y in g),4),observed=round(mean(y for p,y in g),4)) for i,g in sorted(groups.items())])
def valid_id(s):return isinstance(s,str) and re.fullmatch('[A-Za-z0-9_-]{1,80}',s)
def public_link(s):
    if not isinstance(s,str) or not s or any(c.isspace() for c in s):return False
    a=urlsplit(s)
    return a.scheme=='https' and a.hostname and not a.username
def evaluate(questions, forecasts, decisions, asof=None, receipts=False):
    now=instant(asof) if asof else datetime.now(timezone.utc)
    # Receipts require human inspection. A URL alone does not authenticate a date.
    if receipts:
        for r in forecasts+decisions:
            check(r.get('time_basis')=='public-receipt' and public_link(r.get('receipt','')),'missing public receipt')
    qs={q['id']:q for q in questions}
    check(len(qs)==len(questions) and qs,'duplicate or missing questions')
    for k,q in qs.items():
        check(valid_id(k) and q['version']==1 and q['criteria'] and q['authority'],'bad question')
        check(instant(q['opens'])<instant(q['freeze'])<instant(q['review_from'])<instant(q['review_by']),'invalid event dates')
    # Decision sequence is append-only. Appeals require a fresh proposal and reviewer.
    stage={k:'pending' for k in qs}; proposed={}; final={}; trail={}; ids=set()
    people=defaultdict(set)
    for r in forecasts:people[r['event']].add(r['actor'])
    for d in decisions:
        k=d['event']; check(k in qs and d['version']==qs[k]['version'],'bad decision event/version')
        t=instant(d['at']);check(valid_id(d['id']) and d['id'] not in ids,'duplicate or bad id');ids.add(d['id'])
        prev=trail.get(k);check(d['previous']==(prev['id'] if prev else None),'broken decision link')
        if prev:check(t>instant(prev['at']),'decisions out of order')
        check(t<=now and t>=instant(qs[k]['review_from']),'premature decision')
        check(public_link(d['evidence']) and d['reason'].strip(),'need evidence + notes')
        check(valid_id(d['reviewer']) and d['reviewer'] not in people[k],'conflicted reviewer')
        act=d['action']
        if act=='propose':
            check(stage[k] in ('pending','disputed'),'duplicate proposal')
            check(d['outcome'] in ('yes','no','void'),'bad outcome')
            if t>instant(qs[k]['review_by']):check(d['outcome']=='void','late initial proposal must void')
            proposed[k]=d;stage[k]='proposed'
        elif act=='dispute':
            check(stage[k] in ('proposed','final'),'nothing to dispute')
            check(t<=instant(proposed[k]['at'])+timedelta(days=14),'appeal window over')
            stage[k]='disputed';final.pop(k,None)
        elif act=='confirm':
            check(stage[k]=='proposed','proposal required')
            r=proposed[k];check(d['reviewer']!=r['reviewer'],'independent reviewer required')
            check(t>=instant(r['at'])+timedelta(days=7),'review period short')
            check(d['outcome']==r['outcome'],'proposal changed')
            final[k]=d['outcome'];stage[k]='final'
        else:raise ValueError('unknown action')
        trail[k]=d
    last={}; opening={}; kinds={}; updates=Counter()
    for r in forecasts:
        k=r['event']; a=r['actor'];pair=(a,k)
        check(k in qs and r['version']==qs[k]['version'],'unknown event/version')
        check(valid_id(r['id']) and r['id'] not in ids and valid_id(a),'duplicate or invalid forecast id');ids.add(r['id'])
        check(r['kind'] in ('human','ai','market') and kinds.setdefault(a,r['kind'])==r['kind'],'invalid kind')
        check(type(r['p']) in (int,float) and 0<=r['p']<=1 and r['reason'].strip(),'invalid probability or reason')
        check(r['reuse'] in ('evaluation-only','training-opt-in'),'reuse required')
        t=instant(r['at']);q=qs[k]
        check(instant(q['opens'])<=t<instant(q['review_from']) and t<=now,'forecast outside window')
        if r['kind']=='ai':
            check(r['model'] and r['run'] and r['access'] and instant(r['information_cutoff'])<=t,'invalid AI metadata')
        if r['kind']=='market': check(public_link(r['source']) and r['terms_match'] is True,'incompatible market')
        prev=last.get(pair)
        check(r['previous']==(prev['id'] if prev else None),'broken forecast link')
        if prev:check(t>instant(prev['at']),'forecast chronology')
        if 'lr' in r:
            check(prev is not None and abs(posterior(prev['p'],r['lr'])-r['p'])<.00001,'posterior mismatch')
        last[pair]=r
        if t<instant(q['freeze']):opening[pair]=r
        else:updates[a]+=1
    out={};crowds={};event_rows=[]
    ys={k:int(y=='yes') for k,y in final.items() if y!='void'}
    for k,q in qs.items():
        hum=[r['p'] for (a,j),r in opening.items() if j==k and r['kind']=='human']
        if len(hum)>=3:crowds[k]=median(hum)
        limit=instant(proposed[k]['at'])+timedelta(days=14) if k in proposed else None
        event_rows.append(dict(id=k,track=q.get('track'),status=stage[k],outcome=final.get(k),human_n=len(hum),human_median=crowds.get(k),
            appeal_open=stage[k] in ('proposed','final') and now<=limit,
            proposal_due=q['review_by'],last_decision=trail.get(k,{}).get('id')))
    def actor_rows(probs):
        usable={k:p for k,p in probs.items() if k in ys}
        return dict(frozen=len(probs),questions=sorted(usable),by_event={k:round((p-ys[k])**2,6) for k,p in usable.items()},**scorecard([(p,ys[k]) for k,p in usable.items()]))
    for a,kind in kinds.items():
        frozen={k:r['p'] for (who,k),r in opening.items() if who==a}
        out[a]=dict(kind=kind,after_freeze=updates[a],**actor_rows(frozen))
    panel=[a for a in kinds if kinds[a]!='market' and out[a]['frozen']]
    comparable=[k for k in qs if panel and k in ys and all((a,k) in opening for a in panel)]
    shared={a:scorecard([(opening[(a,k)]['p'],ys[k]) for k in comparable]) for a in panel}
    # Keep the original 18 fixed headline calls independent from estimated probabilities.
    original=[k for k in qs if qs[k].get('track')=='original']
    headline=dict(total=len(original),yes=sum(ys.get(k)==1 for k in original),no=sum(ys.get(k)==0 for k in original),
        pending=sum(k not in final for k in original),void=sum(final.get(k)=='void' for k in original))
    return dict(as_of=now.isoformat(),record_mode='receipt-fields-checked-manual-review-required' if receipts else 'simulation-only',
        original_headlines=headline,common_scores=shared,submitted_rows=len(forecasts),question_count=len(qs),resolved=len(ys),void=list(k for k,v in final.items() if v=='void'),
        unresolved=[k for k in qs if k not in final],actors=out,crowd=actor_rows(crowds),common_scored_questions=comparable,events=event_rows)
def main():
    ap=argparse.ArgumentParser();base=Path(__file__).resolve().parent/'data'
    ap.add_argument('--data',type=Path,default=base);ap.add_argument('--as-of',help='Reject future rows relative to this UTC instant, supply a matching snapshot')
    ap.add_argument('--receipts',action='store_true',help='Require a public-receipt link for every entry and decision. Inspect all links separately.')
    a=ap.parse_args();d=a.data
    report=evaluate(json.loads((d/'questions.json').read_text(encoding='utf-8')),read_lines(d/'forecasts.jsonl'),read_lines(d/'decisions.jsonl'),a.as_of,a.receipts)
    print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=='__main__': main()
