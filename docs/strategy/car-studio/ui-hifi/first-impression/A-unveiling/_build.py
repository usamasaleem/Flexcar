#!/usr/bin/env python3
"""A · The Unveiling: builds every screen HTML from one scene so the cue frames stay one continuous set."""
import math, os
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = '../../../img/'
TAN = math.tan(math.radians(34))

# Stage geometry (shared by the launch mark and the cue scene)
IMG_TOP = 248            # landscape stand-in, width-fit 390 → 260 tall
FLOOR = 464              # car ground line in the stage = mark ground line
HIT = (139, 388)         # where the 34° key ray lands on the car = the mark's lamp point
PLATE_B = 508            # stage bottom

HEAD = """<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=390"><title>%s</title><style>
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,700;1,800&family=Inter+Tight:wght@400;600&family=Martian+Mono:wght@400;500&display=block');
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:390px;height:844px;background:#050506;color:#E6E7E9;overflow:hidden}
body{position:relative;font-family:'Inter Tight',sans-serif;font-weight:600}
.b{font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase}
.n{font-family:'Barlow Condensed';font-weight:800;font-style:italic;font-variant-numeric:tabular-nums lining-nums}
.m{font-family:'Martian Mono';font-weight:400;text-transform:uppercase;letter-spacing:.12em}
.sb{position:absolute;top:0;left:0;right:0;z-index:30;height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 28px 0 32px;font-size:15px;font-family:-apple-system,'Inter Tight';font-weight:600}
.sb i{display:inline-block;width:24px;height:11px;border:1px solid #E6E7E9;border-radius:3px;position:relative}
.sb i:after{content:'';position:absolute;inset:1.5px;background:#E6E7E9;border-radius:1px}
.home{position:absolute;bottom:8px;left:50%%;width:134px;height:5px;margin-left:-67px;border-radius:3px;background:#E6E7E9;z-index:30}
.tq{position:absolute;width:4px;height:4px;background:#E6E7E9;z-index:6}
/* stage */
.stage{position:absolute;left:0;top:0;width:390px;height:"""+str(PLATE_B)+"""px;overflow:hidden;background:#050506}
.stage img{position:absolute;left:0;top:"""+str(IMG_TOP)+"""px;width:390px;height:260px;display:block}
.stage img.ph{-webkit-mask-image:linear-gradient(#0000 0,#000 34%%);mask-image:linear-gradient(#0000 0,#000 34%%)}
.stage img.co{left:12.7px;top:"""+str(IMG_TOP+100.3)+"""px;width:365.6px;height:117px}
.floor{position:absolute;left:0;right:0;top:"""+str(FLOOR)+"""px;border-top:.5px dashed #2A2C30;z-index:3}
.ray{position:absolute;height:0;border-top:1px solid #8B8F96;transform-origin:0 0;z-index:5}
.ray.live{border-top-color:#FF4F12}
.hit{position:absolute;width:5px;height:5px;margin:-2.5px 0 0 -2.5px;background:#E6E7E9;z-index:6}
.lab{position:absolute;font-size:11px;color:#8B8F96;z-index:6;white-space:nowrap}
.lab b{color:#E6E7E9;font-weight:500}
.top{position:absolute;left:16px;right:6px;top:44px;height:44px;display:flex;align-items:center;justify-content:space-between;font-size:11px;color:#8B8F96;z-index:12}
.top b{color:#E6E7E9;font-weight:500}
.skip{height:44px;padding:0 10px;display:flex;align-items:center;color:#E6E7E9}
/* rolling cue numeral */
.roll{position:absolute;left:0;right:0;top:92px;height:196px;overflow:hidden;z-index:4}
.roll .n{position:absolute;top:-10px;font-size:212px;line-height:200px;letter-spacing:-.03em}
.roll .g{color:transparent;-webkit-text-stroke:1px #2A2C30}
.roll .k{position:absolute;font-size:11px;color:#8B8F96}
/* cue sheet */
.lh{position:absolute;left:0;right:0;top:508px;height:24px;display:flex;align-items:center;padding:0 16px;font-size:9px;color:#8B8F96;border-top:.5px solid #2A2C30;border-bottom:.5px solid #2A2C30;background:#050506}
.lh .c2{position:absolute;left:68px}.lh .c3{margin-left:auto}
.rows{position:absolute;left:0;right:0;top:508px;border-top:.5px solid #2A2C30}
.row{position:relative;height:56px;margin:0 16px;border-bottom:.5px solid #2A2C30;display:flex;align-items:center}
.row .n{position:absolute;left:0;top:17px;font-size:22px;line-height:22px;color:transparent;-webkit-text-stroke:1px #8B8F96}
.row .t{position:absolute;left:52px;top:10px}
.row .ti{font-size:15px;line-height:18px;color:#8B8F96}
.row .sub{font-size:11px;line-height:12px;color:#8B8F96;margin-top:4px;white-space:nowrap}
.row .v{position:absolute;right:0;top:0;height:56px;display:flex;align-items:center;color:#8B8F96}
.row .v .vn{font-family:'Barlow Condensed';font-weight:800;font-style:italic;font-size:22px;letter-spacing:0;font-variant-numeric:tabular-nums lining-nums}
.row .v .vm{font-family:'Martian Mono';font-weight:500;font-size:11px;letter-spacing:.12em}
.row.next .ti{color:#8B8F96}.row.next .v{color:#2A2C30}.row.next .sub{color:#8B8F96;opacity:.7}
.row.done .n{color:#8B8F96;-webkit-text-stroke:0}.row.done .ti{color:#E6E7E9}.row.done .v{color:#8B8F96}
.row.live .n{color:#E6E7E9;-webkit-text-stroke:0}.row.live .ti{color:#E6E7E9}.row.live .sub{color:#8B8F96}.row.live .v{color:#E6E7E9}
.row.live:before{content:'';position:absolute;left:-16px;top:-1px;bottom:-1px;width:2px;background:#E6E7E9}
.row .dt{position:absolute;left:34px;top:14px;width:6px;height:6px;background:#FF4F12}
/* title block */
.tbw{position:absolute;left:16px;right:16px;top:692px;z-index:10}
.tb{display:grid;grid-template-columns:58%% 42%%;height:56px;border:.5px solid #E6E7E9;position:relative;background:#050506}
.tb .d{display:flex;align-items:center;justify-content:center;font-size:10px;letter-spacing:.16em;color:#8B8F96;position:relative;white-space:nowrap}
.tb .d b{color:#E6E7E9;font-weight:500}
.tb .a{background:#E6E7E9;color:#050506;display:flex;align-items:center;justify-content:center;gap:10px;font-size:22px;letter-spacing:.02em;font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase;white-space:nowrap}
.tb .t1{position:absolute;top:-3px;left:-3px;width:5px;height:5px;background:#E6E7E9}
.tb .t2{position:absolute;bottom:-3px;right:-3px;width:5px;height:5px;background:#E6E7E9}
.hint{position:absolute;left:16px;right:16px;top:772px;font-size:10px;color:#8B8F96;display:flex;justify-content:space-between}
.hint b{color:#E6E7E9;font-weight:500}
/* index (studio) */
.idx{position:absolute;left:0;right:0;top:764px;height:80px;background:#050506;border-top:.5px solid #2A2C30;display:grid;grid-template-columns:1fr 1fr 1fr}
.idx a{display:block;padding:12px 16px 0;height:58px;color:#8B8F96;text-decoration:none;border-right:.5px solid #2A2C30;position:relative}
.idx a:last-child{border-right:0}
.idx a .n{font-size:22px;line-height:1;display:block;color:transparent;-webkit-text-stroke:1px #8B8F96}
.idx a .l{font-size:12px;letter-spacing:.02em;margin-top:4px;display:block}
.idx a.on{color:#E6E7E9}.idx a.on .n{color:#E6E7E9;-webkit-text-stroke:0}
.idx a.on:before{content:'';position:absolute;left:0;right:0;top:-1px;height:2px;background:#E6E7E9}
.idx a.off{color:#2A2C30}.idx a.off .n{-webkit-text-stroke:1px #2A2C30}
%s
</style></head><body>
<div class="sb"><span>9:41</span><span style="display:flex;gap:6px;align-items:center"><svg width="17" height="11"><rect x="0" y="7" width="3" height="4" fill="#E6E7E9"/><rect x="4.5" y="5" width="3" height="6" fill="#E6E7E9"/><rect x="9" y="2.5" width="3" height="8.5" fill="#E6E7E9"/><rect x="13.5" y="0" width="3" height="11" fill="#E6E7E9"/></svg><i></i></span></div>
"""
TAIL = '<div class="home"></div></body></html>\n'
NOSB = '.sb{display:none}'

