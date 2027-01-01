import json,sys
a,b=(json.load(open(f)) for f in sys.argv[1:3])
for k in a: print(k,len(a[k]),'->',len(b[k]),'GONE',sorted(set(a[k])-set(b[k])),'NEW',len(set(b[k])-set(a[k])))
