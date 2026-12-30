"""Refresh the fixed pilot's embedded JSON after editing bilingual text. Offline."""
from pathlib import Path
import json
from score import read_lines,check

def serialize(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',',':')).replace('</','<\\/')

def build():
    root=Path(__file__).resolve().parent
    p=root/'index.html'
    page=p.read_text(encoding='utf-8')
    qs=json.loads((root/'data/questions.json').read_text(encoding='utf-8'))
    masks=json.loads((root/'challenge/grids.json').read_text(encoding='utf-8'))
    ai=read_lines(root/'data/forecasts.jsonl')
    ids=['MR27-%02d'%i for i in range(1,25)]
    check([q['id'] for q in qs]==ids,'fixed pilot requires 24 ordered questions')
    check([r['event'] for r in ai]==ids and all(r['actor']=='AI-Desk-01' and r['kind']=='ai' for r in ai),'pilot AI-only draft required')
    check(len(masks)==12 and sum(m['count'] for m in masks)==705,'unexpected masks')
    coarse=json.loads((root/'challenge/coarse.json').read_text(encoding='utf-8'))
    for m in masks:
        m['classic']=sum(item['win']==m['wins'] for item in coarse['solutions'])
    check(sum(m['classic'] for m in masks)==6,'unexpected Classic results')
    start=page.index('const profiles=')
    end=page.index(',QR=',start)
    return page[:start]+'const profiles='+serialize(masks)+';\nconst events='+serialize(qs)+', AI='+serialize(ai)+page[end:]

if __name__=='__main__':
    Path(__file__).with_name('index.html').write_text(build(),encoding='utf-8')
