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
eb=0
for f in glob.glob('book/0[0-7]*/*.md'):
    t=open(f,encoding='utf-8').read();o=t
    t=re.sub(r"\n\n- ?(?=\n\n)","",t)          # a bullet sign that got separated from its text: an empty bullet is noise
    if t!=o:eb+=len(re.findall(r"\n\n- ?(?=\n\n)",o));open(f,'w',encoding='utf-8',newline='').write(t)
print('empty bullets removed',eb)

for f in glob.glob('book/0[0-7]*/*.md'):
    t=open(f,encoding='utf-8').read();o=t
    t=re.sub(r"(?m)^(#{1,4}) ?\| ?",r"\1 ",t);t=re.sub(r"\bKPS\b","KPs",t);t=t.replace('(FIPTS)','(FIPTs)');t=t.replace('haemo-globinopathies','haemoglobinopathies').replace('ventrom-edial','ventromedial').replace('carcino-matous','carcinomatous').replace('Pharma-ceuticals','Pharmaceuticals').replace('Trime-thoprim','Trimethoprim').replace('valgan-ciclovir','valganciclovir').replace('epidid- ymo-orchitis','epididymo-orchitis');t=re.sub(r"(?m)^(#{1,4}) ?☐ ?",r"\1 ",t)   # the book prints KPs (keratic precipitates); the small s was read as S       # the dark heading bar was read as a vertical stroke
    if t!=o:open(f,'w',encoding='utf-8',newline='').write(t)
P='tools/post_fixes.json'
if os.path.exists(P):
    for fx in json.load(open(P,encoding='utf-8')):
        fs=[f for f in glob.glob('book/**/*.md',recursive=True) if fx['file'] in f.replace('\\','/')]
        done=False
        for f in fs:
            s=open(f,encoding='utf-8').read()
            if s.count(fx['old'])==1:
                open(f,'w',encoding='utf-8',newline='').write(s.replace(fx['old'],fx['new']));done=True;break
        if not done:   # the file may have been renamed by a rebuild: look everywhere for a unique match
            hits=[f for f in glob.glob('book/**/*.md',recursive=True) if open(f,encoding='utf-8').read().count(fx['old'])==1]
            if len(hits)==1:
                s2=open(hits[0],encoding='utf-8').read();open(hits[0],'w',encoding='utf-8',newline='').write(s2.replace(fx['old'],fx['new']));done=True
        if not done: print('NOT APPLIED',fx['file'],fx['old'][:50])
# a lone full stop that the scan program cut off a sentence or bullet (the words are in the line before)
for f in glob.glob('book/0[0-7]*/*.md'):
    t=open(f,encoding='utf-8').read();o=t
    t=re.sub(r"(?m)^(- )?\.[ ]*\n(\n|$)","",t)
    if t!=o:open(f,'w',encoding='utf-8',newline='').write(t)
