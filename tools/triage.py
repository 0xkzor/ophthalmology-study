"""Second sorting of the doubtful places. vFlat is the base. Writes tools/auto_fixes.json (degree signs, missing words), tools/eye_queue2.json (look at the picture)."""
import sys,json,re,collections;sys.path.insert(0,'tools')
from pagetext import *
E=json.load(open('tools/eye_queue.json',encoding='utf8'))+json.load(open('tools/auto_fixes.bad.json',encoding='utf8'))
VE=json.load(open('tools/vempty.json',encoding='utf8'))
agree=collections.Counter(json.load(open('tools/vocab_agree.json',encoding='utf8')))
LOOK=str.maketrans({'°':'0','²':'2','³':'3','μ':'p','µ':'p','g':'p','u':'p','f':'1','t':'1','/':'1','l':'1','I':'1','i':'1','|':'1','O':'0','o':'0','S':'5','s':'5','B':'8','Z':'2','z':'2','q':'9','Ø':'0','.':'',',':'','-':'','–':'','−':''})
def bag(s):return sorted(re.findall(r'[A-Za-z0-9]+',s.lower()))
fixes=[];eye=[];stats=collections.Counter()
for e in E:
    if 630<=e['page']<=659:stats['index page: skipped (sampled later)']+=1;continue
    v,w=e['v'],e['w']
    if '�' in v:
        m=re.fullmatch(r'(.*\d)�(\W*)',v)
        if m:fixes.append(dict(page=e['page'],li=e['li'],wi=e['wi'],new=m[1]+'°'+m[2],v=v,how='degree'));stats['degree']+=1;continue
    if re.sub(r'\W','',v.lower())==re.sub(r'\W','',w.lower()):stats['same letters']+=1;continue
    if bag(v)==bag(w):stats['same words, other order']+=1;continue
    if v.translate(LOOK).lower()==w.translate(LOOK).lower():stats['look-alike marks']+=1;continue
    # win only broke words apart or glued them
    if re.sub(r'\W','',v.lower()).replace(' ','')==re.sub(r'\W','',w.lower()):stats['same']+=1;continue
    toks=re.findall(r"[A-Za-z][A-Za-z'’\-]+",v)
    if toks and all(agree.get(norm(t),0)>=2 for t in toks) and not re.search(r'\d',v):stats['v words all known']+=1;continue
    if len(w)<=1 or not re.search(r'[A-Za-z0-9]{2}',w):stats['win unreadable']+=1;continue
    if len(v.strip())==0:continue
    eye.append(e);stats['eye']+=1
# missing words (Windows saw a word where vFlat has none)
ins=[];vk=0
for x in VE:
    n=x['page']
    if 630<=n<=659:continue
    w=' '.join(x['w']);t=re.sub(r'[^A-Za-z]','',w)
    if len(t)<2 or agree.get(norm(w),0)<5:continue
    bx,by,bw,bh=x['box'];cx=bx+bw/2;cy=by+bh/2
    V=vlines(n);best=None
    for li,L in enumerate(V):
        if L['y0']-6<=cy<=L['y1']+6 and L['x0']-60<=cx<=L['x1']+60:
            best=li;break
    if best is None:continue
    ws=V[best]['words'];at=sum(1 for a in ws if a[1]+a[3]/2<cx)
    ins.append(dict(page=n,li=best,at=at,text=w,box=x['box'],ctx=' '.join(a[0] for a in ws)[:80]))
print(dict(stats),'missing-word candidates',len(ins))
json.dump(fixes,open('tools/auto_fixes.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
json.dump(eye,open('tools/eye_queue2.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
json.dump(ins,open('tools/missing_words.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
