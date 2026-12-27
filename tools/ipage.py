import re,glob,sys
n=int(sys.argv[1]);out=[];cur=None
for f in sorted(glob.glob('book/08-book-index/index_*.md')):
    for ln in open(f,encoding='utf-8'):
        m=re.match(r"\[p\. (\d+)\]",ln.strip())
        if m:cur=int(m.group(1));continue
        if cur==n and ln.strip().startswith('-'):
            d=(len(ln)-len(ln.lstrip()))//2
            out.append(('.'*d)+ln.strip()[2:])
print('\n'.join(out))
