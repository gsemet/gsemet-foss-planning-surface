# Asks GitHub's public renderer, unauthenticated, neutral text only: github.py <docs> <out>
import json,sys,re,urllib.request,concurrent.futures as cf
want=[('alert',['own_line','above']),('note after blank',['inside','above']),('note body after blank line',['inside']),('titled admonition',['inside','above']),('nested note',['inside','above_outer']),('second card',['inside']),('list tight, later item',['inline','after_mark']),('list loose, later item',['after_mark']),('list nested, first inner item',['after_mark']),('task, later item',['inline','after_box']),('item starts bold',['inside_bold']),('table without pipes, body',['row_pipe','whole_pipes'])]
docs={d['id']:d for d in json.load(open(sys.argv[1],encoding='utf8'))}
def ask(t):
  r=urllib.request.Request('https://api.github.com/markdown',json.dumps({'text':t,'mode':'gfm'}).encode(),{'User-Agent':'markdown-placement-check','Content-Type':'application/json'})
  return urllib.request.urlopen(r,timeout=30).read().decode()
jobs=[(k,o) for k,v in want for o in ['base']+v]
with cf.ThreadPoolExecutor(3) as p: r=list(p.map(lambda j:ask(docs[j[0]]['base'] if j[1]=='base' else docs[j[0]]['v'][j[1]]),jobs))
n=lambda h:re.sub(r'\s*(</?[a-z][^>]*>)\s*',r'\1',re.sub(r'\s+',' ',re.sub(r'<!--.*?-->','',h,flags=re.S))).strip()
with open(sys.argv[2],'w',encoding='utf8') as f:
  for (k,o),h in zip(jobs,r):
    if o=='base':b=h;print('##',k,'\n   ',n(b)[:600],file=f)
    else:print(' ',o,'SAME' if n(b)==n(h) else 'CHANGED\n    '+n(h)[:600],file=f)
