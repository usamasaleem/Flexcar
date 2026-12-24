#!/usr/bin/env python3
"""C · Calibration — first impression. Builds NN-name.html files. Render with _render.sh."""
import math, os
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = "../../../img/"
OR = "#FF4F12"; BONE = "#E6E7E9"; ALLOY = "#8B8F96"; GRAPH = "#2A2C30"; VOID = "#050506"; CARB = "#0E0F11"

HEAD = """<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=390"><title>%s</title><style>
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,700;1,800&family=Inter+Tight:wght@400;600&family=Martian+Mono:wght@400;500&display=block');
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:390px;height:844px;background:#050506;color:#E6E7E9;overflow:hidden}
body{position:relative;font-family:'Inter Tight',sans-serif;font-weight:600}
.b{font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase}
.n{font-family:'Barlow Condensed';font-weight:800;font-style:italic;font-variant-numeric:tabular-nums lining-nums}
.m{font-family:'Martian Mono';font-weight:400;text-transform:uppercase;letter-spacing:.12em}
.m b{font-weight:500;color:#E6E7E9}
.sb{position:absolute;top:0;left:0;right:0;z-index:30;height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 28px 0 32px;font-size:15px;font-family:-apple-system,'Inter Tight';font-weight:600}
.sb i{display:inline-block;width:24px;height:11px;border:1px solid #E6E7E9;border-radius:3px;position:relative}
.sb i:after{content:'';position:absolute;inset:1.5px;background:#E6E7E9;border-radius:1px}
.home{position:absolute;bottom:8px;left:50%%;width:134px;height:5px;margin-left:-67px;border-radius:3px;background:#E6E7E9;z-index:30}
.tq{position:absolute;width:4px;height:4px;background:#E6E7E9;z-index:8}
.pl{position:absolute;left:0;top:0;width:390px;overflow:hidden;background:#050506}
.pl img{position:absolute;left:0;top:0;width:100%%;height:100%%;object-fit:cover;object-position:50%% 40%%}
.skip{position:absolute;right:4px;top:44px;height:44px;padding:0 12px;display:flex;align-items:center;font-size:11px;color:#E6E7E9;z-index:20}
.rail{position:absolute;left:0;right:0;height:24px;display:flex;align-items:center;gap:10px;padding:0 16px;font-size:11px;color:#8B8F96;border-top:.5px solid #2A2C30;border-bottom:.5px solid #2A2C30;white-space:nowrap;background:#050506;z-index:9}
.rail i{flex:1;border-top:.5px dashed #2A2C30;font-style:normal}
.hl{position:absolute;left:16px;right:16px;font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase;letter-spacing:-.005em}
.hl span{display:block}.hl .a{color:#8B8F96}
.tbw{position:absolute;left:16px;right:16px;top:692px;z-index:9}
.tb{display:grid;grid-template-columns:58%% 42%%;height:56px;border:.5px solid #E6E7E9;position:relative;background:#050506}
.tb .d{display:flex;align-items:center;justify-content:center;font-size:10px;letter-spacing:.16em;color:#8B8F96;position:relative;white-space:nowrap}
.tb .a{background:#E6E7E9;color:#050506;display:flex;align-items:center;justify-content:center;gap:10px;font-size:22px;letter-spacing:.02em;font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase;white-space:nowrap}
.tb .t1{position:absolute;top:-3px;left:-3px;width:5px;height:5px;background:#E6E7E9}
.tb .t2{position:absolute;bottom:-3px;right:-3px;width:5px;height:5px;background:#E6E7E9}
.tb .dt{position:absolute;top:7px;left:7px;width:6px;height:6px;background:#FF4F12}
.idx{position:absolute;left:0;right:0;top:764px;height:80px;background:#050506;border-top:.5px solid #2A2C30;display:grid;grid-template-columns:1fr 1fr 1fr}
.idx a{display:block;padding:12px 16px 0;height:58px;color:#8B8F96;text-decoration:none;border-right:.5px solid #2A2C30;position:relative}
.idx a:last-child{border-right:0}
.idx a .n{font-size:22px;line-height:1;display:block;color:transparent;-webkit-text-stroke:1px #8B8F96}
.idx a .l{font-size:12px;letter-spacing:.02em;margin-top:4px;display:block}
.idx a.on{color:#E6E7E9}.idx a.on .n{color:#E6E7E9;-webkit-text-stroke:0}
.idx a.on:before{content:'';position:absolute;left:0;right:0;top:-1px;height:2px;background:#E6E7E9}
.idx a.off{color:#2A2C30}.idx a.off .n{-webkit-text-stroke:1px #2A2C30}
.cap{position:absolute;font-size:11px;color:#8B8F96;z-index:8;white-space:nowrap}
/* rolling readout */
.ro{position:absolute;overflow:hidden;z-index:7}
.ro .col{position:absolute;left:0;top:0}
.ro .v{display:block;font-family:'Barlow Condensed';font-weight:800;font-style:italic;font-variant-numeric:tabular-nums lining-nums;letter-spacing:-.03em;white-space:nowrap}
.ro .g{color:transparent;-webkit-text-stroke:1px #8B8F96;opacity:.55}
.ro .deg{font-size:.34em;vertical-align:top;letter-spacing:0;margin-left:.04em;position:relative;top:.16em}
/* ruler */
.rul{position:absolute;left:0;top:764px;width:390px;height:80px;z-index:9;background:#050506;border-top:.5px solid #2A2C30}
.rul .e{position:absolute;top:44px;font-size:11px;color:#8B8F96}
/* ledger rows */
.lh{position:absolute;left:16px;right:16px;height:24px;display:grid;grid-template-columns:52px 1fr 88px;align-items:center;font-size:10px;color:#8B8F96;border-top:.5px solid #2A2C30;border-bottom:.5px solid #2A2C30}
.lh span:last-child{text-align:right}
.rw{position:absolute;left:16px;right:16px;height:56px;display:grid;grid-template-columns:52px 1fr 88px;align-items:center;border-bottom:.5px solid #2A2C30}
.rw .no{font-family:'Barlow Condensed';font-weight:800;font-style:italic;font-size:22px;line-height:1;color:#8B8F96;font-variant-numeric:tabular-nums lining-nums}
.rw .no.on{color:#E6E7E9}
.rw .t{font-size:15px;line-height:18px;color:#E6E7E9}
.rw .t small{display:block;font-family:'Martian Mono';font-weight:400;font-size:11px;line-height:14px;letter-spacing:.12em;text-transform:uppercase;color:#8B8F96;margin-top:4px;white-space:nowrap}
.rw .am{height:56px;border-left:.5px solid #2A2C30;display:flex;align-items:center;justify-content:flex-end}
.rw .am .n{font-size:32px;line-height:1;letter-spacing:-.01em}
.rw .am .n u{text-decoration:none;font-size:.5em;color:#8B8F96;margin-left:1px}
.rw .am .w{font-family:'Barlow Condensed';font-weight:700;font-size:22px;letter-spacing:.02em;text-transform:uppercase}
%s
</style></head><body>
<div class="sb"><span>9:41</span><span style="display:flex;gap:6px;align-items:center"><svg width="17" height="11"><rect x="0" y="7" width="3" height="4" fill="#E6E7E9"/><rect x="4.5" y="5" width="3" height="6" fill="#E6E7E9"/><rect x="9" y="2.5" width="3" height="8.5" fill="#E6E7E9"/><rect x="13.5" y="0" width="3" height="11" fill="#E6E7E9"/></svg><i></i></span></div>
"""
TAIL = '<div class="home"></div></body></html>'
NOSB = ''  # launch frames keep the system status bar (iOS shows it over LaunchScreen)


