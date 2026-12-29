"""Print a scenario and the tests marked for it: dump.py <out/verifier> EDIT-NNN:Sn ..."""
import json, re, sys, pathlib

V = pathlib.Path(sys.argv[1])
marks = {}
for e in json.loads((V / 'trace-head.json').read_text(encoding='utf-8'))['scenario_markers']:
    if e['marker'] == 'tests' and '-EDIT-' in e['id']:
        marks.setdefault((e['id'][-3:], e['fragment']), []).append((e['file'], e['line']))
seen = set()
for arg in sys.argv[2:]:
    num, s = arg.split(':')
    text = (V / 'head/requirements/tiers/swrs/editing' / f'SwRS-MDOKFSTUDIO-EDIT-{num}.md').read_text(encoding='utf-8')
    m = re.search(rf'^### Scenario {s}\b.*?(?=^### |^## |\Z)', text, re.M | re.S)
    print(f'\n=================== EDIT-{num} {s}\n{m[0].strip()}')
    found = []
    for f in sorted({f for f, _ in marks.get((num, s), [])}):
        for i, l in enumerate((V / 'head' / f).read_text(encoding='utf-8').split('\n')):
            if '@tests_req' in l and re.search(rf'EDIT-{num}#{s}(?!\d)', l):
                found.append((f, i + 1))
    for f, line in found:
        lines = (V / 'head' / f).read_text(encoding='utf-8').split('\n')
        start = line - 1
        end, indent = None, None
        for j in range(start + 1, min(len(lines), start + 40)):
            mm = re.match(r'^(\s*)(test|it)(\.\w+)?\(', lines[j]) or re.match(r'^(\s*)(for|async function|function)\b', lines[j])
            if mm:
                indent = mm[1]
                break
        if indent is None:
            end = min(len(lines), start + 25)
        else:
            for k in range(j + 1, min(len(lines), j + 90)):
                if re.match(rf'^{indent}\}}(\);|,|\)|$)', lines[k]):
                    end = k + 1
                    break
            end = end or min(len(lines), j + 90)
        if (f, start) in seen:
            print(f'--- {f}:{line} (shown above)')
            continue
        seen.add((f, start))
        print(f'--- {f}:{line}')
        print('\n'.join(lines[start:end]))
