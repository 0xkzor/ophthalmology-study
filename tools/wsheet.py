"""python tools/wsheet.py word:printedpage ... -> sheet of crops around that word on the photo"""
import cv2,sys,re,numpy as np
sys.path.insert(0,'tools')
from pagetext import load
from pagemap import RUNS
def pdfs(p):
    return [p+o for a,b,o in RUNS if a<=p+o<=b]
OUT='C:/Users/ppriy/AppData/Local/Temp/claude/s/141855224592/scratchpad/book2/crops/ws.jpg'
tiles=[]
for a in sys.argv[1:]:
    w,p=a.rsplit(':',1);p=int(p);found=None
    prev=None
    if '|' in w:prev,w=w.split('|',1)
    for pdf in pdfs(p):
        WS=[x for x in load('vflat',pdf)['words'] if x[0].strip()]
        for i,x in enumerate(WS):
            ok=x[0].lower().strip('.,;:()')==w.lower() or x[0].lower().startswith(w.lower())
            if ok and prev and not (i>0 and WS[i-1][0].lower().strip('.,;:()')==prev.lower()):ok=False
            if ok:found=(pdf,x);break
        if found:break
    if not found:
        t=np.full((30,900,3),255,np.uint8);cv2.putText(t,f"{w} p{p}: NOT FOUND",(2,20),0,.6,(0,0,200),1);tiles.append(t);continue
    pdf,x=found;im=cv2.imread(f'raw/jpg/{pdf:03d}.jpg');H,W=im.shape[:2]
    cx=x[1]+x[3]/2;cy=x[2]+x[4]/2
    x0=int(max(0,cx-480));x1=int(min(W,cx+480));y0=int(max(0,cy-45));y1=int(min(H,cy+45))
    c=im[y0:y1,x0:x1].copy();cv2.rectangle(c,(int(x[1]-x0)-3,int(x[2]-y0)-3),(int(x[1]+x[3]-x0)+3,int(x[2]+x[4]-y0)+3),(0,0,255),2)
    pad=np.full((18,c.shape[1],3),255,np.uint8);cv2.putText(pad,f"{w} p{p} (pdf{pdf})",(2,13),0,.5,(150,0,0),1,cv2.LINE_AA)
    tiles.append(np.vstack([pad,c]))
w=max(t.shape[1] for t in tiles)
img=np.vstack([np.hstack([t,np.full((t.shape[0],w-t.shape[1],3),255,np.uint8)]) if t.shape[1]<w else t for t in tiles])
cv2.imwrite(OUT,img,[cv2.IMWRITE_JPEG_QUALITY,88]);print(img.shape)
