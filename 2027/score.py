"""Offline, reviewable binary forecasting benchmark. Python >=3.10, standard library."""
import argparse,json,math,re,hashlib,unicodedata
from decimal import Decimal
from datetime import datetime, timezone,timedelta
from collections import defaultdict,Counter
from pathlib import Path
from urllib.parse import urlsplit
from statistics import mean, median

def check(ok, msg):
    if not ok: raise ValueError(msg)

def instant(s):
    check(isinstance(s,str) and re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{1,6})?Z',s),'timestamps need UTC seconds and trailing Z')
    return datetime.strptime(s,'%Y-%m-%dT%H:%M:%S'+('.%f' if '.' in s else '')+'Z').replace(tzinfo=timezone.utc)

def read_lines(p):
    return [json.loads(s) for s in Path(p).read_text(encoding='utf-8').split('\n') if s.strip()]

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
    return a.scheme=='https' and bool(a.hostname) and a.username is None and chr(92) not in s and not any(ord(c)<32 for c in s)
# Frozen round-one anchors. Compare a canonical serialization so whitespace and
# object key order in the editor's copy are immaterial.
PUBLIC_START='2026-12-29T13:24:09Z'
PUBLIC_IDS=('MR27-21','MR27-24')
PUBLIC_DIGEST='37c9e7b27023b0d1b2026c2657c2ad21d0993239292f68f9e293409b83c28629'
THREAD='https://github.com/y22t19053/ark-81-coupled-lattice/issues/1#issuecomment-'

def validate_receipts(questions, forecasts, decisions, archive, now):
    """Cross-check a private, manually reviewed archive. No network access."""
    check(isinstance(archive,dict),'reviewed receipts.json required')
    check(now>=instant(PUBLIC_START),'snapshot predates public opening')
    check(len(questions)==2 and {q.get('id') for q in questions}==set(PUBLIC_IDS),'only both public questions belong in round 1')
    packed=json.dumps(sorted(questions,key=lambda q:q['id']),ensure_ascii=False,sort_keys=True,separators=(',',':'))
    check(hashlib.sha256(packed.encode('utf-8')).hexdigest()==PUBLIC_DIGEST,'opening question changed')
    comments={}
    for c in archive.get('comments',[]):
        link=c['html_url']
        check(type(c['id']) is int and c['id']>0 and link==THREAD+str(c['id']) and link not in comments,'wrong or duplicate issue comment')
        comments[link]=c
    reviews=archive.get('reviews',{})
    check(isinstance(reviews,dict) and set(reviews)=={x['id'] for x in forecasts+decisions},'review manifest mismatch')
    aliases={}; logins={}; seen=set()
    for r in forecasts+decisions:
        check(r.get('time_basis')=='public-receipt' and public_link(r.get('receipt')),'missing public receipt')
        v=reviews[r['id']]
        check(v.get('verified') is True and r['receipt']==v.get('url') and
              r['at']==v.get('at') and r['event']==v.get('event'),'receipt review mismatch')
    for r in forecasts:
        check(r['kind']=='human' and r['reuse']=='evaluation-only','only evaluation-only human entries compete')
        c=comments.get(r['receipt'])
        check(c is not None and c['created_at']==c['updated_at']==r['at'],'missing, edited or mistimed comment')
        check(instant(r['at'])>=instant(PUBLIC_START),'comment before question snapshot')
        who=c['user']; uid=who['id']; actor=r['actor']; name=actor.casefold()
        check(who['type']=='User' and type(uid) is int and uid>0 and who['login'].casefold()==name,'GitHub author mismatch')
        check(aliases.setdefault(name,uid)==uid and logins.setdefault(uid,actor)==actor,'duplicate or inconsistent account')
        key=(c['id'],r['event'])
        check(key not in seen,'duplicate comment per question')
        seen.add(key)
        body=c['body']; v=reviews[r['id']]
        check(isinstance(body,str) and v.get('consent') in ('Score my forecast','同意公开计分')
              and v['consent'].casefold() in body.casefold(),'missing scoring permission')
        check(re.search(r'(?<![A-Za-z0-9_-])'+re.escape(r['event'])+r'(?![A-Za-z0-9_-])',body,re.I),'question ID missing')
        check(r['reason'].strip() and r['reason'] in body,'reason missing from receipt')
        check(not re.search(r"(?i)(?:do not|don['’]t|never)\s+score my forecast|不\s*同意公开计分",body),
              'conflicting scoring permission')
        # Match a quoted value, never guess which number belongs to a question.
        token=v.get('value','')
        check(isinstance(token,str) and token and token in body,'absent probability quote')
        check(re.search(r'(?<![0-9.,+−-])'+re.escape(token)+r'(?![0-9%％]|[.,][0-9])',body),'partial probability')
        # Reject a switched pair in the ordinary 'ID value / ID value' template.
        direct=re.findall(re.escape(r['event'])+r'[\s:=：*|·\-]*([0-9]+(?:[.][0-9]+)?[ \t]*[%％])',body,re.I)
        if direct:
            check(len(set(direct))==1 and token==direct[0],'ambiguous or switched probability')
        normalized=unicodedata.normalize('NFKC',token)
        m=re.fullmatch(r'([0-9]{1,3}(?:[.][0-9]+)?|[.][0-9]+)[ \t]*([%％]?)',normalized)
        if m:
            value=Decimal(m[1])/(100 if m[2] else 1)
            check(value==Decimal(str(r['p'])),'probability mismatch')
        else:
            # The issue also permits natural language. Require an explicit
            # transcription verified by the editor for nonnumeric wording.
            check(not re.search(r'[0-9]',token) and v.get('transcribed_p')==r['p'],'manual transcription required')
    for d in decisions:
        v=reviews[d['id']]
        check(d['reviewer']==v.get('reviewer') and d['action']==v.get('action') and
              d.get('outcome')==v.get('outcome') and d['evidence']==v.get('evidence'),'decision receipt mismatch')