def ticks(top, bot, left=10, right=10, z=8):
    return (f"<span class='tq' style='top:{top}px;left:{left}px'></span><span class='tq' style='top:{top}px;right:{right}px'></span>"
            f"<span class='tq' style='top:{bot}px;left:{left}px'></span><span class='tq' style='top:{bot}px;right:{right}px'></span>")


def protractor(angle, r=42, ray=ALLOY, ray_w=1.5, hatch=True, base=BONE, stroke=1.0, pid="h", ghost_was=None):
    """Hatched arc from 0 to angle; ray at angle. Origin bottom-left. Returns svg body for viewBox (r+20)x(r+8)."""
    ox, oy = 2, r + 6
    a = math.radians(angle)
    ex, ey = ox + r * math.cos(a), oy - r * math.sin(a)
    rx, ry = ox + (r + 10) * math.cos(a), oy - (r + 10) * math.sin(a)
    s = (f"<defs><pattern id='{pid}' width='3' height='3' patternUnits='userSpaceOnUse' patternTransform='rotate(48)'>"
         f"<line x1='0' y1='0' x2='0' y2='3' stroke='{BONE}' stroke-width='.6'/></pattern></defs>")
    if hatch and angle > 0:
        s += f"<path d='M{ox} {oy} L{ox+r} {oy} A{r} {r} 0 0 0 {ex:.1f} {ey:.1f} Z' fill='url(#{pid})' opacity='.6'/>"
    s += f"<line x1='{ox}' y1='{oy}' x2='{ox+r+16}' y2='{oy}' stroke='{base}' stroke-width='{stroke}'/>"
    if ghost_was is not None:
        g = math.radians(ghost_was)
        s += f"<line x1='{ox}' y1='{oy}' x2='{ox+(r+10)*math.cos(g):.1f}' y2='{oy-(r+10)*math.sin(g):.1f}' stroke='{ALLOY}' stroke-width='.75' stroke-dasharray='2 2'/>"
    s += f"<line x1='{ox}' y1='{oy}' x2='{rx:.1f}' y2='{ry:.1f}' stroke='{ray}' stroke-width='{ray_w}'/>"
    s += f"<rect x='{ox-2}' y='{oy-2}' width='4' height='4' fill='{BONE}'/>"
    return s, r + 20, r + 8


