import sys, subprocess, re
def sections(text):
    out = {}; cur = None
    for l in text.splitlines():
        if l.startswith('diff --git'):
            cur = l.split(' b/')[-1]; out[cur] = []
        elif cur and l[:1] in '+-' and not l.startswith(('+++', '---')):
            out[cur].append(l)
    return out
a = sections(open(sys.argv[1], encoding='utf-8', errors='replace').read())
b = sections(subprocess.check_output(['git', '-C', sys.argv[2], 'diff', 'ee56682c', 'HEAD'], encoding='utf-8'))
for f in sorted(set(a) | set(b)):
    if a.get(f) != b.get(f): print('differs:', f, len(a.get(f, [])), len(b.get(f, [])))
for f in ('justfile', 'scripts/run-steps.sh', 'test/page/editEqualityCorpus.ts'):
    x = [l for l in a.get(f, []) if not l[1:].lstrip().startswith(('#', '*', '/'))]
    y = [l for l in b.get(f, []) if not l[1:].lstrip().startswith(('#', '*', '/'))]
    print(f, 'non-comment changed lines identical:', x == y, len(x), len(y))
