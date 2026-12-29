"""C1, C7: editing scenarios of a tree against the marked ones in its okfreq trace."""
import json, re, sys, pathlib

def load(tree, trace):
    scen = {}
    for f in sorted(pathlib.Path(tree, 'requirements/tiers/swrs/editing').rglob('*.md')):
        m = re.search(r'EDIT-(\d{3})\.md$', f.name)
        if not m:
            continue
        text = f.read_text(encoding='utf-8')
        front = text.split('---')[1]
        body = set(re.findall(r'^### Scenario (S\d+)', text, re.M))
        block = re.search(r'^scenarios:(.*?)(?=^[a-z_]+:|\Z)', front, re.M | re.S)
        declared = set(re.findall(r'^\s*- id: (S\d+)', block.group(1), re.M)) if block else set()
        status = re.search(r'^req_lifecycle:\s*(\S+)', front, re.M)
        scen['SwRS-MDOKFSTUDIO-EDIT-' + m[1]] = (body, declared, status.group(1) if status else '?')
    markers = {}
    for e in json.loads(pathlib.Path(trace).read_text(encoding='utf-8'))['scenario_markers']:
        if e['marker'] == 'tests' and e['file'].startswith('test/'):
            markers.setdefault((e['id'], e['fragment']), []).append((e['file'], e['line']))
    return scen, markers

if __name__ == '__main__':
    tree, trace = sys.argv[1], sys.argv[2]
    scen, markers = load(tree, trace)
    total = sum(len(b) for b, _, _ in scen.values())
    mismatch = [(k, sorted(b ^ d)) for k, (b, d, _) in scen.items() if b != d]
    unmarked = []
    for k, (b, _, _) in scen.items():
        for s in sorted(b, key=lambda x: int(x[1:])):
            if (k, s) not in markers:
                unmarked.append((k[-8:], s))
    print('swrs', len(scen), 'scenarios', total, 'unmarked', len(unmarked), 'swrs with unmarked', len({a for a, _ in unmarked}))
    print('declared/body mismatch', mismatch[:5])
    stale = sorted((k, f) for (k, f) in markers if k in scen and f not in scen[k][0])
    print('markers naming no scenario', stale[:10])
    print('lifecycle', sorted({v[2] for v in scen.values()}))
    print('first unmarked', unmarked[:10])
