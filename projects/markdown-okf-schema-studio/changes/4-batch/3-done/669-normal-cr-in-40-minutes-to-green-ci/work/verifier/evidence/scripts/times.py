import json, subprocess, statistics
from datetime import datetime
R = 'repos/gsemet/markdown-okf-schema-studio/actions/runs'
t = lambda s: datetime.fromisoformat(s.replace('Z', '+00:00'))
def jobs(run, att):
    return json.loads(subprocess.check_output(['gh', 'api', f'{R}/{run}/attempts/{att}/jobs?per_page=100']))['jobs']
def stats(run, att):
    js = [j for j in jobs(run, att) if j['conclusion'] != 'skipped']
    start = min(t(j['created_at']) for j in js)
    ck = [j for j in js if j['name'] == 'checks']
    tot = (t(ck[0]['completed_at']) - start).total_seconds() / 60
    w = max((t(j['started_at']) - t(j['created_at'])).total_seconds() / 60 for j in js)
    per = {j['name']: (t(j['completed_at']) - t(j['started_at'])).total_seconds() / 60 for j in js}
    bad = [j['name'] + ':' + j['conclusion'] for j in js if j['conclusion'] != 'success']
    return tot, w, per, bad, start
def table(label, runs):
    print('==', label); per = {}; tots = []
    for run, att in runs:
        tot, w, p, bad, start = stats(run, att); tots.append(tot)
        print(run, att, f'total {tot:.2f} maxwait {w:.2f} start {start:%m-%d %H:%M}', bad or '')
        for k, v in p.items(): per.setdefault(k, []).append(v)
    print('total median %.2f max %.2f' % (statistics.median(tots), max(tots)))
    for k, v in sorted(per.items()): print(f'{k}|{statistics.median(v):.1f}|{max(v):.1f}|{len(v)}')
table('before', [(r, 1) for r in (51333141492, 51317811642, 51311825651, 51303672839, 51298351816)])
table('after five', [(51437153110, a) for a in range(6, 11)])
table('968024a attempts 1-5', [(51437153110, a) for a in range(1, 6)])
table('10d6b62 all attempts', [(51417121416, a) for a in range(1, 6)])
table('head cc2e3a2', [(51473419657, 1)])
