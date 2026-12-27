"""python tools/pg.py PRINTED_PAGE -> prints the built text of that page, writes two crops of its photo (_build... scratchpad crops pg_a.jpg, pg_b.jpg)"""
import re,glob,sys,cv2
sys.path.insert(0,'tools')
from pagemap import RUNS
n=int(sys.argv[1])
pdf=[n+o for a,b,o in RUNS if a<=n+o<=b][0]
txt=[];cur=None
for f in sorted(glob.glob('book/0[0-7]*/*.md')):
    s=open(f,encoding='utf-8').read()
    # split at page markers (own line or inline)
    parts=re.split(r"\[p\. (\w+)\]",s)
    # parts[0] before first marker; then marker,text,...
    for i in range(1,len(parts),2):
        if parts[i]==str(n): txt.append(parts[i+1])
print('\n'.join(t.strip() for t in txt))
im=cv2.imread(f'raw/jpg/{pdf:03d}.jpg');H,W=im.shape[:2]
O='C:/Users/ppriy/AppData/Local/Temp/claude/s/141855224592/scratchpad/book2/crops/'
a=im[250:2150,60:W];b=im[2000:H-150,60:W]
for nm,c in(('pg_a',a),('pg_b',b)):
    c=cv2.resize(c,None,fx=.47,fy=.47,interpolation=cv2.INTER_AREA);cv2.imwrite(O+nm+'.jpg',c,[cv2.IMWRITE_JPEG_QUALITY,90])
