import sys,re,subprocess,shlex
d=sys.argv[1]; s=open(d+'/pr-body.md',encoding='utf-8').read()
sec=s[s.index('## Known gaps'):s.index('## Test plan')]
gaps=[]
for l in sec.splitlines():
    if l.startswith('- '):
        t=l[2:]; m=re.search(r'(?<=\.)\s+(?=[A-Z])',t); gaps.append(t[:m.start()] if m else t)
link='https://github.com/gsemet/markdown-okf-schema-studio/pull/848'
ch=['uvx','--from','C:/Users/gaeta/Projets/chantier','chantier','--skill','C:/Users/gaeta/Projets/chantier/skills/chantier','--project','C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio']
r=subprocess.run(ch+['handback','CR-710','ready',link,'gaps:','; '.join(gaps),'--no-gate','A change is complete when `just preflight` passes, or when the pull request CI is green at the same commit','--lease','2','--batch','batch-16'],capture_output=True,text=True,encoding='utf-8')
print(r.returncode); print(r.stdout); print(r.stderr)
