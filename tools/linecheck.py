"""For each line the SECOND reader sees: are its words (as a run of 3) in the built text of that page? Lines that fail are candidates for lost / moved text. Noise from the second reader is high, so only lines whose words are mostly ordinary book words are reported."""
import re,glob,json,sys,collections;sys.path.insert(0,'tools')
from pagemap import printed
from pagetext import load
pages={}
for f in sorted(glob.glob('book/0[0-7]*/*.md')):
    s=open(f,encoding='utf-8').read();parts=re.split(r"\[p\. ([^\]]+)\]",s)
    for i in range(1,len(parts),2):pages[parts[i]]=pages.get(parts[i],'')+' '+parts[i+1]
voc=collections.Counter(json.load(open('tools/vocab_agree.json',encoding='utf-8')))
n=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
out=[]
for pdf in range(15,626):
    p=printed(pdf)
    if not p:continue
    txt=n(pages.get(str(p),'')+pages.get(str(p+1),'')+pages.get(str(p-1),''))
    H=load('vflat',pdf)['h']
    for ln in load('winocr',pdf)['lines']:
        ws=[w[0] for w in ln if re.search(r"[A-Za-z]{2,}",w[0])]
        if len(ws)<4 or ln[0][2]<0.1*H or ln[0][2]>0.955*H:continue
        known=sum(1 for w in ws if voc.get(re.sub(r"[^a-z\-']","",w.lower()),0)>=3)
        if known<0.8*len(ws):continue
        bad=0
        for i in range(0,len(ws)-2):
            tri=n(''.join(ws[i:i+3]))
            if len(tri)>=12 and tri not in txt:bad+=1
        if bad>=2:out.append((p,' '.join(ws)[:110],bad))
print(len(out))
json.dump(out,open('_build/linecheck.json','w',encoding='utf-8'),ensure_ascii=False)
import collections as C
c=C.Counter(o[0] for o in out)
print(c.most_common(15))
for o in out[:30]:print(o)
