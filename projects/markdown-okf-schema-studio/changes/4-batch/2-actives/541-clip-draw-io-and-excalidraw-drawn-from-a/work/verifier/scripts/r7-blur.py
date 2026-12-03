import sys, numpy as np
O=sys.argv[1]
def box(a,k=8):
    h,w=a.shape[:2]
    return a[:h//k*k,:w//k*k].reshape(h//k,k,w//k,k,3).mean(axis=(1,3))
for ext,w in (('mp4',1280),('webm',1280),('gif',960)):
    a=np.load(f'{O}/{ext}_t.npy'); b=np.load(f'{O}/{ext}_c.npy')
    cut=int(w*1240/1280)//8*8
    rows=[]
    for i in range(len(a)):
        d=np.abs(box(a[i].astype(np.float32))-box(b[i].astype(np.float32))).max(axis=2)
        out=d[:,:cut//8]
        y,x=np.unravel_index(out.argmax(),out.shape)
        rows.append((i,float(out.max()),int(x*8),int(y*8),int((out>12).sum())))
    print(ext,'cut_x',cut,'frames with an 8x8 block mean diff >12 left of the strip:',[(r[0],round(r[1]),r[2],r[3],r[4]) for r in rows if r[1]>12])
    rest=[r[1] for r in rows if r[1]<=12]
    print(ext,'other frames',len(rest),'max block diff',round(max(rest),1))
a=np.load(f'{O}/mp4_t.npy').astype(np.int16); b=np.load(f'{O}/mp4_c.npy').astype(np.int16)
def n(x,y): return int((np.abs(x-y).max(axis=2)[:,:1230]>40).sum())
for i in range(94,101):
    print('frame',i,'t',round(i/24,3),'head vs head95',n(b[i],b[95]),'head vs head100',n(b[i],b[100]),'trial vs trial95',n(a[i],a[95]),'trial vs trial100',n(a[i],a[100]))
