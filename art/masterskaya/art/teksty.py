"""Страницы с настоящим письмом для книг и листов: собирает html, снимает Chrome.  python3 teksty.py && node ../../style/shoot.js (команды печатает сама)"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; F = "@font-face{font-family:N;src:local('Noto Nastaliq Urdu')}"
page = lambda w, h, b, css='': f"<!doctype html><meta charset=utf-8><style>{F}*{{box-sizing:border-box}}body{{margin:0;width:{w}px;height:{h}px;background:#e6d3a4;font-family:N,'Geeza Pro',serif;direction:rtl;color:#1c120a;overflow:hidden}}{css}</style>{b}"
# Физули, «Məni candan usandırdı»
fuz = ['منى جاندن اوصاندردى جفادن يار اوصانمزمى', 'فلكلر ياندى آهمدن مرادم شمعى يانمزمى']
open(H + 'tx_fuzuli.html', 'w').write(page(1400, 940, '<div class=f><div class=g>' + ''.join(f'<p>{x}</p>' for x in fuz) + '</div></div>', '.f{position:absolute;inset:46px;border:16px solid #1f5f74;outline:6px solid #b8862f;box-shadow:inset 0 0 0 6px #b8862f,inset 0 0 0 26px #e6d3a4,inset 0 0 0 30px #8c2420}.g{position:absolute;inset:60px;display:flex;flex-direction:column;justify-content:space-around}p{margin:0;font-size:78px;-webkit-text-stroke:2.2px #1c120a;line-height:2.3;text-align:center;white-space:nowrap}'))
rows = [('حرير', '٢٤٠'), ('دوز', '٨٥'), ('كومرك', '١٣٢'), ('باغ', '٤٧'), ('نفت', '٣١٠'), ('حرير', '١٩٨'), ('دكان', '٦٤'), ('باج', '٧٥')]
pg = lambda k: '<div class=p>' + ''.join(f'<div class=r><span>{a}</span><i></i><b>{b}</b></div>' for a, b in rows[k:] + rows[:k]) + '</div>'
open(H + 'tx_hesab.html', 'w').write(page(1400, 1030, pg(0) + pg(3), '.p{position:absolute;top:70px;bottom:70px;width:560px;border:4px solid #8c2420;padding:14px 34px}.p:nth-of-type(1){right:70px}.p:nth-of-type(2){left:70px}.r{display:flex;align-items:center;height:104px;border-bottom:2px solid #b89a62;font-size:38px;line-height:104px}.r i{flex:1}.r b{font:600 44px "Geeza Pro";color:#7a1c14}'))
mk = ['خان حضرتلرينه', 'چكرتكه كلدى تارلالرده كوك قالمادى', 'آنبارلرى آچ كه اوشاقلر آج قالماسين', 'كند اهلى']
open(H + 'tx_mektub.html', 'w').write(page(1200, 860, ''.join(f'<p>{x}</p>' for x in mk) + '<div class=s></div>', 'p{margin:0 60px;font-size:54px;line-height:3.1;-webkit-text-stroke:1.4px #1c120a}p:first-of-type{text-align:center;padding-top:30px}p:last-of-type{text-align:left}.s{position:absolute;right:90px;bottom:60px;width:120px;height:120px;border-radius:50%;background:radial-gradient(#7c1c14 40%,#8f1d16 60%,#8f1d1600 70%)}'))
ot = ['ياغ', 'نعنع', 'زعفران', 'كشنيز', 'زنجبيل', 'بابونه']
bk = lambda k: '<div class=p><h3>باب</h3>' + ''.join(f'<p>{a} درهم {b}</p>' for a, b in zip(ot[k:] + ot[:k], '٣٥٢٧٤٦')) + '</div>'
open(H + 'tx_hekim.html', 'w').write(page(1400, 1030, bk(0) + bk(3), '.p{position:absolute;top:60px;bottom:60px;width:560px;border:5px solid #1f5f74;outline:3px solid #b8862f;padding:6px 40px}.p:nth-of-type(1){right:70px}.p:nth-of-type(2){left:70px}h3{margin:0;text-align:center;color:#8c2420;font-size:50px;line-height:130px}p{margin:0;font-size:42px;line-height:122px;-webkit-text-stroke:1px #1c120a}'))
# гороскоп: квадрат двенадцати домов, планеты словами
L = lambda a, b, c, d: f'<line x1={a} y1={b} x2={c} y2={d} />'
pl = [('شمس', 500, 260), ('قمر', 740, 500), ('مريخ', 260, 500), ('زهره', 500, 745), ('زحل', 290, 130), ('مشترى', 715, 130), ('عطارد', 130, 290), ('حمل', 870, 290), ('ثور', 870, 725), ('اسد', 130, 725), ('عقرب', 290, 880), ('حوت', 715, 880)]
open(H + 'tx_ulduz.html', 'w').write(page(1100, 1034, f'<svg width=1100 height=1034 viewBox="-50 -17 1100 1034"><rect x=0 y=0 width=1000 height=1000 fill="none" stroke="#1f5f74" stroke-width=14 /><g stroke="#8c2420" stroke-width=6 fill=none><rect x=24 y=24 width=952 height=952 />{L(24,24,976,976)}{L(976,24,24,976)}{L(500,24,976,500)}{L(976,500,500,976)}{L(500,976,24,500)}{L(24,500,500,24)}</g><g font-family=N font-size=52 text-anchor=middle fill="#1c120a" stroke="#1c120a" stroke-width=1.2>' + ''.join(f'<text x={x} y={y}>{t}</text>' for t, x, y in pl) + '</g></svg>'))
# чернь Кубачи: серебряный завиток по тёмному и эскиз на бумаге; чертёж шебеке
import math
def vit(w, h, bg, fg, rows, sw):
    o = []
    for r in range(rows):
        y = h * (r + .5) / rows; A = h / rows * .34; o.append(f'<path d="M0 {y}' + ''.join(f' Q{x + 30} {y + (A if i % 2 else -A) * 1.9} {x + 60} {y}' for i, x in enumerate(range(0, w, 60))) + f'" fill=none stroke="{fg}" stroke-width={sw} />')
        for i, x in enumerate(range(0, w, 60)):
            s = 1 if i % 2 else -1; cx, cy = x + 30, y + s * A * .15; o.append(f'<path d="M{x + 52} {y + s * A * .3} C{x + 40} {cy - s * A * 1.2} {x + 10} {cy - s * A} {x + 16} {cy} S{x + 38} {cy + s * A * .5} {x + 32} {cy - s * A * .2}" fill=none stroke="{fg}" stroke-width={sw * .8} /><circle cx={x + 28} cy={cy} r={sw * 1.3} fill="{fg}" /><path d="M{x + 4} {y + s * A} q10 {-s * A * .7} 22 0 q-12 {s * A * .3} -22 0" fill="{fg}" />')
    return f'<svg width={w} height={h}><rect width={w} height={h} fill="{bg}" />' + ''.join(o) + '</svg>'
open(H + 'tx_niello.html', 'w').write(page(1200, 200, vit(1200, 200, '#1a1816', '#d8d2c4', 2, 5)))
open(H + 'tx_niello_e.html', 'w').write(page(900, 640, '<div style="padding:90px 60px">' + vit(780, 460, '#e6d3a4', '#1c120a', 3, 5) + '</div>'))
hx = lambda x, y, r, a0=0: ' '.join(f'{x + r * math.cos(a0 + k * math.pi / 3):.1f},{y + r * math.sin(a0 + k * math.pi / 3):.1f}' for k in range(6))
open(H + 'tx_chert.html', 'w').write(page(1240, 1000, '<svg width=1240 height=1000><g fill=none stroke="#1c120a" stroke-width=5>' + ''.join(f'<polygon points="{hx(120 + i * 200 + (j % 2) * 100, 120 + j * 173, 62, math.pi / 6)}" />' + ''.join(f'<line x1={120 + i * 200 + (j % 2) * 100 + 54 * math.cos(k * math.pi / 3):.1f} y1={120 + j * 173 + 54 * math.sin(k * math.pi / 3):.1f} x2={120 + i * 200 + (j % 2) * 100 + 146 * math.cos(k * math.pi / 3):.1f} y2={120 + j * 173 + 146 * math.sin(k * math.pi / 3):.1f} />' for k in range(3)) for i in range(6) for j in range(6)) + '</g><g fill=none stroke="#8c2420" stroke-width=3>' + ''.join(f'<circle cx={420 + i * 200} cy={466} r=115 />' for i in range(3)) + '</g></svg>'))
lat = lambda w, h, b, css='': f"<!doctype html><meta charset=utf-8><style>*{{box-sizing:border-box}}body{{margin:0;width:{w}px;height:{h}px;background:#e6d3a4;font-family:'Snell Roundhand','Apple Chancery',cursive;color:#1c120a;overflow:hidden}}p{{margin:0}}{css}</style>{b}"
open(H + 'tx_dogovor.html', 'w').write(lat(1200, 876, '<h1>Договоръ</h1><p>Дозволяется россійскому купцу поставить на берегу анбаръ для желѣза, сукна и сахару, и торгъ вести вольный, пошлину же платить въ ханскую казну по сту рублей въ годъ.</p><p class=e>Астраханскій купецъ</p>', "h1{font-size:92px;text-align:center;margin:44px 0 20px;font-weight:700}p{font-size:50px;line-height:1.55;padding:0 90px}.e{text-align:left;margin-top:34px;font-style:italic}"))
open(H + 'tx_gramota.html', 'w').write(lat(1300, 943, '<div class=r><h1>Божіею милостію</h1><h2>Императоръ и Самодержецъ Всероссійскій</h2><p>Жалуемъ вѣрнаго владѣтеля чиномъ генерала и жалованьемъ серебромъ по шести тысячъ рублей на годъ, да шубою собольею.</p></div>', "body{background:#ead9ae}.r{position:absolute;inset:34px;border:12px solid #b8862f;outline:4px solid #7a1c14;outline-offset:-26px;text-align:center;padding:46px 70px}h1{font-size:92px;margin:0;color:#7a1c14}h2{font-size:58px;margin:8px 0 26px}p{font-size:50px;line-height:1.5}"))
# мирный договор: слева по-русски, справа арабским письмом. Крупно только начало, оно известно точно; ниже мелкие строки, их не прочесть
import random; random.seed(7)
def pero(w, n, h, rtl=0):   # строка беглого пера без слов
    o = ''
    for k in range(n):
        x = 0; y = h * (k + .6); d = f'M0 {y:.0f}'; end = w * (.62 if k == n - 1 else 1)
        while x < end - 26:
            for _ in range(random.randint(3, 8)): a = random.uniform(5, 13); u = random.choice((9, 9, 10, 24, -14)); d += f' q{a / 2:.1f} {-u} {a:.1f} 0'; x += a
            g = random.uniform(9, 16); x += g; d += f' m{g:.1f} 0'
        o += f'<path d="{d}" />'
    return f'<svg width={w} height={int(n * h + h)} fill=none stroke="#2a1a10" stroke-width=2.6 stroke-linecap=round style="{"transform:scaleX(-1)" if rtl else ""}">{o}</svg>'
muhr = '<svg width=130 height=96 style="position:absolute;bottom:50px;right:120px"><ellipse cx=65 cy=48 rx=58 ry=40 fill="#241810" opacity=.86 /><g stroke="#e6d3a4" stroke-width=4 fill=none><path d="M24 40q20-22 40 0t40 0M28 58q18-18 36 0t36 0M46 26q18 10 38 0" /></g></svg>'
open(H + 'tx_sulh.html', 'w').write(lat(1400, 966, f'<div class=a><h1>Во имя всемогущаго Бога</h1>{pero(500, 11, 48)}</div><div class=b><h2>بسم الله الرحمن الرحيم</h2>{pero(500, 10, 48, 1)}{muhr}</div>', "@font-face{font-family:N;src:local('Noto Nastaliq Urdu')}body{border:0}.a,.b{position:absolute;top:56px;bottom:56px;width:590px;padding:26px 40px;border:5px solid #8c2420;outline:4px solid #b8862f;outline-offset:6px}.a{left:70px}.b{right:70px;direction:rtl}h1{font-size:40px;margin:8px 0 26px;font-weight:400;-webkit-text-stroke:1.2px #1c120a;white-space:nowrap}h2{font:400 46px/110px N,serif;margin:0 0 8px;text-align:center}"))
print(' '.join(f'{H}{n}.html,{H}{n}.png,{w},{h}' for n, w, h in (('tx_fuzuli', 1400, 940), ('tx_hesab', 1400, 1030), ('tx_mektub', 1200, 860), ('tx_hekim', 1400, 1030), ('tx_ulduz', 1100, 1034), ('tx_niello', 1200, 200), ('tx_niello_e', 900, 640), ('tx_chert', 1240, 1000), ('tx_dogovor', 1200, 876), ('tx_gramota', 1300, 943), ('tx_sulh', 1400, 966))))
