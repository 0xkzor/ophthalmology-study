"""Words the first reader saw on a page but that are not in the built text of that page (and the other way round). Page furniture (running header, page number) is ignored."""
import re,glob,json,sys,collections;sys.path.insert(0,'tools')
from pagemap import printed
from pagetext import load
pages={}
for f in sorted(glob.glob('book/0[0-7]*/*.md')):
    s=open(f,encoding='utf-8').read();parts=re.split(r"\[p\. ([^\]]+)\]",s)
    for i in range(1,len(parts),2):pages[parts[i]]=pages.get(parts[i],'')+' '+parts[i+1]
tok=lambda s:[w for w in re.findall(r"[a-z0-9]{3,}",s.lower())]
res=[]
for pdf in range(15,626):
    p=printed(pdf)
    if not p:continue
    j=load('vflat',pdf);H=j['h']
    vw=collections.Counter(tok(' '.join(w[0] for w in j['words'] if w[2]>0.1*H and w[2]<0.955*H)))
    bw=collections.Counter(tok(pages.get(str(p),'')+' '+pages.get(str(p+1),'')+' '+pages.get(str(p-1),'')))
    miss=vw-bw
    res.append((sum(miss.values()),p,list(miss.items())[:12]))
res.sort(reverse=True)
tot=sum(r[0] for r in res)
print('total words missing from their page:',tot,'in',sum(1 for r in res if r[0]>0),'pages')
for r in res[:25]:print(r[1],r[0],r[2])
