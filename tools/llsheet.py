import cv2,json,sys,numpy as np
T=json.load(open('_build/lostlines2.json',encoding='utf-8'));ids=[int(a) for a in sys.argv[1:]]
tiles=[]
for k in ids:
    t=T[k];im=cv2.imread(f"raw/jpg/{t['pdf']:03d}.jpg");H,W=im.shape[:2];x,y,w,h=t['box']
    x0=int(max(0,x-40));x1=int(min(W,x+w+60));y0=int(max(0,y-12));y1=int(min(H,y+h+12))
    cr=im[y0:y1,x0:x1].copy();s=min(1.0,1150/cr.shape[1]);cr=cv2.resize(cr,None,fx=s,fy=s,interpolation=cv2.INTER_AREA) if s<1 else cr
    pad=np.full((18,max(cr.shape[1],900),3),255,np.uint8);cv2.putText(pad,f"#{k} pdf{t['pdf']} WIN: {t['text']}"[:120],(2,13),0,.48,(150,0,0),1,cv2.LINE_AA)
    c2=np.full((cr.shape[0],pad.shape[1],3),255,np.uint8);c2[:,:cr.shape[1]]=cr
    tiles.append(np.vstack([pad,c2]))
w=max(t.shape[1] for t in tiles)
img=np.vstack([np.hstack([t,np.full((t.shape[0],w-t.shape[1],3),255,np.uint8)]) for t in tiles])
cv2.imwrite('C:/Users/ppriy/AppData/Local/Temp/claude/s/141855224592/scratchpad/book2/crops/ll.jpg',img,[cv2.IMWRITE_JPEG_QUALITY,88]);print(img.shape)
