"""Люди открытой галереи Баку. Тела, позы и ткань те же, что в lyudi_baku.py, поэтому пересчёт не нужен: другие цвета, шапки, занятия. Знание: znaniya/baku.md, одежда [П]"""
import lyudi_baku as LB
from lyudi_baku import *
_s = LB.spec; papaq = lambda c, h=.95, fl=.10, **k: dict(k='papaq', h=h, c=c, fl=fl, n=20000, z=.33, **k); turb = lambda c, top, t=10, **k: dict(k='turban', c=c, top=top, t=t, **k)
DR = {   # хан в той же шапке с пером, что на его портрете: игрок узнаёт его по ней
 'khan': dict(coat='1d3560', robe='e6dec8', trim='c8a24e', sash='b9913c', fur=None, prop=None),
 'general': dict(hat=turb('c9b48a', '7a2b2e', 6, bulk=.75), coat='7a3a2a', robe='d8ccb0', trim='4a2018', sash='2c5068', gaz=0),                      # капитан: загорелый, широкий пояс, небольшая чалма
 'bazaar': dict(coat='c9b27e', polosa='8a3a26', robe='2d6a66', trim='6a2a1c', sash='e0d2a8'),
 'ulema': dict(hat=turb('f0eadb', '2f4a35', 12, bulk=1.3), coat='d9cfb4', robe='5a6a5c', trim='a89870', sash='6a7a5c'),
 'scribe': dict(coat='2c3038', robe='b6a67c', trim='5a5a58', sash='8a5a2c'),
 'bek': dict(coat='5a2030', trim='b98c3e', robe='c0a870'), 'heir': dict(coat='8fa6a0', robe='e8dcc0', sash='a8502a', trim='d8b45a'), 'poet': dict(coat='6a5a7a'),
 'petitioner': dict(hat=dict(k='skull', c='8a7a62', top='9a8a70', h=1.25, z=.36), coat='8d8a80', robe='b8ae98', trim='77746a', sash='6a5a44', bos=1, kinjal=0, dlina=.74),   # рыбак: серая рубаха, войлочная шапка, босой
 'guard1': dict(coat='2c4a58', robe='c0a070', sash='8a2e24'), 'guard2': dict(coat='2c4a58', robe='c0a070', sash='8a2e24')}
def spec(n): c = _s(n); c.update(DR.get(n, {})); return c
court.spec = LB.spec = spec; build = LB.build
