import sys, numpy as np
from PIL import Image, ImageDraw
O=sys.argv[1]
a=np.load(f'{O}/mp4_c.npy')
idx=[0,6,10,16,21,26,36,48,52,57,62,66,68,70,72,77,90,97,98,100,108,130,143,150,156,158,160,162]
tiles=[]
for i in idx:
    im=Image.fromarray(a[i]).resize((480,270)); d=ImageDraw.Draw(im); d.rectangle((0,250,90,270),fill=(255,255,255)); d.text((4,254),f'{i} {i/24:.3f}s',fill=(255,0,0)); tiles.append(np.array(im))
while len(tiles)%4: tiles.append(np.zeros_like(tiles[0]))
rows=[np.concatenate(tiles[i:i+4],axis=1) for i in range(0,len(tiles),4)]
Image.fromarray(np.concatenate(rows,axis=0)).save(f'{O}/head-sheet.png')
