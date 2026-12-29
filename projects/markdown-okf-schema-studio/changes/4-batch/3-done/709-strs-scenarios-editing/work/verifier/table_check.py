"""C2: the posted PR comment's table against the unmarked scenarios of the base and the marked tests of the head."""
import collections, re, sys, pathlib
from count import load

V = sys.argv[1]
_, bm = load(V + '/base', V + '/trace-base.json')
bs = load(V + '/base', V + '/trace-base.json')[0]
hs, hm = load(V + '/head', V + '/trace-head.json')
base_unmarked = {(k[-3:], s) for k, v in bs.items() for s in v[0] if (k, s) not in bm}

def short(f):
    f = f[len('test/'):]
    return re.sub(r'(\.test)?\.ts$', '', f)

rows = {}
for line in pathlib.Path(V, 'comment.md').read_text(encoding='utf-8').splitlines():
    m = re.match(r'\| EDIT-(\d{3}) (S\d+) \|(.*)\|\s*$', line)
    if m:
        cells = [c.strip() for c in m[3].split(' | ')]
        rows[(m[1], m[2])] = (cells + ['', '', ''])[:3]
print('rows', len(rows), 'base unmarked', len(base_unmarked))
print('missing from table', sorted(base_unmarked - set(rows)))
print('extra in table', sorted(set(rows) - base_unmarked))
bad = []
for (i, s), (tests, how, brk) in sorted(rows.items()):
    actual = {short(f) for f, _ in hm.get(('SwRS-MDOKFSTUDIO-EDIT-' + i, s), [])}
    listed = {t.strip() for t in tests.split(',') if t.strip()}
    if actual != listed:
        bad.append((i, s, 'only table', sorted(listed - actual), 'only tree', sorted(actual - listed)))
print('rows whose tests differ from the markers', len(bad))
for b in bad:
    print('  ', b)
cat = collections.Counter()
for k, (t, how, brk) in sorted(rows.items()):
    c = 'written' if 'written' in how else 'completed' if ('completed' in how or 'added' in how or 'assert' in how) else 'marked' if ('marked' in how or 'repair' in how) else 'UNSTATED'
    cat[c] += 1
    if c == 'UNSTATED':
        print('how not stated', k, repr(how))
    if c in ('written', 'completed') and brk in ('', '-'):
        print('no break named', k, how)
print(dict(cat), 'sum', sum(cat.values()))
