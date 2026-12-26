"""Decide, for every place where the two readers differ, who is right. Output: tools/auto_fixes.json (applied), tools/eye_queue.json (to look at in the picture), tools/vempty.json (text only Windows saw).
Rule order: same letters -> fine; Windows read nothing -> keep vFlat; look-alike l/1/I/O/0 -> keep vFlat; word known to the book (read the same by both readers elsewhere)
beats an unknown one; everything else -> eye queue."""
import sys,json,collections;sys.path.insert(0,'tools')
from pagetext import *
def run():
    agree=collections.Counter();allc=[]
    for n in range(1,661):
        V,W,C=components(n);allc.append((n,V,W,C))
        for c in C:
            vt=''.join(squash(V[a]['words'][b][0]) for a,b in c['v']);wt=''.join(squash(w[0]) for w in c['w'])
            if vt==wt and vt:
                for a,b in c['v']:agree[norm(V[a]['words'][b][0])]+=1
    json.dump(agree,open('tools/vocab_agree.json','w',encoding='utf8'),ensure_ascii=False)
    fixes=[];eye=[];vempty=[];stats=collections.Counter()
    conf=str.maketrans('lIiO|oS','1111005')
    for n,V,W,C in allc:
        for c in C:
            vw=[V[a]['words'][b] for a,b in c['v']];ww=sorted(c['w'],key=lambda w:w[1])
            vt=''.join(squash(w[0]) for w in vw);wt=''.join(squash(w[0]) for w in ww)
            if vt==wt:stats['equal']+=1;continue
            if not ww:stats['win empty']+=1;continue
            if not vw:
                if len(wt)>=3 and agree.get(norm(''.join(w[0] for w in ww)),0)>=2:vempty.append(dict(page=n,w=[w[0] for w in ww],box=[ww[0][1],ww[0][2],ww[-1][1]+ww[-1][3]-ww[0][1],ww[0][4]]))
                stats['vflat empty']+=1;continue
            vtxt=' '.join(w[0] for w in vw);wtxt=' '.join(w[0] for w in ww)
            box=[min(w[1] for w in vw),min(w[2] for w in vw),max(w[1]+w[3] for w in vw)-min(w[1] for w in vw),max(w[2]+w[4] for w in vw)-min(w[2] for w in vw)]
            if vt.translate(conf)==wt.translate(conf):stats['lookalike keep v']+=1;continue
            ref=dict(page=n,li=c['v'][0][0],wi=[b for a,b in c['v']],v=vtxt,w=wtxt,box=box)
            if '�' in vtxt:
                m=re.fullmatch(r'(\d[\d.,]*)�(\W*)',vtxt)
                if m:fixes.append(dict(ref,new=m[1]+'°'+m[2],how='degree'));stats['degree']+=1;continue
                if vtxt.startswith('�') and len(vw)==1 and len(c['v'])==1 and c['v'][0][1]==0:stats['bullet']+=1;continue
                eye.append(dict(ref,why='odd char'));stats['eye odd']+=1;continue
            fv=agree.get(norm(vtxt),0) if len(vw)==1 else 0
            fw=agree.get(norm(wtxt),0) if len(ww)==1 else 0
            if len(vw)==1 and fv>=2 and fw*3<fv:stats['known v']+=1;continue
            if len(vw)==1 and len(ww)==1 and fw>=3 and fv==0:fixes.append(dict(ref,new=ww[0][0],how='known w'));stats['known w']+=1;continue
            eye.append(dict(ref,why='unsure'));stats['eye']+=1
    json.dump(fixes,open('tools/auto_fixes.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
    json.dump(eye,open('tools/eye_queue.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
    json.dump(vempty,open('tools/vempty.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
    print(dict(stats),'vocab',len(agree))
if __name__=='__main__':run()
