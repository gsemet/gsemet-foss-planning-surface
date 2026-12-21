import json,re,sys,collections
docs=json.load(open(sys.argv[1]));res={}
for p in sys.argv[2:]:res.update(json.load(open(p)))
def n(h):
  h=re.sub(r'\s*<comment[^>]*>\s*\n\s*COMMENT:[^\n]*','',h)
  h=re.sub(r'<raw [^>]*>\s*\n\s*<!-- COMMENT[^\n]*','',h)
  h=re.sub(r'<!-- COMMENT:.*?-->','',h)
  return re.sub(r'\s+','',h)
opts=['end-alone','inline','pipe-left','pipe-both','whole-table-piped','own-line','glued']
for row in (0,1,2):
  print('ROW',['header','first body','second body'][row])
  for o in opts:
    line=[]
    for r,x in res.items():
      idx=[i for i,d in enumerate(docs) if d['row']==row and o in d['v']]
      bad=[i for i in idx if n(x[i]['base'])!=n(x[i]['v'][o])]
      if idx: line.append(f'{r}: {len(bad)}/{len(idx)}'+(f" e.g. {docs[bad[0]]['id']}" if bad and len(bad)<len(idx) else ''))
    print(' ',o,'|',' ; '.join(line))
bt=collections.Counter((r,'<table' in x[i]['base']) for r,x in res.items() for i in range(len(docs)))
print(bt)
