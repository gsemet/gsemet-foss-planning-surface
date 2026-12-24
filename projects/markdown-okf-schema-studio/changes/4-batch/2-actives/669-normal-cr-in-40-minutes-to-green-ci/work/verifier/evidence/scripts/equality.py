import sys, re, collections, pathlib, xml.etree.ElementTree as ET
S = pathlib.Path(sys.argv[1]); L = S/'verifier-logs'
def parse(p):
    out = collections.Counter(); on = False; suite = None
    for line in p.read_text(encoding='utf-8').splitlines():
        line = re.sub(r'\x1b\[[0-9;]*m', '', line.split(' ', 1)[1] if ' ' in line else '')
        if re.search(r'> .* test:equality$', line): on = True; continue
        if not on: continue
        if line.startswith('\u2139 tests'): break
        m = re.match(r'^\u25b6 (.*)$', line)
        if m: suite = m.group(1); continue
        m = re.match(r'^(\s*)(\S) (.*?) \([0-9.]+ms\)( # .*)?$', line)
        if not m: continue
        ind, mark, name, note = m.groups()
        if not ind and name == suite: suite = None; continue
        res = 'todo' if note else {'\u2714': 'passed', '\u2716': 'failed', '\ufe63': 'skipped'}.get(mark, mark)
        out[(suite if ind else '', name, res)] += 1
    return out
base = collections.Counter(); head = collections.Counter(); xml = collections.Counter()
for n in (2, 3, 4):
    c = parse(L/f'51448783037-visual-{n}.log'); print('base visual', n, sum(c.values()), dict(collections.Counter(k[2] for k in c.elements()))); base += c
for n in (1, 2, 3, 4):
    c = parse(L/f'51473419657-equality{n}.log'); print('head equality', n, sum(c.values()), dict(collections.Counter(k[2] for k in c.elements()))); head += c
    r = ET.parse(S/f'verifier-head/reports-equality-{n}/equality/tests-equality.xml').getroot()
    for el in r:
        for t in ([el] if el.tag == 'testcase' else el.findall('testcase')):
            sk = t.find('skipped')
            res = ('todo' if sk.get('type') == 'todo' else 'skipped') if sk is not None else 'todo' if t.find('todo') is not None else 'failed' if t.find('failure') is not None else 'passed'
            xml[(el.get('name') if el.tag == 'testsuite' else '', t.get('name'), res)] += 1
for n in (1,2,3,4):
    pass
print('base total', sum(base.values()), dict(collections.Counter(k[2] for k in base.elements())))
print('head total', sum(head.values()), dict(collections.Counter(k[2] for k in head.elements())))
print('xml  total', sum(xml.values()), 'xml-vs-log', list((xml-head).items())[:5], list((head-xml).items())[:5])
print('only base', sorted((base-head).items()))
print('only head', sorted((head-base).items()))
print('suites base', len({k[0] for k in base}), 'head', len({k[0] for k in head}))
todo = sorted({(k[0]) for k in head if k[2]=='todo'}); print('todo suites', todo)
