import cv2,glob,sys,numpy as np,os
fs=sorted(glob.glob('images/*/*_fig*.jpg'));start=int(sys.argv[1]);step=int(sys.argv[2]);n=int(sys.argv[3])
sel=fs[start::step][:n];tiles=[]
for f in sel:
    im=cv2.imread(f);h,w=im.shape[:2];s=min(300/w,230/h);t=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    canvas=np.full((250,320,3),255,np.uint8);canvas[16:16+t.shape[0],4:4+t.shape[1]]=t
    cv2.putText(canvas,os.path.basename(f)[:42],(2,12),cv2.FONT_HERSHEY_SIMPLEX,.38,(160,0,0),1,cv2.LINE_AA);tiles.append(canvas)
while len(tiles)%6:tiles.append(np.full((250,320,3),255,np.uint8))
img=np.vstack([np.hstack(tiles[i:i+6]) for i in range(0,len(tiles),6)])
out='C:/Users/ppriy/AppData/Local/Temp/claude/s/141855224592/scratchpad/book2/crops/figs_%d.jpg'%start;cv2.imwrite(out,img,[cv2.IMWRITE_JPEG_QUALITY,85]);print(out,img.shape,len(fs))
