import re,subprocess,collections,sys
def sh(*a): return subprocess.run(['git',*a],capture_output=True,text=True,encoding='utf-8').stdout
def scen(ref):
    out={}
    for f in sh('ls-tree','-r','--name-only',ref,'requirements/tiers/swrs/editing').split():
        t=sh('show',f'{ref}:{f}'); n=re.search(r'EDIT-(\d{3})\.md',f)
        if n: out[n[1]]=set(re.findall(r'^### Scenario S(\d+)',t,re.M))
    return out
def marked(ref):
    m=set()
    for l in sh('grep','-h','-E','SwRS-MDOKFSTUDIO-EDIT-[0-9]{3}#S',ref,'--','test').split('\n'):
        if '@tests_req' not in l: continue
        for i,s in re.findall(r'EDIT-(\d{3})#((?:S\d+)(?:(?:,|\s)*#?S\d+)*)',l):
            for x in re.findall(r'S(\d+)',s): m.add((i,x))
    return m
for ref in ('origin/main','HEAD'):
    s=scen(ref);m=marked(ref)
    u=sorted((i,int(x)) for i in s for x in s[i] if (i,x) not in m)
    print(ref,sum(map(len,s.values())),len(u),u[:8])

# comment: scenarios without a marked test on main, their tests now
W=r'C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/709-strs-scenarios-editing/work'
def rows(ref):
    out=collections.defaultdict(set)
    for l in sh('grep','-E','SwRS-MDOKFSTUDIO-EDIT-[0-9]{3}#S',ref,'--','test').split('\n'):
        if '@tests_req' not in l: continue
        _,f,text=l.split(':',2)
        for i,s in re.findall(r'EDIT-(\d{3})#((?:S\d+)(?:(?:,|\s)*#?S\d+)*)',text):
            for x in re.findall(r'S(\d+)',s): out[(i,x)].add(f[5:].replace('.test.ts','').replace('.ts',''))
    return out
breaks={}
for l in open(W+'/coder/r1.md',encoding='utf-8').read().split('\n'):
    c=[x.strip() for x in l.split(' | ')]
    if len(c)>=3 and re.match(r'\| \d{3} S\d',l):
        ids=c[0].lstrip('| '); cur=None
        brk=c[-1].rstrip(' |')
        for a,b in re.findall(r'(?:(\d{3}) )?S(\d+)',ids):
            cur=a or cur
            breaks[(cur,b)]=(c[1],brk)
s=scen('origin/main');m=marked('origin/main');now=rows('HEAD')
u=sorted(((i,x) for i in s for x in s[i] if (i,x) not in m),key=lambda k:(k[0],int(k[1])))
lines=['### Editing scenarios that had no marked test on `main`','',
 '| Scenario | Marked tests now (under `test/`) | How | Temporary break in `src/` and the assertion that failed |','| --- | --- | --- | --- |']
for k in u:
    how,brk=breaks.get(k,('',''))
    lines.append(f"| EDIT-{k[0]} S{k[1]} | {', '.join(sorted(now[k]))} | {how.replace(chr(124),'/')} | {brk} |")
out=re.sub(r'\bCR ?\d{3}\b:?\s*','','\n'.join(lines))
open(W+'/pr-comment.md','w',encoding='utf-8').write(out)
print(len(u),len(out),sum(1 for k in u if k not in breaks))
