import sys,json
for l in open(sys.argv[1],encoding='utf-8'):
    if l.startswith(('Traceback','Exception','handle',' ','ConnectionReset','Installed','Error')) or not l.strip(): continue
    if l.startswith('shell'):
        n,_,j=l.partition(' {'); j=json.loads('{'+j)
        print(n, '|', {k:j[k] for k in ('appH','token','bar','mainSh','mainCh','mainScrollTop','atEnd','lastBottom','lastAboveBar','padB') if k!='bar'}, 'bar', j['bar']['top'],j['bar']['h'], j['barPos'])
    else: print(l.rstrip())
