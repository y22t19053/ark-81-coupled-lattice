import unittest, json, pathlib, copy
import score
base=pathlib.Path(__file__).resolve().parents[1]/'data'
Q=json.loads((base/'questions.json').read_text(encoding='utf-8'))
F=score.read_lines(base/'forecasts.jsonl')
end='2029-01-01T00:00:00Z'
def proposal(**changes):
    return dict(dict(id='d1',version=1,event=Q[0]['id'],action='propose',outcome='yes',reviewer='first',evidence='https://example.org/results',reason='fixture only',at='2028-01-02T01:00:00Z',previous=None),**changes)
def confirm(**changes):
    return dict(proposal(id='d2',action='confirm',at='2028-01-09T01:00:00Z',reviewer='second',previous='d1'),**changes)
def human(**changes):
    return dict(dict(F[0],actor='Rin',id='u1',kind='human',p=.7),**changes)
done=[proposal(),confirm()]
def run(f,d=done):return score.evaluate(Q,f,d,end)
class Benchmark(unittest.TestCase):
 def test_unsettled(self):
    o=run(F,[]);self.assertEqual((o['resolved'],o['submitted_rows'],o['crowd']['n']),(0,24,0));self.assertIsNone(o['actors']['AI-Desk-01']['brier'])
 def test_final(self):self.assertEqual(run([human()])['actors']['Rin']['brier'],.09)
 def test_correction(self):
    self.assertEqual(run([human(),human(id='u2',previous='u1',at='2026-12-30T00:00:00Z',p=.8)])['actors']['Rin']['brier'],.04)
 def test_late(self):
    self.assertEqual(run([human(),human(id='u2',previous='u1',at=Q[0]['freeze'],p=1)])['actors']['Rin']['brier'],.09)
 def test_too_late_entry(self):self.assertEqual(run([human(at='2027-01-02T00:00:00Z')])['actors']['Rin']['n'],0)
 def test_dispute(self):
    self.assertEqual(run([human()],done+[proposal(action='dispute',id='d3',previous='d2',reviewer='review',at='2028-01-10T00:00:00Z')])['resolved'],0)
 def test_void(self):
    o=run([human()],[proposal(outcome='void'),confirm(outcome='void')]);self.assertEqual((o['actors']['Rin']['n'],len(o['void'])),(0,1))
 def test_review(self):
    for change in [dict(reviewer='first'),dict(reviewer='Rin'),dict(outcome='no'),dict(at='2028-01-03T01:00:00Z'),dict(evidence=''),dict(previous='bad')]:
        with self.assertRaises(ValueError):run([human()],[proposal(),confirm(**change)])
 def test_median(self):
    ff=[human(),human(id='a2',actor='two',p=.5),human(id='a3',actor='three',p=.2)]
    self.assertIsNone(run(ff[:2]+F)['events'][0]['human_median']);self.assertEqual(run(ff+F)['events'][0]['human_median'],.5)
 def test_invalid(self):
    for change in [dict(p=2),dict(p=float('nan')),dict(p=True),dict(previous='bad'),dict(version=2),dict(at='2028-01-02T00:00:00Z'),dict(kind='market',source='https://example.com',terms_match=False)]:
        with self.assertRaises(ValueError):run([human(**change)])
 def test_duplicate(self):
    with self.assertRaises(ValueError):run([human(),human()])
 def test_bayes(self):
    self.assertAlmostEqual(score.posterior(.4,2),4/7)
    u=human(id='u2',at='2026-12-30T01:00:00Z',p=4/7,lr=2,previous='u1')
    run([human(p=.4),u])
    with self.assertRaises(ValueError):run([human(p=.4),dict(u,p=.8)])
 def test_calibration(self):
    s=score.scorecard([(1,1),(.8,0),(.2,1),(0,0)])
    self.assertEqual(s['brier'],.32);self.assertEqual(s['bins'][-1]['n'],2)
 def test_receipts(self):
    with self.assertRaises(ValueError):score.evaluate(Q,[human(time_basis='local-unverified')],done,end,True)
    rows=[dict(r,time_basis='public-receipt',receipt='https://example.org/'+r['id']) for r in [human()]+done]
    self.assertEqual(score.evaluate(Q,rows[:1],rows[1:],end,True)['actors']['Rin']['brier'],.09)
 def test_common(self):
    r=run([human()]+F)
    self.assertEqual(r['common_scored_questions'],['MR27-01'])
    self.assertEqual(r['common_scores']['AI-Desk-01']['n'],1)
    self.assertEqual(r['original_headlines'],dict(yes=1,no=0,pending=17,void=0,total=18))
    self.assertEqual(run([],done)['common_scored_questions'],[])
 def test_appeal_clock(self):
    self.assertTrue(score.evaluate(Q,F,done,'2028-01-10T00:00:00Z')['events'][0]['appeal_open'])
    self.assertFalse(run(F)['events'][0]['appeal_open'])
    late=proposal(action='dispute',id='d3',previous='d2',at='2028-01-17T00:00:00Z')
    with self.assertRaises(ValueError):run([human()],done+[late])
 def test_market_track(self):
    m=human(kind='market',terms_match=True,source='https://example.org/market')
    r=run([m]+F)
    self.assertEqual(r['events'][0]['human_n'],0)
    self.assertNotIn(m['actor'],r['common_scores'])
 def test_timestamps(self):
    for t in ('2026-12-29Z','2026-12-29T00:00:00+03:00Z','2026-12-29T00:00:00'):
        with self.assertRaises(ValueError):score.instant(t)
if __name__=='__main__':unittest.main()
