# B · One Plate, One Take — frame builder. Writes NN-name.html into this folder.
# Geometry (pt): take plate y 112–536 full bleed; Studio plate y 184–424 (approved).
import os
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = '../../../img/'
FONTS = "https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,700;1,800&family=Inter+Tight:wght@400;600&family=Martian+Mono:wght@400;500&display=block"

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:390px;height:844px;background:#050506;color:#E6E7E9;overflow:hidden}
body{position:relative;font-family:'Inter Tight',sans-serif;font-weight:600}
.b{font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase}
.n{font-family:'Barlow Condensed';font-weight:800;font-style:italic;font-variant-numeric:tabular-nums lining-nums}
.m{font-family:'Martian Mono';font-weight:400;text-transform:uppercase;letter-spacing:.12em}
.sb{position:absolute;top:0;left:0;right:0;z-index:30;height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 28px 0 32px;font-size:15px;font-family:-apple-system,'Inter Tight';font-weight:600}
.sb i{display:inline-block;width:24px;height:11px;border:1px solid #E6E7E9;border-radius:3px;position:relative}
.sb i:after{content:'';position:absolute;inset:1.5px;background:#E6E7E9;border-radius:1px}
.home{position:absolute;bottom:8px;left:50%;width:134px;height:5px;margin-left:-67px;border-radius:3px;background:#E6E7E9;z-index:30}
.tq{position:absolute;width:4px;height:4px;background:#E6E7E9;z-index:8}
/* top row */
.top{position:absolute;left:16px;right:6px;top:44px;height:44px;display:flex;align-items:center;justify-content:space-between;font-size:11px;color:#8B8F96;z-index:12}
.top .sk{height:44px;padding:0 10px;display:flex;align-items:center;color:#E6E7E9}
/* rail */
.rail{position:absolute;left:0;right:0;height:24px;display:flex;align-items:center;gap:10px;padding:0 16px;font-size:11px;color:#8B8F96;border-top:.5px solid #2A2C30;border-bottom:.5px solid #2A2C30;white-space:nowrap;z-index:10;background:#050506}
.rail b{font-weight:500;color:#E6E7E9}.rail i{flex:1;border-top:.5px dashed #2A2C30;font-style:normal}
/* plate */
.pl{position:absolute;left:0;width:390px;overflow:hidden;background:#0E0F11}
.pl .fl{position:absolute;left:0;right:0;bottom:0;background:#16171A;border-top:.5px solid #2A2C30}
.pl .print{position:absolute;left:16px;width:358px;height:358px;overflow:hidden}
.pl .print img{width:358px;height:358px;display:block}
.pl .car{position:absolute;left:24px;width:342px;z-index:3}
.pl .rf{position:absolute;left:24px;width:342px;z-index:2;transform:scaleY(-1);opacity:.12;-webkit-mask-image:linear-gradient(to top,#000 0,transparent 55%)}
.pl .cs1{position:absolute;left:28px;width:340px;height:28px;border-radius:50%;background:#000;filter:blur(12px);opacity:.85;z-index:2}
.pl .cs2{position:absolute;left:30px;width:320px;height:6px;border-radius:50%;background:#000;filter:blur(2px);z-index:2}
.cap{position:absolute;font-size:11px;color:#8B8F96;z-index:9;white-space:nowrap}
.cap b{color:#E6E7E9;font-weight:500}
/* numeral stage */
.stage{position:absolute;left:0;right:0;overflow:hidden;z-index:6}
.num{position:absolute;left:10px;font-family:'Barlow Condensed';font-weight:800;font-style:italic;font-variant-numeric:tabular-nums lining-nums;letter-spacing:-.03em;line-height:1;white-space:nowrap}
.ghost{color:transparent;-webkit-text-stroke:1px #2A2C30}
.words{position:absolute;left:16px;right:16px;font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase;font-size:28px;line-height:28px;letter-spacing:-.005em;z-index:7;white-space:nowrap}
.words .a{color:#8B8F96}
/* ruler (lives inside the title-block frame) */
.tbw{position:absolute;left:16px;right:16px;top:692px;z-index:12}
.tb{display:grid;grid-template-columns:58% 42%;height:56px;border:.5px solid #E6E7E9;position:relative}
.tb .d{display:flex;align-items:center;justify-content:center;font-size:10px;letter-spacing:.16em;color:#8B8F96;position:relative}
.tb .d b{color:#E6E7E9;font-weight:500}
.tb .a{background:#E6E7E9;color:#050506;display:flex;align-items:center;justify-content:center;gap:10px;font-size:22px;letter-spacing:.02em;font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase}
.t1{position:absolute;top:-3px;left:-3px;width:5px;height:5px;background:#E6E7E9;z-index:3}
.t2{position:absolute;bottom:-3px;right:-3px;width:5px;height:5px;background:#E6E7E9;z-index:3}
.ru{position:relative;height:56px;border:.5px solid #E6E7E9}
.ru svg{position:absolute;left:0;top:0}
.hint{position:absolute;left:16px;right:16px;top:756px;height:20px;display:flex;justify-content:space-between;font-size:9px;color:#8B8F96;z-index:12}
/* Studio chrome */
.mast{position:absolute;left:16px;right:16px;top:44px;height:116px;padding-top:8px;display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:12px;z-index:11}
.mast h1{font-family:'Barlow Condensed';font-weight:700;font-size:52px;line-height:48px;text-transform:uppercase}
.mast .c{text-align:right;font-size:12px;color:#8B8F96;line-height:16px}
.mast .c .n{font-size:32px;line-height:28px;color:#E6E7E9;display:block;margin-bottom:2px}
.lm{position:absolute;left:16px;right:16px;top:424px;height:64px;display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:6px;z-index:6}
.lm .n{font-size:68px;line-height:.8;letter-spacing:-.025em;margin-left:-3px;color:transparent;-webkit-text-stroke:1px #2A2C30}
.line{position:absolute;left:16px;right:16px;top:512px;font-size:15px;line-height:20px;color:#8B8F96;border-top:.5px solid #2A2C30;padding-top:16px;z-index:6}
.line span{color:#E6E7E9}
.idx{position:absolute;left:0;right:0;top:764px;height:80px;background:#050506;border-top:.5px solid #2A2C30;display:grid;grid-template-columns:1fr 1fr 1fr;z-index:12}
.idx a{display:block;padding:12px 16px 0;height:58px;color:#8B8F96;text-decoration:none;border-right:.5px solid #2A2C30;position:relative}
.idx a:last-child{border-right:0}
.idx a .n{font-size:22px;line-height:1;display:block;color:transparent;-webkit-text-stroke:1px #8B8F96}
.idx a .l{font-size:12px;letter-spacing:.02em;margin-top:4px;display:block}
.idx a.on{color:#E6E7E9}.idx a.on .n{color:#E6E7E9;-webkit-text-stroke:0}
.idx a.on:before{content:'';position:absolute;left:0;right:0;top:-1px;height:2px;background:#E6E7E9}
.idx a.off{color:#2A2C30}.idx a.off .n{-webkit-text-stroke:1px #2A2C30}
"""

SB = '<div class="sb"><span>9:41</span><span style="display:flex;gap:6px;align-items:center"><svg width="17" height="11"><rect x="0" y="7" width="3" height="4" fill="#E6E7E9"/><rect x="4.5" y="5" width="3" height="6" fill="#E6E7E9"/><rect x="9" y="2.5" width="3" height="8.5" fill="#E6E7E9"/><rect x="13.5" y="0" width="3" height="11" fill="#E6E7E9"/></svg><i></i></span></div>'

def page(title, body, extra_css=''):
    return f"""<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=390"><title>{title}</title><style>
@import url('{FONTS}');{CSS}{extra_css}</style></head><body>{SB}{body}<div class="home"></div></body></html>"""

# ---------- geometry ----------
PT, PB = 112, 536          # take plate
FLOOR = 344                # plate-relative floor top in the take plate (Studio: 206 of 240)
CAR_TOP = 202              # plate-relative top of cutout (342 wide, 149 tall)
PRINT_TOP = CAR_TOP - 168  # hero photo placed so its car sits exactly on the cutout

def ticks(top, bottom, left=0, right=390, inset=10):
    h = bottom - top
    s = ''
    for x, y in [(left+inset, top+inset), (right-inset-4, top+inset), (left+inset, bottom-inset-4), (right-inset-4, bottom-inset-4)]:
        s += f'<span class="tq" style="left:{x}px;top:{y}px"></span>'
    return s

def protractor(x, y, r=92, show_val=False):
    # ground line, 34° ray and hatched wedge, bone (not orange: light is not being edited here)
    import math
    a = math.radians(34)
    ex, ey = x + r*math.cos(a), y - r*math.sin(a)
    hatch = (f'<defs><pattern id="h" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="5" stroke="#8B8F96" stroke-width=".7"/></pattern></defs>'
             f'<polygon points="{x},{y} {ex:.1f},{y} {ex:.1f},{ey:.1f}" fill="url(#h)"/>')
    arc_r = 40
    ax, ay = x + arc_r*math.cos(a), y - arc_r*math.sin(a)
    return f'''<svg style="position:absolute;left:0;top:0;z-index:4" width="390" height="440">
<line x1="{x}" y1="{y}" x2="{x+r+18}" y2="{y}" stroke="#E6E7E9" stroke-width="1"/>
{hatch}
<line x1="{x}" y1="{y}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#E6E7E9" stroke-width="1"/>

<rect x="{x-2}" y="{y-2}" width="4" height="4" fill="#E6E7E9"/>
</svg>'''

def plate(top, bottom, inner='', bg=True):
    st = f'top:{top}px;height:{bottom-top}px;' + ('' if bg else 'background:transparent;')
    return f'<div class="pl" style="{st}">{inner}</div>' + ticks(top, bottom)

def car_layers(floor=FLOOR, car_top=CAR_TOP, car_op=1, shadow=1, reflect=True, floor_on=True, floor_op=1):
    s = ''
    if floor_on:
        s += f'<div class="fl" style="top:{floor}px;opacity:{floor_op}"></div>'
    if shadow:
        s += f'<div class="cs1" style="top:{floor-12}px;opacity:{.85*shadow}"></div><div class="cs2" style="top:{floor}px;opacity:{shadow}"></div>'
    if car_op:
        s += f'<img class="car" style="top:{car_top}px;opacity:{car_op}" src="{IMG}cutout-front34.png" alt="Sedan, cut out">'
        if reflect:
            s += f'<div style="position:absolute;left:0;right:0;top:{floor}px;bottom:0;overflow:hidden;z-index:2"><img class="rf" style="top:{car_top+149-floor-7+149-149}px;top:-2px;opacity:{.12*car_op}" src="{IMG}cutout-front34.png" alt=""></div>'
    return s

# ---------- ruler ----------
STAGES = [(0, 'Shot'), (10, 'Cutout'), (20, 'Light'), (30, '0001')]
def ruler(pos, compress=0):
    """Tolerance ruler 0–30, one unit = one step of the take. pos = current value."""
    W, H = 357, 56
    x0, x1 = 20, W-20
    u = (x1-x0)/30
    base = 30
    s = f'<svg width="{W}" height="{H}">'
    for i in range(31):
        x = x0 + i*u
        major = i % 5 == 0
        lab = i % 10 == 0
        h = 16 if lab else (10 if major else 5)
        # fade toward the ends like the approved tolerance ruler
        col = '#E6E7E9' if lab else ('#8B8F96' if major else '#2A2C30' if i > pos else '#8B8F96')
        s += f'<line x1="{x:.1f}" y1="{base-h}" x2="{x:.1f}" y2="{base}" stroke="{col}" stroke-width="{1 if lab else .75}"/>'
    s += f'<line x1="{x0}" y1="{base}" x2="{x1}" y2="{base}" stroke="#8B8F96" stroke-width=".5"/>'
    for v, name in STAGES:
        x = x0 + v*u
        anchor = 'start' if v == 0 else ('end' if v == 30 else 'middle')
        on = v <= pos
        s += f'<text x="{x:.1f}" y="{base+16}" text-anchor="{anchor}" font-family="Martian Mono" font-size="9" letter-spacing="1.1" fill="{"#E6E7E9" if on else "#8B8F96"}">{name.upper()}</text>'
    # orange: was→now segment + thumb (D16 ruler pattern). 2 marks.
    xp = x0 + pos*u
    if pos > 0:
        s += f'<rect x="{x0}" y="{base-1}" width="{xp-x0:.1f}" height="2" fill="#FF4F12"/>'
    s += f'<line x1="{xp:.1f}" y1="{base-20}" x2="{xp:.1f}" y2="{base+1}" stroke="#FF4F12" stroke-width="1.5"/><rect x="{xp-4:.1f}" y="{base-26}" width="8" height="8" fill="#FF4F12"/>'
    s += '</svg>'
    return f'<div class="tbw"><div class="ru"><span class="t1"></span><span class="t2"></span>{s}</div></div>'

def titleblock(label='New entry <span style="font-family:Inter Tight">+</span>', cell_w=42):
    return f'<div class="tbw"><div class="tb" style="grid-template-columns:{100-cell_w}% {cell_w}%"><span class="t1"></span><span class="t2"></span><div class="d m">Next&nbsp;·&nbsp;<b>0001</b></div><div class="a">{label}</div></div></div>'

def hint(left='Drag the ruler', right='or tap'):
    return f'<div class="hint m"><span>{left}</span><span>{right}</span></div>'

def topbar(skip=True, left='Car studio'):
    return f'<div class="top m"><span>{left}</span>' + ('<span class="sk">Skip</span>' if skip else '') + '</div>'

def rail(y, left, right):
    return f'<div class="rail m" style="top:{y}px"><b>{left}</b><i></i>{right}</div>'

WIN_T, WIN_H = 580, 110   # odometer window: numerals roll vertically inside it
def stage(numerals, words=None):
    s = f'<div class="stage" style="top:{WIN_T}px;height:{WIN_H}px">{numerals}</div>'
    if words:
        a, b = words
        s += f'<div class="words" style="top:548px"><span>{a}</span> <span class="a">{b}</span></div>'
    return s

def num(txt, size=132, y=0, cls='', extra=''):
    return f'<span class="num {cls}" style="font-size:{size}px;top:{y}px;{extra}">{txt}</span>'

DASH = '<b style="color:#2A2C30">—</b>'
def values(sc=None, sh=None, lt=None):
    f = lambda k, v: f'{k} ' + (f'<b>{v}</b>' if v else DASH)
    return ' · '.join([f('SC', sc), f('SH', sh), f('LT', lt)])

Y0 = -19  # Barlow 800i at 132: cap top .19em -> y 586, baseline .90em -> y 680 (12 pt above the title block)
frames = {}
WINDOW = f'<div style="position:absolute;left:0;right:0;top:{WIN_T}px;height:{WIN_H}px;z-index:5"></div>'

# 01 · native launch: solid Void, plate mark (crop corners + ground + 34° ray) inside a 96 pt box.
mark = '''<svg style="position:absolute;left:147px;top:374px" width="96" height="96">
<g stroke="#E6E7E9" stroke-width="1.5" fill="none">
<path d="M0 16V0H16"/><path d="M80 0H96V16"/><path d="M0 80V96H16"/><path d="M96 80V96H80"/></g>
<rect x="10" y="10" width="4" height="4" fill="#E6E7E9"/><rect x="82" y="10" width="4" height="4" fill="#E6E7E9"/>
<rect x="10" y="82" width="4" height="4" fill="#E6E7E9"/><rect x="82" y="82" width="4" height="4" fill="#E6E7E9"/>
<line x1="20" y1="60" x2="76" y2="60" stroke="#E6E7E9" stroke-width="1"/>
<line x1="20" y1="60" x2="62" y2="31.7" stroke="#8B8F96" stroke-width="1"/>
</svg>'''
frames['01-launch'] = page('Launch', mark + '<div class="m" style="position:absolute;left:0;right:0;top:772px;text-align:center;font-size:11px;color:#8B8F96">Car studio</div>')

# 02 · the mark opens: corners travel to the take plate, ground line becomes the floor, ruler frame draws.
def open_frame(t):
    # t 0..1 from mark box (147,374)-(243,470) to plate (0,112)-(390,536)
    L = 147 + (0-147)*t; R = 243 + (390-243)*t; T = 374 + (PT-374)*t; B = 470 + (PB-470)*t
    corners = f'''<svg style="position:absolute;left:0;top:0;z-index:9" width="390" height="844"><g stroke="#E6E7E9" stroke-width="1.5" fill="none" opacity=".9">
<path d="M{L} {T+16}V{T}H{L+16}"/><path d="M{R-16} {T}H{R}V{T+16}"/><path d="M{L} {B-16}V{B}H{L+16}"/><path d="M{R} {B-16}V{B}H{R-16}"/></g>
<g stroke="#2A2C30" stroke-width=".5" stroke-dasharray="2 3"><line x1="147" y1="374" x2="{L}" y2="{T}"/><line x1="243" y1="374" x2="{R}" y2="{T}"/><line x1="147" y1="470" x2="{L}" y2="{B}"/><line x1="243" y1="470" x2="{R}" y2="{B}"/></g>
<line x1="{L+20}" y1="{T+(B-T)*(FLOOR/424)}" x2="{R-20}" y2="{T+(B-T)*(FLOOR/424)}" stroke="#E6E7E9" stroke-width=".75"/></svg>'''
    corners += ticks(T, B, L, R)
    return corners
frames['02-open'] = page('Mark opens', open_frame(.62) + '<div class="tbw" style="opacity:.0"></div>' +
    ruler(0).replace('class="ru"','class="ru" style="border-color:transparent;clip-path:inset(0 42% 0 0);opacity:.6"').replace('#FF4F12','#050506'))

# 03 · photo lands in the plate (welcome)
def take_plate(inner):
    return plate(PT, PB, inner)
print_img = f'<div class="print" style="top:{PRINT_TOP}px"><img src="{IMG}hero-front34.png" alt="A red sedan, as shot outdoors"></div>'
frames['03-photo'] = page('One photo', topbar() + rail(88, 'As shot', values()) + take_plate(print_img) +
    stage(num('1', y=Y0), ('One photo.', 'As shot.')) + WINDOW + ruler(0) + hint())

# 04 · lifting the background (mid-scrub, keyframe): upward wipe, numeral rolls 1→0
WIPE = 250
lift = (f'<div style="position:absolute;left:0;right:0;top:0;height:{WIPE}px;overflow:hidden;z-index:5">{print_img}</div>'
        + car_layers(floor_on=False, shadow=0, reflect=False)
        + f'<div style="position:absolute;left:16px;width:358px;top:{WIPE}px;border-top:1px solid #E6E7E9;z-index:6"></div>'
        + f'<span class="tq" style="left:12px;top:{WIPE-2}px;z-index:7"></span><span class="tq" style="left:374px;top:{WIPE-2}px;z-index:7"></span>')
frames['04-lift'] = page('Lifting the background', topbar() + rail(88, 'Cutout', values()) + take_plate(lift) +
    stage(num('1', y=-14-70, extra='opacity:.35') + num('0', y=-14+62)) , '') .replace('</body>', '</body>')
frames['04-lift'] = page('Lifting the background', topbar() + rail(88, 'Cutout', values()) + take_plate(lift) +
    stage(num('1', y=Y0-66, extra='color:#2A2C30') + num('0', y=Y0+44), ('Brush strokes.', 'None needed.')) + WINDOW + ruler(6) + hint())

# 05 · cutout done
frames['05-cutout'] = page('Cutout', topbar() + rail(88, 'Cutout', values()) + take_plate(car_layers(floor_on=False, shadow=0, reflect=False)) +
    stage(num('0', y=Y0), ('Brush strokes.', 'None needed.')) + WINDOW + ruler(10) + hint())

# 06 · floor, contact shadow, 34° light: the studio arrives
studio_in = car_layers() + protractor(26, 112) + f'<span class="cap m" style="left:24px;top:12px">05 Graphite cyc · <b>5600K</b></span>'
frames['06-light'] = page('Light', topbar() + rail(88, 'Studio', values('5600K', '64', '34°')) + take_plate(studio_in) +
    stage(num('34°', y=Y0), ('Key light.', 'Measured.')) + WINDOW + ruler(20) + hint())

# 07 · get started: car lifted out, plate empty and lit, ruler has become the title block
empty_in = car_layers(car_op=0, shadow=.7) + f'<img class="car" style="top:{CAR_TOP-28}px;opacity:.14" src="{IMG}cutout-front34.png" alt="">' + f'<span class="cap m" style="left:24px;top:12px">No entries · Plate <b>00</b></span>'
frames['07-yours'] = page('Yours', topbar(skip=False) + rail(88, '0000', 'No&nbsp;entries') + take_plate(empty_in) +
    stage(num('0001', y=Y0, cls='ghost', extra='-webkit-text-stroke:1.5px #8B8F96'), ('Your first', 'entry.')) + WINDOW + titleblock())

# 08 · settle (keyframe ~60%): plate closes to y184–424, masthead and index arrive, numeral shrinks to the 0001 slot
t = .6
pt, pb = PT + (184-PT)*t, PB + (424-PB)*t
fl = FLOOR + (206-FLOOR)*t
ry = 88 + (160-88)*t
settle = (f'<div style="position:absolute;left:0;right:0;top:44px;height:{ry-44}px;overflow:hidden;z-index:11"><div class="mast" style="top:0"><h1>Studio<br><span style="color:#8B8F96">ledger</span></h1><div class="c"><span class="n">00</span>entries</div></div></div>'
          + rail(ry, '0000', 'No&nbsp;entries')
          + plate(pt, pb, f'<div class="fl" style="top:{fl}px"></div><span class="cap m" style="left:24px;top:12px">No entries · Plate <b>00</b></span>')
          + f'<span class="num ghost" style="left:{10+(13-10)*t:.1f}px;font-size:{132+(68-132)*t:.1f}px;top:{(586+(434-586)*t) - .19*(132+(68-132)*t):.1f}px;-webkit-text-stroke:1px #55585e">0001</span>'
          + f'<span class="m" style="position:absolute;right:16px;top:{(586+(434-586)*t) + .71*(132+(68-132)*t) - 14:.1f}px;font-size:11px;color:#8B8F96;opacity:{t*t:.2f}">Your first entry</span>'
          + titleblock()
          + f'<nav class="idx" style="top:{764+(1-t)*24}px;opacity:{t}"><a class="on"><span class="n">01</span><span class="l">Studio</span></a><a class="off"><span class="n">02</span><span class="l">Edit</span></a><a class="off"><span class="n">03</span><span class="l">Scenes</span></a></nav>')
frames['08-settle'] = page('Settle', settle)

# 09 · landing ST-01 (content unchanged from the approved empty Studio)
land = ('<div class="mast"><h1>Studio<br><span style="color:#8B8F96">ledger</span></h1><div class="c"><span class="n">00</span>entries</div></div>'
        + rail(160, '0000', 'No&nbsp;entries')
        + plate(184, 424, '<div class="fl" style="top:206px"></div><span class="cap m" style="left:24px;top:12px">No entries · Plate <b>00</b></span>')
        + '<div class="lm"><span class="n">0001</span><span class="m" style="font-size:11px;color:#8B8F96;text-align:right">Your first entry</span></div>'
        + '<div class="line"><span>Photograph a car.</span> We do the studio.</div>'
        + titleblock()
        + '<nav class="idx"><a class="on"><span class="n">01</span><span class="l">Studio</span></a><a class="off"><span class="n">02</span><span class="l">Edit</span></a><a class="off"><span class="n">03</span><span class="l">Scenes</span></a></nav>')
frames['09-studio'] = page('Studio · empty', land)

# 10 · returning launch: mark corners fly straight to the open entry's plate; ledger fills in around it
ret = ('<iframe src="../../ledger-evo/final/home.html" style="position:absolute;inset:0;width:390px;height:844px;border:0;z-index:1"></iframe>'
       + '<div style="position:absolute;left:0;right:0;top:44px;height:140px;background:#050506;opacity:.72;z-index:5"></div>'
       + '<div style="position:absolute;left:0;right:0;top:424px;bottom:0;background:#050506;opacity:.72;z-index:5"></div>')
frames['10-returning'] = page('Returning launch', ret)

for name, html in frames.items():
    with open(os.path.join(HERE, name + '.html'), 'w') as f:
        f.write(html)
print('\n'.join(frames))
