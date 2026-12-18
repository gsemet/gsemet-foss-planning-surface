import json,sys,collections
d=json.load(open(sys.argv[1]))
errs=[k for k,v in d.items() if 'error' in v]; print("errors",errs)
cols=collections.Counter(); cut=[]; nolink=0;tot=0;notown=collections.Counter()
for k,v in d.items():
    if 'error' in v: continue
    for l in v['links']:
        cols[(l['cls'] or '-',l['color'])]+=1
    for n in v['numbers']:
        tot+=1
        if n['lines']>1: cut.append((k,n['num'],n['where'],n['ctx']))
        if not n['own']: notown[(n['where'])]+=1
print("visited rules", {v['visited'] for v in d.values() if 'visited' in v})
for c,n in sorted(cols.items()): print(n,c)
print("numbers",tot,"cut",len(cut)); [print(c) for c in cut[:15]]
print("numbers not in .nw:",sum(notown.values())); print(notown.most_common(15))
