"""python tools/decide.py eye 15='illumination),' 19='test).' ...  (value 'v' = keep vFlat). Stored in tools/eye_decisions.json / miss_decisions.json"""
import sys,json,os
kind=sys.argv[1];p=f'tools/{ {"eye":"eye","miss":"miss","num":"num"}[kind] }_decisions.json'
D=json.load(open(p,encoding='utf8')) if os.path.exists(p) else {}
for a in sys.argv[2:]:
    k,v=a.split('=',1);D[k]=v
json.dump(D,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(D),'decisions')
