"""Run after build_book.py, before make_docs.py. (1) index: an italic t after a page number was read as 1 (4411 -> 441t). (2) exact replacements in tools/post_fixes.json: [{"file":"part of path","old":..,"new":..}] (old must occur exactly once)."""
import re,glob,json,os,sys
n=0
for f in glob.glob('book/08-book-index/index_*.md'):
    s=open(f,encoding='utf-8').read();o=s
    def r(m):
        return m.group(1)+('t' if int(m.group(2))<=656 else m.group(0)[len(m.group(1)):])
    s=re.sub(r"(?<![\d.])()(\d{3})1(?![\d])",lambda m:(m.group(2)+'t') if int(m.group(2))<=656 else m.group(0),s)
    if s!=o: n+=len(re.findall(r"(?<![\d.])\d{3}1(?!\d)",o));open(f,'w',encoding='utf-8',newline='').write(s)
print('index t fixes',n)
# scan watermark (a Telegram channel stamp on a few pages) is not book text
wm=0
for f in glob.glob('book/**/*.md',recursive=True):
    t=open(f,encoding='utf-8').read();o=t
    t=re.sub(r"\n[ ]*- (Join for|me @mbbsbookstreasury)[ ]*(?=\n)","",t)
    t=t.replace('Join for me @mbbsbookstreasury','')
    if t!=o:
        t=re.sub(r"\n{3,}","\n\n",t);t=re.sub(r"(?m)^ +$","",t);open(f,'w',encoding='utf-8',newline='').write(t);wm+=1
print('watermark removed in',wm,'files')
P='tools/post_fixes.json'
if os.path.exists(P):
    for fx in json.load(open(P,encoding='utf-8')):
        fs=[f for f in glob.glob('book/**/*.md',recursive=True) if fx['file'] in f.replace('\\','/')]
        done=False
        for f in fs:
            s=open(f,encoding='utf-8').read()
            if s.count(fx['old'])==1:
                open(f,'w',encoding='utf-8',newline='').write(s.replace(fx['old'],fx['new']));done=True;break
        if not done: print('NOT APPLIED',fx['file'],fx['old'][:50])
