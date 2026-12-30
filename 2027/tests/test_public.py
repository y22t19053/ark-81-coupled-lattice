"""Synthetic public-round fixtures. Nothing is fetched or posted."""
import json
import unittest
from pathlib import Path
from score import evaluate, PUBLIC_START, THREAD
from audit_report import render

root=Path(__file__).resolve().parents[1]
all_questions=json.loads((root/'data/questions.json').read_text(encoding='utf-8'))
questions=[all_questions[20],all_questions[23]]
stamp='2026-12-30T02:00:00Z'
lock='2026-12-31T10:00:00Z'
start='2027-04-01T00:00:00Z'
later='2027-05-01T00:00:00Z'

def inputs():
    c=dict(id=1,html_url=THREAD+'1',created_at=stamp,updated_at=stamp,
           body='MR27-21 70% · MR27-24 40%\nI would update after a delay.\nScore my forecast',
           user=dict(id=7,type='User',login='Rin'))
    row=dict(id='f1',actor='Rin',event='MR27-21',version=1,at=stamp,previous=None,
             reason='I would update after a delay.',p=.7,reuse='evaluation-only',
             kind='human',time_basis='public-receipt',receipt=c['html_url'])
    r=dict(url=c['html_url'],at=stamp,event='MR27-21',consent='Score my forecast',value='70%',verified=True)
    return [row],[],dict(comments=[c],reviews={'f1':r})

def audit(args,when=later,qs=questions):
    f,d,a=args
    return evaluate(qs,f,d,when,True,a)

def actions(args):
    f,d,a=args
    for i,(action,at,reviewer) in enumerate([('propose',start,'Ada'),('confirm','2027-04-08T00:00:00Z','Max')]):
        v=dict(event='MR27-21',reviewer=reviewer,action=action,at=at,outcome='yes',evidence='https://example.org/evidence')
        key='d'+str(i)
        url='https://example.org/review/'+key
        d.append(dict(v,id=key,version=1,time_basis='public-receipt',receipt=url,previous='d0' if i else None,reason='synthetic test'))
        a['reviews'][key]=dict(v,verified=True,url=url)
    return args