def ruler(val, target=34, live=False, done=False, x0=16, x1=374, h=28, hint=None):
    """Engraved 0–90 ruler. Minor every 1°, mid every 5°, major every 10°. Target 34 as outline square."""
    def X(d): return x0 + (x1 - x0) * d / 90
    s = []
    for d in range(0, 91):
        x = X(d)
        if d % 10 == 0: y, c, w = 4, ALLOY, 1
        elif d % 5 == 0: y, c, w = 10, ALLOY, .75
        else: y, c, w = 15, GRAPH, .75
        s.append(f"<line x1='{x:.2f}' y1='{y+6}' x2='{x:.2f}' y2='{h}' stroke='{c}' stroke-width='{w}'/>")
    s.append(f"<line x1='{x0}' y1='{h+.25}' x2='{x1}' y2='{h+.25}' stroke='{GRAPH}' stroke-width='.5'/>")
    tx = X(target)
    if not done:
        s.append(f"<rect x='{tx-2.5:.2f}' y='0' width='5' height='5' fill='none' stroke='{BONE}' stroke-width='.75'/>")
        s.append(f"<line x1='{tx:.2f}' y1='5' x2='{tx:.2f}' y2='{h}' stroke='{BONE}' stroke-width='.75' stroke-dasharray='1.5 1.5'/>")
    vx = X(val)
    col = OR if live or done else BONE
    if val > 0:
        s.append(f"<line x1='{x0}' y1='{h+.25}' x2='{vx:.2f}' y2='{h+.25}' stroke='{col}' stroke-width='2'/>")
    s.append(f"<line x1='{vx:.2f}' y1='2' x2='{vx:.2f}' y2='{h+3}' stroke='{col}' stroke-width='2'/>")
    if live:
        s.append(f"<rect x='{vx-3:.2f}' y='-5' width='6' height='6' fill='{OR}'/>")
    else:
        s.append(f"<rect x='{vx-3:.2f}' y='-5' width='6' height='6' fill='{BONE}'/>")
    return f"<svg width='390' height='{h+6}' style='position:absolute;left:0;top:14px;overflow:visible'>{''.join(s)}</svg>"


def readout(v, left, top, size, window_h, pitch=None, lo=0):
    """Huge numeral with ±1 neighbours as outlined ghosts, clipped by a hard odometer window."""
    pitch = pitch or int(size * .82)
    def fmt(x): return f"{x:02d}"
    prev = fmt(v - 1) if v - 1 >= lo else "&nbsp;"
    nxt = fmt(v + 1)
    # current sits in middle of window
    col_top = window_h / 2 - pitch * 1.5
    lines = (f"<span class='v g' style='font-size:{size}px;line-height:{pitch}px'>{prev}</span>"
             f"<span class='v' style='font-size:{size}px;line-height:{pitch}px'>{fmt(v)}<span class='deg'>°</span></span>"
             f"<span class='v g' style='font-size:{size}px;line-height:{pitch}px'>{nxt}</span>")
    return f"<div class='ro' style='left:{left}px;top:{top}px;width:300px;height:{window_h}px'><div class='col' style='top:{col_top:.0f}px'>{lines}</div></div>"


