import sys, numpy as np
O=sys.argv[1]
a=np.load(f'{O}/mp4_c.npy').astype(np.int16)
def orange(f):
    r,g,b=f[...,0],f[...,1],f[...,2]
    # saturated orange outline, above the caption area
    m=(r>200)&(g>80)&(g<180)&(b<110)&(r-b>110)
    return int(m[:600,:1220].sum())
o=[orange(f) for f in a]
mot=[float((np.abs(a[i]-a[i-1]).max(axis=2)[:600,:1220]>40).mean()) for i in range(1,len(a))]
print('orange pixels per frame (i:t:n), non zero runs')
for i,n in enumerate(o):
    if n>200 and (i==0 or o[i-1]<=200 or i+1>=len(o) or o[i+1]<=200): print('  edge',i,round(i/24,3),n)
print('orange samples', {i:o[i] for i in (23,24,25,29,48,52,53,95,96,97,98,99,100,103,140,143,144,145)})
runs=[]; 
for i,m in enumerate(mot,1):
    if m>0.002:
        if runs and i-runs[-1][1]<=1: runs[-1][1]=i
        else: runs.append([i,i])
print('moving frames runs',[(s,e,round(s/24,3),round(e/24,3)) for s,e in runs])
