#!/usr/bin/env python3
"""First-launch proposal (O13): splash, ident, intro 01-03, transition, landing.
Writes <id>.html here; render with _render.sh. Images: ../../img/ (internal only)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = "../../img/"

HEAD = """<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=390"><title>%s</title><style>
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,700;1,800&family=Inter+Tight:wght@400;600&family=Martian+Mono:wght@400;500&display=block');
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:390px;height:844px;background:#050506;color:#E6E7E9;overflow:hidden}
body{position:relative;font-family:'Inter Tight',sans-serif;font-weight:600}
.b{font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase}
.n{font-family:'Barlow Condensed';font-weight:800;font-style:italic;font-variant-numeric:tabular-nums lining-nums}
.m{font-family:'Martian Mono';font-weight:400;text-transform:uppercase;letter-spacing:.12em}
.sb{position:absolute;top:0;left:0;right:0;z-index:20;height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 28px 0 32px;font-size:15px;font-family:-apple-system,'Inter Tight';font-weight:600}
.sb i{display:inline-block;width:24px;height:11px;border:1px solid #E6E7E9;border-radius:3px;position:relative}
.sb i:after{content:'';position:absolute;inset:1.5px;background:#E6E7E9;border-radius:1px}
.home{position:absolute;bottom:8px;left:50%%;width:134px;height:5px;margin-left:-67px;border-radius:3px;background:#E6E7E9;z-index:20}
.tq{position:absolute;width:4px;height:4px;background:#E6E7E9;z-index:6}
/* full-bleed plate 0-560 */
.pl{position:absolute;left:0;top:0;width:390px;height:560px;overflow:hidden;background:#0E0F11}
.pl>img.full{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover}
.skip{position:absolute;right:6px;top:44px;height:44px;padding:0 10px;display:flex;align-items:center;gap:8px;font-size:11px;color:#E6E7E9;z-index:12}
.skip:before{content:'';position:absolute;inset:6px 0;border:.5px solid rgba(230,231,233,.0)}
.rail{position:absolute;left:0;right:0;top:560px;height:24px;display:flex;align-items:center;gap:10px;padding:0 16px;font-size:11px;color:#8B8F96;border-top:.5px solid #2A2C30;border-bottom:.5px solid #2A2C30;white-space:nowrap;background:#050506}
.rail b{font-weight:500;color:#E6E7E9}.rail i{flex:1;border-top:.5px dashed #2A2C30;font-style:normal}
.hl{position:absolute;left:16px;right:16px;top:600px;font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase;font-size:42px;line-height:40px;letter-spacing:-.005em}
.hl span{display:block}.hl .a{color:#8B8F96}
.tbw{position:absolute;left:16px;right:16px;top:692px}
.tb{display:grid;grid-template-columns:58%% 42%%;height:56px;border:.5px solid #E6E7E9;position:relative}
.tb .d{display:flex;align-items:center;justify-content:center;font-size:10px;letter-spacing:.16em;color:#8B8F96;position:relative}
.tb .d b{color:#E6E7E9;font-weight:500}
.tb .a{background:#E6E7E9;color:#050506;display:flex;align-items:center;justify-content:center;gap:10px;font-size:22px;letter-spacing:.02em;font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase}
.tb .t1{position:absolute;top:-3px;left:-3px;width:5px;height:5px;background:#E6E7E9}
.tb .t2{position:absolute;bottom:-3px;right:-3px;width:5px;height:5px;background:#E6E7E9}
.tb .dt{position:absolute;top:7px;left:7px;width:6px;height:6px;background:#FF4F12}
.idx{position:absolute;left:0;right:0;top:764px;height:80px;background:#050506;border-top:.5px solid #2A2C30;display:grid;grid-template-columns:1fr 1fr 1fr}
.idx a{display:block;padding:12px 16px 0;height:58px;color:#8B8F96;text-decoration:none;border-right:.5px solid #2A2C30;position:relative}
.idx a:last-child{border-right:0}
.idx a .n{font-size:22px;line-height:1;display:block;color:transparent;-webkit-text-stroke:1px #8B8F96}
.idx a .l{font-size:12px;letter-spacing:.02em;margin-top:4px;display:block}
.idx a.done .n{color:#8B8F96;-webkit-text-stroke:0}
.idx a.on{color:#E6E7E9}.idx a.on .n{color:#E6E7E9;-webkit-text-stroke:0}
.idx a.on:before{content:'';position:absolute;left:0;right:0;top:-1px;height:2px;background:#E6E7E9}
.idx a.off{color:#2A2C30}.idx a.off .n{-webkit-text-stroke:1px #2A2C30}
.cap{position:absolute;font-size:11px;color:#8B8F96;z-index:6}
.cap b{color:#E6E7E9;font-weight:500}
%s
</style></head><body>
<div class="sb"><span>9:41</span><span style="display:flex;gap:6px;align-items:center"><svg width="17" height="11"><rect x="0" y="7" width="3" height="4" fill="#E6E7E9"/><rect x="4.5" y="5" width="3" height="6" fill="#E6E7E9"/><rect x="9" y="2.5" width="3" height="8.5" fill="#E6E7E9"/><rect x="13.5" y="0" width="3" height="11" fill="#E6E7E9"/></svg><i></i></span></div>
%s
<div class="home"></div></body></html>"""


def ticks(top, bottom, left=10, right=10):
    return ("<span class='tq' style='top:%dpx;left:%dpx'></span><span class='tq' style='top:%dpx;right:%dpx'></span>"
            "<span class='tq' style='top:%dpx;left:%dpx'></span><span class='tq' style='top:%dpx;right:%dpx'></span>"
            % (top, left, top, right, bottom - 4, left, bottom - 4, right))


def progress(step):
    names = ["Photo", "Cutout", "Studio"]
    out = []
    for i, nm in enumerate(names, 1):
        cls = "on" if i == step else ("done" if i < step else "")
        out.append('<a class="%s"><span class="n">%02d</span><span class="l">%s</span></a>' % (cls, i, nm))
    return '<nav class="idx" aria-label="Intro, step %d of 3">%s</nav>' % (step, "".join(out))


def tb(left, action, datum=False):
    return ('<div class="tbw"><div class="tb"><span class="t1"></span><span class="t2"></span>'
            '<div class="d m">%s%s</div><div class="a">%s</div></div></div>'
            % ('<span class="dt"></span>' if datum else "", left, action))


SKIP = '<a class="skip m">Skip <span style="font-family:Inter Tight;font-size:13px">→</span></a>'

# ---------- S-17 Splash (static launch screen, every launch) ----------
MARK_CSS = """
.mk{position:absolute;left:147px;top:374px;width:96px;height:96px}
.mk .c{position:absolute;width:16px;height:16px;border-color:#E6E7E9;border-style:solid}
.mk .c1{top:0;left:0;border-width:1.5px 0 0 1.5px}.mk .c2{top:0;right:0;border-width:1.5px 1.5px 0 0}
.mk .c3{bottom:0;left:0;border-width:0 0 1.5px 1.5px}.mk .c4{bottom:0;right:0;border-width:0 1.5px 1.5px 0}
.mk .g{position:absolute;left:20px;right:20px;top:60px;border-top:1.5px solid #E6E7E9}
.mk .s{position:absolute;width:4px;height:4px;background:#E6E7E9;top:58.5px}
.mk .ray{position:absolute;left:20px;top:60px;width:52px;border-top:1px solid #8B8F96;transform-origin:0 0;transform:rotate(-34deg)}
"""
MARK = ('<div class="mk" aria-label="Car Studio"><span class="c c1"></span><span class="c c2"></span><span class="c c3"></span>'
        '<span class="c c4"></span><span class="g"></span><span class="s" style="left:18px"></span><span class="s" style="right:18px"></span>'
        '<span class="ray"></span></div>')

splash = MARK + '<div class="m" style="position:absolute;left:0;right:0;top:780px;text-align:center;font-size:11px;color:#8B8F96">Car&nbsp;Studio</div>'

# ---------- S-17b Ident (first launch only, keyframe ~0.45 s) ----------
ident_css = MARK_CSS + """
.pl{opacity:.38}
.mk2{position:absolute;left:10px;top:54px;right:10px;height:496px;z-index:7}
.mk2 .c{position:absolute;width:16px;height:16px;border-color:#E6E7E9;border-style:solid}
.mk2 .c1{top:0;left:0;border-width:1.5px 0 0 1.5px}.mk2 .c2{top:0;right:0;border-width:1.5px 1.5px 0 0}
.mk2 .c3{bottom:0;left:0;border-width:0 0 1.5px 1.5px}.mk2 .c4{bottom:0;right:0;border-width:0 1.5px 1.5px 0}
.mk2 .g{position:absolute;left:0;right:0;top:307px;border-top:.5px solid rgba(230,231,233,.55)}
.ghost{position:absolute;left:147px;top:374px;width:96px;height:96px;opacity:.25}
"""
ident = ('<div class="pl"><img class="full" src="%sshadowed-performance-car.png" style="object-position:50%% 38%%" alt=""></div>' % IMG
         + '<div class="mk2"><span class="c c1"></span><span class="c c2"></span><span class="c c3"></span><span class="c c4"></span></div>'
         + '<div class="b" style="position:absolute;left:16px;top:100px;font-size:52px;line-height:48px;opacity:.5;z-index:8">Car<br><span style="color:#8B8F96">Studio</span></div>')

# ---------- Intro 01 · Welcome ----------
o1_css = ".pl>img.full{filter:contrast(1.06)}"
o1 = ('<div class="pl"><img class="full" src="%sshadowed-performance-car.png" style="object-position:50%% 38%%" alt="A car in a dark studio, lit by one raking light">%s</div>' % (IMG, ticks(54, 550))
      + '<div class="b" style="position:absolute;left:16px;top:100px;font-size:52px;line-height:48px;z-index:8">Car<br><span style="color:#8B8F96">Studio</span></div>'
      + SKIP
      + '<div class="rail m"><b>01</b>·&nbsp;Photo<i></i>As&nbsp;shot</div>'
      + '<div class="hl"><span>Photograph a car.</span><span class="a">We do the studio.</span></div>'
      + tb("Under&nbsp;a&nbsp;<b>minute</b>", "Next <span style='font-family:Inter Tight'>→</span>")
      + progress(1))

# ---------- Intro 02 · Cutout (split keyframe, wipe at 52%) ----------
o2_css = """
.half{position:absolute;top:0;bottom:0;overflow:hidden}
.half img{position:absolute}
.L{left:0;width:203px}.R{left:203px;right:0;background:#0E0F11}
.R .fl{position:absolute;left:-203px;width:390px;top:488px;bottom:0;background:#16171A;border-top:.5px solid #2A2C30}
.R .cs1{position:absolute;left:-200px;width:420px;top:468px;height:30px;border-radius:50%;background:#000;filter:blur(12px);opacity:.85}
.R .cs2{position:absolute;left:-190px;width:400px;top:482px;height:7px;border-radius:50%;background:#000;filter:blur(2px)}
.wipe{position:absolute;left:203px;top:44px;height:516px;border-left:1px solid #E6E7E9;z-index:7}
.wipe .s{position:absolute;left:-3px;width:5px;height:5px;background:#E6E7E9}
.wipe .live{position:absolute;left:-4px;top:18px;width:7px;height:7px;background:#FF4F12}
.lbl{position:absolute;top:66px;font-size:11px;z-index:7}
"""
HERO = 'src="%shero-front34.png" style="left:-83px;top:0;width:560px;height:560px"' % IMG
CUT = 'src="%scutout-front34.png" style="left:-278px;top:262px;width:540px"' % IMG
o2 = ('<div style="position:absolute;left:0;right:0;top:0;height:44px;background:#050506;z-index:9"></div><div class="pl">'
      '<div class="half L"><img %s alt="The same car, as shot outdoors"></div>' % HERO
      + '<div class="half R"><div class="fl"></div><div class="cs1"></div><div class="cs2"></div><img %s alt="The car cut out"></div>' % CUT
      + ticks(54, 550) + '</div>'
      + '<div class="wipe"><span class="live"></span><span class="s" style="top:250px"></span><span class="s" style="top:350px"></span></div>'
      + '<span class="lbl m" style="left:16px;color:#E6E7E9;background:#050506;padding:3px 6px">As shot</span>'
      + '<span class="lbl m" style="left:215px;color:#E6E7E9;padding:3px 0">Cutout</span>'
      + SKIP
      + '<div class="rail m"><b>02</b>·&nbsp;Cutout<i></i>No&nbsp;masking</div>'
      + '<div class="hl"><span>The car, lifted out.</span><span class="a">Automatically.</span></div>'
      + tb("Cutout&nbsp;·&nbsp;<b>Auto</b>", "Next <span style='font-family:Inter Tight'>→</span>")
      + progress(2))

# ---------- Intro 03 · Studio (light ray, D16 Light marks) ----------
o3_css = """
.fl{position:absolute;left:0;right:0;top:446px;bottom:0;background:#16171A;border-top:.5px solid #2A2C30}
.cs1{position:absolute;left:40px;width:320px;top:424px;height:30px;border-radius:50%;background:#000;filter:blur(12px);opacity:.9}
.cs2{position:absolute;left:50px;width:296px;top:438px;height:7px;border-radius:50%;background:#000;filter:blur(2px)}
.car{position:absolute;left:30px;top:304px;width:330px;z-index:3}
.ray{position:absolute;left:196px;top:300px;width:170px;border-top:1px solid #FF4F12;transform-origin:0 0;transform:rotate(-146deg);z-index:5}
.ref{position:absolute;left:96px;width:100px;top:300px;border-top:.5px dashed #8B8F96;z-index:4}
.arc{position:absolute;left:136px;top:240px;width:120px;height:120px;border-radius:50%;border:.5px dashed #8B8F96;clip-path:polygon(0 0,50% 0,50% 50%,0 50%);z-index:4}
.deg{position:absolute;left:24px;top:124px;font-size:56px;line-height:1;color:#FF4F12;z-index:6}
.dl{position:absolute;left:28px;top:182px;font-size:11px;color:#8B8F96;z-index:6}
"""
o3 = ('<div class="pl"><div class="fl"></div><div class="cs1"></div><div class="cs2"></div>'
      '<img class="car" src="%scutout-front34.png" alt="The car in a graphite studio">' % IMG
      + '<div class="ref"></div><div class="arc"></div><div class="ray"></div><span class="deg n">34°</span><span class="dl m">Light · elevation</span>'
      + '<span class="cap m" style="left:16px;top:66px"><b>05</b> Graphite cyc · 5600K</span>'
      + ticks(54, 550) + '</div>'
      + '<div class="rail m"><b>03</b>·&nbsp;Studio<i></i>SC&nbsp;<b>5600K</b>&nbsp;·&nbsp;LT&nbsp;<b>34°</b></div>'
      + '<div class="hl"><span>Set the light.</span><span class="a">By the number.</span></div>'
      + tb("Next&nbsp;·&nbsp;<b>0001</b>", "Start <span style='font-family:Inter Tight'>→</span>")
      + progress(3))

# ---------- T-01 · Transition keyframe (~0.26 s of 0.52 s) ----------
t1_css = o3_css + """
.pl{top:112px;height:376px;left:0;width:390px;transition:none}
.car,.cs1,.cs2{opacity:.35}
.car{top:130px;left:40px;width:310px}
.fl{top:290px}.cs1{top:270px}.cs2{top:283px}
.hl{opacity:.25;top:620px}
.mast{position:absolute;left:16px;top:52px;font-family:'Barlow Condensed';font-weight:700;font-size:52px;line-height:48px;text-transform:uppercase;opacity:.5}
"""
t1 = ('<div class="b mast">Studio<br><span style="color:#8B8F96">ledger</span></div>'
      '<div class="pl" style="top:184px;height:300px"><div class="fl" style="top:214px"></div><div class="cs1" style="top:196px;left:60px;width:270px"></div>'
      '<img class="car" src="%scutout-front34.png" style="top:96px;left:56px;width:278px;opacity:.3" alt="">' % IMG
      + ticks(10, 290) + '</div>'
      + '<div class="hl" style="opacity:.2;top:604px"><span>Set the light.</span></div>'
      + tb("Next&nbsp;·&nbsp;<b>0001</b>", "New entry <span style='font-family:Inter Tight'>+</span>")
      + '<nav class="idx"><a class="on"><span class="n">01</span><span class="l">Studio</span></a><a class="off"><span class="n">02</span><span class="l">Edit</span></a><a class="off"><span class="n">03</span><span class="l">Scenes</span></a></nav>')
t1_css = """
.pl{position:absolute;left:0;width:390px;overflow:hidden;background:#0E0F11}
.fl{position:absolute;left:0;right:0;bottom:0;background:#16171A;border-top:.5px solid #2A2C30}
.cs1{position:absolute;height:26px;border-radius:50%;background:#000;filter:blur(12px);opacity:.5}
.car{position:absolute;z-index:3}
.mast{position:absolute;left:16px;top:52px;font-size:52px;line-height:48px;opacity:.6}
"""

# ---------- S-01 · ST-01 landing (empty Studio, per 04 §8) ----------
land_css = """
.mast{position:absolute;left:16px;right:16px;top:44px;height:116px;padding-top:8px;display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:12px}
.mast h1{font-family:'Barlow Condensed';font-weight:700;font-size:52px;line-height:48px;text-transform:uppercase}
.mast .c{text-align:right;font-size:12px;color:#8B8F96;line-height:16px}
.mast .c .n{font-size:32px;line-height:28px;color:#E6E7E9;display:block;margin-bottom:2px}
.rh{position:absolute;left:0;right:0;top:160px;height:24px;display:flex;align-items:center;gap:10px;padding:0 16px;font-size:11px;color:#8B8F96;border-top:.5px solid #2A2C30;border-bottom:.5px solid #2A2C30}
.rh b{font-weight:500;color:#E6E7E9}.rh i{flex:1;border-top:.5px dashed #2A2C30}
.lead{position:absolute;left:0;right:0;top:184px;height:240px;background:#0E0F11}
.lead .fl{position:absolute;left:0;right:0;top:206px;bottom:0;background:#16171A;border-top:.5px solid #2A2C30}
.lm{position:absolute;left:16px;right:16px;top:424px;height:64px;display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:6px}
.lm .n{font-size:68px;line-height:.8;letter-spacing:-.025em;margin-left:-3px;color:transparent;-webkit-text-stroke:1px #2A2C30}
.line{position:absolute;left:16px;right:16px;top:512px;font-size:15px;line-height:20px;color:#8B8F96;border-top:.5px solid #2A2C30;padding-top:16px}
.line span{color:#E6E7E9}
"""
land = ('<div class="mast"><h1>Studio<br><span style="color:#8B8F96">ledger</span></h1><div class="c"><span class="n">00</span>entries</div></div>'
        '<div class="rh m"><b>0000</b><i></i>No&nbsp;entries</div>'
        '<div class="lead"><div class="fl"></div>%s<span class="cap m" style="left:16px;top:12px">No entries · Plate <b>00</b></span></div>' % ticks(10, 230)
        + '<div class="lm"><span class="n">0001</span><span class="m" style="font-size:11px;color:#8B8F96;text-align:right">Your first entry</span></div>'
        + '<div class="line"><span>Photograph a car.</span> We do the studio.</div>'
        + tb("Next&nbsp;·&nbsp;<b>0001</b>", "New entry <span style='font-family:Inter Tight'>+</span>")
        + '<nav class="idx"><a class="on"><span class="n">01</span><span class="l">Studio</span></a><a class="off"><span class="n">02</span><span class="l">Edit</span></a><a class="off"><span class="n">03</span><span class="l">Scenes</span></a></nav>')

SCREENS = [
    ("s17-splash", "Splash", MARK_CSS, splash),
    ("s17b-ident", "Ident", ident_css, MARK + ident),
    ("o01-welcome", "Intro 01", o1_css, o1),
    ("o02-cutout", "Intro 02", o2_css, o2),
    ("o03-studio", "Intro 03", o3_css, o3),
    ("t01-transition", "Transition", t1_css, t1),
    ("t02-landing", "Studio empty", land_css, land),
]

if __name__ == "__main__":
    for sid, title, css, body in SCREENS:
        if sid == "s17b-ident":
            body = body.replace(MARK, '', 1)
        open(os.path.join(HERE, sid + ".html"), "w").write(HEAD % (title, css, body))
    print("wrote", len(SCREENS))
