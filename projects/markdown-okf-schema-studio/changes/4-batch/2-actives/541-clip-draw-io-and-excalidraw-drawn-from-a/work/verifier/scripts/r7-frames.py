import sys, numpy as np, glob, os
from PIL import Image, ImageDraw
O,C=sys.argv[1],sys.argv[2]
tiles=[]
for p in sorted(glob.glob(f'{C}/frames/*.png')):
    im=Image.open(p).convert('RGB'); n=os.path.basename(p); s=im.size
    im=im.resize((640,360)); d=ImageDraw.Draw(im); d.rectangle((0,340,260,360),fill=(255,255,255)); d.text((4,344),f'{n} {s}',fill=(255,0,0)); tiles.append(np.array(im))
    print(n,s,Image.open(p).info.keys())
while len(tiles)%2: tiles.append(np.zeros_like(tiles[0]))
rows=[np.concatenate(tiles[i:i+2],axis=1) for i in range(0,len(tiles),2)]
Image.fromarray(np.concatenate(rows,axis=0)).save(f'{O}/keyframes.png')