class Round(unittest.TestCase):
    def test_question_freeze(self):
        o=audit(inputs(),stamp)
        self.assertFalse(o['locked'])
        self.assertEqual(o['actors']['Rin']['frozen'],0)
        self.assertEqual(audit(inputs(),lock)['actors']['Rin']['frozen'],1)
        self.assertNotIn('原 18 条',render(o))
        self.assertNotIn('| Frozen |',render(o))
        for qs in (questions[:1],all_questions,[dict(questions[0],criteria='changed'),questions[1]]):
            with self.assertRaises(ValueError):audit(inputs(),qs=qs)
    def test_ineligible(self):
        for bad in [dict(kind='ai'),dict(version=True),dict(actor='other'),dict(actor='rin2'),
                    dict(event='MR27-01'),dict(p=.4),dict(at=lock),dict(reason='substitution'),
                    dict(reuse='training-opt-in'),dict(receipt='https://example.org/1')]:
            args=inputs();args[0][0].update(bad)
            with self.assertRaises(ValueError):audit(args)
    def test_archive(self):
        for bad in [dict(updated_at=lock),dict(body='MR27-21 70%'),dict(user=dict(id=7,login='Rin',type='Bot')),
                    dict(id=9),dict(body='I would update after a delay.\nMR27-21 170%\nScore my forecast')]:
            args=inputs();args[2]['comments'][0].update(bad)
            with self.assertRaises(ValueError):audit(args)
        for bad in [dict(verified=False),dict(value='40%'),dict(event='MR27-24'),dict(value='70'),dict(consent='')]:
            args=inputs();args[2]['reviews']['f1'].update(bad)
            with self.assertRaises(ValueError):audit(args)
    def test_reject_reversed_values_and_negation(self):
        args=inputs()
        args[0][0]['p']=.4
        args[2]['reviews']['f1']['value']='40%'
        with self.assertRaises(ValueError):audit(args)
        args=inputs()
        args[2]['comments'][0]['body']=args[2]['comments'][0]['body'].replace('Score my forecast','Do not score my forecast')
        with self.assertRaises(ValueError):audit(args)
    def test_before_and_at_cutoffs(self):
        for t,n in [('2026-12-29T13:24:08Z',None),(PUBLIC_START,1),('2026-12-31T09:59:59Z',1),(lock,0)]:
            args=inputs()
            args[0][0]['at']=args[2]['reviews']['f1']['at']=t
            args[2]['comments'][0].update(created_at=t,updated_at=t)
            if n is None:
                with self.assertRaises(ValueError):audit(args)
            else:self.assertEqual(audit(args)['actors']['Rin']['frozen'],n)
    def test_two_claims_one_comment(self):
        args=inputs();f,d,a=args
        f.append(dict(f[0],id='f2',event='MR27-24',p=.4))
        a['reviews']['f2']=dict(a['reviews']['f1'],event='MR27-24',value='40%')
        self.assertEqual(audit(args)['actors']['Rin']['frozen'],2)
    def test_chinese(self):
        args=inputs();f,d,a=args
        f[0].update(reason='时间推迟就下调。')
        a['comments'][0]['body']='MR27-21 70％ 时间推迟就下调。同意公开计分'
        a['reviews']['f1'].update(value='70％',consent='同意公开计分')
        self.assertEqual(audit(args)['actors']['Rin']['frozen'],1)
    def test_casefold(self):
        args=inputs();f,d,a=args;t='2026-12-30T02:15:00Z'
        f.append(dict(f[0],id='f2',actor='rin',at=t,receipt=THREAD+'2'))
        a['comments'].append(dict(a['comments'][0],id=2,created_at=t,updated_at=t,html_url=THREAD+'2'))
        a['reviews']['f2']=dict(a['reviews']['f1'],at=t,url=THREAD+'2')
        with self.assertRaises(ValueError):audit(args)
        for alias in ('RIN','ADA'):
            args=actions(inputs())
            args[1][1]['reviewer']=args[2]['reviews']['d1']['reviewer']=alias
            with self.assertRaises(ValueError):audit(args)
    def test_provisional(self):
        args=actions(inputs())
        o=audit(args,'2027-04-15T00:00:00Z')
        self.assertEqual(o['events'][0]['status'],'provisional')
        self.assertIn('申诉期内',render(o))
        self.assertEqual(audit(args,'2027-04-15T00:00:00.1Z')['events'][0]['status'],'final')
        self.assertEqual(audit(args)['actors']['Rin']['brier'],.09)
        args[2]['reviews']['d0']['outcome']='no'
        with self.assertRaises(ValueError):audit(args)
    def test_empty_round(self):
        o=audit(([],[],dict(comments=[],reviews={})))
        self.assertEqual(o['question_count'],2)
        self.assertEqual(o['resolved'],0)
        self.assertIn('暂无共同结算题',render(o))

class ChineseEdition(unittest.TestCase):
    def test_separate(self):
        from cn.check import calculations
        x=json.loads((root/'cn'/'calls.json').read_text(encoding='utf-8'))
        html=(root/'cn'/'index.html').read_text(encoding='utf-8')
        self.assertEqual(len(x['rows']),18)
        for i,r in enumerate(x['rows'],1):
            self.assertEqual(r['id'],f'CN27-{i:02}')
            self.assertTrue(r['sources'])
            self.assertIn(r['title'],html)
            self.assertIn(r['rule'],html)
            self.assertIn(r['calc'],html)
            for s in r['sources']:
                self.assertTrue(s['url'].startswith('https://'))
                self.assertIn(s['url'].replace('&','&amp;'),html)
        self.assertEqual(list(calculations().values())[0],(2977,596))
        self.assertEqual(list(calculations().values())[10],(968.63,939.53,30.47))
