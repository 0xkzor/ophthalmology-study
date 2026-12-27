import cv2,json,sys,numpy as np
Q=json.load(open('tools/idx_queue.json',encoding='utf8'))
ks=[int(a) for a in sys.argv[1:]]
OUT='C:/Users/ppriy/AppData/Local/Temp/claude/s/141855224592/scratchpad/book2/crops/idxq.jpg'
tiles=[]
for k in ks:
    e=Q[k];im=cv2.imread(f"raw/jpg/{e['page']:03d}.jpg");H,W=im.shape[:2];x,y,w,h=e['box']
    x0=int(max(0,x-300));x1=int(min(W,x+w+120));y0=int(max(0,y-18));y1=int(min(H,y+h+18))
    c=im[y0:y1,x0:x1].copy();cv2.rectangle(c,(int(x-x0)-3,int(y-y0)-3),(int(x+w-x0)+3,int(y+h-y0)+3),(0,0,255),2)
    c=cv2.resize(c,None,fx=1.6,fy=1.6)
    pad=np.full((20,c.shape[1],3),255,np.uint8);cv2.putText(pad,f"#{k} p{e['page']} V:{e['v']} | W:{e['w']}"[:90],(2,14),0,.5,(150,0,0),1,cv2.LINE_AA)
    tiles.append(np.vstack([pad,c]))
w=max(t.shape[1] for t in tiles)
img=np.vstack([np.hstack([t,np.full((t.shape[0],w-t.shape[1],3),255,np.uint8)]) if t.shape[1]<w else t for t in tiles])
cv2.imwrite(OUT,img,[cv2.IMWRITE_JPEG_QUALITY,88]);print(img.shape)
