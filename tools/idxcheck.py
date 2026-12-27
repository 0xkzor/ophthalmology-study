import re,glob,json,collections
pages=collections.defaultdict(str)
for f in sorted(glob.glob('book/0[0-7]*/*.md',recursive=True)):
    cur=None
    for ln in open(f,encoding='utf-8'):
        m=re.match(r"\[p\. (\d+)\]",ln.strip())
        if m: cur=int(m.group(1)); continue
        if cur is not None: pages[cur]+=ln.lower()+' '
def norm(s): return re.sub(r'[^a-z0-9 ]','',s.lower())
entries=[];parent=['']*6
for f in sorted(glob.glob('book/08-book-index/index_*.md')):
    pg=None
    for ln in open(f,encoding='utf-8'):
        m=re.match(r"\[p\. (\d+)\]",ln.strip())
        if m: pg=int(m.group(1));continue
        m=re.match(r"^(\s*)- (.*)",ln.rstrip('\n'))
        if not m: continue
        lvl=len(m.group(1))//2;txt=m.group(2)
        mm=re.match(r"^(.*?)[ ,]*((?:\d+[a-z]?(?:-\d+)?[,;.]? ?)+)\.?$",txt)
        if mm: term,nums=mm.group(1),mm.group(2)
        else: term,nums=txt,''
        parent[lvl]=term
        entries.append(dict(file=f,pg=pg,lvl=lvl,term=term,parent=parent[:lvl],nums=re.findall(r"\d+",nums) if nums else [],raw=txt,raw_nums=nums))
bad=[];tot=0
for e in entries:
    for n in e['nums']:
        n=int(n);tot+=1
        words=[w for w in norm(e['term']).split() if len(w)>=4]
        if not words: words=[w for w in norm(' '.join(e['parent'])).split() if len(w)>=4]
        txt=norm(pages.get(n,'')+pages.get(n-1,'')[-0:0])
        pt=norm(pages.get(n,'')+pages.get(n-1,'')+pages.get(n+1,''))
        ok=any(w[:max(4,len(w)-2)] in pt for w in words) if words else True
        if not ok: bad.append((e['file'][-14:-3],e['pg'],e['raw'],n))
print(len(entries),tot,len(bad))
json.dump(bad,open('_build/idx_bad.json','w'))
for b in bad[:60]:print(b)
