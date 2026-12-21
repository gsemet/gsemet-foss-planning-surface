import json,re,sys
docs=json.load(open(sys.argv[1],encoding='utf8'));res={}
for p in sys.argv[2:]:res.update(json.load(open(p,encoding='utf8')))
def n(h):
  h=re.sub(r'<!-- COMMENT:.*?-->','',h,flags=re.S);h=re.sub(r'\s+',' ',h)
  return re.sub(r'\s*(</?(?:p|ul|ol|li|div|table|thead|tbody|tr|t[hd]|blockquote|section|aside|h\d|dl|dt|dd|details|summary|label|input)\b[^>]*>)\s*',r'\1',h).strip()
for i,d in enumerate(docs):
  print('##',d['id'])
  for o in d['v']:
    bad=[r for r in res if n(res[r][i]['base'])!=n(res[r][i]['v'][o])]
    print(f'  {o:15} {len(res)-len(bad)}/{len(res)} unchanged; changes: '+(', '.join(bad) or 'none'))
    for r in bad:
      print('     ',r,'\n         <',n(res[r][i]['base'])[:420],'\n         >',n(res[r][i]['v'][o])[:420])
