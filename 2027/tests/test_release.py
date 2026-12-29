import json,csv,unittest
from pathlib import Path
from collections import Counter
from refresh import build
from score import read_lines,evaluate
from audit_report import render
from example import example
root=Path(__file__).resolve().parents[1]
def read(file):return (root/file).read_text(encoding='utf-8')
class Release(unittest.TestCase):
    def test_embedded(self):
        self.assertEqual(read('index.html'),build())
        self.assertIn('Copyright (c) 2026 Jason Yao',read('index.html'))
    def test_bilingual_season(self):
        qs=json.loads(read('data/questions.json'))
        self.assertEqual(len(qs),24)
        self.assertEqual(sum(q['track']=='world' for q in qs),6)
        for q in qs:
            for k in ('title','criteria','authority'):
                self.assertTrue(q[k] and q[k+'_zh'])
            self.assertTrue(q['background'].startswith('https://'))
    def test_grid_pack(self):
        fine=json.loads(read('challenge/fine.json'))
        grids=json.loads(read('challenge/grids.json'))
        coarse=json.loads(read('challenge/coarse.json'))
        self.assertEqual((coarse['hits'],coarse['patterns']),(6,4))
        self.assertEqual((fine['hits'],fine['patterns']),(705,12))
        for scan in (fine,coarse):
            self.assertEqual(sum(scan['counts_by_wins']),scan['settings'])
            self.assertEqual(scan['settings']*81,scan['trajectories'])
            self.assertEqual(len(scan['solutions']),scan['counts_by_wins'][41])
            self.assertTrue(all(len(set(s['win']))==41 for s in scan['solutions']))
        self.assertTrue(all(s in fine['solutions'] for s in coarse['solutions']))
        counts=Counter(tuple(s['win']) for s in fine['solutions'])
        self.assertEqual({tuple(t['wins']):t['count'] for t in grids},counts)
        csv_rows=list(csv.DictReader(read('challenge/all-705.csv').splitlines()))
        expected={tuple(s['p']):tuple(s['win']) for s in fine['solutions']}
        lookup={r['id']:tuple(r['wins']) for r in grids}
        self.assertEqual({tuple(float(r[k]) for k in ['alpha','beta','gamma']):lookup[r['grid']] for r in csv_rows},expected)
        self.assertEqual((len(csv_rows),len(expected),counts[lookup['G12']]),(705,705,3))
    def test_trial(self):
        trial=example()
        self.assertEqual(trial['frozen_medians'],[.7,.4])
    def test_snapshot(self):
        qs=json.loads(read('data/questions.json'))
        draft=read_lines(root/'data/forecasts.jsonl')
        d=read_lines(root/'data/decisions.jsonl')
        self.assertEqual(render(evaluate(qs,draft,d,'2026-12-29T13:00:00Z')),read('PILOT.md').rstrip())
if __name__=='__main__':unittest.main()