def ray(x0, y0, x1, y1, live=False, op=1):
    L = math.hypot(x1 - x0, y1 - y0); a = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return f'<span class="ray{" live" if live else ""}" style="left:{x0:.1f}px;top:{y0:.1f}px;width:{L:.1f}px;transform:rotate({a:.2f}deg);opacity:{op}"></span>'

def key_ray(live=False, op=1):
    x0 = 0; y0 = HIT[1] - TAN * HIT[0]
    return ray(x0, y0, HIT[0], HIT[1], live, op) + f'<span class="hit" style="left:{HIT[0]}px;top:{HIT[1]}px;opacity:{op}"></span>'

def ticks(t=92, b=PLATE_B - 14):
    return ''.join(f"<span class='tq' style='top:{y}px;{s}:10px'></span>" for y in (t, b) for s in ('left', 'right'))

CUES = [
    ('01', 'Cutout', 'Background removed', 'AUTO'),
    ('02', 'Scene', '05 Graphite cyc', '5600K'),
    ('03', 'Light', 'Key light, raking', '34°'),
]

def sheet(states, live_dot=None, head=('Cue', 'What comes up', 'Value')):
    h = '<div class="rows">'
    for i, (n, ti, sub, v) in enumerate(CUES):
        st = states[i]
        dt = '<span class="dt"></span>' if live_dot == i else ''
        vv = f'<span class="vn">{v}</span>' if v[0].isdigit() else f'<span class="vm">{v}</span>'
        h += f'<div class="row {st}"><span class="n">{n}</span>{dt}<div class="t"><div class="ti">{ti}</div><div class="sub m">{sub}</div></div><div class="v">{vv}</div></div>'
    return h + '</div>'

