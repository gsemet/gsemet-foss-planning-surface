import subprocess, sys, numpy as np
T,C,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
def frames(p,w,h):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','rawvideo','-pix_fmt','rgb24','-fps_mode','passthrough','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,h,w,3)
for ext,w,h,fps in (('mp4',1280,720,24),('webm',1280,720,24),('gif',960,540,12)):
    a=frames(f'{T}/drawio-excalidraw-files.{ext}',w,h); b=frames(f'{C}/drawio-excalidraw-files.{ext}',w,h)
    print('==',ext,len(a),len(b))
    np.save(f'{OUT}/{ext}_t.npy',a); np.save(f'{OUT}/{ext}_c.npy',b)
    for i in range(min(len(a),len(b))):
        d=np.abs(a[i].astype(np.int16)-b[i].astype(np.int16)).max(axis=2)
        m=d>40
        n=int(m.sum())
        if n:
            ys,xs=np.nonzero(m)
            # coarse regions: 16px blocks with many differing pixels
            blk=m[:h//16*16,:w//16*16].reshape(h//16,16,w//16,16).sum(axis=(1,3))
            bys,bxs=np.nonzero(blk>8)
            bb=(bxs.min()*16,bys.min()*16,(bxs.max()+1)*16,(bys.max()+1)*16) if len(bxs) else None
            left=int(m[:, :int(w*0.955)].sum())
            print(f'{i:3d} t={i/fps:.3f} n={n} bbox=({xs.min()},{ys.min()},{xs.max()},{ys.max()}) dense={bb} outside_right4.5%={left} mean={d.mean():.2f} max={d.max()}')
        else:
            print(f'{i:3d} t={i/fps:.3f} same mean={d.mean():.3f} max={d.max()}')
