import re,subprocess,sys,yaml,glob,os
body=open(sys.argv[1],encoding='utf8').read()
def fm(t): return yaml.safe_load(t.split('---')[1])
def un(s): return re.sub(r'\s+',' ',str(s)).strip()
bad=0;cnt=0
rows=set(l for l in body.splitlines())
for p in sorted(glob.glob('requirements/tiers/*/review/*REVIEW-*.md')):
    p=p.replace('\\','/'); b=os.path.basename(p)
    kind='StRS' if b.startswith('StRS') else 'SwRS'
    num=re.search(r'REVIEW-(\d+)',b).group(1); rid=f'{kind}-REVIEW-{num}'
    new=fm(open(p,encoding='utf8').read())
    try: old=fm(subprocess.check_output(['git','show','7531b8a5:'+p],text=True,encoding='utf8',stderr=subprocess.DEVNULL)); ot=un(old['title'])
    except Exception: ot='(new)'
    nt=un(new['title']); cnt+=1
    row=f'| {rid} | {ot} | {nt} |'
    if row not in body: print('ROW MISSING',row[:120]); bad+=1
    st=f'- **{rid}**: {un(new["description"])}'
    if st not in body: print('STMT MISSING',rid); bad+=1
print(cnt,'bad',bad)