def tblock(left, right):
    return f'<div class="tbw"><div class="tb"><span class="t1"></span><span class="t2"></span><div class="d m">{left}</div><div class="a">{right}</div></div></div>'

def roll(active, prev=None, nxt=None, cap=''):
    # active centred-left at x 16; ghosts: previous above-left cropped, next to the right
    h = '<div class="roll">'
    h += f'<span class="n" style="left:8px">{active}</span>'
    if nxt: h += f'<span class="n g" style="left:210px">{nxt}</span>'
    h += '</div>'
    if prev: h += f'<div class="roll" style="top:92px;height:196px;z-index:3"><span class="n g" style="left:-206px">{prev}</span></div>'
    if cap: h += cap
    return h

def top(left, skip=True):
    return f'<div class="top m"><span>{left}</span>' + ('<span class="skip">Skip&nbsp;→</span>' if skip else '') + '</div>'

def write(name, title, body, css=''):
    with open(os.path.join(HERE, name + '.html'), 'w') as f:
        f.write(HEAD % (title, css) + body + TAIL)

# ---------- 01 native launch ----------
# The mark: a lamp (bone square), its 34° ray, the floor it lands on, and the angle it measures.
G = (HIT[0] + 112, FLOOR)                 # ray lands on the floor here
LAMP = HIT                                 # the lamp sits exactly where the key ray will touch the car
def arc_path(cx, cy, r):
    x1, y1 = cx - r, cy
    x2, y2 = cx - r * math.cos(math.radians(34)), cy - r * math.sin(math.radians(34))
    return f'M{x1:.1f} {y1:.1f} A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}'
def svg(inner):
    return f'<svg width="390" height="844" viewBox="0 0 390 844" style="position:absolute;left:0;top:0;z-index:7" shape-rendering="geometricPrecision">{inner}</svg>'
def mark_svg(arc_op=1, ground=(LAMP[0] - 16, G[0] + 16)):
    i = f'<line x1="{ground[0]}" y1="{FLOOR}" x2="{ground[1]}" y2="{FLOOR}" stroke="#E6E7E9" stroke-width="1.5"/>'
    i += f'<line x1="{LAMP[0]}" y1="{LAMP[1]}" x2="{G[0]}" y2="{G[1]}" stroke="#8B8F96" stroke-width="1"/>'
    i += f'<path d="{arc_path(G[0], G[1], 30)}" fill="none" stroke="#8B8F96" stroke-width="1" opacity="{arc_op}"/>'
    # hatching inside the angle (signature hatched protractor), 3 strokes
    for r in (14, 20, 26):
        i += f'<path d="{arc_path(G[0], G[1], r)}" fill="none" stroke="#2A2C30" stroke-width="1" opacity="{arc_op}"/>'
    i += f'<rect x="{LAMP[0]-4}" y="{LAMP[1]-4}" width="8" height="8" fill="#E6E7E9"/>'
    return svg(i)

FOOT = '<div class="m" style="position:absolute;left:0;right:0;top:780px;text-align:center;font-size:11px;color:#8B8F96">Car&nbsp;Studio</div>'
write('01-launch', 'Launch', mark_svg() + FOOT)

