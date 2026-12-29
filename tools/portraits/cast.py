# Who is drawn: the rulers of 1748, the scripted successors and named characters, and the pool.
# Each entry -> people.spec(). Likeness cues are from SOURCES.md.
from people import spec, rng_of, mix, BLACK, DBROWN, BROWN, LBROWN, RED, FAIR

FCOL = {'kar': 'd1495b', 'gan': 'e08a2b', 'shk': '5fa84e', 'shr': '3f7fbf', 'qub': '9461c2', 'bak': 'd9b93f', 'der': '4aa8a8', 'jav': 'a5855a', 'tal': '2f9470', 'nax': 'c9709f', 'eri': '7c72d6', 'ili': 'a9b74e', 'jar': '6f953c',
        'tab': 'd4643f', 'urm': 'b83d72', 'khy': '6494dc', 'mak': '93b8dd', 'qdg': '9b653d', 'ard': '40b594', 'sar': 'cfa660', 'mar': '82a563', 'zan': 'ad63a5', 'gil': '3fa353', 'geo': 'e6d3a3', 'ime': 'cfa9dc', 'min': 'a3cfb5',
        'abk': '82b88e', 'sha': '5f74b8', 'ava': '8f5353', 'gaz': 'b58f3d', 'kai': '528f8f', 'kab': 'b8a870', 'che': '70945f', 'cir': '94a87f', 'nog': 'c7b785', 'kal': 'e5bd4e', 'adl': 'a85333', 'znd': '52a3c4', 'qaj': '7a3fa6',
        'afs': '84849f', 'rus': '3d6e49', 'ott': 'a53f3f'}
acc = lambda f, t=.55: mix(FCOL[f], '1a1210', t)   # the faction colour, deepened, for the robe


def papaq(h=1.3, c='17120f', **k): return dict(_replace=True, k='papaq', h=h, c=c, fl=k.pop('fl', .08), z=.44, **k)
def turban(c='e4dcc8', top='6d1f1f', t=9, bulk=1.1, **k): return dict(_replace=True, k='turban', c=c, top=top, t=t, bulk=bulk, **k)
def kulah(c='7a2b2e', top='161210', **k): return dict(_replace=True, k='kulah', c=c, top=top, t=k.pop('t', 5), **k)
def shaggy(c='2a221c', h=1., **k): return dict(_replace=True, k='shaggy', c=c, h=h, z=.62, **k)
def furcap(c='2a1c14', top='7a1c24', h=.6, **k): return dict(_replace=True, k='furhat', c=c, top=top, h=h, z=.47, **k)
JQ = dict(z=.5)
full = lambda ln=.5, **k: dict(len=ln, side=k.pop('side', .18), mo=k.pop('mo', .3), curl=.02, **k)
mous = lambda mo=.34, **k: dict(len=0, side=0, mo=mo, stubble=k.pop('stubble', .45), **k)

