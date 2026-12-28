# Check every row of the scenario table: the named test file at head holds the quoted title and a marker.
import re, subprocess, sys
W, body = sys.argv[1], open(sys.argv[2], encoding='utf-8').read()
def show(p): return subprocess.run(['git', '-C', W, 'show', 'HEAD:' + p], capture_output=True, text=True, encoding='utf-8').stdout
sec = body[body.index('### Preview scenarios that had no test'):body.index('#### Corrected markers')]
rows = [l for l in sec.splitlines() if re.match(r'\| 0\d\d S', l)]
print('rows', len(rows), 'without the extra row', sum('not in the 92' not in l for l in rows))
for l in rows:
    c = [x.strip() for x in l.split(' | ')]
    sid = c[0].lstrip('| ').split(' (')[0]
    for part in l.rsplit(' | ', 1)[1].rstrip(' |').split('<br>'):
        m = re.match(r'`([^`]+)` "(.*)"$', part)
        path, title = m.group(1), m.group(2)
        text = show(path)
        cr, sc = sid.split()
        marked = bool(re.search(r'PREVIEW-%s\b[^\n]*\b%s\b' % (cr, sc), text))
        lit = title in text or title.replace('"', '\\"') in text
        kind = 'title' if re.search(r'(test|it|step)\(\s*["\'`]' + re.escape(title), text) else ('text' if lit else 'ABSENT')
        if kind != 'title' or not marked:
            print(sid, path, kind, 'marked' if marked else 'NO MARKER', '|', title[:110])