# ---------- 02 splash k1 (≈320 ms): the ray slides up its own 34° line; the lamp stays and becomes the point the light touches ----------
def on_line(x): return HIT[1] + TAN * (x - HIT[0])
k1 = '<div class="stage" style="background:none"><img class="ph" src="%scovered-side.png" style="filter:grayscale(1) brightness(.2) contrast(1.1);-webkit-mask-image:linear-gradient(#0000 30%%,#000 60%%,#000 80%%,#0000)"></div>' % IMG
i = f'<line x1="40" y1="{FLOOR}" x2="350" y2="{FLOOR}" stroke="#8B8F96" stroke-width="1"/>'
i += f'<line x1="44" y1="{on_line(44):.1f}" x2="196" y2="{on_line(196):.1f}" stroke="#8B8F96" stroke-width="1"/>'
i += f'<path d="{arc_path(G[0], G[1], 30)}" fill="none" stroke="#8B8F96" stroke-width="1" opacity=".25"/>'
i += f'<rect x="{HIT[0]-3.5}" y="{HIT[1]-3.5}" width="7" height="7" fill="#E6E7E9"/>'
k1 += svg(i) + FOOT
write('02-splash-k1', 'Splash k1', k1)

# ---------- 03 splash k2 (≈700 ms): work light is up, the covered car is there, the title arrives ----------
k2 = '<div class="stage"><img class="ph" src="%scovered-side.png" style="filter:grayscale(1) brightness(.4) contrast(1.15)"></div>' % IMG
k2 += '<div class="floor"></div>' + key_ray() + ticks()
k2 += '<div class="lab m" style="left:16px;top:%dpx">Cue&nbsp;<b>00</b>&nbsp;·&nbsp;Work&nbsp;light</div>' % (HIT[1] - TAN * HIT[0] - 30)
k2 += '<div class="b" style="position:absolute;left:16px;top:108px;font-size:52px;line-height:48px;z-index:6;opacity:.45">Car<br><span style="color:#8B8F96">Studio</span></div>'
write('03-splash-k2', 'Splash k2', k2)

# ---------- 04 welcome = CUE 00 · standby ----------
def stage(kind):
    if kind == 'covered':
        return '<img class="ph" src="%scovered-side.png" style="filter:grayscale(1) brightness(.5) contrast(1.15)">' % IMG
    if kind == 'cutout':
        return '<img class="co" src="%scutout-side-red.png">' % IMG
    if kind == 'scene':
        return ('<img class="ph" src="%srevealed-side.png" style="filter:grayscale(1) brightness(.62) contrast(1.05)">' % IMG) + '<img class="co" src="%scutout-side-red.png" style="filter:brightness(.8) saturate(.85)">' % IMG
    if kind == 'light':
        return '<img class="ph" src="%srevealed-side.png" style="filter:contrast(1.08)">' % IMG
    if kind == 'house':
        return '<img class="ph" src="%srevealed-side.png" style="filter:brightness(1.32) contrast(.94)">' % IMG

w = '<div class="stage">' + stage('covered') + '</div><div class="floor"></div>' + key_ray(op=.9) + ticks() + top('Car&nbsp;Studio&nbsp;·&nbsp;<b>Cue&nbsp;sheet</b>')
w += '<div class="b" style="position:absolute;left:16px;top:100px;font-size:52px;line-height:48px;z-index:6">Car<br><span style="color:#8B8F96">Studio</span></div>'
w += '<div style="position:absolute;left:16px;top:212px;font-size:15px;line-height:20px;color:#8B8F96;z-index:6"><span style="color:#E6E7E9">One car under a cover.</span><br>Three cues bring the studio up.</div>'
w += sheet(['next', 'next', 'next'])
w += tblock('Standby&nbsp;·&nbsp;cue&nbsp;<b>01</b>', 'Go&nbsp;<span style="font-family:Inter Tight">→</span>')
w += '<div class="hint m"><span>Tap&nbsp;<b>Go</b></span><span>No&nbsp;account</span></div>'
write('04-welcome', 'Welcome · cue 00', w)

# ---------- 05-07 cues ----------
def cue(idx, kind, ray_live, live_dot, nxt_label, val_cap):
    n = CUES[idx][0]
    prev = CUES[idx - 1][0] if idx > 0 else '00'
    nxt = CUES[idx + 1][0] if idx < 2 else '04'
    states = ['done'] * idx + ['live'] + ['next'] * (2 - idx)
    h = '<div class="stage">' + stage(kind) + '</div><div class="floor"></div>'
    h += key_ray(live=ray_live, op=1 if idx else .5) + ticks() + top(f'Cue&nbsp;<b>{n}</b>&nbsp;of&nbsp;03&nbsp;·&nbsp;{CUES[idx][1]}')
    h += roll(n, prev, nxt) + val_cap
    h += sheet(states, live_dot)
    h += tblock(nxt_label, 'Go&nbsp;<span style="font-family:Inter Tight">→</span>')
    h += '<div class="hint m"><span>Tap&nbsp;<b>Go</b></span><span>Hold&nbsp;plate&nbsp;·&nbsp;<b>compare</b></span></div>'
    return h