# id, faction, name, people, face, apparent age, expression, extra
RULERS = [
    ('r_kar', 'kar', 'Panah Ali Khan Javanshir', 'az', 4, 55, 'firm', dict(weight=.45, muscle=.7, hat=papaq(1.45, jiqqa=JQ), hair=dict(full(.55), c=BLACK, grey=.35), dress=dict(coat='4a1a24', robe='2f4a35', brocade=('2a4a34', 'c9a24a', '7a1c24'), fur='2a1c14'))),
    ('r_gan', 'gan', 'Shahverdi Khan Ziyadoghlu', 'az', 5, 48, 'firm', dict(weight=.7, hat=papaq(1.3), hair=dict(full(.4), grey=.3), dress=dict(coat='1c1917', robe='8a2a1e', fur=None, brocade=None))),
    ('r_shk', 'shk', 'Haji Chalabi Khan', 'az', 2, 45, 'fierce', dict(weight=.68, muscle=.7, skin='c8a080', eye='brown', hat=turban('e0d6bc', '5a1a1e', 10, 1.25), hair=dict(full(.28, side=.14), c=BROWN, grey=.08), dress=dict(coat='24406a', robe='2a5a3a', trim='c9a24a', shirt='c8a84a', fur=None, brocade=None))),
    ('r_shr', 'shr', 'Haji Muhammad Ali Khan', 'az', 1, 43, 'sly', dict(weight=.3, hat=turban('e8e2d4', 'e0d8c8', 9, 1.0), hair=dict(full(.5), grey=.1), dress=dict(coat='c8bca0', robe='3a5a7a', fur=None, brocade=None))),
    ('r_qub', 'qub', 'Huseyn Ali Khan', 'az', 4, 52, 'proud', dict(weight=.62, base='r_qub_2', vary=.18, hat=papaq(1.25, c='1a1512', jiqqa=dict(z=.55, plume='e8e2d2')), hair=dict(full(.45), c=BLACK, grey=.45), dress=dict(coat='4a2a6a', robe='8a6a30', brocade=('96702c', '60201e', '1e4854'), fur='1a1512'))),
    ('r_bak', 'bak', 'Mirza Muhammad Khan', 'az', 2, 21, 'merry', dict(weight=.3, hat=kulah('b89a5a', '1e2a3a', h=.9, jiqqa=JQ), hair=dict(len=.16, side=.07, mo=.18, mothick=.6, c=BLACK, curl=.01), eye='brownlight', dress=dict(coat='24406a', robe='8a7a30', fur='3a2a1e'))),
    ('r_der', 'der', 'Muhammad Huseyn Khan', 'az', 6, 38, 'firm', dict(weight=.5, hat=papaq(1.35, jiqqa=JQ), hair=dict(full(.55), c=BLACK), dress=dict(coat='1c3a3a', robe='7a5a3a'))),
    ('r_jav', 'jav', 'Tala Hasan Khan', 'az', 3, 36, 'firm', dict(weight=.65, skin='a87a5c', hat=shaggy('1c1815', .9), hair=dict(len=.16, side=.08, mo=.38, mothick=1.2, dens=.8, c=BLACK), dress=dict(_replace=True, k='burka', coat='3a3028', robe='5a4a34', shirt='c8bca0'))),
    ('r_tal', 'tal', 'Jamaladdin "Qara" Khan', 'az', 1, 40, 'sly', dict(weight=.35, skin='8a6248', hat=turban('1e4a30', '161210', 9, 1.1), hair=dict(full(.6), c=BLACK), dress=dict(coat='16301f', robe='3a5a3a', fur=None, brocade=None))),
    ('r_nax', 'nax', 'Heydar Qoli Khan Kangarli', 'az', 5, 43, 'proud', dict(weight=.6, muscle=.8, hat=papaq(1.4, jiqqa=JQ), hair=dict(full(.35), mo=.42, moup=.2, c=BLACK), dress=dict(coat='1c1917', robe='8a1e22', fur='2a1c14', brocade=None))),
    ('r_eri', 'eri', 'Mir Mehdi Khan Qasimli', 'az', 4, 48, 'proud', dict(weight=.4, hat=kulah('c8b890', '5a1a1e', t=6, h=1., bulk=1.1, jiqqa=JQ), hair=dict(full(1.05), c=BLACK, grey=.15), dress=dict(coat='1e1a2a', robe='4a3a7a', trim='c9a24a', fur=None))),
    ('r_ili', 'ili', 'Ali Sultan of Ilisu', 'dg', 5, 46, 'sly', dict(weight=.25, eye='grey', hat=shaggy('c9c2b2', 1.15, shag=1.2), hair=dict(len=.3, side=.1, mo=.28, kind='full', c=DBROWN, grey=.1), dress=dict(coat='8a8070', robe='3a3a44', gazyr='c8c8c0'))),
    ('r_jar', 'jar', 'Elder Ali of Jar', 'dg', 1, 66, 'fierce', dict(weight=.2, hat=shaggy('8a8074', 1.05), hair=dict(full(1.1, side=.24), c=DBROWN, grey=.9), dress=dict(_replace=True, k='burka', coat='1d1a18', robe='2c2824', shirt='b8ae98'), scar=dict(side=-1))),
    ('r_tab', 'tab', 'Amir Aslan Khan Afshar', 'az', 5, 53, 'proud', dict(weight=.75, muscle=.9, hat=dict(_replace=True, k='helmet', z=.42), hair=dict(full(.5), mo=.4, c=BLACK, grey=.25), dress=dict(k='mail', robe='a8401e', coat='6e6e6a', fur=None, brocade=None))),
    ('r_urm', 'urm', 'Fath-Ali Khan Afshar', 'az', 6, 38, 'fierce', dict(weight=.62, muscle=.8, eye='brown', hat=furcap('2a1c14', 'a01e22', 1.5, jiqqa=dict(z=.55, gem='8a1220', plume=None)), hair=dict(full(.26, side=.14), c=BLACK), dress=dict(coat='1c2a4a', robe='a02a22', trim='c9a24a', fur=None, brocade=None))),
    ('r_khy', 'khy', 'Shahbaz Khan Dunbuli', 'ku', 3, 48, 'firm', dict(weight=.3, hat=turban('8a2a2a', '1c1917', 11, 1.5, hh=1.1, jiqqa=JQ), hair=dict(full(.6), c=BLACK, grey=.2), dress=dict(coat='3a2a22', robe='7a8aa0', fur='5a3a22'))),
    ('r_mak', 'mak', 'Ahmad Sultan Bayat', 'az', 3, 50, 'firm', dict(weight=.6, hat=papaq(1.0, c='3b2415', fl=.12), hair=dict(full(.4), dens=.9, c=DBROWN, grey=.55), dress=dict(coat='2a2622', robe='5a6a8a', fur=None, brocade=None))),
    ('r_qdg', 'qdg', 'Kazim Khan Qaradaghi', 'az', 1, 46, 'sly', dict(weight=.65, muscle=.7, hat=papaq(1.2, c='1a1512', taper=.2), hair=dict(full(.5), mo=.4, c=BLACK, grey=.1), dress=dict(coat='4a3420', robe='6a4a2a', fur='2a1c14', brocade=None))),
    ('r_ard', 'ard', 'Nazar Ali Khan Shahsevan', 'az', 2, 33, 'proud', dict(weight=.45, skin='c89a78', eye='brown', hat=papaq(1.75, fl=.02), hair=dict(len=.2, side=.1, mo=.46, moup=.15, mothick=1.1, c=BLACK, curl=.012), dress=dict(coat='1a1c22', robe='1e5a4a', v=.14, vz=5.9, fur=None, brocade=None, buttons='c9a24a'))),
    ('r_sar', 'sar', 'Ali Khan Shaqaqi', 'ku', 2, 40, 'merry', dict(weight=.9, hat=turban('c8a850', '6d1f1f', 10, 1.4, hh=1.1), hair=dict(len=.2, side=.1, mo=.44, mothick=1.3, c=BLACK), dress=dict(coat='5a2a1e', robe='a08040', fur='3a2a1e'))),
    ('r_mar', 'mar', 'Ali Qoli Khan Muqaddam', 'az', 4, 42, 'firm', dict(weight=.5, hat=turban('d8ccb2', '2a4a34', 9, 1.15, jiqqa=JQ), hair=dict(full(.95), c=BLACK), dress=dict(coat='2a4a2a', robe='8a7a3a', brocade=('2a4a34', 'c9a24a', '7a1c24'), fur='c9b594'))),
    ('r_zan', 'zan', 'Zulfaqar Khan Afshar', 'ir', 5, 50, 'fierce', dict(weight=.25, hat=kulah('6a3a6a', '161210', h=.95), hair=dict(full(.5), c=BLACK, grey=.4), dress=dict(coat='3a1e3a', robe='7a4a6a', fur=None))),
    ('r_gil', 'gil', 'Hajji Jamal Fumani', 'ir', 3, 53, 'merry', dict(weight=.88, hat=turban('e8e2d4', 'e0d8c8', 9, 1.1), hair=dict(full(.45), c=DBROWN, grey=.5), dress=dict(coat='2a4a2a', robe='6a8a3a', fur=None, brocade=('2a4a34', 'c9a24a', '7a1c24')))),
    ('r_geo', 'geo', 'King Teimuraz II', 'ge', 2, 58, 'firm', dict(weight=.82, hat=turban('e8e2d4', 'a0281e', 10, 1.3, jiqqa=dict(z=.5, gem='8a1220', plume=None)), hair=dict(full(.5, side=.22), c=DBROWN, grey=.3, head='temples'), dress=dict(coat='a8842e', robe='a8842e', brocade=('b08a30', '7a2a1a', 'f0e0a0'), buttons='d8b050', fur=None, gazyr=None, v=.12, vz=5.9, trim='d8b050'))),
    ('r_ime', 'ime', 'King Alexander V', 'ge', 1, 46, 'proud', dict(weight=.45, base='r_ime_2', vary=.18, hat=dict(_replace=True, k='crown', top='5a1a4a', z=.44), hair=dict(len=.14, side=.08, mo=.44, moup=.5, mothick=1.2, c=BLACK, grey=.2, head='mid'), dress=dict(coat='2a5a3a', robe='7a1c24', trim='c9a24a', gazyr='c8c8c0'))),
    ('r_min', 'min', 'Otia Dadiani', 'ge', 4, 48, 'sly', dict(weight=.4, hat=dict(_replace=True, k='skull', top='1e3a2a', band='b98c3e', z=.46), hair=dict(len=.18, side=.1, mo=.42, c=BLACK, grey=.2, head='long'), dress=dict(coat='8a1c24', robe='d8cdb5', fur='3a2a1e', gazyr='b98c3e'))),
    ('r_abk', 'abk', 'Manuchar Shervashidze', 'ge', 5, 43, 'firm', dict(weight=.22, hat=furcap('1a1512', '1c1917', .45), hair=dict(len=.15, side=.08, mo=.36, c=DBROWN, head='short'), dress=dict(coat='1e2420', robe='3a3a34', trim='c8c8c0', gazyr='c8c8c0', fur=None))),
    ('r_sha', 'sha', 'Khasbulat Shamkhal', 'dg', 3, 48, 'proud', dict(weight=.75, hat=dict(_replace=True, k='papaq', h=1.35, c='2a1c14', fl=.14, z=.46, jiqqa=JQ), hair=dict(full(.55), c=BLACK, grey=.2), dress=dict(k='kaftan', coat='2a3a6a', robe='8a6a30', brocade=('1e3a5a', 'c9a24a', 'e8d8a0'), fur='5a3a22', trim='c9a24a', gazyr=None))),
    ('r_ava', 'ava', 'Muhammad Nutsal', 'dg', 1, 36, 'fierce', dict(weight=.3, muscle=.8, hat=shaggy('1c1815', 1.05), hair=dict(len=.42, side=.12, mo=.3, c=BLACK, curl=.012), dress=dict(_replace=True, k='kaftan', coat='c0b8a0', robe='5a2a22', shirt='d8ccb2', v=.16, vz=5.8, trim='8a8a86', gazyr='c8c8c0'))),
    ('r_gaz', 'gaz', 'Muhammad Khan of Kumukh', 'dg', 2, 50, 'sly', dict(weight=.55, hat=dict(_replace=True, k='papaq', h=.85, c='3b2415', fl=.14, z=.48), hair=dict(len=.24, side=.12, mo=.28, c=RED, grey=.3), dress=dict(_replace=True, k='kaftan', coat='5a3820', robe='6a4a8a', shirt='d8ccb2', v=.2, vz=5.7, trim='b98c3e', fur='5a3a22'))),
    ('r_kai', 'kai', 'Ahmad Khan Utsmi', 'dg', 4, 68, 'pious', dict(weight=.35, hat=dict(_replace=True, k='papaq', h=1.0, c='8a8078', fl=.1, z=.48), hair=dict(full(.8), c=DBROWN, grey=1.), dress=dict(_replace=True, k='kaftan', coat='1e2a2a', robe='3a4a4a', shirt='d8ccb2', v=.18, vz=5.8, trim='c8c8c0', gazyr='c8c8c0'))),
    ('r_kab', 'kab', 'Batoko Bekmurzin', 'nc', 2, 53, 'firm', dict(weight=.3, hat=furcap('1a1512', '8a7a40', .45), hair=dict(len=.18, side=.09, mo=.34, c=DBROWN, grey=.5), dress=dict(_replace=True, k='mail', coat='6e6e6a', robe='8a7a50', shirt='d8ccb2', v=.16, vz=5.8, trim='c8c8c0'))),
    ('r_che', 'che', 'Aidemir Turlov', 'nc', 4, 48, 'fierce', dict(weight=.28, hat=shaggy('4a3a2a', .95), hair=dict(len=.22, side=.1, mo=.3, c=BROWN, grey=.3), dress=dict(_replace=True, k='burka', coat='1d1a18', robe='3a4a34', shirt='c8bca0'))),
    ('r_cir', 'cir', 'Aslan-Giray of Temirgoy', 'nc', 1, 43, 'proud', dict(weight=.25, hat=furcap('2a1c14', 'c8c0a8', .5), hair=dict(kind='chin', len=.22, side=.05, mo=.36, moup=.2, c=BROWN, stubble=.3), dress=dict(coat='a8a294', robe='1c1917', trim='c8c8c0', gazyr='c8c8c0', fur=None))),
    ('r_nog', 'nog', 'Kasay Murza', 'st', 1, 48, 'sly', dict(weight=.6, hat=furcap('7a4a24', '8a6a30', 1.4), hair=dict(kind='chin', len=.35, side=.04, mo=.34, mothick=.5, dens=.25, c=BLACK, grey=.2), dress=dict(coat='5a3820', robe='8a3a2a', lap=.25, fur='7a4a24'))),
    ('r_kal', 'kal', 'Donduk-Dashi Khan', 'st', 3, 58, 'firm', dict(weight=.88, hat=dict(_replace=True, k='kalmyk', c='1a1512', top='b3202a', h=1.1, z=.46), hair=dict(len=0, side=0, mo=.4, mothick=.45, dens=.2, c=BLACK, grey=.4, stubble=.1), dress=dict(coat='c8a030', robe='c8a030', lap=.28, v=.1, fur='1a1512', brocade=('c8a030', '8a2a1e', '2a4a34')))),
    ('r_adl', 'adl', 'Hasan Ali Khan Ardalan', 'ku', 1, 43, 'proud', dict(weight=.45, hat=turban('2a3a6a', '6d1f1f', 11, 1.5, hh=1.1, jiqqa=JQ), hair=dict(full(.6), c=BLACK), dress=dict(coat='5a2a1e', robe='a85a33', fur='2a1c14'))),
    ('r_znd', 'znd', 'Karim Khan Zand', 'ir', 2, 50, 'merry', dict(weight=.8, muscle=.8, hat=turban('7a8a9a', '8a3a22', 10, 1.2, hh=1.25), hair=dict(full(.42, side=.24), c=BLACK, curl=.016, cheek=.04), brow=dict(thick=1.7), dress=dict(coat='5a3a22', robe='d8ccb2', fur='3a2a1e', brocade=None, trim='7d5c2c'))),
    ('r_qaj', 'qaj', 'Muhammad Hasan Khan Qajar', 'ir', 4, 38, 'proud', dict(weight=.25, hat=turban('e4dcc8', '8a1e22', 9, 1.1, jiqqa=JQ), hair=dict(full(1.25, side=.2), dens=1., c=BLACK), dress=dict(coat='a8842e', robe='5a6a8a', brocade=('96702c', '60201e', '1e4854'), fur='2a1c14'))),
    ('r_afs', 'afs', 'Ibrahim Shah Afshar', 'ir', 1, 31, 'fierce', dict(weight=.45, hat=kulah('a01e22', '8a1e22', h=1.05, t=4, sq=.5, jiqqa=dict(z=.75, gem='1d5a3a', plume='1a1512')), hair=dict(full(.4), c=BLACK), dress=dict(coat='8a1e22', robe='a8842e', brocade=('5c0a16', 'cd963c', 'f0d796'), fur=None, trim='d8b050'))),
    ('r_rus', 'rus', 'Governor of Astrakhan', 'ru', 2, 52, 'sly', dict(weight=.5, hat=dict(_replace=True, k='none'), hair=dict(len=0, side=0, mo=0, stubble=.15, head='mid', wig=True, hc='d8d4c8', hgrey=0, hcurl=.012, recede=-.1, hdens=1.5, hlen=(.5, .85), b='4a3a2c'), dress=dict(coat='7a1a1e', robe='8a8a86', sash='2a4a8a', star='2a4a8a'))),
    ('r_ott', 'ott', 'Pasha of Erzurum', 'ot', 1, 44, 'proud', dict(weight=.7, hat=dict(_replace=True, k='kavuk', c='e8e2d4', top='7a1c24', t=9, h=1.05, bulk=1.55, hh=1.05, jiqqa=dict(z=.45, gem='1d5a3a', plume=None)), hair=dict(full(.5), c=BROWN), dress=dict(coat='e0d8c8', robe='d8cdb5', fur='3a2416', brocade=None, trim='c9a24a'))),
]

