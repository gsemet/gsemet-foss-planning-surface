import sys, numpy as np
from PIL import Image, ImageDraw
T,H,out=sys.argv[1],sys.argv[2],sys.argv[3]
a=np.load(f'{T}/mp4_c.npy'); h=np.load(f'{H}/mp4_c.npy')
for tag,v in (('committed',h),('verification take',a)):
    for i in (97,98,99,100):
        d=np.abs(v[i].astype(np.int16)-v[i-1].astype(np.int16)).max(axis=2)
        print(tag,'frame',i,'vs previous: max',int(d[:600,:1200].max()),'pixels>15',int((d[:600,:1200]>15).sum()))
rows=[]
for i in (98,99,100,101):
    row=np.concatenate([h[i][0:130,0:1230],np.full((130,6,3),(255,0,0),np.uint8),a[i][0:130,0:1230]],axis=1)
    im=Image.fromarray(row); ImageDraw.Draw(im).text((4,2),f'frame {i} {i/24:.3f}s: committed clip | verification take',fill=(255,0,0)); rows.append(np.array(im))
    rows.append(np.full((4,row.shape[1],3),0,np.uint8))
Image.fromarray(np.concatenate(rows)).save(out)
