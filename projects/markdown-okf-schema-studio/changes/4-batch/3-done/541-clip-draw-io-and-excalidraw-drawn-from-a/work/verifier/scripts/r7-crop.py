import sys, numpy as np
from PIL import Image, ImageDraw
O=sys.argv[1]
def load(ext): return np.load(f'{O}/{ext}_t.npy'), np.load(f'{O}/{ext}_c.npy')
def crops(ext,items,name,k=5):
    a,b=load(ext); rows=[]
    for i,(x,y,w,h) in items:
        row=np.concatenate([a[i][y:y+h,x:x+w],np.full((h,3,3),(255,0,0),np.uint8),b[i][y:y+h,x:x+w]],axis=1)
        im=Image.fromarray(row).resize((row.shape[1]*k,h*k),Image.NEAREST)
        ImageDraw.Draw(im).text((4,4),f'{ext} {i}',fill=(255,0,0)); rows.append(np.array(im))
    W=max(r.shape[1] for r in rows)
    rows=[np.pad(r,((0,4),(0,W-r.shape[1]),(0,0)),constant_values=128) for r in rows]
    Image.fromarray(np.concatenate(rows,axis=0)).save(f'{O}/{name}.png')
crops('gif',[(36,(30,470,90,50)),(79,(610,255,120,60)),(80,(640,265,100,50))],'gif-crops')
# right edge strips of the HEAD at many frames, full res, side by side (trial first for reference)
for ext,w in (('mp4',1280),('webm',1280),('gif',960)):
    a,b=load(ext); sw=int(w*50/1280)
    idx=range(len(b))
    strips=[]
    for i in idx:
        strips.append(b[i][:, -sw:]); strips.append(np.full((b[i].shape[0],4,3),(255,0,255),np.uint8))
    per=len(strips)//2
    half=(per+1)//2
    r1=np.concatenate(strips[:half*2],axis=1); r2=np.concatenate(strips[half*2:],axis=1)
    r2=np.pad(r2,((0,0),(0,r1.shape[1]-r2.shape[1]),(0,0)),constant_values=0)
    Image.fromarray(np.concatenate([r1,np.full((8,r1.shape[1],3),(0,255,0),np.uint8),r2])).save(f'{O}/{ext}-head-right-all.png')
    ref=np.concatenate([x for i in (0,7,40,74,90,130,159,162) if i<len(a) for x in (a[i][:,-sw:],np.full((a[i].shape[0],3,3),(0,255,0),np.uint8),b[i][:,-sw:],np.full((a[i].shape[0],10,3),(255,0,255),np.uint8))],axis=1)
    Image.fromarray(ref).resize((ref.shape[1]*2,ref.shape[0]*2),Image.NEAREST).save(f'{O}/{ext}-right-ref.png')
    # per-frame variation inside the head strip: count of dark pixels in the last columns, y inside the page area
    cols=b[:, :, -int(w*40/1280):].astype(np.int16)
    dark=(cols.max(axis=3)<160).sum(axis=(1,2))
    tdark=(a[:, :, -int(w*40/1280):].max(axis=3)<160).sum(axis=(1,2))
    print(ext,'dark pixels in right 40px: trial max',int(tdark.max()),'head max',int(dark.max()),'head frames with >60 dark',[(i,int(d)) for i,d in enumerate(dark) if d>60][:40])