def tb(data, action, dot=False):
    return (f"<div class='tbw'><div class='tb'><span class='t1'></span><span class='t2'></span>"
            f"<div class='d m'>{'<span class=dt></span>' if dot else ''}{data}</div><div class='a'>{action}</div></div></div>")


ARROW = "<span style='font-family:Inter Tight'>→</span>"
PLUS = "<span style='font-family:Inter Tight'>+</span>"


def write(name, title, body, css=""):
    with open(os.path.join(HERE, name + ".html"), "w") as f:
        f.write(HEAD % (title, css.replace("<style>","").replace("</style>","")) + body + TAIL)


# ---------- 01 launch (native, static) ----------
def mark(angle=34, ray=ALLOY, scale=1.0):
    svg, w, h = protractor(angle, r=72, ray=ray, ray_w=2, base=BONE, stroke=1.5, pid="hm")
    return svg, w, h

svg, w, h = mark()
write("01-launch", "Launch", f"""
<div style="position:absolute;left:0;right:0;top:0;bottom:0;background:#050506"></div>
<svg style="position:absolute;left:{195-(w-2)/2:.0f}px;top:{422-h/2:.0f}px" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{svg}</svg>
<span class="m cap" style="left:0;right:0;text-align:center;top:776px;color:#8B8F96">Car&nbsp;Studio</span>
""", NOSB)

# ---------- 02a ident: the light falls to 0 ----------
svg0, w0, h0 = protractor(0, r=72, ray=BONE, ray_w=2, stroke=1.5, pid="h0", ghost_was=34)
write("02-ident-a", "Ident · light off", f"""
<div style="position:absolute;inset:0;background:#050506"></div>
<svg style="position:absolute;left:{195-(w0-2)/2:.0f}px;top:{422-h0/2:.0f}px;overflow:visible" width="{w0}" height="{h0}" viewBox="0 0 {w0} {h0}">{svg0}</svg>
<span class="m cap" style="left:0;right:0;text-align:center;top:776px;color:#8B8F96">Car&nbsp;Studio</span>
""", NOSB)

# ---------- 02b ident: mark travels to the plate corner, the car is there in the dark ----------
svgp, wp, hp = protractor(0, r=28, ray=BONE, ray_w=1.5, pid="hp")
write("02-ident-b", "Ident · plate", css="<style>.ghostonly .v{color:transparent!important;-webkit-text-stroke:1px #8B8F96;opacity:.9}.ghostonly .g{opacity:0}</style>", body=f"""
<div class="pl" style="height:560px"><img src="{IMG}shadowed-performance-car.png" style="filter:grayscale(1) brightness(.24) contrast(1.35);transform:scale(1.08);transform-origin:70% 30%"></div>
{ticks(54, 546)}
<svg style="position:absolute;left:14px;top:{544-hp-14}px;overflow:visible;z-index:8" width="{wp}" height="{hp}" viewBox="0 0 {wp} {hp}">{svgp}</svg>
<div class="ghostonly">{readout(0, 12, 84, 176, 224)}</div><span class="m cap" style="left:70px;top:518px">Plate 00 · Studio 04</span>
""")

# ---------- calibration frames ----------
def cal(name, title, v, photo_html, head_a, head_b, rail, tbd, tba, live=False, done=False, skip=True, extra="", tbdot=False, cap="Plate 00 · Studio 04"):
    ray = OR if (live or done) else BONE
    sv, sw, sh = protractor(v, r=28, ray=ray, ray_w=1.5, pid="hc")
    body = f"""
<div class="pl" style="height:560px">{photo_html}</div>
{ticks(54, 546)}
<svg style="position:absolute;left:14px;top:{544-sh-14}px;overflow:visible;z-index:8" width="{sw}" height="{sh}" viewBox="0 0 {sw} {sh}">{sv}</svg>
{('<span class="m skip">Skip&nbsp;'+ARROW+'</span>') if skip else ''}
{readout(v, 12, 84, 176, 224)}
<span class="m cap" style="left:70px;top:518px">{cap}</span>
<div class="rail m" style="top:560px">{rail}</div>
<div class="hl" style="top:600px;font-size:38px;line-height:36px"><span class="a">{head_a}</span><span>{head_b}</span></div>
{tb(tbd, tba, tbdot)}
<div class="rul">{ruler(v, live=live, done=done)}<span class="m e" style="left:16px">0&nbsp;·&nbsp;Side</span><span class="m e" style="right:16px">Front&nbsp;·&nbsp;90</span>{extra}</div>
"""
    write(name, title, body)

