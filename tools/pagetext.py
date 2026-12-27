"""Page reading: vFlat lines (reading order) + Windows OCR words, aligned token by token. Differences are listed for a look at the picture."""
import json,re,collections,difflib,os
def load(kind,n):return json.load(open(f'raw/{kind}/{n:03d}.json',encoding='utf8'))
_LOST=None
def _lost_for(n):
    global _LOST
    if _LOST is None:
        _LOST={}
        if os.path.exists('tools/lost_add.json'):
            for e in json.load(open('tools/lost_add.json',encoding='utf8')):_LOST.setdefault(e['pdf'],[]).append(e)
    return _LOST.get(n,[])
def vlines(n):
    """vFlat words -> printed lines [{t,x0,y0,x1,y1,words:[(text,x,y,w,h)]}], in vFlat order, split pieces of one line joined."""
    j=load('vflat',n);L=[]
    cur=None
    for w in j['words']:
        t,x,y,ww,h=w[:5];key=(w[5],w[6])
        if cur is not None and key==cur['key']:cur['w'].append((t,x,y,ww,h));continue
        # same printed line broken by the reader: same y, directly to the right of the previous piece
        if cur is not None and abs(y-cur['w'][-1][2])<28 and x>=cur['w'][-1][1]+cur['w'][-1][3]-30 and x-(cur['w'][-1][1]+cur['w'][-1][3])<90:
            cur['w'].append((t,x,y,ww,h));cur['key']=key;continue
        if cur:L.append(cur)
        cur={'key':key,'w':[(t,x,y,ww,h)]}
    if cur:L.append(cur)
    out=[]
    for c in L:
        ws=c['w'];out.append(dict(t=' '.join(a[0] for a in ws),x0=min(a[1] for a in ws),y0=min(a[2] for a in ws),x1=max(a[1]+a[3] for a in ws),y1=max(a[2]+a[4] for a in ws),words=ws))
    # whole lines the first reader dropped but the second reader has (checked on the photo): tools/lost_add.json. Appended at the END so no line number changes.
    for e in _lost_for(n):
        if e.get('replace'):   # the first reader has part of this line (its words stay out): drop them and use the corrected whole line
            bx,by,bw,bh=e['box']
            out=[c for c in out if not (abs((c['y0']+c['y1'])/2-(by+bh/2))<0.6*bh and c['x1']>bx-30 and c['x0']<bx+bw+30)]
        x,y,w,h=e['box'];toks=e['text'].split();tot=sum(len(t)+1 for t in toks);cx=x;ws=[]
        if e.get('bullet'):ws.append(('•',x-34,y,24,h))
        for t in toks:
            tw=w*(len(t)+1)/tot;ws.append((t,cx,y,tw*0.9,h));cx+=tw
        out.append(dict(t=' '.join(a[0] for a in ws),x0=min(a[1] for a in ws),y0=y,x1=x+w,y1=y+h,words=ws))
    return out
def wwords(n):
    j=load('winocr',n);return [w for l in j['lines'] for w in l]
NORM=re.compile(r"[^0-9a-z%µμ°±<>=+\-/.,]+")
def norm(t):
    t=t.lower().replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
    t=re.sub(r"^[^0-9a-zµμ<>+\-]+|[^0-9a-z%µμ°>)]+$",'',t.replace("'",""))
    return NORM.sub('',t)

def squash(t):return re.sub(r'[^0-9a-z]','',norm(t))
def compare(n):
    """Geometric comparison: for every vFlat line, the Windows words standing on the same place. Returns (diffs, winonly)."""
    V=vlines(n);W=wwords(n);used=set();diffs=[]
    for li,L in enumerate(V):
        cand=[(i,w) for i,w in enumerate(W) if L['y0']-10<=w[2]+w[4]/2<=L['y1']+10 and L['x0']-20<=w[1]+w[3]/2<=L['x1']+20]
        for i,_ in cand:used.add(i)
        cand.sort(key=lambda t:t[1][1])
        a=''.join(squash(w[0]) for w in L['words']);b=''.join(squash(w[0]) for _,w in cand)
        if a==b:continue
        # character level difference
        sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
        if sm.ratio()>0.98 and len(a)>40 or a==b:pass
        pos=0;starts=[]
        for wi,w in enumerate(L['words']):
            starts.append(pos);pos+=len(squash(w[0]))
        for op,i1,i2,j1,j2 in sm.get_opcodes():
            if op=='equal':continue
            # word index touched in vFlat line
            k=max(0,max(i for i,s in enumerate(starts) if s<=min(i1,max(len(a)-1,0)))) if a else 0
            diffs.append(dict(page=n,line=li,word=k,v=a[i1:i2],w=b[j1:j2],vword=L['words'][k][0] if L['words'] else '',box=L['words'][k][1:5] if L['words'] else L['x0']))
    wonly=[w for i,w in enumerate(W) if i not in used and len(squash(w[0]))>=2]
    return V,diffs,wonly

def components(n):
    """Word level, by position. Returns vflat lines (with per-word 'cmp' = index of component) and components [{v:[(li,wi)], w:[win words], box}]"""
    V=vlines(n);W=wwords(n)
    items=[]   # (x0,x1,yc,kind,ref)
    for li,L in enumerate(V):
        for wi,w in enumerate(L['words']):items.append((w[1],w[1]+w[3],w[2]+w[4]/2,'v',(li,wi)))
    for i,w in enumerate(W):items.append((w[1],w[1]+w[3],w[2]+w[4]/2,'w',i))
    # union-find over overlapping boxes on the same text row
    par=list(range(len(items)))
    def f(a):
        while par[a]!=a:par[a]=par[par[a]];a=par[a]
        return a
    items_s=sorted(range(len(items)),key=lambda k:items[k][2])
    for ai in range(len(items_s)):
        a=items[items_s[ai]]
        for bi in range(ai+1,len(items_s)):
            b=items[items_s[bi]]
            if b[2]-a[2]>40:break
            if abs(a[2]-b[2])>22:continue
            if a[3]==b[3]:continue
            ov=min(a[1],b[1])-max(a[0],b[0])
            if ov>0.35*min(a[1]-a[0],b[1]-b[0]):par[f(items_s[ai])]=f(items_s[bi])
    comp=collections.defaultdict(lambda:{'v':[],'w':[]})
    for k,it in enumerate(items):
        c=comp[f(k)]
        if it[3]=='v':c['v'].append(it[4])
        else:c['w'].append(W[it[4]])
    return V,W,list(comp.values())
