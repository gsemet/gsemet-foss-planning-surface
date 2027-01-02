import sys, json, subprocess, pathlib
code = '''
import sys, json, test_visual_scope as m
mark=[x for x in m.test_checks_fails_on_every_other_combination.pytestmark if x.name=="parametrize"][0]
print(json.dumps([[sorted((k,v) for k,v in r.items() if v!="success"), vis] for r,vis in mark.args[1]]))
'''
def load(tree):
    out = subprocess.check_output([sys.executable, '-B', '-c', code], cwd=pathlib.Path(tree)/'test'/'build', text=True)
    return [(frozenset(map(tuple, c)), v) for c, v in json.loads(out)]
b, h = load(sys.argv[1]), load(sys.argv[2])
for i, (c, v) in enumerate(b):
    if (c, v) in h: continue
    wider = [j for j, (c2, v2) in enumerate(h) if v2 == v and c2 == c | {('equality', 'skipped')}]
    print('base', i, sorted(c), repr(v), '-> head', f'same plus equality skipped: index {wider}' if wider else 'ABSENT')
print('base combos', len(b), 'head combos', len(h))
for i in (16,17,18): print('base results%d' % i, sorted(b[i][0]), b[i][1], '| head index', [j for j,x in enumerate(h) if x==b[i] or (x[1]==b[i][1] and x[0]==b[i][0]|{('equality','skipped')})])
