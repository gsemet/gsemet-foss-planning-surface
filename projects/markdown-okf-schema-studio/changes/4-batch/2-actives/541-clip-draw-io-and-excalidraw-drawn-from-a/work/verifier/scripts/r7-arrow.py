import sys, numpy as np
O=sys.argv[1]
for ext in ('mp4','webm'):
    for tag in ('t','c'):
        a=np.load(f'{O}/{ext}_{tag}.npy').astype(np.int16)
        for name,(y0,y1) in (('top',(71,80)),('bottom',(702,713))):
            reg=a[:, y0:y1, 1260:1271]
            # contrast inside the arrow box, whole-window frames only
            c=[int((reg[i].max(axis=(0,1))-reg[i].min(axis=(0,1))).max()) for i in (0,1,2,3,4,5,6,161,162)]
            print(ext,'trial' if tag=='t' else 'head',name,'contrast per whole-window frame',c)
