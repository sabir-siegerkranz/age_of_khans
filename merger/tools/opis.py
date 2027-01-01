# python opis.py <git ref> <out.json>: what the game can do, read from the sources of a commit
import re,sys,json,subprocess as s
import os; V=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../../khanates-vypusk"); r=sys.argv[1]
g=lambda *a:s.run(['git','-C',V,*a],capture_output=True,text=True,errors='replace').stdout
fs=g('ls-tree','-r','--name-only',r,'src').split('\n'); js={f:g('show',f'{r}:{f}') for f in fs if f.endswith('.js')}; t='\n'.join(js.values())
u=lambda p:sorted(set(re.findall(p,t)))
o={'actions':u(r'\bA\.(\w+)\s*=(?!=)'),'functions':u(r'\bfunction\s+(\w+)\s*\('),'ids':u(r"\bid:\s*'([\w-]+)'"),'keys':u(r"\bkey\s*===?\s*'([^']+)'"),'letters':u(r"\badd\('([\w-]+)'"),'pictures':sorted(f for f in fs if re.search(r'\.(jpg|png|webp|svg)$',f)),'tests':g('ls-tree','-r','--name-only',r,'tools').split()}
json.dump(o,open(sys.argv[2],'w')); print({k:len(v) for k,v in o.items()})
