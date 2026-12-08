import re, sys, collections, io
W, E = sys.argv[1], sys.argv[2]
ansi = re.compile(r'\x1b\[[0-9;]*m')
def lines(p):
    return [ansi.sub('', l.rstrip('\r\n')).lstrip('\ufeff') for l in io.open(p, encoding='utf-8', errors='replace')]
n = lines(W + '/n-stress1.log')
ex = lines(E)
norm = lambda l: re.sub(r'^\d{4}-\d\d-\d\dT[\d:.]+Z ', '', l)
forge_full = set(n); forge_norm = set(map(norm, n))
missing = [l for l in ex if l not in forge_full and norm(l) not in forge_norm]
print('excerpt lines', len(ex), 'not in forge log', len(missing))
for l in missing[:10]: print('  MISSING:', l[:200])
rounds = [int(m.group(1)) for l in n for m in [re.search(r'PASS reverse-migration round (\d+)/30 \(', l)] if m]
print('PASS rounds == 1..30:', rounds == list(range(1, 31)), 'count', len(rounds))
times = [int(m.group(1)) for l in n for m in [re.search(r'PASS reverse-migration round \d+/30 \((\d+) ms\)', l)] if m]
print('round ms min/max', min(times), max(times))
print('end-state lines', sum('holds the end state | holds the end state' in l for l in n))
bad = [l for l in n if re.search(r'round \d+/30 failed|STEP failed|ci-stress: FAILED|at the failure|diagnostics: failed', l)]
print('failure lines', len(bad))
for l in n:
    if re.search(r'ci-stress: (passed|FAILED)|round 30/30|no scenario of the|no reverse-migration round|just ci-stress', l): print(' n-stress1:', l[:200])
ixs = [i for i, l in enumerate(n) if 'holds the end state' in l]
print('sample:', n[ixs[0]][:300] if ixs else None)
for name in ['n-stress2', 'd-stress1', 'd-stress2']:
    d = lines(W + '/' + name + '.log')
    hits = [l for l in d if re.search(r'reverse-migration', l, re.I)]
    print(name, 'lines naming reverse-migration:', len(hits))
    for l in hits[:8]: print('   ', l[:200])
    for l in d:
        if re.search(r'ci-stress: (passed|FAILED)|PASS reverse-migration round', l): print('   ', l[:200])
for name in ['d-int3', 'n-int3']:
    d = lines(W + '/' + name + '.log')
    print(name)
    for l in d:
        if re.search(r'STEP (start|done|failed): reverse-migration|holds the end state|ci-integration: (passed|FAILED)|just ci-integration', l): print('   ', l[:220])
for name in ['pr-static', 'pr-staticwin']:
    d = lines(W + '/' + name + '.log')
    print(name)
    for l in d:
        if re.search(r'check: (requirements-lint|check-markers|unit|summary|passed|FAILED)|ci-static: (passed|FAILED)|\b(pass|fail|skipped) \d+$|"errors": \d|release.*\d+ passed|\d{3} passed in', l): print('   ', l[:200])
