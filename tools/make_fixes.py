import json,os
Q=json.load(open('tools/eye_queue2.json',encoding='utf8'));D=json.load(open('tools/eye_decisions.json',encoding='utf8'))
F=[]
for k,v in D.items():
    if v in('v','skip') or v.startswith('check'):continue
    e=Q[int(k)];F.append(dict(page=e['page'],li=e['li'],wi=e['wi'],new=v,was=e['v']))
json.dump(F,open('tools/eye_fixes.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
print(len(F),'eye fixes')

import os
if os.path.exists('tools/miss_decisions.json'):
    M=json.load(open('tools/missing_words.json',encoding='utf8'));MD=json.load(open('tools/miss_decisions.json',encoding='utf8'))
    I=[dict(page=M[int(k)]['page'],li=M[int(k)]['li'],at=M[int(k)]['at'],text=M[int(k)]['text']) for k,v in MD.items() if v=='ins']
    json.dump(I,open('tools/ins_fixes.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(I),'insertions')
