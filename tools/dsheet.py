import cv2,json,sys,numpy as np
T=json.load(open('_build/dots2.json',encoding='utf-8'));s,c=int(sys.argv[1]),int(sys.argv[2])
tiles=[]
for k in range(s,min(len(T),s+c)):
    t=T[k];im=cv2.imread(f"raw/jpg/{t['pdf']:03d}.jpg");H,W=im.shape[:2];x,y,w,h=t['box']
    x0=int(max(0,x-80));x1=int(min(W,x+1250));y0=int(max(0,y-70));y1=int(min(H,y+h+70))
    cr=im[y0:y1,x0:x1].copy();cv2.rectangle(cr,(int(x-x0)-3,int(y-y0)-3),(int(x+w-x0)+3,int(y+h-y0)+3),(0,0,255),2)
    cr=cv2.resize(cr,None,fx=.7,fy=.7)
    pad=np.full((16,cr.shape[1],3),255,np.uint8);cv2.putText(pad,f"#{k} pdf{t['pdf']}",(2,12),0,.45,(150,0,0),1)
    tiles.append(np.vstack([pad,cr]))
w=max(t.shape[1] for t in tiles)
img=np.vstack([np.hstack([t,np.full((t.shape[0],w-t.shape[1],3),255,np.uint8)]) for t in tiles])
cv2.imwrite('C:/Users/ppriy/AppData/Local/Temp/claude/s/141855224592/scratchpad/book2/crops/ds.jpg',img,[cv2.IMWRITE_JPEG_QUALITY,88]);print(img.shape)
