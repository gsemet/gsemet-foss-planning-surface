import re,subprocess,sys,yaml
body=open(sys.argv[1],encoding='utf8').read()
def fm(txt):
    return yaml.safe_load(txt.split('---')[1])
def un(s): return re.sub(r'\s+',' ',str(s)).strip()
bad=0
for n in ['001','002','004','005']:
    p=f'requirements/tiers/strs/review/StRS-MDOKFSTUDIO-REVIEW-{n}.md'
    old=fm(subprocess.check_output(['git','show','7531b8a5:'+p],text=True,encoding='utf8'))
    new=fm(open(p,encoding='utf8').read())
    for k in ['title','description','user_need']:
        for lab,d in (('old',old),('new',new)):
            v=un(d.get(k)) if k in d else None
            if v is None: print(n,k,lab,'MISSING KEY',list(d)[:20]); continue
            if v not in un(body): print('NOT IN BODY',n,k,lab,v[:80]); bad+=1
print('bad',bad)