IMGF = f"{IMG}shadowed-performance-car.png"
DARK = f"<img src='{IMGF}' style='filter:grayscale(1) brightness(.3) contrast(1.35);transform:scale(1.06);transform-origin:70% 30%'>"
MID = (f"<img src='{IMGF}' style='filter:grayscale(1) brightness(.3) contrast(1.35);transform:scale(1.03);transform-origin:70% 30%'>"
       f"<img src='{IMGF}' style='filter:grayscale(1) brightness(.78) contrast(1.3);transform:scale(1.03);transform-origin:70% 30%;"
       f"-webkit-mask-image:linear-gradient(212deg,#000 0%,#000 30%,rgba(0,0,0,.35) 52%,transparent 70%)'>")
LIT = f"<img src='{IMGF}' style='filter:grayscale(1) brightness(1.06) contrast(1.16)'>"

cal("03-welcome", "Welcome · 0°", 0, DARK,
    "The car is in the dark.", "Set the key light.",
    "<b>0000</b><i></i>Drag&nbsp;the&nbsp;ruler&nbsp;to&nbsp;<b>34°</b>",
    "Key&nbsp;<b>00°</b>&nbsp;·&nbsp;target&nbsp;<b>34°</b>", f"Light it {ARROW}")
cal("04-drag", "Drag · 18°", 18, MID,
    "The car is in the dark.", "Set the key light.",
    "<b>0000</b><i></i>Light&nbsp;<b>arriving</b>",
    "Key&nbsp;<b>18°</b>&nbsp;·&nbsp;target&nbsp;<b>34°</b>", f"Light it {ARROW}", live=True)
cal("05-lit", "Lit · 34°", 34, LIT,
    "Editing is", "calibration.",
    "<b>0000</b><i></i>Key&nbsp;light&nbsp;<b>set</b>",
    "Next&nbsp;·&nbsp;<b>0001</b>", f"<span style='font-size:20px'>Get started</span> {ARROW}", done=True, skip=False)

SHEETRUL = ("<div style='position:absolute;left:0;top:632px;width:390px;height:48px'>" + ruler(34, done=True, x0=68, x1=374, h=22).replace("top:14px","top:8px")
  + "<span class='m cap' style='left:68px;top:38px'>0&nbsp;·&nbsp;Side</span><span class='m cap' style='right:16px;top:38px'>Front&nbsp;·&nbsp;90</span></div>")
# ---------- 06 specification sheet (the only explanatory beat) ----------
svs, sws, shs = protractor(34, r=22, ray=OR, ray_w=1.5, pid="hs")
rows = [
    ("01", "Cutout", "Background · removed", "<span class='w'>Auto</span>", False),
    ("02", "Scene", "05 Graphite cyc", "<span class='n'>5600<u>K</u></span>", False),
    ("03", "Shadow", "Softness · contact", "<span class='n'>64<u>%</u></span>", False),
    ("04", "Light", "Key azimuth · yours", "<span class='n'>34<u>°</u></span>", True),
]
rh = ""
y = 416
for no, t, sub, am, on in rows:
    rh += f"<div class='rw' style='top:{y}px'><span class='no{' on' if on else ''}'>{no}</span><span class='t'>{t}<small>{sub}</small></span><span class='am'>{am}</span></div>"
    y += 56
write("06-sheet", "Specification sheet", f"""
<div class="pl" style="height:280px"><img src="{IMGF}" style="filter:grayscale(1) brightness(1.06) contrast(1.16);object-position:50% 58%"></div>
{ticks(54, 266)}
<svg style="position:absolute;left:14px;top:{264-shs-10}px;overflow:visible;z-index:8" width="{sws}" height="{shs}" viewBox="0 0 {sws} {shs}">{svs}</svg>
<span class="m cap" style="left:64px;top:240px">Plate 00 · Key <b>34°</b></span>
<div class="rail m" style="top:280px"><b>0000</b><i></i>Specification</div>
<div class="hl" style="top:320px;font-size:32px;line-height:32px"><span class="a">You set the light.</span><span>The studio does the rest.</span></div>
<div class="lh m" style="top:392px"><span>No</span><span>Studio does</span><span>Amount</span></div>
{rh}
{tb("Next&nbsp;·&nbsp;<b>0001</b>", f"<span style='font-size:20px'>Get started</span> {ARROW}")}
{SHEETRUL}
""")

