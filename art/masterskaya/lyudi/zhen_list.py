"""Женщины и сидящие из готового host.json, без Blender: python zhen_list.py host.json -> zhen_list.png (сверху близкая копия, ниже обычная и дальняя)"""
from list34 import *
Q=json.load(open(sys.argv[1]));Zh,Mn=Q['zhen'],Q['man'];hx=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],float);R_=Q['roli']
def zh(role,lv,f=3,go=0,horse=0):
    r=R_[role];L=Zh if lv==0 else Zh['lod'][lv-1];V,F,W,p,c=model(L,20);N=Zh['names'];v=r['vid'];clip=r['go'] if go else r['clip'];show={'telo'}|({'chadra'} if v==1 else {'arx','plat','kant',('yubver' if v==2 else 'yubsid' if clip in('weave','sit','edge') else 'yubka')})|({'ditya'} if v==2 else set())|(set() if clip in('weave','sit','edge') else {'obuvv'} if v==2 else {'obuv'})|(set() if v==1 or clip in('weave','sit','edge') else {'baska','tesma'})|({1:{'podnos'},2:{'kuvshin'}}.get(r.get('veshch'),set()))
    k=np.isin(p[F[:,0]],[N.index(x) for x in show if x in N]);c=c.copy()
    for names_,key in((('arx','baska'),'arx'),(('yubka','yubsid','yubver'),'yubka'),(('plat','chadra'),'plat')):
        if key in r:q=np.isin(p,[N.index(x) for x in names_ if x in N]);c[q]=c[q]/255*hx(r[key])
    A=anim(Mn,clip,f);return [(posed(V,W,A),F[k],np.clip(c*1.15,0,255))]+([horse_('hw',f)] if horse else [])
def muj(role,lv,f=3,go=0):
    r=R_[role];L=Mn if lv==0 else Mn['lod'][lv-1];V,F,W,p,c=model(L,20);N=Mn['names'];clip=r['go'] if go else r['clip'];things=N[N.index('v_kryuk'):];sit=clip in('sit','edge')
    hide=set(drop)|set(things)|{'gazyr','burka','polas'}|({'pola'} if sit else set());hide-={'lapc' if clip=='sit' else 'lape' if clip=='edge' else ''}
    if r.get('item'):hide-={things[r['item']-1]}
    k=~np.isin(p[F[:,0]],[N.index(x) for x in hide if x in N]);c=c.copy();q=np.isin(p,[N.index(x) for x in('coat','pola','lapc','lape')]);c[q]=hx(r['coatc'])
    return [(posed(V,W,anim(Mn,clip,f)),F[k],c)]
if __name__=='__main__':
    W1=[('zh_plat',0),('zh_podnos',0),('zh_kuvshin',1),('zh_chadra',0),('zh_chadra',1),('tkachiha',0),('devochka',0)];M1=['chay','kray','motyga','nosilshik','vodonos','kuznec'];rows=[]
    rows.append(np.concatenate([rast(zh(n,0,3,g),240,400,19,120,330,-28) for n,g in W1],1));rows.append(np.concatenate([rast(zh(n,0,3,g),240,400,19,120,330,152) for n,g in W1],1))
    rows.append(np.concatenate([rast(zh(n,0,f,1),240,400,19,120,330,a) for n,f,a in(('zh_plat',9,152),('zh_plat',15,90),('zh_chadra',21,152),('zh_chadra',9,90))]+[rast(zh('kochevnica',0,4,1,1),360,400,15,180,360,a) for a in(-50,140)],1))
    rows.append(np.concatenate([rast(zh(n,0,3),420,400,70,210,z,-22) for n,z in(('zh_plat',1230),('zh_chadra',1230),('tkachiha',810),('zh_kuvshin',1230))],1))
    Image.fromarray(np.concatenate(rows).clip(0,255).astype('uint8')).save(H+'zhen_list.png')