def evaluate(questions, forecasts, decisions, asof=None, receipts=False, archive=None):
    now=instant(asof) if asof else datetime.now(timezone.utc)
    if receipts:validate_receipts(questions,forecasts,decisions,archive,now)
    qs={q['id']:q for q in questions}
    check(len(qs)==len(questions) and qs,'duplicate or missing questions')
    for k,q in qs.items():
        check(valid_id(k) and type(q['version']) is int and q['version']==1 and q['criteria'] and q['authority'],'bad question')
        check(instant(q['opens'])<instant(q['freeze'])<instant(q['review_from'])<instant(q['review_by']),'invalid event dates')
    # Decision sequence is append-only. Appeals require a fresh proposal and reviewer.
    stage={k:'pending' for k in qs}; proposed={}; final={}; trail={}; ids=set()
    people=defaultdict(set)
    for r in forecasts:people[r['event']].add(r['actor'].casefold())
    for d in decisions:
        k=d['event']; check(k in qs and type(d['version']) is int and d['version']==qs[k]['version'],'bad decision event/version')
        t=instant(d['at']);check(valid_id(d['id']) and d['id'] not in ids,'duplicate or bad id');ids.add(d['id'])
        prev=trail.get(k);check(d['previous']==(prev['id'] if prev else None),'broken decision link')
        if prev:check(t>instant(prev['at']),'decisions out of order')
        check(t<=now and t>=instant(qs[k]['review_from']),'premature decision')
        check(public_link(d['evidence']) and d['reason'].strip(),'need evidence + notes')
        check(valid_id(d['reviewer']) and d['reviewer'].casefold() not in people[k],'conflicted reviewer')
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
            r=proposed[k];check(d['reviewer'].casefold()!=r['reviewer'].casefold(),'independent reviewer required')
            check(t>=instant(r['at'])+timedelta(days=7),'review period short')
            check(d['outcome']==r['outcome'],'proposal changed')
            final[k]=d['outcome'];stage[k]='final'
        else:raise ValueError('unknown action')
        trail[k]=d
    last={}; opening={}; kinds={}; updates=Counter()
    for r in forecasts:
        k=r['event']; a=r['actor'];pair=(a,k)
        check(k in qs and type(r['version']) is int and r['version']==qs[k]['version'],'unknown event/version')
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
        status='provisional' if stage[k]=='final' and now<=limit else stage[k]
        event_rows.append(dict(id=k,track=q.get('track'),status=status,outcome=final.get(k),human_n=len(hum),human_median=crowds.get(k),
            appeal_until=limit.isoformat() if limit else None,appeal_open=stage[k] in ('proposed','final') and now<=limit,
            proposal_due=q['review_by'],last_decision=trail.get(k,{}).get('id')))
    def actor_rows(probs):
        usable={k:p for k,p in probs.items() if k in ys}
        return dict(frozen=sum(now>=instant(qs[k]['freeze']) for k in probs),opening_count=len(probs),questions=sorted(usable),by_event={k:round((p-ys[k])**2,6) for k,p in usable.items()},**scorecard([(p,ys[k]) for k,p in usable.items()]))
    for a,kind in kinds.items():
        frozen={k:r['p'] for (who,k),r in opening.items() if who==a}
        out[a]=dict(kind=kind,after_freeze=updates[a],**actor_rows(frozen))
    panel=[a for a in kinds if kinds[a]!='market' and out[a]['opening_count']]
    comparable=[k for k in qs if panel and k in ys and all((a,k) in opening for a in panel)]
    shared={a:scorecard([(opening[(a,k)]['p'],ys[k]) for k in comparable]) for a in panel}
    # Keep the original 18 fixed headline calls independent from estimated probabilities.
    original=[k for k in qs if qs[k].get('track')=='original']
    headline=dict(total=len(original),yes=sum(ys.get(k)==1 for k in original),no=sum(ys.get(k)==0 for k in original),
        pending=sum(k not in final for k in original),void=sum(final.get(k)=='void' for k in original))
    return dict(as_of=now.isoformat().replace('+00:00','Z'),locked=all(now>=instant(q['freeze']) for q in questions),
        record_mode='round-1-archive-checked-manual-verification-required' if receipts else 'simulation-only',
        original_headlines=headline,common_scores=shared,submitted_rows=len(forecasts),question_count=len(qs),resolved=len(ys),void=list(k for k,v in final.items() if v=='void'),
        unresolved=[k for k in qs if k not in final],actors=out,crowd=actor_rows(crowds),common_scored_questions=comparable,events=event_rows)
def from_directory(d,asof=None,receipts=False):
    archive=None
    if receipts:
        check((d/'receipts.json').is_file(),'reviewed receipts.json required')
        archive=json.loads((d/'receipts.json').read_text(encoding='utf-8'))
    return evaluate(json.loads((d/'questions.json').read_text(encoding='utf-8')),
                    read_lines(d/'forecasts.jsonl'),read_lines(d/'decisions.jsonl'),asof,receipts,archive)

def main():
    ap=argparse.ArgumentParser();base=Path(__file__).resolve().parent/'data'
    ap.add_argument('--data',type=Path,default=base);ap.add_argument('--as-of',help='Reject future rows relative to this UTC instant, supply a matching snapshot')
    ap.add_argument('--receipts',action='store_true',help='Validate the separate round-one archive and receipts.json. Inspect links manually.')
    a=ap.parse_args();d=a.data
    try:report=from_directory(d,a.as_of,a.receipts)
    except (ValueError,KeyError,TypeError,AttributeError,OSError) as error:ap.error(str(error))
    print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=='__main__': main()
