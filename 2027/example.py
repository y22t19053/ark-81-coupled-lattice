"""Fictional data in memory only. This file never writes to the season ledger."""
import json
from score import evaluate,posterior

def example():
    times=dict(opens='2001-12-01T00:00:00Z',freeze='2002-01-01T00:00:00Z',
               review_from='2003-01-01T00:00:00Z',review_by='2003-06-30T00:00:00Z')
    questions=[dict(id=k,version=1,track='fixture',authority='Fictional race office',
                    criteria='Did the boat finish the fictional race?',**times) for k in ('blue','red')]
    rows=[]
    for i,(actor,kind,ps) in enumerate([('Amy','human',[.7,.6]),('Ben','human',[.4,.2]),('Cai','human',[.9,.4]),
                            ('bot','ai',[.6,.3]),('market','market',[.8,.6])]):
        for k,p in zip(('blue','red'),ps):
            r=dict(id=actor+'-'+k,actor=actor,kind=kind,version=1,event=k,p=p,at='2001-12-28T12:00:00Z',
                   reason='Synthetic example',reuse='evaluation-only',previous=None)
            if kind=='market':r.update(source='https://example.org/market',terms_match=True)
            if kind=='ai':r.update(model='fiction',run='dry-run',access='none',information_cutoff=r['at'])
            rows.append(r)
    rows.append(dict(rows[2],id='Ben-update',previous='Ben-blue',p=posterior(.4,2),lr=2,at='2002-02-02T12:00:00Z'))
    decisions=[]
    for k,result in [('blue','yes'),('red','no')]:
        d=dict(id='d-'+k,action='propose',at='2003-01-03T00:00:00Z',event=k,version=1,outcome=result,
               previous=None,reviewer='judge1',evidence='https://example.org/'+k,reason='Synthetic fixture')
        decisions.extend([d,dict(d,id='c-'+k,action='confirm',reviewer='judge2',at='2003-01-11T00:00:00Z',previous=d['id'])])
    out=evaluate(questions,rows,decisions,'2003-01-25T00:00:00Z')
    assert out['crowd']['brier']==.125 and out['actors']['Ben']['brier']==.2
    assert out['actors']['bot']['brier']==.125 and out['actors']['market']['brier']==.2
    assert out['actors']['Ben']['after_freeze']==1
    return dict(note='FICTIONAL DATA / no season results',frozen_medians=[q['human_median'] for q in out['events']],
                example_update=rows[-1]['p'],brier={a:x['brier'] for a,x in out['actors'].items()},crowd=out['crowd'])
if __name__=='__main__':print(json.dumps(example(),indent=2))