# id, faction, name, people, face, apparent age, expression, role, father-or-kin id (or None), extra
HEIRS = [
    ('r_kar_2', 'kar', 'Ibrahim Khalil Javanshir', 'az', 4, 45, 'sly', 'ruler', 'r_kar', dict(weight=.3, hat=papaq(1.5, fl=.14, jiqqa=dict(z=.5, plume=None)), hair=dict(full(.5), mo=.36, moup=.25, c=BLACK), dress=dict(coat='1c1917', robe='7a5a2a', fur=None))),
    ('g_kar_1', 'kar', 'Mehrali Bey Javanshir', 'az', 4, 30, 'fierce', 'general', 'r_kar', dict(weight=.5, muscle=.9, hat=papaq(1.2), hair=dict(len=.2, side=.1, mo=.36, c=BLACK), dress=dict(k='mail', robe='7a2028'))),
    ('g_kar_2', 'kar', 'Molla Panah Vagif', 'az', 2, 52, 'merry', 'poet', None, dict(weight=.3, skin='c8a080', eye='brown', hat=dict(_replace=True, k='skull', top='3a2a4a', t=4, c='c8b890', hh=.4, bulk=.6, z=.46), hair=dict(kind='chin', len=.3, side=.1, mo=.2, mothick=.6, c=DBROWN, grey=.35, stubble=.3), dress=dict(coat='3a3028', robe='8a8a6a', fur=None, brocade=None))),
    ('r_kar_3', 'kar', 'Mehdi Qoli Javanshir', 'az', 4, 42, 'tired', 'ruler', 'r_kar_2', dict(weight=.55, hat=papaq(1.4, fl=.04), hair=dict(full(.4), c=BLACK, grey=.1), dress=dict(coat='1c2420', robe='1c1917', buttons='c9a24a', star='8a1a1e', fur=None, brocade=None))),
    ('r_qub_2', 'qub', 'Fatali Khan of Quba', 'az', 4, 36, 'proud', 'ruler', None, dict(weight=.62, muscle=.75, hat=papaq(1.35, c='1a1512', jiqqa=dict(z=.6, plume='e8e2d2', gem='8a1220')), hair=dict(len=.26, side=.14, mo=.4, mothick=1.2, c=BLACK, curl=.014), dress=dict(coat='8a6a30', robe='c0b0d0', brocade=('96702c', '60201e', '1e4854'), fur='1a1512'))),
    ('r_qub_3', 'qub', 'Ahmad Khan of Quba', 'az', 4, 21, 'tired', 'ruler', 'r_qub_2', dict(weight=.4, hat=papaq(1.2, jiqqa=JQ), hair=dict(len=0, side=0, mo=.2, mothick=.6, c=BLACK, stubble=.4))),
    ('r_qub_4', 'qub', 'Sheikh Ali Khan', 'az', 4, 40, 'fierce', 'ruler', 'r_qub_2', dict(weight=.5, hat=furcap('3b2415', '8a3a2a', 1.3), hair=dict(len=.28, side=.14, mo=.32, c=BLACK, grey=.3), dress=dict(coat='1c1917', robe='a0281e', v=.12, vz=6.0, fur=None, brocade=None))),
    ('r_shk_2', 'shk', 'Aghakishi Bey', 'az', 2, 30, 'tired', 'ruler', 'r_shk', dict(weight=.5, hat=papaq(1.1, c='2a1c14'), hair=dict(len=.2, side=.1, mo=.26, c=BROWN))),
    ('r_shk_3', 'shk', 'Muhammad Huseyn Khan Mushtaq', 'az', 2, 40, 'pious', 'ruler', 'r_shk', dict(weight=.3, vary=.3, hat=kulah('2a6a5a', '161210', h=.95, jiqqa=JQ), hair=dict(len=.24, side=.1, mo=.24, c=DBROWN), dress=dict(coat='1e4a4a', robe='3a6a9a', fur=None))),
    ('r_shk_4', 'shk', 'Selim Khan', 'az', 2, 35, 'proud', 'ruler', 'r_shk_3', dict(weight=.28, muscle=.8, hat=papaq(1.45, fl=.03), hair=dict(len=.3, side=.12, mo=.32, c=BLACK), dress=dict(k='mail', robe='1c1917'), scar=True)),
    ('r_shr_2', 'shr', 'Aghasi Khan Sarkar', 'az', 1, 35, 'firm', 'ruler', 'r_shr', dict(weight=.5, muscle=.8, hat=papaq(1.2, taper=.2), hair=dict(len=.25, side=.12, mo=.36, c=BLACK))),
    ('r_shr_3', 'shr', 'Mustafa Khan of Shirvan', 'az', 1, 40, 'sly', 'ruler', 'r_shr_2', dict(weight=.35, hat=papaq(1.6, taper=.3, fl=0), hair=dict(full(.55), c=BLACK), dress=dict(coat='c8bca0', robe='7a2a3a', fur=None, brocade=None))),
    ('r_gan_2', 'gan', 'Javad Khan Ziyadoghlu', 'az', 5, 55, 'fierce', 'ruler', 'r_gan', dict(weight=.72, muscle=.85, hat=papaq(1.45, fl=.05), hair=dict(len=.24, side=.14, mo=.42, mothick=1.3, c=BLACK, grey=.5), dress=dict(coat='141210', robe='8a2a1a', fur=None, brocade=None))),
    ('r_bak_2', 'bak', 'Malik Muhammad Khan', 'az', 2, 35, 'firm', 'ruler', 'r_bak', dict(weight=.5, hat=kulah('24406a', '161210', h=.9, jiqqa=JQ), hair=dict(full(.4), c=BLACK), dress=dict(coat='24406a', robe='8a7a30', fur='3a2a1e'))),
    ('r_bak_3', 'bak', 'Huseyn Qoli Khan of Baku', 'az', 2, 31, 'sly', 'ruler', 'r_bak_2', dict(weight=.25, hat=papaq(1.65, fl=0, taper=.1), hair=dict(len=.2, side=.1, mo=.26, c=BLACK), dress=dict(coat='1c1917', robe='5a4a1e', fur=None, brocade=None))),
    ('r_tal_2', 'tal', 'Mir Mustafa Khan', 'az', 1, 45, 'firm', 'ruler', 'r_tal', dict(weight=.6, skin='9a7052', hat=papaq(1.4, fl=.03), hair=dict(len=.3, side=.16, mo=.3, c=BLACK, grey=.2), dress=dict(coat='16301f', robe='2a4a34', fur=None, brocade=None))),
    ('r_nax_2', 'nax', 'Kalb Ali Khan Kangarli', 'az', 5, 45, 'tired', 'ruler', 'r_nax', dict(weight=.7, hat=papaq(1.4), hair=dict(full(.4), mo=.4, c=BLACK, grey=.35), dress=dict(coat='1c1917', robe='5a2a3a'), scar=dict(side=1, a=(.2, 8.3), b=(.5, 8.0)))),
    ('r_nax_3', 'nax', 'Ehsan Khan Kangarli', 'az', 5, 36, 'proud', 'ruler', 'r_nax_2', dict(weight=.6, hat=papaq(1.6, fl=0), hair=dict(len=.16, side=.08, mo=.4, mothick=1.2, c=BLACK), dress=dict(coat='1c2420', robe='1c1917', buttons='c9a24a', star='8a1a1e', fur=None, brocade=None, v=.12, vz=6.0))),
    ('r_eri_2', 'eri', 'Huseyn Ali Khan Qajar', 'ir', 4, 45, 'firm', 'ruler', None, dict(weight=.5, hat=kulah('c8b890', '161210', h=1., jiqqa=JQ), hair=dict(full(.7), dens=1., c=BLACK, grey=.15))),
    ('r_eri_3', 'eri', 'Muhammad Khan Qajar of Erivan', 'ir', 4, 30, 'tired', 'ruler', 'r_eri_2', dict(weight=.4, hat=papaq(1.5, fl=0, jiqqa=JQ), hair=dict(full(.6), dens=1., c=BLACK), dress=dict(coat='1e1a2a', robe='3a3a6a', trim='c9a24a'))),
    ('r_eri_4', 'eri', 'Huseyn Qoli Khan Sardar', 'ir', 1, 62, 'firm', 'ruler', None, dict(weight=.5, muscle=.7, hat=dict(_replace=True, k='kulah', c='e8e2d4', top='e8e2d4', t=7, h=1.15, hh=1.2, bulk=.8), hair=dict(full(1.2), c=BLACK, grey=.4), dress=dict(coat='14182a', robe='14182a', trim='d8b050', trimw=.04, fur=None, brocade=None))),
    ('r_tab_2', 'tab', 'Najaf Qoli Khan Dunbuli', 'ku', 3, 62, 'tired', 'ruler', None, dict(weight=.45, hat=turban('c8b890', '6d1f1f', 11, 1.45, hh=1.1, jiqqa=JQ), hair=dict(full(1.1), c=BLACK, grey=.85), dress=dict(coat='5a2a1e', robe='8a6a30', fur='c9b594', brocade=('96702c', '60201e', '1e4854')))),
    ('r_urm_2', 'urm', 'Imam Qoli Khan Afshar', 'az', 6, 30, 'firm', 'ruler', 'r_urm', dict(weight=.3, hat=furcap('2a1c14', 'a01e22', 1.4, jiqqa=dict(z=.55, plume=None)), hair=dict(len=.2, side=.1, mo=.28, c=BLACK), dress=dict(coat='1e4a3a', robe='a02a22', fur=None))),
    ('r_khy_2', 'khy', 'Ahmad Khan Dunbuli', 'ku', 3, 42, 'firm', 'ruler', 'r_khy', dict(weight=.5, hat=turban('c8b890', '24364a', 10, 1.35, hh=1.2, jiqqa=JQ), hair=dict(full(.6), c=BLACK), dress=dict(coat='24406a', robe='8a6a30', fur='2a1c14'))),
    ('r_khy_3', 'khy', 'Jafar Qoli Khan Dunbuli', 'ku', 3, 36, 'proud', 'ruler', 'r_khy_2', dict(weight=.4, muscle=.8, hat=papaq(1.5, fl=0, jiqqa=JQ), hair=dict(len=.3, side=.14, mo=.36, c=BLACK))),
    ('r_gil_2', 'gil', 'Hedayatollah Khan', 'ir', 3, 36, 'merry', 'ruler', 'r_gil', dict(weight=.82, hat=turban('b8c8a0', '2a4a34', 10, 1.3, hh=1.2, jiqqa=JQ), hair=dict(full(.4), c=BLACK), dress=dict(coat='2a5a3a', robe='a8842e', fur='5a3a22', brocade=('2a4a34', 'c9a24a', '7a1c24')))),
    ('r_geo_2', 'geo', 'Erekle II', 'ge', 2, 60, 'firm', 'ruler', 'r_geo', dict(weight=.6, muscle=.8, vary=.3, hat=dict(_replace=True, k='kulah', c='b98c3e', top='1c1917', t=3, h=.85, hh=.9, bulk=.35, z=.46), hair=dict(len=.3, side=.16, mo=.46, moup=.55, mothick=1.2, c=DBROWN, grey=.6, head='short'), dress=dict(coat='1c1917', robe='22262a', buttons='c9a24a', sash='2a4a8a', star='d8d8d0', fur='e8e4d8', gazyr=None, v=.12, vz=6.0))),
    ('r_geo_3', 'geo', 'Giorgi XII', 'ge', 2, 50, 'pious', 'ruler', 'r_geo_2', dict(weight=1., vary=.2, skin='dcb8a0', hat=dict(_replace=True, k='none'), hair=dict(len=.16, side=.1, mo=.2, mothick=.6, c=BROWN, grey=.15, head='short', recede=-.12), dress=dict(coat='3a1e4a', robe='3a1e4a', sash='2a4a8a', star='d8d8d0', fur='e8e4d8', gazyr=None, brocade=('3a1e4a', '6a4a8a', 'c9a24a')))),
    ('g_geo_1', 'geo', 'Prince Alexander Batonishvili', 'ge', 2, 30, 'fierce', 'general', 'r_geo_2', dict(weight=.35, muscle=.9, hat=furcap('1a1512', '7a1c24', .6), hair=dict(len=0, side=0, mo=.4, moup=.3, c=BLACK, stubble=.6, head='mid'), dress=dict(coat='5a1a1e', robe='1c1917', gazyr='c8c8c0'))),
    ('r_ime_2', 'ime', 'Solomon I', 'ge', 1, 42, 'proud', 'ruler', None, dict(weight=.5, muscle=.8, hat=dict(_replace=True, k='none'), hair=dict(len=0, side=0, mo=.52, moup=.7, mothick=1.4, c=BLACK, stubble=.5, head='long', hcurl=.035), dress=dict(coat='1e4a34', robe='8a1c24', trim='c9a24a', gazyr='c8c8c0', fur=None))),
    ('r_ime_3', 'ime', 'Solomon II', 'ge', 1, 30, 'firm', 'ruler', 'r_ime_2', dict(weight=.35, vary=.3, hat=dict(_replace=True, k='none'), hair=dict(len=0, side=0, mo=.36, moup=.2, c=DBROWN, stubble=.4, head='mid', hcurl=.05), dress=dict(coat='a01c2a', robe='e0d8c8', trim='d8b050', gazyr='d8b050', fur='e8e4d8'))),
    ('r_min_2', 'min', 'Katsia II Dadiani', 'ge', 4, 36, 'firm', 'ruler', 'r_min', dict(weight=.5, hat=furcap('2a1c14', '2a4a34', .6), hair=dict(len=0, side=0, mo=.44, moup=.3, mothick=1.2, c=BLACK, stubble=.5, head='long'), dress=dict(coat='2a5a3a', robe='7a1c24', gazyr='c8c8c0', fur='3a2a1e'))),
    ('r_ava_2', 'ava', 'Umma Khan the Great', 'dg', 1, 30, 'proud', 'ruler', 'r_ava', dict(weight=.35, muscle=.9, hat=dict(_replace=True, k='papaq', h=1.35, c='17120f', fl=.1, z=.46), hair=dict(len=.4, side=.12, mo=.3, c=BLACK, curl=.012), dress=dict(_replace=True, k='kaftan', coat='d0c8b0', robe='7a1c24', shirt='d8ccb2', v=.16, vz=5.8, trim='c8c8c0', gazyr='c8c8c0'))),
    ('r_gaz_2', 'gaz', 'Surkhay Khan II', 'dg', 2, 64, 'fierce', 'ruler', 'r_gaz', dict(weight=.4, hat=shaggy('2a221c', 1.15, shag=1.2), hair=dict(full(.7), c=RED, grey=.9), brow=dict(thick=1.8), dress=dict(_replace=True, k='kaftan', coat='5a3820', robe='5a3a7a', shirt='d8ccb2', v=.2, vz=5.7, trim='b98c3e', fur='5a3a22'), scar=True)),
    ('r_kai_2', 'kai', 'Amir Hamza Utsmi', 'dg', 4, 40, 'fierce', 'ruler', 'r_kai', dict(weight=.3, muscle=.8, hat=shaggy('1c1815', 1.), hair=dict(len=.4, side=.14, mo=.32, c=BLACK), dress=dict(_replace=True, k='mail', coat='6e6e6a', robe='1e2a2a', shirt='d8ccb2', v=.16, vz=5.8, trim='c8c8c0'))),
    ('r_che_2', 'che', 'Sheikh Mansur', 'nc', 4, 30, 'pious', 'ruler', None, dict(weight=.15, hat=dict(_replace=True, k='papaq', h=.85, c='c9c2b2', fl=.1, z=.5), hair=dict(len=.4, side=.14, mo=.26, c=LBROWN, curl=.014), eye='green', dress=dict(_replace=True, k='kaftan', coat='22241f', robe='e0d8c8', shirt='e0d8c8', v=.16, vz=5.8, trim='8a8a86', gazyr='1c1917'))),
    ('r_kal_2', 'kal', 'Ubashi Khan', 'st', 3, 28, 'tired', 'ruler', 'r_kal', dict(weight=.65, hat=dict(_replace=True, k='kalmyk', c='141210', top='b3202a', h=1.2, z=.46), hair=dict(len=0, side=0, mo=.3, mothick=.4, dens=.2, c=BLACK, stubble=.1), dress=dict(coat='1a1e3a', robe='1a1e3a', lap=.28, v=.1, fur=None, brocade=('1a1e3a', 'c9a24a', '8a2a1e')))),
    ('r_adl_2', 'adl', 'Khosrow Khan Ardalan', 'ku', 1, 42, 'firm', 'ruler', 'r_adl', dict(weight=.5, hat=turban('c8b890', '8a3a22', 10, 1.3, hh=1.25, jiqqa=JQ), hair=dict(full(.6), c=BLACK), dress=dict(coat='5a2a1e', robe='d8ccb2', fur='3a2a1e'))),
    ('r_adl_3', 'adl', 'Amanollah Khan Ardalan', 'ku', 1, 36, 'proud', 'ruler', 'r_adl_2', dict(weight=.3, hat=papaq(1.7, fl=0, jiqqa=JQ), hair=dict(full(.7), c=BLACK), dress=dict(coat='1c1917', robe='a85a33', brocade=('5c0a16', 'cd963c', 'f0d796')))),
    ('r_znd_2', 'znd', 'Sadeq Khan Zand', 'ir', 2, 45, 'firm', 'ruler', 'r_znd', dict(weight=.6, vary=.2, hat=turban('a89a6a', '5a1a1e', 10, 1.2, hh=1.25), hair=dict(full(.5), c=BLACK, grey=.15), dress=dict(coat='3a2a4a', robe='c8b890', fur='2a1c14'))),
    ('r_znd_3', 'znd', 'Lotf Ali Khan Zand', 'ir', 2, 21, 'proud', 'ruler', 'r_znd', dict(weight=.25, vary=.3, skin='d4aa8c', hat=turban('d8c890', '8a3a22', 11, 1.5, hh=1.3, jiqqa=dict(z=.75, gem='8a1220')), hair=dict(len=0, side=0, mo=.12, mothick=.4, c=BLACK, stubble=.2, head='short'), dress=dict(coat='c89a98', robe='e0d0c0', fur='5a3a22', brocade=('c89a98', 'a86a6a', 'f0e0d0')))),
    ('r_qaj_2', 'qaj', 'Agha Mohammad Khan', 'ir', 4, 52, 'fierce', 'ruler', 'r_qaj', dict(weight=.05, vary=.2, wr=1.6, hat=kulah('24406a', '8a1e22', h=1.05, t=3, hh=.4, bulk=.5, jiqqa=dict(z=.7, gem='8a1220', plume=None)), hair=dict(len=0, side=0, mo=0, stubble=.0, c=BLACK, head='temples'), dress=dict(coat='8a9ac0', robe='8a9ac0', trim='d8b050', fur=None, brocade=('8a9ac0', 'c9a24a', 'a04a2a')))),
    ('r_qaj_3', 'qaj', 'Fath-Ali (Baba Khan)', 'ir', 4, 38, 'proud', 'ruler', 'r_qaj', dict(weight=.3, vary=.25, skin='d8b094', hat=kulah('1c1917', '1c1917', h=1.25, t=0, jiqqa=dict(z=.85, gem='8a1220', plume='1a1512', size=1.3)), hair=dict(full(1.3, side=.26), mo=.36, moup=.2, dens=1.15, c=BLACK), brow=dict(thick=1.8, x0=.02), dress=dict(coat='e0d8c8', robe='a01e22', trim='d8b050', fur=None, brocade=('e0d8c8', 'c9a24a', '8a1220')))),
    ('r_qaj_4', 'qaj', 'Abbas Mirza', 'ir', 4, 36, 'firm', 'ruler', 'r_qaj_3', dict(weight=.35, vary=.3, hat=papaq(1.75, fl=0, taper=.08), hair=dict(full(.5), dens=1., c=BLACK), dress=dict(coat='1a1e2a', robe='1a1e2a', buttons='c9a24a', sash='8a1a1e', star='d8d8d0', fur=None, brocade=None, v=.12, vz=6.0))),
    ('r_afs_2', 'afs', 'Shahrokh Mirza', 'ir', 1, 18, 'tired', 'ruler', 'r_afs', dict(weight=.3, vary=.3, hat=kulah('a01e22', '8a1e22', h=1., t=4, sq=.5, jiqqa=dict(z=.7, gem='1d5a3a')), hair=dict(len=0, side=0, mo=0, stubble=.05, c=BLACK, head='short'), dress=dict(coat='8a1e22', robe='d8cdb5', trim='d8b050', brocade=('5c0a16', 'cd963c', 'f0d796')))),
]

