import json,sys,glob,collections
for name in sys.argv[1:]:
    L=[]
    for fn in sorted(glob.glob('/private/tmp/claude-501/s/700441686501/scratchpad/r75/'+name+'.*.out')):
        L+=[json.loads(l) for l in open(fn) if l.startswith('{')]
    n=len(L)
    if not n: continue
    s=sum(x['s'] for x in L)
    top=collections.Counter(x['top'] for x in L).most_common(3)
    print(f"{name:10} n={n} alive1758={sum(x.get('p10',0) for x in L)} alive1830={sum(not x['died'] for x in L)} seasons={s} realms10={sum(x['a10'] for x in L)/n:.1f} realms1830={sum(x['al'] for x in L)/n:.1f} quiet%={100*sum(x['q'] for x in L)/s:.1f} ch/10s={10*sum(x['c'] for x in L)/s:.2f} idle%={100*sum(x['idle'] for x in L)/max(1,sum(x['ps'] for x in L)):.1f} top={top} topn={sum(x['topn'] for x in L)/n:.1f} err={[x['why'] for x in L if x['why']][:1]}")
