import json,re
docs=json.load(open('d2.json'));res={**json.load(open('j2.json')),**json.load(open('p2.json'))}
src=open('cmp.py').read();exec('def n'+src.split('def n')[1].split('opts=')[0])
for i,d in enumerate(docs):
  for o in d['v']:
    bad=[r for r in res if n(res[r][i]['base'])!=n(res[r][i]['v'][o])]
    print(f"{d['id']} | {o} | changes: {', '.join(bad) or 'none'}")
    for r in bad:
      if r in('cmark-gfm (GitHub engine)','myst-parser (docutils)'): print('   ',r,'\n      before',re.sub(r'\s+',' ',res[r][i]['base'])[:330],'\n      after ',re.sub(r'\s+',' ',res[r][i]['v'][o])[:420])
