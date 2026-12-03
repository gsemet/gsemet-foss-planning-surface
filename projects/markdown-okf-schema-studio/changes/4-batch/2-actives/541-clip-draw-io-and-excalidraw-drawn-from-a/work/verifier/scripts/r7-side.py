import sys, numpy as np
from PIL import Image, ImageDraw
O=sys.argv[1]
def sheet(ext,idx,name,scale=0.75):
    a=np.load(f'{O}/{ext}_t.npy'); b=np.load(f'{O}/{ext}_c.npy')
    rows=[]
    for i in idx:
        d=np.clip(np.abs(a[i].astype(np.int16)-b[i].astype(np.int16))*4,0,255).astype(np.uint8)
        row=np.concatenate([a[i],b[i],d],axis=1)
        im=Image.fromarray(row); im=im.resize((int(im.width*scale),int(im.height*scale)))
        ImageDraw.Draw(im).text((4,4),f'{ext} frame {i}: trial | head | diff x4',fill=(255,0,0))
        rows.append(np.array(im))
    Image.fromarray(np.concatenate(rows,axis=0)).save(f'{O}/{name}.png')
sheet('gif',[35,36,79,80],'gif-flagged',0.6)
sheet('mp4',[0,40,74,96],'mp4-a',0.45)
sheet('mp4',[98,130,159,162],'mp4-b',0.45)
