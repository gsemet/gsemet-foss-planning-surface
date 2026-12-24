import sys, json, re, collections, pathlib, xml.etree.ElementTree as ET
S = pathlib.Path(sys.argv[1])
def cases(path):
    out = collections.Counter()
    root = ET.parse(path).getroot()
    def walk(el, prefix):
        for c in el:
            if c.tag == 'testsuite':
                walk(c, prefix + (c.get('name') or '',))
            elif c.tag == 'testcase':
                sk = c.find('skipped'); todo = c.find('todo')
                if c.find('failure') is not None or c.find('error') is not None: res = 'failed'
                elif todo is not None or (sk is not None and (sk.get('type') == 'todo')): res = 'todo'
                elif sk is not None: res = 'skipped'
                else: res = 'passed'
                f = (c.get('file') or '').replace('\\', '/')
                f = re.sub(r'^.*/markdown-okf-schema-studio/', '', f)
                cls = c.get('classname') or ''
                out[(f, ' > '.join(prefix), '' if cls == 'test' else cls, c.get('name'), res)] += 1
    walk(root, ())
    return out
def show(label, b, h, limit=80):
    tb = collections.Counter(); th = collections.Counter()
    for k, v in b.items(): tb[k[-1]] += v
    for k, v in h.items(): th[k[-1]] += v
    print(f'== {label}: base {sum(b.values())} {dict(tb)} | head {sum(h.values())} {dict(th)}')
    for tag, d in (('only base', b - h), ('only head', h - b)):
        print(f'   {tag}: {sum(d.values())}')
        for k, v in sorted(d.items())[:limit]:
            print('     ', v, k)
B, H = S/'verifier-base', S/'verifier-head'
for label, bp, hp in [
  ('unit ubuntu', 'reports-static/unit/tests-unit.xml', 'reports-static-unit/unit/tests-unit.xml'),
  ('unit windows', 'reports-static-windows/unit/tests-unit.xml', 'reports-static-windows-unit/unit/tests-unit.xml'),
  *[(f'{n} {o}', f'reports-static{s}/{p}', f'reports-static{s}/{p}') for o, s in (('ubuntu', ''), ('windows', '-windows')) for n, p in
     (('contract', 'contract/tests-contract.xml'), ('sphinx', 'contract/tests-sphinx.xml'), ('security', 'security/tests-security.xml'), ('clip-kit', 'clip-kit/tests-clip-kit.xml'))],
  ('viewer-graph', 'reports-viewer-graph/viewer-graph/tests-viewer-graph.xml', 'reports-viewer-graph/viewer-graph/tests-viewer-graph.xml'),
  ('breakout', 'studio-reports/breakout/tests-breakout.xml', 'studio-reports/breakout/tests-breakout.xml'),
]:
    show(label, cases(B/bp), cases(H/hp))
# visual scenarios
def vis(p):
    d = json.loads((p/'studio-reports/e2e/screenshots/run-manifest.json').read_text(encoding='utf-8'))
    return d, collections.Counter((r['id'], r.get('status')) for r in d['results'])
bd, b = vis(B); hd, h = vis(H)
show('visual scenarios', b, h)
for d in (bd, hd):
    print({k: d.get(k) for k in ('revision','status','partial','scenarioCount','pngCount','stepPngCount','screenshotCount','passedScenarioCount','failedScenarioCount')})
