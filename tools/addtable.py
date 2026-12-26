"""python tools/addtable.py ID PAGE X0 Y0 X1 Y1 "Caption text"   (markdown table on stdin) -> tables_src/T<ID>.md + tools/tables.json"""
import sys,json,os
a=sys.argv;tid,page=a[1],int(a[2]);bb=[int(x) for x in a[3:7]];cap=a[7]
md=sys.stdin.buffer.read().decode('utf8').strip('\n')
os.makedirs('tables_src',exist_ok=True)
open(f'tables_src/T{tid}.md','w',encoding='utf8',newline='\n').write(md+'\n')
p='tools/tables.json';T=json.load(open(p,encoding='utf8')) if os.path.exists(p) else {}
T[tid]=dict(page=page,bbox=bb,caption=cap);json.dump(T,open(p,'w',encoding='utf8'),indent=1,ensure_ascii=False)
print('saved',tid)