# ---------- 07 transition keyframe (≈55%) ----------
write("07-transition", "Transition · keyframe", f"""
<div class="mast" style="position:absolute;left:16px;right:16px;top:44px;height:116px;padding-top:8px;display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:12px;opacity:.6">
<h1 style="font-family:'Barlow Condensed';font-weight:700;font-size:52px;line-height:48px;text-transform:uppercase">Studio<br><span style="color:#8B8F96">ledger</span></h1>
<div style="text-align:right;font-size:12px;color:#8B8F96;line-height:16px"><span class="n" style="font-size:32px;line-height:28px;color:#E6E7E9;display:block;margin-bottom:2px">00</span>entries</div></div>
<div class="rail m" style="top:160px;opacity:.6"><b>0000</b><i></i>No&nbsp;entries</div>
<div class="pl" style="top:184px;height:260px;background:#0E0F11"><img src="{IMGF}" style="filter:grayscale(1) brightness(.5) contrast(1.2);object-position:50% 58%;opacity:.4"></div>
{ticks(194, 430)}
<span class="m cap" style="left:16px;top:196px">No&nbsp;entries&nbsp;·&nbsp;Plate&nbsp;<b>00</b></span>
<div style="position:absolute;left:0;right:0;top:470px;opacity:.25">
<div class="rw" style="top:0"><span class="no">03</span><span class="t">Shadow<small>Softness · contact</small></span><span class="am"><span class="n">64<u>%</u></span></span></div>
<div class="rw" style="top:56px"><span class="no">04</span><span class="t">Light<small>Key azimuth</small></span><span class="am"><span class="n">34<u>°</u></span></span></div></div>
<div class="tbw"><div class="tb"><span class="t1"></span><span class="t2"></span><div class="d m">Next&nbsp;·&nbsp;<b>0001</b></div><div class="a" style="overflow:hidden;position:relative;display:block"><span style="position:absolute;left:0;right:0;top:-50px;height:56px;display:flex;align-items:center;justify-content:center;gap:10px;font-size:20px">Get started {ARROW}</span><span style="position:absolute;left:0;right:0;top:8px;height:56px;display:flex;align-items:center;justify-content:center;gap:10px">New entry {PLUS}</span></div></div></div>
<nav class="idx" style="opacity:.7"><a class="on"><span class="n">01</span><span class="l">Studio</span></a><a class="off"><span class="n">02</span><span class="l">Edit</span></a><a class="off"><span class="n">03</span><span class="l">Scenes</span></a></nav>
""")

# ---------- 09 returning launch (note frame) ----------
write("09-returning", "Returning launch", f"""
<div class="hl" style="top:64px;font-size:38px;line-height:36px"><span class="a">Second launch.</span><span>Straight to work.</span></div>
<div class="rail m" style="top:152px"><b>ST-27</b><i></i>Every&nbsp;later&nbsp;launch</div>
<div style="position:absolute;left:16px;top:200px;width:170px;height:368px;outline:.5px solid #2A2C30;overflow:hidden"><img src="01-launch.png" style="width:170px;height:368px"></div>
<div style="position:absolute;left:204px;top:200px;width:170px;height:368px;outline:.5px solid #2A2C30;overflow:hidden"><img src="../../ledger-evo/final/home.png" style="width:170px;height:368px"></div>
<span class="m cap" style="left:16px;top:580px">01 · Native splash</span>
<span class="m cap" style="left:204px;top:580px">Studio · open entry</span>
<span class="m cap" style="left:16px;top:600px;color:#E6E7E9">≤ App start</span>
<span class="m cap" style="left:204px;top:600px;color:#E6E7E9">Cut · 0 ms</span>
<div style="position:absolute;left:16px;right:16px;top:640px;font-size:15px;line-height:20px;color:#8B8F96;border-top:.5px solid #2A2C30;padding-top:16px"><span style="color:#E6E7E9">No ident, no light, no sheet.</span> The splash holds only as long as the app takes to start, then the approved Studio. Calibration replays from About.</div>
""")
print("built")
