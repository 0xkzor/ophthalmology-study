"""python tools/sheet.py eye|miss START COUNT  -> contact sheet of crops with the doubtful box in red"""
import cv2,json,sys,numpy as np
kind,start,count=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
Q=json.load(open({'eye':'tools/eye_queue2.json','miss':'tools/missing_words.json','num':'tools/missing_numbers2.json'}[kind],encoding='utf8'))
OUT='C:/Users/ppriy/AppData/Local/Temp/claude/s/141855224592/scratchpad/book2/crops/'
import os
_f={'eye':'tools/eye_decisions.json','miss':'tools/miss_decisions.json','num':'tools/num_decisions.json'}[kind]
D=json.load(open(_f,encoding='utf8')) if os.path.exists(_f) else {}
todo=[k for k in range(start,len(Q)) if str(k) not in D][:count]
tiles=[]
for k in todo:
    e=Q[k];im=cv2.imread(f"raw/jpg/{e['page']:03d}.jpg");H,W=im.shape[:2];x,y,w,h=e['box']
    cx=x+w/2;x0=int(max(0,min(W-1100,cx-550)));y0=int(max(0,y-28));y1=int(min(H,y+h+28))
    c=im[y0:y1,x0:x0+1100].copy();cv2.rectangle(c,(int(x-x0)-4,int(y-y0)-4),(int(x+w-x0)+4,int(y+h-y0)+4),(0,0,255),3)
    c=cv2.resize(c,None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA)
    lab=f"#{k} p{e['page']}  "+(f"V: {e['v']}  |  W: {e['w']}" if kind=='eye' else (f"missing? '{e['text']}'" if kind=='miss' else f"number only Windows saw: {e['w']}  | line: {e['line'][:40]}"))
    pad=np.full((22,c.shape[1],3),255,np.uint8);cv2.putText(pad,lab[:95],(2,16),cv2.FONT_HERSHEY_SIMPLEX,.5,(150,0,0),1,cv2.LINE_AA)
    t=np.vstack([pad,c]);t=cv2.copyMakeBorder(t,0,0,0,0,cv2.BORDER_CONSTANT);tiles.append(t)
w=max(t.shape[1] for t in tiles);rows=[]
for i in range(0,len(tiles),2):
    pair=tiles[i:i+2]
    if len(pair)<2:pair.append(np.full_like(pair[0],255))
    h=max(p.shape[0] for p in pair);pair=[cv2.copyMakeBorder(p,0,h-p.shape[0],0,0,cv2.BORDER_CONSTANT,value=(255,255,255)) for p in pair]
    rows.append(np.hstack(pair))
img=np.vstack(rows);cv2.imwrite(OUT+f'sheet_{kind}_{start}.jpg',img,[cv2.IMWRITE_JPEG_QUALITY,88]);print(OUT+f'sheet_{kind}_{start}.jpg',img.shape,'items',todo[0],'..',todo[-1],'left',len([k for k in range(len(Q)) if str(k) not in D]))
