import cv2,json,sys,numpy as np
T=json.load(open('_build/ltgt.json',encoding='utf-8'))
s,c=int(sys.argv[1]),int(sys.argv[2])
O='C:/Users/ppriy/AppData/Local/Temp/claude/s/141855224592/scratchpad/book2/crops/ls.jpg'
tiles=[]
for k in range(s,min(len(T),s+c)):
    t=T[k];im=cv2.imread(f"raw/jpg/{t['pdf']:03d}.jpg");H,W=im.shape[:2];x,y,w,h=t['box']
    cx=x+w/2;x0=int(max(0,cx-330));x1=int(min(W,cx+330));y0=int(max(0,y-22));y1=int(min(H,y+h+22))
    cr=im[y0:y1,x0:x1].copy();cv2.rectangle(cr,(int(x-x0)-2,int(y-y0)-2),(int(x+w-x0)+2,int(y+h-y0)+2),(0,0,255),2)
    cr=cv2.resize(cr,None,fx=.9,fy=.9)
    pad=np.full((16,cr.shape[1],3),255,np.uint8);cv2.putText(pad,f"#{k} pdf{t['pdf']} [{t['t']}]",(2,12),0,.45,(150,0,0),1,cv2.LINE_AA)
    tiles.append(np.vstack([pad,cr]))
ww=max(t.shape[1] for t in tiles)
rows=[]
for i in range(0,len(tiles),2):
    p=tiles[i:i+2]
    if len(p)<2:p.append(np.full_like(p[0],255))
    hh=max(q.shape[0] for q in p);p=[cv2.copyMakeBorder(q,0,hh-q.shape[0],0,ww-q.shape[1],cv2.BORDER_CONSTANT,value=(255,255,255)) for q in p]
    rows.append(np.hstack(p))
cv2.imwrite(O,np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,88]);print(np.vstack(rows).shape)
