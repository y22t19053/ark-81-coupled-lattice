"""After Tomorrow, ORB-01. Run python3 2027/orbit/audit.py in the repository (Python 3.10+).
Recomputes every panel in this experiment. No code or data are fetched.
"""
import csv
import hashlib
import inspect
import itertools
import json
import math
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parents[1]
src = root / "ark_qimen_audit.py"
if hashlib.sha256(src.read_bytes().replace(b"\r\n", b"\n")).hexdigest() != "1c731c8e1a776ef2df58476cd2cd3207e5093875c1403e726471dfe5dd361c3f":
    raise ValueError("Use the model revision in 50feeb8e4b5b998a76926e96c7e04f1e77b2e06d.")
sys.path.insert(0, str(root))
sys.dont_write_bytecode = True
import ark_qimen_audit as model

grid = list(itertools.product(model.WAGE_CAP_MULTIPLES, model.SPILLOVER_FACTORS,
                              model.ANNUAL_CHURN_RATES, model.TERRESTRIAL_CAGRS))
assert len(grid) == len(set(grid)) == 81
# Instrument only the original loop. Compare all fields against the unmodified function below.
code = inspect.getsource(model.simulate_trajectory)
edits = [
    ("        # Operator 3 (runtime", """        if t < 4 and fleet is not None:
            reference = 6.40 + 2.20 * t
            orbit = fleet * 175 / 1_000_000 if t == 3 else 0.0
            k_spx = reference if backfill else 0.78 * reference + orbit
            orbital_frac = orbit / k_spx
        # Operator 3 (runtime"""),
    ("0.4521 *", "multiplier * 0.4521 *"),
    ("0.16 * gamma", "0.16 * runtime"),
    ("gamma * 0.046", "attrition * 0.046"),
    ("gamma * (0.34", "build * (0.34"),
]
for before, after in edits:
    if code.count(before) != 1:
        raise ValueError(before)
    code = code.replace(before, after)
env = dict(vars(model))
exec(compile(code, "<instrumented local trajectory>", "exec"), env)
rows = []
series = {}

def panel(key, a=1, b=1, g=1, multiplier=1, fleet=None, backfill=False, split=None, verify=False):
    runtime, attrition, build = (g,g,g) if split is None else split
    env.update(runtime=runtime, attrition=attrition, build=build, multiplier=multiplier,
               fleet=fleet, backfill=backfill)
    d = model.CouplingDampers(a,b,g)
    wins = []
    for i, inputs in enumerate(grid,1):
        result = env['simulate_trajectory'](*inputs, d)
        if verify:
            original = model.simulate_trajectory(*inputs, d)
            if result != original:
                raise ValueError((key, i))
        lead = int(result['spacex_wins'])
        wins.append(str(lead))
        rows.append([key, f'S{i:02d}', *inputs, a,b,runtime,attrition,build,multiplier,
                     'original' if fleet is None else fleet, int(backfill),
                     result['spacex_2027q4_gw'],lead,result['spacex_ai_rev_2036_t'],
                     result['top_rival_ai_rev_2036_t']])
    series[key] = ''.join(wins)
    return wins.count('1')

base = {}
for a,b,g in itertools.product((0,1), repeat=3):
    k = f'A{a}B{b}G{g}'
    base[k] = panel(k,a,b,g,verify=True)
assert list(base.values()) == [80,11,73,2,72,6,54,0]
# In the split tests the reported radiator fraction is diagnostic only.
loss = {}
for flags in itertools.product((0,1),repeat=3):
    k = 'loss' + ''.join(map(str,flags))
    loss[k] = panel(k,0,0,flags[-1],split=flags)

paths = {}
for name,count,fill in [('original', None, False), ('pilot',25,False), ('earth',25,True),
                        ('none',0,False),('one',1,False),('upper',99,False)]:
    paths[name] = [panel(f'{name}{m}',multiplier=m,fleet=count,backfill=fill) for m in range(1,5)]

def diff(a,b):
    return [f'S{i:02d}' for i,(x,y) in enumerate(zip(series[a],series[b]),1) if x!=y]

print('Original',base,'\nLoss split',loss,'\nStress',paths)
print('Original vs pilot',diff('original4','pilot4'),'\nOriginal vs earth',diff('original4','earth4'))
assert series['original1']==series['A1B1G1']
assert paths['original']==[0,19,31,42] and paths['pilot'][-1]==39 and paths['earth'][-1]==42
assert len(diff('original4','pilot4'))==3 and not diff('original4','earth4')
assert math.ceil(13*1_000_000*.22/175)==16343
with (here/'runs.csv').open('w',newline='',encoding='utf8') as file:
    writer = csv.writer(file,lineterminator='\n')
    writer.writerow('case id wage_cap spillover churn cagr market lessee runtime attrition build launch_factor q4_fleet earth_fill q4_total_gw leads spx_T_USD rival_T_USD'.split())
    writer.writerows(rows)
(here/'grid.json').write_text(json.dumps(series, indent=2)+'\n',encoding='utf8')
print(len(rows),'logged trajectories, plus 648 direct checks')
