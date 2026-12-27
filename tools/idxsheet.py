"""python tools/idxsheet.py START COUNT -> sheet of crops for flagged index entries (tools/idx_todo.json)"""
import cv2,json,sys,re,numpy as np
sys.path.insert(0,'tools')
from pagetext import vlines
T=json.load(open('_build/idx_todo.json',encoding='utf8'))
start,count=int(sys.argv[1]),int(sys.argv[2])
OUT='C:/Users/ppriy/AppData/Local/Temp/claude/s/141855224592/scratchpad/book2/crops/'
tiles=[]
for k in range(start,min(len(T),start+count)):
    t=T[k];pdf=t['pg']+3
    VL=vlines(pdf)
    im=cv2.imread(f'raw/jpg/{pdf:03d}.jpg');H,W=im.shape[:2]
    key=re.sub(r'[^a-z]','',t['raw'].lower())[:7]
    best=None
    for ln0 in VL:
        ln=ln0['words'];txt=''.join(w[0] for w in ln);tl=re.sub(r'[^a-z]','',txt.lower())
        if key and tl.startswith(key[:5]) or (key and key[:6] in tl):
            nums=re.findall(r"\d+",txt)
            if any(n in t['raw'] for n in nums) or best is None: best=ln
    if best is None: tiles.append(np.full((60,900,3),255,np.uint8));cv2.putText(tiles[-1],f"#{k} NOT FOUND {t['raw'][:60]}",(2,30),0,.6,(0,0,200),1);continue
    x0=min(w[1] for w in best);y0=min(w[2] for w in best);x1=max(w[1]+w[3] for w in best);y1=max(w[2]+w[4] for w in best)
    cx0=int(max(0,x0-30));cx1=int(min(W,x1+90));cy0=int(max(0,y0-14));cy1=int(min(H,y1+14))
    c=im[cy0:cy1,cx0:cx1].copy()
    sc=min(1.0,900/c.shape[1]);c=cv2.resize(c,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA) if sc<1 else c
    pad=np.full((20,max(c.shape[1],700),3),255,np.uint8);cv2.putText(pad,f"#{k} p{t['pg']}: {t['raw']}"[:100],(2,14),0,.5,(150,0,0),1,cv2.LINE_AA)
    c2=np.full((c.shape[0],pad.shape[1],3),255,np.uint8);c2[:,:c.shape[1]]=c
    tiles.append(np.vstack([pad,c2]))
w=max(t.shape[1] for t in tiles)
img=np.vstack([np.hstack([t,np.full((t.shape[0],w-t.shape[1],3),255,np.uint8)]) if t.shape[1]<w else t for t in tiles])
cv2.imwrite(OUT+f'idx_{start}.jpg',img,[cv2.IMWRITE_JPEG_QUALITY,88]);print(OUT+f'idx_{start}.jpg',img.shape)
