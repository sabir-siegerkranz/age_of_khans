import re,sys
M=sys.argv[1]
def L(b): return {m[0]:tuple(map(int,m[1:])) for m in re.findall(r'^(\S+)\s+texts\s+(\d+)\s+small\s+(\d+)\s+pale\s+(\d+)',open(f'{M}/chitat-{b}.log').read(),re.M)}
a,b=L('bylo'),L('stalo'); c=[k for k in b if k in a]
print('common',len(c),'small',sum(a[k][1] for k in c),'->',sum(b[k][1] for k in c),'pale',sum(a[k][2] for k in c),'->',sum(b[k][2] for k in c),'texts',sum(a[k][0] for k in c),'->',sum(b[k][0] for k in c))
for k in sorted(c,key=lambda k:a[k][2]-b[k][2]):
    if a[k][1:]!=b[k][1:]: print(k,'texts',a[k][0],b[k][0],'small',a[k][1],b[k][1],'pale',a[k][2],b[k][2])
print('only new',{k:b[k] for k in b if k not in a}); print('only old',[k for k in a if k not in b])
