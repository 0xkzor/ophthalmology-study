"""Index pages (PDF 630-659): three columns found from the empty gutters (not fixed x values), lines by y, sub-entry level by indent."""
import sys,re,json;sys.path.insert(0,'tools')
from pagetext import load
def gutters(words,W,H=4032):
    cov=[0]*(W+1)
    for t,x,y,w,h in words:
        if not (0.3*H<y<0.9*H):continue
        for i in range(int(max(0,x)),int(min(W,x+w))+1):cov[i]+=1
    def best(a,b):
        a,b=int(a*W),int(b*W);bs=(0,0);i=a
        while i<b:
            if cov[i]==0:
                j=i
                while j<b and cov[j]==0:j+=1
                if j-i>bs[1]-bs[0]:bs=(i,j)
                i=j
            else:i+=1
        return (bs[0]+bs[1])/2 if bs[1]>bs[0] else None
    return best(.22,.45),best(.55,.78)
def fix_markers(n,ws):
    """vFlat drops or misreads the italic f / t after a page number (306f -> 306, 4411 -> 441t). The Windows reader sees it: use it when it shows a clear f or t on the same number."""
    W=[w for l in load('winocr',n)['lines'] for w in l];out=[]
    for v in ws:
        m=re.fullmatch(r"(\d{1,3})(1?)([,.]?)",v[0])
        if m:
            cx=v[1]+v[3]/2;cy=v[2]+v[4]/2
            for w in W:
                if w[1]<=cx<=w[1]+w[3]+4 and w[2]-6<=cy<=w[2]+w[4]+6:
                    mm=re.fullmatch(r"(\d{1,3})([ft])([,.]?)",w[0])
                    if mm and mm.group(1)==m.group(1) and (m.group(2)=='' or True):
                        v=(mm.group(1)+mm.group(2)+(m.group(3) or mm.group(3)),)+tuple(v[1:]);break
                    mm=re.fullmatch(r"(\d{1,3})(1)([,.]?)",w[0])
                    if m.group(2)=='1' and mm: pass
        out.append(v)
    return out
def columns(n):
    j=load('vflat',n);W,H=j['w'],j['h']
    ws=[tuple(w[:5]) for w in j['words'] if w[0].strip()]
    ws=fix_markers(n,ws)
    ws=[w for w in ws if not (w[2]<0.114*H and (re.fullmatch(r'\d{1,3}',w[0]) or w[0]=='Index'))]
    note=[]
    cap=[w for w in ws if w[0]=='Page' and w[2]<0.3*H]
    if cap:
        cy=cap[0][2]+cap[0][4]/2;note=[w for w in ws if abs(w[2]+w[4]/2-cy)<14]
        ws=[w for w in ws if w not in note]
    ws=[w for w in ws if not (w[0]=='Index' and w[2]<0.3*H)]
    g1,g2=gutters(ws,W,H)
    g1=g1 or .335*W;g2=g2 or .66*W
    cols=[[],[],[]]
    for w in ws:
        cx=w[1]+w[3]/2;cols[0 if cx<g1 else (1 if cx<g2 else 2)].append(w)
    return cols,W,H,note
def lines_of(col):
    col=sorted(col,key=lambda w:(w[2]+w[4]/2))
    L=[]
    for w in col:
        cy=w[2]+w[4]/2
        for l in L:
            if abs(l['cy']-cy)<max(10,0.55*w[4]):
                l['w'].append(w);n=len(l['w']);l['cy']=(l['cy']*(n-1)+cy)/n;break
        else:L.append(dict(cy=cy,w=[w]))
    for l in L:l['w'].sort(key=lambda w:w[1])
    return sorted(L,key=lambda l:l['cy'])
def index_page_text(n,tidy=lambda s:s):
    cols,W,H,note=columns(n);out=[]
    if note:out.append(dict(t='*'+' '.join(w[0] for w in sorted(note,key=lambda w:w[1])).replace('by frefer to figure and refer to table','by f refer to figure and t refer to table')+'*',d=-1))
    for c in cols:
        if not c:continue
        L=lines_of(c)
        x0s=sorted(l['w'][0][1] for l in L if len(l['w'])>=2);base=x0s[max(0,len(x0s)//8)] if x0s else min(l['w'][0][1] for l in L)
        cur=None;shift=0;ref=base
        for l in L:
            t=tidy(' '.join(w[0] for w in l['w']).strip());t=re.sub(r'(\d[ft]?)\.$',r'\1',t)
            if not t:continue
            x=l['w'][0][1];d=x-ref
            if len(t)==1 and t.isalpha() and t.isupper():
                out.append(dict(t='## '+t,d=0));cur=None;continue
            if cur is not None and ((re.match(r'^[\d(]',t) and (d>30 or cur['t'].endswith(','))) or (d>60 and re.search(r'(\b(of|and|for|in|to|with|by|the)|[,-])$',cur['t']))):
                cur['t']+=' '+t;continue
            lv=0 if d<35 else (1 if d<85 else 2)
            if lv==0:shift=1 if (t[0].isalpha() and t[0].islower() and (len(t)<2 or not t[1].isupper())) else 0   # a lowercase line at the left edge continues the entry of the column before: it is a sub-entry
            if lv==0 and (t[0].isupper() or t[0].isdigit()):ref=0.5*ref+0.5*x
            lv=min(3,lv+shift)
            cur=dict(t=t,d=lv,x=x);out.append(cur)
    lines=[]
    for o in out:
        if o['d']==-1:lines.append(o['t']+'\n')
        elif o['t'].startswith('## '):lines.append('\n'+o['t']+'\n')
        else:lines.append('  '*o['d']+'- '+o['t'])
    return '\n'.join(lines)
if __name__=='__main__':
    print(index_page_text(int(sys.argv[1])))
