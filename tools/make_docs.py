import json,re,os,csv,collections,sys,glob;sys.path.insert(0,'tools')
from pagemap import printed
CH=json.load(open('tools/chapters.json',encoding='utf8'));F=json.load(open('tools/book_files.json',encoding='utf8'))
SEC={s[0]:s for s in CH['sections']}
SECDIR={'0':'00-front-matter','I':'01-anatomy-and-physiology-of-eye','II':'02-optics-and-refraction','III':'03-diseases-of-eye-and-ocular-adnexa','IV':'04-ocular-therapeutics','V':'05-systemic-and-community-ophthalmology','VI':'06-practical-ophthalmology','A':'07-annexure','X':'08-book-index'}
def pr(p):
    x=printed(p);return str(x) if x else f'(PDF {p})'
units=collections.OrderedDict()
for f in F:units.setdefault(f['unit'],[]).append(f)
rows=[]
for u,fs in units.items():
    a,b=fs[0]['pdf'];rows.append(dict(unit=u,num=fs[0]['num'],title=fs[0]['title'],sec=fs[0]['sec'],dir=fs[0]['dir'],pdf_first=a,pdf_last=b,pr_first=pr(a),pr_last=pr(b),files=len(fs)))
with open('chapters.csv','w',encoding='utf8',newline='') as f:
    w=csv.writer(f);w.writerow(['unit','chapter','title','section','folder','pdf_first','pdf_last','printed_first','printed_last','files'])
    for r in rows:w.writerow([r['unit'],r['num'] if r['num']<=28 else '',r['title'],r['sec'],'book/'+r['dir']+'/',r['pdf_first'],r['pdf_last'],r['pr_first'],r['pr_last'],r['files']])
# master index
L=['# index.md: what is in this repo','',"Source: *Comprehensive Ophthalmology* by AK Khurana, 10th edition (Jaypee Brothers), one phone-scanned PDF of 660 pages (SHA-256 in manifest.json).","Private study copy. Page numbers are PRINTED page numbers, as in the `[p. N]` markers in every file. The pictures of the real pages are in `pages/` (`pages/p146.jpg` = printed page 146).",'',
'How to find something:','1. Find the chapter below, then open `book/<folder>/index.md` for its files and headings.','2. Search the files for the word AND other names of it (`abbreviations.md`, and the book\'s own index in `book/08-book-index/`).','3. Tables are inside the chapter files, with a picture of each table in `images/`. Before using a dose, number or criterion, open the page picture in `pages/` and read it there.','',
'## Sections and chapters','','| Folder | Section | Chapters | Printed pages |','|---|---|---|---|']
for k,s in SEC.items():
    chs=[r for r in rows if r['sec']==k and r['num']<=28]
    if chs:L.append(f"| book/{SECDIR[k]}/ | Section {k}: {s[1]} | {chs[0]['num']}–{chs[-1]['num']} | {chs[0]['pr_first']}–{chs[-1]['pr_last']} |")
L+=['| book/00-front-matter/ | Front matter and CBME competency contents | – | (PDF pages 1–14) |','| book/07-annexure/ | Annexure: guidelines, theory paper pattern | – | 623–626 |','| book/08-book-index/ | The book\'s own subject index (PDF 630–659) and back cover | – | 627–656 |','','## All chapters','','| Chapter | Title | Folder | Printed pages |','|---|---|---|---|']
for r in rows:
    if r['num']<=28 and r['num']>0:L.append(f"| {r['num']} | {r['title']} | book/{r['dir']}/ | {r['pr_first']}–{r['pr_last']} |")
open('index.md','w',encoding='utf8',newline='\n').write('\n'.join(L)+'\n')
# section indexes
bydir=collections.OrderedDict()
for f in F:bydir.setdefault(f['dir'],[]).append(f)
for d,fs in bydir.items():
    L=[f'# {d}','','Pages are PRINTED page numbers (`[p. N]`).','']
    cur=None
    for f in fs:
        if f['unit']!=cur:
            cur=f['unit'];a,b=f['pdf'];L+=['',f"## {('Chapter '+str(f['num'])+': ') if f['num']<=28 else ''}{f['title']}",f"PDF pages {a}–{b}, printed pages {pr(a)}–{pr(b)}.",'','| File | Headings in the file | Printed pages |','|---|---|---|']
        pg=[p for p in f['pages']]
        rng=(pg[0]+'–'+pg[-1]) if pg else ''
        L.append(f"| {f['file']} | {'; '.join(f['heads'][:6])} | {rng} |")
    open(f'book/{d}/index.md','w',encoding='utf8',newline='\n').write('\n'.join(L)+'\n')
# manifest
M={'source':{'file':'parthiv study book 1.pdf','pdf_pages':660,'note':'phone scan (vFlat); every page is one JPEG with a hidden text layer'},'pages':{}}
import hashlib
for n in range(1,661):
    p=printed(n);M['pages'][str(n)]={'pdf_page':n,'printed':p,'picture':f"pages/p{p:03d}.jpg" if p else f'pages/pdf{n:03d}.jpg'}
for f in F:
    a,b=f['pdf']
    for n in range(a,b+1):M['pages'][str(n)].setdefault('files',[]).append(f"book/{f['dir']}/{f['file']}")
json.dump(M,open('manifest.json','w',encoding='utf8'),indent=0,ensure_ascii=False)
# abbreviations (auto collected)
txt='\n'.join(open(f,encoding='utf8').read() for f in glob.glob('book/0[1-7]*/ch*.md'))
pat=re.compile(r"((?:[A-Z][A-Za-z\-]+|of|the|and|in|for|with)(?: (?:[A-Za-z\-]+)){0,6}) \(([A-Z][A-Za-z]{1,7}s?)\)")
cnt=collections.Counter()
for m in pat.finditer(txt):
    ab=m[2];words=m[1].split();k=len(re.sub('[^A-Z]','',ab))
    cand=words[-max(k,1):] if k>1 else words[-1:]
    if len(ab)>=2 and ''.join(w[0].upper() for w in cand if w[0].isalpha())==re.sub('[^A-Z]','',ab.upper())[:len(cand)] or ab in('IOP','ROP'):
        cnt[(ab,' '.join(cand))]+=1
best={}
for (ab,lf),c in cnt.items():
    if ab not in best or c>best[ab][1]:best[ab]=(lf,c)
L=['# abbreviations.md','','Collected by program from the text ("long form (ABBR)"). Use them as extra search words. Not part of the book: check the book text before quoting.','','| Abbreviation | Long form as written in the book |','|---|---|']
for ab,(lf,c) in sorted(best.items()):L.append(f'| {ab} | {lf} |')
open('abbreviations.md','w',encoding='utf8',newline='\n').write('\n'.join(L)+'\n');print(len(best),'abbreviations')
