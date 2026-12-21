import json,collections
exec(open('cmp.py').read().split("opts=")[0].replace('sys.argv[1]','"docs.json"').replace('sys.argv[2:]','["js.json","py.json"]'))
c=collections.Counter()
for r,x in res.items():
  for i,d in enumerate(docs):
    b=x[i]['base']
    for o in ('whole-table-piped','pipe-left','own-line'):
      if n(b)!=n(x[i]['v'][o]): c[(o,'header' if d['row']==0 else 'body',r,d['ctx'],'was a table' if '<table' in b else 'was NOT a table')]+=1
for k,v in sorted(c.items()):
  if k[0]!='own-line' or k[1]=='header': print(v,*k,sep=' | ')