POOL_N = {'az': 26, 'ir': 13, 'ge': 14, 'dg': 14, 'nc': 12, 'st': 10, 'ku': 8, 'ru': 9, 'ot': 7}
ROLES = ['general', 'courtier', 'heir', 'scribe', 'mullah', 'merchant', 'agent', 'poet', 'chief', 'general', 'courtier', 'heir', 'chief']
AGES = [35, 50, 20, 70, 50, 35, 70, 20]
EXPRS = ['firm', 'sly', 'merry', 'tired', 'proud', 'pious']


def everyone():
    """All specs in delivery order: rulers, successors, pool. Returns list of (spec, manifest entry)."""
    out = {}; order = []

    def add(pid, fac, name, people, face, years, expr, role, kin, ex):
        ex = dict(ex); kin = ex.pop('base', kin); base = out[kin][0]['_m'] if kin else None
        C = spec(pid, people, face, years, role, expr, ruler=(role == 'ruler'), accent=acc(fac) if fac else None, base=base, turn=1 if len(out) % 2 else -1, **ex)
        j = C['hat'].get('jiqqa')
        if isinstance(j, dict) and 'gem' not in j and pid not in ('r_kar', 'r_qub'):   # no two courts wear the same jewel
            q = rng_of('jq' + pid); C['hat']['jiqqa'] = dict(j, gem=['8a1220', '1d5a3a', '1d3a7a', '8a1220'][int(q.integers(4))], plume=[None, None, '1a1512', 'e8e2d2'][int(q.integers(4))], size=float(q.uniform(.85, 1.15)))
        out[pid] = (C, dict(id=pid, people=people, face=face, age=years, role=role, expr={'fierce': 'firm'}.get(expr, expr), ruler=fac, name=name)); order.append(pid)
    # fathers are built from sons where the son is the historical face (Quba, Imereti), so resolve in dependency order
    todo = [(r[0], r[1], r[2], r[3], r[4], r[5], r[6], 'ruler', None, r[7]) for r in RULERS] + [h for h in HEIRS]
    while todo:
        rest = []
        for t in todo:
            kin = t[9].get('base', t[8])
            if kin and kin not in out: rest.append(t)
            else: add(*t)
        assert len(rest) < len(todo), [t[0] for t in rest]; todo = rest
    order = [r[0] for r in RULERS]
    for people, n in POOL_N.items():
        from people import FACES
        r = rng_of('pool' + people)
        for i in range(n):
            role = ROLES[i % len(ROLES)]; years = AGES[(i + i // 4) % len(AGES)]; face = i % len(FACES[people]) + 1; expr = EXPRS[(i * 5 + i // 3) % 6]
            if role == 'heir': years = [20, 20, 35][i % 3]
            if role in ('mullah', 'chief') and years == 20: years = 50
            if people == 'st' and role in ('scribe', 'poet', 'merchant'): role = ['chief', 'general', 'agent'][i % 3]
            pid = 'p_%s_%02d' % (people, i + 1); C = spec(pid, people, face, years, role, expr, turn=1 if i % 2 else -1, scar=True if (role in ('general', 'chief') and r.random() < .3) else None)
            if C.get('scar') is None: C.pop('scar', None)
            out[pid] = (C, dict(id=pid, people=people, face=face, age=years, role=role, expr=expr, ruler=None, name=None)); order.append(pid)
    order += [h[0] for h in HEIRS]
    return [out[p] for p in order]


if __name__ == '__main__':
    E = everyone(); print(len(E))
    import collections; print(collections.Counter((m['people']) for _, m in E)); print(collections.Counter((m['role']) for _, m in E))


# Soldier busts for the unit cards: key = unit id in UNITS of src/data.js. Not in the manifest.
SOLDIERS = [
    ('levy', 'az', 5, 32, 'tired', 'agent', dict(weight=.4, hat=dict(_replace=True, k='skull', top='5a4a3a', h=1., z=.46), hair=dict(len=.2, side=.1, mo=.26, c=DBROWN), dress=dict(coat='5a4632', robe='7a6a50', fur=None, brocade=None, trim=0, edge=0))),
    ('tuf', 'az', 1, 30, 'firm', 'general', dict(weight=.45, hat=papaq(1.0, c='2a1c14'), hair=dict(len=.22, side=.1, mo=.3, c=BLACK), dress=dict(k='kaftan', coat='2a3a4a', robe='7a2a22', fur=None, brocade=None))),
    ('jaz', 'ir', 5, 36, 'sly', 'general', dict(weight=.35, hat=kulah('8a5a2a', '161210', h=.9), hair=dict(len=.3, side=.12, mo=.3, c=BLACK), dress=dict(k='kaftan', coat='3a2a22', robe='2f4a45', fur=None, brocade=None))),
    ('sarbaz', 'ir', 1, 24, 'firm', 'general', dict(weight=.4, hat=papaq(1.45, fl=0, taper=.1), hair=dict(len=0, side=0, mo=.26, c=BLACK, stubble=.4), dress=dict(k='kaftan', coat='1e2e5a', robe='1e2e5a', buttons='c9a24a', v=.1, vz=6.0, fur=None, brocade=None, edgec='a01e22', trim='a01e22'))),
    ('elat', 'az', 3, 38, 'fierce', 'chief', dict(weight=.5, hat=shaggy('2a221c', .9), hair=dict(len=.14, side=.06, mo=.36, dens=.7, c=BLACK), dress=dict(_replace=True, k='burka', coat='3a3028', robe='5a3a2a', shirt='c8bca0'))),
    ('noker', 'az', 4, 30, 'proud', 'general', dict(weight=.5, muscle=.9, hat=dict(_replace=True, k='helmet', z=.42), hair=dict(len=.24, side=.1, mo=.32, c=BLACK), dress=dict(k='mail', robe='7a2028', fur=None, brocade=None))),
    ('lezgi', 'dg', 5, 30, 'sly', 'general', dict(weight=.3, hat=shaggy('4a3a2a', 1.0), hair=dict(len=.25, side=.1, mo=.28, c=BROWN), dress=dict(_replace=True, k='kaftan', coat='4a4034', robe='2a2622', shirt='c8bca0', v=.16, vz=5.8, trim='8a8a86', gazyr='c8c8c0'), scar=True)),
    ('high', 'dg', 1, 42, 'fierce', 'chief', dict(weight=.3, hat=shaggy('c9c2b2', 1.05), hair=dict(len=.5, side=.16, mo=.3, c=BLACK, grey=.2), dress=dict(_replace=True, k='burka', coat='1d1a18', robe='2c2824', shirt='b8ae98'))),
    ('uzden', 'nc', 2, 30, 'proud', 'general', dict(weight=.35, hat=furcap('1a1512', 'c8c0a8', .45), hair=dict(len=0, side=0, mo=.36, c=DBROWN, stubble=.4), dress=dict(_replace=True, k='mail', coat='6e6e6a', robe='8a8478', shirt='d8ccb2', v=.16, vz=5.8, trim='c8c8c0'))),
    ('tavadi', 'ge', 1, 32, 'proud', 'general', dict(weight=.4, hat=furcap('1a1512', '7a1c24', .6), hair=dict(len=0, side=0, mo=.42, moup=.3, c=BLACK, stubble=.5, head='mid'), dress=dict(coat='6a1a22', robe='20303c', trim='c9a24a', gazyr='c8c8c0', fur=None))),
    ('kalm', 'st', 4, 30, 'firm', 'general', dict(weight=.5, hat=dict(_replace=True, k='kalmyk', c='2a1c14', top='b3202a', h=1., z=.46), hair=dict(len=0, side=0, mo=.3, mothick=.45, dens=.2, c=BLACK, stubble=.1), dress=dict(coat='5a3820', robe='2f4a45', lap=.25, fur='7a4a24', brocade=None))),
    ('line', 'ru', 1, 24, 'firm', 'agent', dict(weight=.4, hat=dict(_replace=True, k='tricorne', c='141210', z=.52, lace='d8d8d0'), hair=dict(len=0, side=0, mo=0, stubble=.2, head='short', c=LBROWN), dress=dict(_replace=True, k='kaftan', coat='1e3a2a', robe='7a1a1e', shirt='e8e4d8', v=.16, vz=5.9, trim='c9a24a', open=.42, openk=.12, buttons='c9a24a', robe_top=6.7, shirt_top=6.86))),
]


def soldiers():
    return [(spec('u_' + k, people, face, years, role, expr, turn=1 if i % 2 else -1, **dict(ex)), 'u_' + k) for i, (k, people, face, years, expr, role, ex) in enumerate(SOLDIERS)]
