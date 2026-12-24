# D · Final first impression (B spine + C light beat + A copy). Writes NN-name.html here.
# Grid (pt): top row 44–88 · rail 88–112 · plate 112–496 · words 508 · readout window 544–624
#            · key-light ruler band 636–684 (48 pt hit area) · title block 692–748 · index 764 (Studio only)
import os, math, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = '../../../img/'
CUT = IMG + 'cutout-front34.png'
FONTS = "https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,700;1,800&family=Inter+Tight:wght@400;600&family=Martian+Mono:wght@400;500&display=block"
OR, BONE, ALLOY, GRAPH, CARBON, VOID = '#FF4F12', '#E6E7E9', '#8B8F96', '#2A2C30', '#0E0F11', '#050506'

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:390px;height:844px;background:#050506;color:#E6E7E9;overflow:hidden}
body{position:relative;font-family:'Inter Tight',sans-serif;font-weight:600}
.m{font-family:'Martian Mono';font-weight:400;text-transform:uppercase;letter-spacing:.12em}
.n{font-family:'Barlow Condensed';font-weight:800;font-style:italic;font-variant-numeric:tabular-nums lining-nums}
.sb{position:absolute;top:0;left:0;right:0;z-index:30;height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 28px 0 32px;font-size:15px;font-family:-apple-system,'Inter Tight';font-weight:600}
.sb i{display:inline-block;width:24px;height:11px;border:1px solid #E6E7E9;border-radius:3px;position:relative}
.sb i:after{content:'';position:absolute;inset:1.5px;background:#E6E7E9;border-radius:1px}
.home{position:absolute;bottom:8px;left:50%;width:134px;height:5px;margin-left:-67px;border-radius:3px;background:#E6E7E9;z-index:30}
.tq{position:absolute;width:4px;height:4px;background:#E6E7E9;z-index:8}
.top{position:absolute;left:16px;right:6px;top:44px;height:44px;display:flex;align-items:center;justify-content:space-between;font-size:11px;color:#8B8F96;z-index:12}
.top .sk{height:44px;padding:0 10px;display:flex;align-items:center;color:#E6E7E9}
.rail{position:absolute;left:0;right:0;height:24px;display:flex;align-items:center;gap:10px;padding:0 16px;font-size:11px;color:#8B8F96;border-top:.5px solid #2A2C30;border-bottom:.5px solid #2A2C30;white-space:nowrap;z-index:10;background:#050506}
.rail b{font-weight:500;color:#E6E7E9}.rail i{flex:1;border-top:.5px dashed #2A2C30;font-style:normal}
.pl{position:absolute;left:0;width:390px;overflow:hidden;background:#0E0F11}
.pl .fl{position:absolute;left:0;right:0;bottom:0;background:#16171A;border-top:.5px solid #2A2C30}
.pl .print{position:absolute;left:16px;width:358px;height:346px;overflow:hidden;z-index:3}
.pl .print img{width:358px;height:358px;display:block}
.pl .car{position:absolute;left:24px;width:342px;z-index:4}
.cap{position:absolute;font-size:11px;color:#8B8F96;z-index:9;white-space:nowrap}
.cap b{color:#E6E7E9;font-weight:500}
.hl{position:absolute;left:16px;right:16px;font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase;font-size:42px;line-height:40px;letter-spacing:-.005em;z-index:7}
.hl span{display:block}.hl .a{color:#8B8F96}
.words{position:absolute;left:16px;right:16px;top:508px;font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase;font-size:28px;line-height:28px;z-index:7;white-space:nowrap}
.words .a{color:#8B8F96}
.ro{position:absolute;left:0;right:0;top:544px;height:80px;overflow:hidden;z-index:6}
.tbw{position:absolute;left:16px;right:16px;top:692px;z-index:12}
.tb{display:grid;height:56px;border:.5px solid #E6E7E9;position:relative}
.tb .d{display:flex;align-items:center;justify-content:center;font-size:10px;letter-spacing:.16em;color:#8B8F96;position:relative;white-space:nowrap}
.tb .d b{color:#E6E7E9;font-weight:500}
.tb .a{background:#E6E7E9;color:#050506;display:flex;align-items:center;justify-content:center;gap:10px;font-size:22px;letter-spacing:.02em;font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase;white-space:nowrap}
.t1{position:absolute;top:-3px;left:-3px;width:5px;height:5px;background:#E6E7E9;z-index:3}
.t2{position:absolute;bottom:-3px;right:-3px;width:5px;height:5px;background:#E6E7E9;z-index:3}
.mast{position:absolute;left:16px;right:16px;top:44px;height:116px;padding-top:8px;display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:12px;z-index:11}
.mast h1{font-family:'Barlow Condensed';font-weight:700;font-size:52px;line-height:48px;text-transform:uppercase}
.mast .c{text-align:right;font-size:12px;color:#8B8F96;line-height:16px}
.mast .c .n{font-size:32px;line-height:28px;color:#E6E7E9;display:block;margin-bottom:2px}
.line{position:absolute;left:16px;right:16px;top:512px;font-size:15px;line-height:20px;color:#8B8F96;border-top:.5px solid #2A2C30;padding-top:16px;z-index:6}
.line span{color:#E6E7E9}
.idx{position:absolute;left:0;right:0;top:764px;height:80px;background:#050506;border-top:.5px solid #2A2C30;display:grid;grid-template-columns:1fr 1fr 1fr;z-index:12}
.idx a{display:block;padding:12px 16px 0;height:58px;color:#8B8F96;border-right:.5px solid #2A2C30;position:relative}
.idx a:last-child{border-right:0}
.idx a .n{font-size:22px;line-height:1;display:block;color:transparent;-webkit-text-stroke:1px #8B8F96}
.idx a .l{font-size:12px;letter-spacing:.02em;margin-top:4px;display:block}
.idx a.on{color:#E6E7E9}.idx a.on .n{color:#E6E7E9;-webkit-text-stroke:0}
.idx a.on:before{content:'';position:absolute;left:0;right:0;top:-1px;height:2px;background:#E6E7E9}
.idx a.off{color:#2A2C30}.idx a.off .n{-webkit-text-stroke:1px #2A2C30}
"""
SB = '<div class="sb"><span>9:41</span><span style="display:flex;gap:6px;align-items:center"><svg width="17" height="11"><rect x="0" y="7" width="3" height="4" fill="#E6E7E9"/><rect x="4.5" y="5" width="3" height="6" fill="#E6E7E9"/><rect x="9" y="2.5" width="3" height="8.5" fill="#E6E7E9"/><rect x="13.5" y="0" width="3" height="11" fill="#E6E7E9"/></svg><i></i></span></div>'

def page(title, body):
    return f"""<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=390"><title>{title}</title><style>
@import url('{FONTS}');{CSS}</style></head><body>{SB}{body}<div class="home"></div></body></html>"""

# ---------- geometry ----------
PT, PB = 112, 496            # take plate (384 tall)
PH = PB - PT
FLOOR = 330                  # plate-relative floor top
CAR_TOP = FLOOR + 7 - 149    # cutout 342×149, wheels 7 pt below the floor line (as in the approved Studio plate)
PRINT_TOP = CAR_TOP - 168    # the as-shot photo is placed so its car sits exactly on the cutout

def ticks(top, bottom, left=0, right=390, inset=10):
    return ''.join(f'<span class="tq" style="left:{x}px;top:{y}px"></span>' for x, y in
                   [(left+inset, top+inset), (right-inset-4, top+inset), (left+inset, bottom-inset-4), (right-inset-4, bottom-inset-4)])

def plate(top, bottom, inner):
    return f'<div class="pl" style="top:{top}px;height:{bottom-top}px">{inner}</div>' + ticks(top, bottom)

def topbar(skip=True):
    return '<div class="top m"><span>Car studio</span>' + ('<span class="sk">Skip</span>' if skip else '') + '</div>'

def rail(y, left, right):
    return f'<div class="rail m" style="top:{y}px"><b>{left}</b><i></i>{right}</div>'

DASH = '<b style="color:#2A2C30">—</b>'
def values(sc=None, sh=None, lt=None, lt_col=BONE):
    f = lambda k, v, c=BONE: f'{k} ' + (f'<b style="color:{c}">{v}</b>' if v else DASH)
    return ' · '.join([f('SC', sc), f('SH', sh), f('LT', lt, lt_col)])

def titleblock(data, action, split=58):
    return (f'<div class="tbw"><div class="tb" style="grid-template-columns:{split}% {100-split}%"><span class="t1"></span><span class="t2"></span>'
            f'<div class="d m">{data}</div><div class="a">{action}</div></div></div>')

# ---------- the light (faked in CSS; see NOTES) ----------
def lit_car(elev, active=False):
    """elev = key elevation in degrees, 0 = key off. Base = ambient exposure; a lit copy is masked
    along the light direction (from upper left, perpendicular to the ray); the cast shadow falls to the
    right and shortens as elevation rises: length = h / tan(elev) × 0.25 (floor foreshortening)."""
    s = '<div class="fl" style="top:%dpx"></div>' % FLOOR
    # contact occlusion (always) — the car touches the floor
    s += f'<div style="position:absolute;left:34px;width:322px;top:{FLOOR-3}px;height:6px;border-radius:50%;background:#000;filter:blur(2px);z-index:3"></div>'
    k = min(elev/34, 1)
    if elev > 0:
        L = 110 / math.tan(math.radians(elev)) * .25
        # cast shadow: from under the car toward the right
        s += (f'<div style="position:absolute;left:{60+L*.3:.0f}px;width:{300+L:.0f}px;top:{FLOOR-10}px;height:{22+L*.08:.0f}px;'
              f'border-radius:50%;background:#000;filter:blur({10+L*.06:.0f}px);opacity:{.55+.3*k:.2f};z-index:3"></div>')
        # floor reflection grows with the key
        s += (f'<div style="position:absolute;left:0;right:0;top:{FLOOR}px;bottom:0;overflow:hidden;z-index:2">'
              f'<img style="position:absolute;left:24px;width:342px;top:-2px;transform:scaleY(-1);opacity:{.12*k:.2f};'
              f'-webkit-mask-image:linear-gradient(to top,#000 0,transparent 55%)" src="{CUT}" alt=""></div>')
    s += f'<img class="car" style="top:{CAR_TOP}px" src="{CUT}" alt="Sedan, cut out">'
    if elev > 0:
        # raking key: lit copy revealed from the light side; the mask edge sits perpendicular to a 34° ray
        # light travels down-right at `elev` below horizontal -> CSS angle 90+elev; lit share grows with elevation
        stop = 30 + 45*k
        s += (f'<img class="car" style="top:{CAR_TOP}px;z-index:5;filter:brightness({1+.26*k:.2f}) contrast(1.03);'
              f'-webkit-mask-image:linear-gradient({90+elev:.0f}deg,#000 0,#000 {stop-14:.0f}%,transparent {stop+12:.0f}%)" src="{CUT}" alt="">')
    return s

def key_ray(elev, col):
    """Floor datum in the narrow space ahead of the bumper."""
    ex, ey = 25.75, FLOOR  # 12 pt minimum clearance at 34 degrees
    a = math.radians(elev)
    sx, sy = 0, ey - ex*math.tan(a)
    r = 22
    ax, ay = ex - r*math.cos(a), ey - r*math.sin(a)
    hatch = (f'<defs><pattern id="h" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             f'<line x1="0" y1="0" x2="0" y2="5" stroke="{ALLOY}" stroke-width=".7"/></pattern></defs>'
             f'<polygon points="{ex},{ey} {ex-r},{ey} {ax:.1f},{ay:.1f}" fill="url(#h)"/>')
    return (f'<svg style="position:absolute;left:0;top:0;z-index:7" width="390" height="{PH}">{hatch}'
            f'<line x1="0" y1="{ey}" x2="{ex}" y2="{ey}" stroke="{BONE}" stroke-width=".75"/>'
            f'<line x1="{sx}" y1="{sy:.1f}" x2="{ex}" y2="{ey}" stroke="{col}" stroke-width="1"/>'
            f'<rect x="{ex-2}" y="{ey-2}" width="4" height="4" fill="{BONE}"/></svg>')

# ---------- key-elevation ruler (band 636–684) ----------
def ruler(val, active=False, target=34):
    W, x0, x1, base = 390, 16, 374, 660
    u = (x1-x0)/90
    s = f'<svg style="position:absolute;left:0;top:636px;z-index:12" width="{W}" height="48" viewBox="0 636 390 48">'
    for i in range(0, 91, 2):
        x = x0 + i*u
        major = i % 10 == 0
        h = 12 if major else 6
        col = ALLOY if (major or i <= val) else GRAPH
        s += f'<line x1="{x:.1f}" y1="{base-h}" x2="{x:.1f}" y2="{base}" stroke="{col}" stroke-width="{.9 if major else .6}"/>'
    s += f'<line x1="{x0}" y1="{base}" x2="{x1}" y2="{base}" stroke="{ALLOY}" stroke-width=".5"/>'
    # target outline (bone) until reached
    xt = x0 + target*u
    if val < target:
        s += f'<rect x="{xt-3.5:.1f}" y="{base-24.5}" width="7" height="7" fill="none" stroke="{BONE}" stroke-width="1"/><line x1="{xt:.1f}" y1="{base-17}" x2="{xt:.1f}" y2="{base}" stroke="{BONE}" stroke-width=".75" stroke-dasharray="2 2"/>'
    xp = x0 + val*u
    c = OR if active else BONE
    if active and val > 0:
        s += f'<rect x="{x0}" y="{base-1}" width="{xp-x0:.1f}" height="2" fill="{OR}"/>'
    s += f'<line x1="{xp:.1f}" y1="{base-18}" x2="{xp:.1f}" y2="{base+1}" stroke="{c}" stroke-width="1.5"/><rect x="{xp-4:.1f}" y="{base-26}" width="8" height="8" fill="{c}"/>'
    lab = 'font-family="Martian Mono" font-size="9" letter-spacing="1.1"'
    s += f'<text x="{x0}" y="{base+16}" {lab} fill="{ALLOY}">0° · FLOOR</text>'
    s += f'<text x="195" y="{base+16}" text-anchor="middle" {lab} fill="{BONE}">KEY ELEVATION</text>'
    s += f'<text x="{x1}" y="{base+16}" text-anchor="end" {lab} fill="{ALLOY}">OVERHEAD · 90°</text>'
    return s + '</svg>'

# ---------- readout (window 544–624) ----------
def readout(v, unit='°'):
    main = f'<span class="n" style="position:absolute;left:12px;top:{-21}px;font-size:112px;line-height:1;letter-spacing:-.03em">{v:02d}<span style="font-size:56px;vertical-align:top;position:relative;top:10px">{unit}</span></span>'
    return f'<div class="ro">{main}</div>'

def word_hero(txt):
    # a word, not a number: upright Barlow 700, cap height = readout cap height
    return f'<div class="ro"><span style="position:absolute;left:14px;top:-25px;font-family:Barlow Condensed;font-weight:700;font-size:114px;line-height:1;text-transform:uppercase;letter-spacing:-.01em">{txt}</span></div>'

frames = {}

# 01 · native launch
MARK = '''<svg style="position:absolute;left:147px;top:374px" width="96" height="96">
<g stroke="#E6E7E9" stroke-width="1.5" fill="none"><path d="M0 16V0H16"/><path d="M80 0H96V16"/><path d="M0 80V96H16"/><path d="M96 80V96H80"/></g>
<rect x="10" y="10" width="4" height="4" fill="#E6E7E9"/><rect x="82" y="10" width="4" height="4" fill="#E6E7E9"/>
<rect x="10" y="82" width="4" height="4" fill="#E6E7E9"/><rect x="82" y="82" width="4" height="4" fill="#E6E7E9"/>
<line x1="20" y1="60" x2="76" y2="60" stroke="#E6E7E9" stroke-width="1"/>
<line x1="20" y1="60" x2="62" y2="31.7" stroke="#8B8F96" stroke-width="1"/></svg>'''
BRAND = '<div class="m" style="position:absolute;left:0;right:0;top:772px;text-align:center;font-size:11px;color:#8B8F96">Car studio</div>'
frames['01-launch'] = page('Launch', MARK + BRAND)

# 02 · ident keyframe (≤ 600 ms): corners open to the take plate, ground line becomes the floor. Nothing else.
t = .62
L, R, T, B = 147*(1-t), 243+(390-243)*t, 374+(PT-374)*t, 470+(PB-470)*t
fy = T + (B-T)*(FLOOR/PH)
ident = (f'<svg style="position:absolute;left:0;top:0;z-index:9" width="390" height="844"><g stroke="#E6E7E9" stroke-width="1.5" fill="none">'
         f'<path d="M{L} {T+16}V{T}H{L+16}"/><path d="M{R-16} {T}H{R}V{T+16}"/><path d="M{L} {B-16}V{B}H{L+16}"/><path d="M{R} {B-16}V{B}H{R-16}"/></g>'
         f'<line x1="{L+20:.1f}" y1="{fy:.1f}" x2="{R-20:.1f}" y2="{fy:.1f}" stroke="#E6E7E9" stroke-width=".75"/></svg>' + ticks(T, B, L, R)
         + f'<div class="m" style="position:absolute;left:0;right:0;top:772px;text-align:center;font-size:11px;color:#8B8F96;opacity:{1-t:.2f}">Car studio</div>')
frames['02-ident'] = page('Ident', ident)

PRINT = f'<div class="print" style="top:{PRINT_TOP}px"><img src="{IMG}hero-front34.png" alt="A red sedan, as shot outdoors"></div>'

# 03 · welcome: the ordinary photo lands. No hero number (nothing is measured yet).
frames['03-photo'] = page('Your photo', topbar() + rail(88, 'As shot', values())
    + plate(PT, PB, PRINT)
    + '<div class="hl" style="top:516px"><span>One photo.</span><span class="a">As you shot it.</span></div>'
    + titleblock('Entry&nbsp;<b>0001</b>&nbsp;·&nbsp;As&nbsp;shot', 'Cut it out <span style="font-family:Inter Tight">→</span>'))

# 04 · cutout (settled): car on Carbon at the same scale, floor arrives, key off. Hold to compare is taught here.
frames['04-cutout'] = page('Cutout', topbar() + rail(88, 'Cutout', values('5600K', '64'))
    + plate(PT, PB, lit_car(0) + f'<span class="cap m" style="left:24px;bottom:14px">Hold&nbsp;·&nbsp;<b>As shot</b></span>')
    + '<div class="words"><span>Background.</span> <span class="a">Removed.</span></div>' + word_hero('Auto')
    + ruler(0) + titleblock('Key&nbsp;<b>off</b>&nbsp;·&nbsp;Target&nbsp;<b>34°</b>', 'Light it <span style="font-family:Inter Tight">→</span>'))

# 05 · dragging the key light (18°): the only frame with orange — segment, thumb, ray (3, all the key light).
frames['05-drag'] = page('Key light · dragging', topbar() + rail(88, 'Light', values('5600K', '64', '18°'))
    + plate(PT, PB, lit_car(18) + key_ray(18, OR))
    + '<div class="words"><span>Key light.</span> <span class="a">Elevation.</span></div>' + readout(18)
    + ruler(18, active=True) + titleblock('Key&nbsp;<b>18°</b>&nbsp;·&nbsp;Target&nbsp;<b>34°</b>', 'Light it <span style="font-family:Inter Tight">→</span>'))

# 06 · lit at 34° (rest): orange 0. The studio's defaults fill the rail. Headline earned.
frames['06-lit'] = page('Calibrated', topbar() + rail(88, 'Studio', values('5600K', '64', '34°'))
    + plate(PT, PB, lit_car(34) + key_ray(34, BONE))
    + '<div class="words"><span class="a">Editing is</span> <span>calibration.</span></div>' + readout(34)
    + ruler(34) + titleblock('Key&nbsp;<b>34°</b>&nbsp;·&nbsp;Set', 'Your car <span style="font-family:Inter Tight">→</span>'))

# 07 · get started: the plate empties cleanly; the ruler has folded into the title block.
frames['07-next'] = page('Your car is next', topbar(skip=False) + rail(88, '0000', 'No&nbsp;entries')
    + plate(PT, PB, f'<div class="fl" style="top:{FLOOR}px"></div><span class="cap m" style="left:16px;top:12px">No entries · Plate <b>00</b></span>')
    + '<div class="hl" style="top:516px"><span>Your car</span><span class="a">is next.</span></div>'
    + titleblock('Next&nbsp;·&nbsp;<b>0001</b>', 'New entry <span style="font-family:Inter Tight">+</span>'))

# 08 · settle keyframe (60%): rail descends and uncovers the masthead; plate closes to 184–424; headline gives way
t = .6
ry = 88 + (160-88)*t
pt, pb = PT + (184-PT)*t, PB + (424-PB)*t
fl = FLOOR + (206-FLOOR)*t
settle = (f'<div style="position:absolute;left:0;right:0;top:44px;height:{ry-44:.0f}px;overflow:hidden;z-index:11"><div class="mast" style="top:0"><h1>Studio<br><span style="color:#8B8F96">ledger</span></h1><div class="c"><span class="n">00</span>entries</div></div></div>'
          + rail(ry, '0000', 'No&nbsp;entries')
          + plate(pt, pb, f'<div class="fl" style="top:{fl:.0f}px"></div><span class="cap m" style="left:16px;top:12px">No entries · Plate <b>00</b></span>')
          + f'<div class="hl" style="top:{516+8*min(1,t/.4):.0f}px;opacity:{max(0,1-t/.4):.2f}"><span>Your car</span><span class="a">is next.</span></div>'
          + f'<div style="position:absolute;left:16px;right:16px;top:{424 + (pb-424):.0f}px;height:64px;display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:6px;opacity:{min(1,max(0,(t-.5)/.14)):.2f};z-index:6"><span class="n" style="font-size:68px;line-height:.8;letter-spacing:-.025em;margin-left:-3px;color:transparent;-webkit-text-stroke:1px #2A2C30">0001</span><span class="m" style="font-size:11px;color:#8B8F96">Your first entry</span></div>'
          + titleblock('Next&nbsp;·&nbsp;<b>0001</b>', 'New entry <span style="font-family:Inter Tight">+</span>')
          + f'<nav class="idx" style="top:{764+(1-t)*24:.0f}px;opacity:{t:.2f}"><a class="on"><span class="n">01</span><span class="l">Studio</span></a><a class="off"><span class="n">02</span><span class="l">Edit</span></a><a class="off"><span class="n">03</span><span class="l">Scenes</span></a></nav>')
frames['08-settle'] = page('Settle', settle)

# 10 · 90 ms mark out through Void, then 90 ms home in. Show the end.
with open(os.path.join(HERE, "../../ledger-evo/final/home.html")) as home:
    frames["10-returning"] = home.read()

for name, html in frames.items():
    with open(os.path.join(HERE, name + '.html'), 'w') as f:
        f.write(html)
# 09 · landing = the reference ST-01, byte for byte
shutil.copy(os.path.join(HERE, '../../onboarding/t02-landing.html'), os.path.join(HERE, '09-studio.html'))
print('ok')