y_ray0 = HIT[1] - TAN * HIT[0]
write('05-cue01-cutout', 'Cue 01 · Cutout', cue(0, 'cutout', False, 0, 'Standby&nbsp;·&nbsp;cue&nbsp;<b>02</b>',
      ''))
write('06-cue02-scene', 'Cue 02 · Scene', cue(1, 'scene', False, 1, 'Standby&nbsp;·&nbsp;cue&nbsp;<b>03</b>',
      '<div class="lab m" style="right:16px;top:%dpx">05&nbsp;Graphite&nbsp;cyc&nbsp;·&nbsp;<b>5600K</b></div>' % (FLOOR + 10)))
write('07-cue03-light', 'Cue 03 · Light', cue(2, 'light', True, None, 'Standby&nbsp;·&nbsp;<b>House&nbsp;lights</b>',
      '<div class="lab m" style="left:16px;top:%dpx">Key&nbsp;<span class="n" style="font-size:22px;letter-spacing:0;color:#FF4F12;vertical-align:-3px">34°</span></div>' % (y_ray0 - 26)))

# ---------- 08 house lights = get started ----------
h = '<div class="stage">' + stage('house') + '</div><div class="floor"></div>' + key_ray(op=.6) + ticks() + top('Cue&nbsp;<b>04</b>&nbsp;·&nbsp;House&nbsp;lights', skip=False)
h += '<div class="b" style="position:absolute;left:16px;top:100px;font-size:52px;line-height:48px;z-index:6">Your car<br><span style="color:#8B8F96">is next.</span></div>'
h += sheet(['done', 'done', 'done'])
h += tblock('Cue&nbsp;<b>04</b>&nbsp;·&nbsp;House&nbsp;lights', 'Studio&nbsp;<span style="font-family:Inter Tight">→</span>')
h += '<div class="hint m"><span>No&nbsp;account&nbsp;·&nbsp;no&nbsp;sign-up</span></div>'
write('08-house-lights', 'House lights', h)

# ---------- 09 transition keyframe (≈260 ms of 520): the demo car leaves, the stage folds into the Studio plate ----------
# stage (0–508) → ST-01 plate (184–424); here at ~50 %: 92–466. Cue rows sink and fade; masthead and index arrive.
t = '<div style="position:absolute;left:0;right:0;top:168px;height:264px;background:#0E0F11;overflow:hidden">'
t += '<img src="%srevealed-side.png" style="position:absolute;left:0;top:0;width:390px;height:260px;opacity:.22;filter:brightness(1.1)">' % IMG
t += '<div style="position:absolute;left:0;right:0;top:222px;bottom:0;background:#16171A;border-top:.5px solid #2A2C30;opacity:.7"></div>'
t += "<span class='tq' style='top:10px;left:10px'></span><span class='tq' style='top:10px;right:10px'></span><span class='tq' style='bottom:10px;left:10px'></span><span class='tq' style='bottom:10px;right:10px'></span></div>"
t += '<div class="b" style="position:absolute;left:16px;top:52px;font-size:52px;line-height:48px;opacity:.35">Studio<br><span style="color:#8B8F96">ledger</span></div>'
t += '<div style="position:absolute;right:16px;top:108px;text-align:right;font-size:12px;color:#8B8F96;line-height:16px;opacity:.35"><span class="n" style="font-size:32px;line-height:28px;color:#E6E7E9;display:block;margin-bottom:2px">00</span>entries</div>'
t += '<div style="position:absolute;left:0;right:0;top:24px;opacity:.18">' + sheet(['done', 'done', 'done']).replace('top:508px', 'top:508px') + '</div>'
t += tblock('Next&nbsp;·&nbsp;<b>0001</b>', 'New&nbsp;entry&nbsp;<span style="font-family:Inter Tight">+</span>')
t += '<nav class="idx" style="top:780px;opacity:.7"><a class="on"><span class="n">01</span><span class="l">Studio</span></a><a class="off"><span class="n">02</span><span class="l">Edit</span></a><a class="off"><span class="n">03</span><span class="l">Scenes</span></a></nav>'
write('09-transition-k1', 'Transition k1', t)
print('ok')
