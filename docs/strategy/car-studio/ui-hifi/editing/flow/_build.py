#!/usr/bin/env python3
"""Builds p01–p06 from copies of the approved Ledger Refined Final editor/library markup.
Each output HTML is self-contained (approved CSS copied in, plus a <style id="flow"> delta)."""
import re, pathlib

HERE = pathlib.Path(__file__).resolve().parent
FINAL = HERE.parent.parent / "ledger-evo" / "final"
ED = (FINAL / "editor.html").read_text()
LB = (FINAL / "library.html").read_text()
IMG = "../../../img"  # flow/ -> car-studio/img

def fix_img(s):
    return s.replace("../../../img", IMG)

ED_HEAD = fix_img(ED.split("</head>")[0])
LB_HEAD = fix_img(LB.split("</head>")[0])
RULER = re.search(r'(<div class="rl">.*?</div>)\n', ED, re.S).group(1)
SB = re.search(r'(<div class="sb">.*?</div>)\n', ED, re.S).group(1)
PROTRACTOR = re.search(r'(<svg style="position:absolute;left:18px;top:18px.*?</svg>\n <span class="n"[^>]*>34°</span>)', ED, re.S).group(1)

FLOW_CSS = """
/* ===== Flow · editing states (delta on approved Final) ===== */
/* V-7: rail + mono sub-lines 9 -> 11 pt */
.rh{font-size:11px;gap:8px}
span.nm.rt small,span.lb.rt small{font-size:11px;line-height:14px;margin-top:3px}
/* header: V-1 Undo glyph 44pt left of Export; V-5 CANCEL */
.hd .x{gap:0}
.hd .ug{width:44px;height:44px;display:flex;align-items:center;justify-content:center;margin-right:4px}
.hd .xo{font-size:14px;min-height:44px;display:flex;align-items:center}
.hd .dis{color:#8B8F96}
.hd .cx{font-family:'Martian Mono';font-weight:500;font-size:11px;letter-spacing:.12em;text-transform:uppercase;min-height:44px;min-width:64px;display:flex;align-items:center;justify-content:flex-end}
/* V-4 rail CUTOUT cell (44 pt hit area extends into plate top margin, not drawn) */
.rh .cc{display:flex;align-items:center;height:24px;padding-left:8px;border-left:.5px solid #2A2C30;color:#E6E7E9;font-weight:500}
.rh .cc s{text-decoration:none;color:#8B8F96;font-weight:400}
/* photo as shot (processing / failed) */
.plate .shot{position:absolute;left:0;top:-122px;width:390px;max-width:none;z-index:2}
.plate .cap.tag{background:#050506;padding:5px 8px 4px;left:16px;bottom:16px;line-height:12px}
/* disabled rows */
.r.off .lb.rt{color:#8B8F96}
.r.off .v{color:transparent;-webkit-text-stroke:.75px #8B8F96}
.r.off .v u{color:transparent;-webkit-text-stroke:.6px #8B8F96}
/* step strip (fills the band the active row occupies once editing starts) */
.steps{display:grid;grid-template-columns:repeat(4,1fr);height:56px;border-bottom:.5px solid #2A2C30}
.steps div{position:relative;padding:12px 0 0 10px;border-left:.5px solid #2A2C30}
.steps div:first-child{border-left:0;padding-left:0}
.steps .k{display:flex;align-items:center;gap:6px;font-size:11px;color:#8B8F96;line-height:14px}
.steps .k i{width:5px;height:5px;display:inline-block}
.steps .done i{background:#8B8F96}
.steps .now i{background:#E6E7E9}
.steps .todo i{border:.75px solid #8B8F96}
.steps .nm2{display:block;font-size:13px;line-height:16px;color:#8B8F96;margin-top:6px}
.steps .now .k,.steps .now .nm2{color:#E6E7E9}
.steps .now:before{content:'';position:absolute;left:0;right:0;top:-.5px;height:2px;background:#E6E7E9}
.steps div:first-child.now:before{left:0}
/* title block states */
.tb.dis{border-color:#2A2C30}
.tb.dis .t1,.tb.dis .t2{background:#8B8F96}
.tb.dis .d{color:#8B8F96}
.tb.dis .a{background:#0E0F11;color:#8B8F96;border-left:.5px solid #2A2C30}
.tb .d.two{flex-direction:column;gap:5px;text-align:center;line-height:13px}
.tb .d.two em{font-style:normal;color:#8B8F96}
.tb .a.inert{background:#0E0F11;color:#E6E7E9;border-left:.5px solid #E6E7E9}
/* failed: secondary action band */
.acts{display:grid;grid-template-columns:1fr 1fr;height:56px;border-bottom:.5px solid #2A2C30}
.acts div{position:relative;display:flex;flex-direction:column;justify-content:center;padding-left:0}
.acts div+div{border-left:.5px solid #2A2C30;padding-left:12px}
.acts .tt{font-size:15px;line-height:18px;color:#E6E7E9}
.acts .ss{font-size:11px;line-height:14px;color:#8B8F96;margin-top:3px}
.acts .ar{position:absolute;right:10px;top:12px;font-size:15px;color:#8B8F96;font-family:'Inter Tight'}
.acts div+div .ar{right:0}

/* ===== Round 2 ===== */
.rh{gap:8px}
.rh .cell{align-self:stretch;display:flex;align-items:center;gap:6px;padding-left:10px;margin-left:0;border-left:.5px solid #2A2C30;color:#E6E7E9;font-weight:500}
.rh .cell em{font-style:normal;font-family:'Inter Tight';font-weight:600;font-size:13px;line-height:1;margin-top:-1px}
.rh .cell s{text-decoration:none;color:#8B8F96;font-weight:400}
.plate .cap,.plate .cap2{font-size:11px}
.ch{font-size:10px}
.plate.shotp .tq{box-shadow:0 0 0 1px #050506}
.plate.short{height:208px}
.plate.short .shot{top:-150px}
/* title block pinned at y 692 (as editor/e01) so empty bands stay empty */
.tb{position:absolute;top:692px;left:16px;right:16px;margin:0}
/* one inactive style: Carbon fill, 0.5 Graphite border, Alloy text, Alloy ticks, no arrow */
.tb.off{border-color:#2A2C30}
.tb.off .t1,.tb.off .t2{background:#8B8F96}
.tb.off .d{color:#8B8F96}
.tb.off .a{background:#0E0F11;color:#8B8F96;border-left:.5px solid #2A2C30}
.tb .d.two{flex-direction:column;gap:4px;text-align:center;line-height:14px;padding:0 12px}
.tb.fail .d{color:#E6E7E9}
.r.act .lb.rt{color:#E6E7E9}
"""

def page(head, title, body, extra_css=""):
    head = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", head)
    return f'{head}<style id="flow">{FLOW_CSS}{extra_css}</style></head><body>{SB}\n{body}\n</body></html>\n'

UNDO = '<svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="{c}" stroke-width="1.5" stroke-linecap="square"><path d="M7 4 L3 8 L7 12"/><path d="M3 8 H12.5 A4.5 4.5 0 0 1 12.5 17 H8"/></svg>'

def header(right):
    return f'<div class="hd"><span class="b t">‹ 0042 · Photo 14:02</span><span class="x">{right}</span></div>'

H_CANCEL = header('<span class="cx">Cancel</span>')
H_NORMAL = header(f'<span class="ug" aria-label="Undo">{UNDO.format(c="#E6E7E9")}</span><span class="xo">Export</span>')
H_DIS = header(f'<span class="ug dis" aria-label="Undo, unavailable">{UNDO.format(c="#8B8F96")}</span><span class="xo dis">Export</span>')

TICKS = '<span class="tq q1"></span><span class="tq q2"></span><span class="tq q3"></span><span class="tq q4"></span>'

def plate_shot(cap, short=False):
    return f'''<div class="plate shotp{' short' if short else ''}">
 <img class="shot" src="{IMG}/hero-front34.png" alt="Photo as shot">
 {TICKS}
 <span class="m cap tag" style="z-index:4">{cap}</span>
</div>'''

def plate_cutout(cap, scene="cyc", shadow="64"):
    bg = ""
    if scene == "dusk":
        bg = f'<div class="sky" style="position:absolute;inset:0;background:url({IMG}/offer-dusk.png) 0% 0%/260% auto no-repeat;filter:grayscale(.35) brightness(.5) blur(2px);z-index:0"></div>'
    fl = '<div class="fl" style="background:#141518;opacity:1"></div>' if scene == "dusk" else '<div class="fl"></div>'
    sh = '<div class="sh" style="filter:blur(16px);height:40px;top:172px"></div>' if shadow == "52" else '<div class="sh"></div>'
    return f'''<div class="plate">
 {bg}<img src="{IMG}/cutout-front34.png" alt="">{fl}{sh}<div class="sh2"></div>
 <div class="gl"></div><div class="ax"></div>
 {TICKS}
 {PROTRACTOR}
 <span class="m cap" style="z-index:4">{cap}</span>
</div>'''

LH = '<div class="ch m"><span>No</span><span>Entry</span><span>Amount</span></div>'

def row(no, title, sub, val, unit, off=False, on=False):
    cls = "r off" if off else "r"
    noc = "nc on no" if on else "nc no"
    return f'<div class="{cls}"><span class="{noc}">{no}</span><span class="lb rt">{title}<small>{sub}</small></span><span class="am"><span class="n v">{val}<u>{unit}</u></span></span></div>'

def steps(now):
    names = ["Prepare", "Cutout", "Scene", "Shadow"]
    out = []
    for i, n in enumerate(names, 1):
        st = "done" if i < now else ("now" if i == now else "todo")
        out.append(f'<div class="{st}"><span class="k m"><i></i>Step {i}</span><span class="nm2">{n}</span></div>')
    return '<div class="steps">' + "".join(out) + "</div>"

def tb(left, right, cls="", dot=False, acls=""):
    d = '<span class="dt"></span>' if dot else ""
    return f'<div class="tb {cls}"><span class="t1"></span><span class="t2"></span><div class="d m{" two" if "<br>" in left else ""}">{d}{left.replace("<br>","")}</div><div class="a b {acls}">{right}</div></div>'

ARROW = '<span style="font-family:Inter Tight">→</span>'

IDX_EDIT = '<nav class="idx"><a class=""><span class="n">01</span><span class="l">Studio</span></a><a class="on"><span class="n">02</span><span class="l">Edit</span></a><a class=""><span class="n">03</span><span class="l">Scenes</span></a></nav><div class="home"></div>'

def processing_rows(state):
    return (row("01", "Scene", "Graphite cyc", "5600", "K")
            + row("02", "Shadow", f"Softness · {state}", "52", "%", off=True)
            + row("03", "Light", f"Azimuth · {state}", "34", "°", off=True)
            + row("04", "Reflection", f"Floor · {state}", "12", "%", off=True))

def off_tb(left):
    return tb(left, "Apply", cls="off")

# ---------- p01 processing ----------
p01 = f'''{H_CANCEL}
<div class="rh m"><b>0042</b><i></i>Step <b>2/4</b> · Cutout · <b>00:05</b></div>
{plate_shot("Original · as shot")}
<div class="tbl">{LH}{processing_rows("after cutout")}</div>
{off_tb("Cutout in progress")}
{IDX_EDIT}'''

# ---------- p02 slow ----------
p02 = f'''{H_CANCEL}
<div class="rh m"><b>0042</b><i></i>Step <b>2/4</b> · Cutout · <b>00:12</b></div>
{plate_shot("Original · as shot")}
<div class="tbl">{LH}{processing_rows("after cutout")}</div>
{tb('<span>Taking longer</span><span>You can leave</span><br>', "Apply", cls="off")}
{IDX_EDIT}'''

# ---------- p03 failed ----------
FAIL_TB = tb('<span>Couldn&rsquo;t cut out</span><span>the car</span><br>', "Try again " + ARROW, cls="fail")
def act_row(title, sub):
    return f'<div class="r act"><span class="nc no"></span><span class="lb rt">{title}<small>{sub}</small></span><span></span></div>'
p03 = f'''{H_DIS}
<div class="rh m"><b>0042</b><i></i>Cutout · <b>No connection</b> · 00:31</div>
{plate_shot("Original · as shot", short=True)}
<div class="tbl">{LH}{processing_rows("no cutout")}{act_row("Choose another photo", "From Photos")}{act_row("Keep original", "Original only")}</div>
{FAIL_TB}
{IDX_EDIT}'''

CELL = '<span class="cell">Cutout <em>›</em></span>'
CELL_CHECK = '<span class="cell">Cutout <s>· check</s> <em>›</em></span>'

# ---------- base editor (after cutout), all rows collapsed as in e01 ----------
def editor_body(cap, r01sub, r01val, r04, title_block, header=H_NORMAL, scene="cyc", cell=CELL):
    return f'''{header}
<div class="rh m"><b>0042</b><i></i>{cell}</div>
{plate_cutout(cap, scene=scene, shadow="52")}
<div class="tbl">{LH}
 {row("01", "Scene", r01sub, r01val, "K")}
 {row("02", "Shadow", "Softness", "52", "%")}
 {row("03", "Light", "Key azimuth", "34", "°")}
 {row("04", "Reflection", "Floor", r04, "%")}
</div>
{title_block}
{IDX_EDIT}'''

# ---------- p04 review sheet ----------
SHEET_CSS = """
.dim{position:absolute;inset:0;background:rgba(5,5,6,.78);z-index:50}
.sheet{position:absolute;left:0;right:0;top:152px;bottom:0;background:#050506;border-top:.5px solid #2A2C30;z-index:60}
.sheet .lh2{height:24px;display:flex;justify-content:space-between;align-items:center;padding:0 16px;font-size:10px;color:#8B8F96;border-bottom:.5px solid #2A2C30}
.sheet .lh2 b{font-weight:500;color:#E6E7E9}
.zoom{position:absolute;left:16px;right:16px;top:36px;height:276px;background:#0E0F11;overflow:hidden;outline:.5px solid #2A2C30}
.zoom img{position:absolute;width:855px;max-width:none;left:-299px;top:-148px;filter:url(#edge)}
.zoom .tq{z-index:4}
.mini{position:absolute;right:12px;top:12px;width:64px;height:28px;border:.5px solid #2A2C30;z-index:3;background:#0E0F11}
.mini img{position:absolute;left:4px;top:3px;width:56px;filter:brightness(.7)}
.mini i{position:absolute;left:23px;top:14px;width:24px;height:13px;border:.75px solid #E6E7E9;border-bottom:0}
.rd{position:absolute;left:16px;right:16px;top:312px;height:40px;display:flex;align-items:flex-end;padding-bottom:9px;justify-content:space-between;border-bottom:.5px solid #2A2C30}
.rd .n{font-size:24px;line-height:1;margin-right:8px}
.rd .m{font-size:11px;color:#8B8F96}
.note{position:absolute;left:16px;right:16px;top:352px;height:64px;display:flex;align-items:center}
.note i{position:absolute;left:0;top:29.5px;width:5px;height:5px;background:#E6E7E9}
.note .t{position:absolute;left:52px;font-size:11px;line-height:14px;color:#E6E7E9}
.sheet .tbl{position:absolute;left:0;right:0;top:416px;border-top:.5px solid #2A2C30;margin:0 16px}
.sheet .tbl .r{border-top:0}
.sheet .tb{position:absolute;top:540px;left:16px;right:16px;margin:0}
.sheet .home{z-index:70}
"""
EDGE_SVG = '''<svg width="0" height="0" style="position:absolute"><filter id="edge" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB">
<feComponentTransfer in="SourceAlpha" result="a"><feFuncA type="discrete" tableValues="0 1"/></feComponentTransfer>
<feMorphology in="a" operator="dilate" radius="1" result="d"/><feComposite in="d" in2="a" operator="out" result="o"/>
<feFlood flood-color="#8B8F96"/><feComposite in2="o" operator="in" result="line"/>
<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="line"/></feMerge></filter></svg>'''
review_bg = editor_body("05 Graphite cyc · 5600K", "Graphite cyc", "5600", "12",
                        tb("No changes to apply", "Apply", cls="off"), cell=CELL_CHECK)
sheet = f'''<div class="dim"></div>
<div class="sheet">{EDGE_SVG}
 <div class="lh2 m"><b>Cutout review</b><span>0042</span></div>
 <div class="zoom">
  <img src="{IMG}/cutout-front34.png" alt="Cutout edge at the front wheel, 2.5x">
  <span class="tq q1"></span><span class="tq q2"></span><span class="tq q3"></span><span class="tq q4"></span>
  <span class="mini"><img src="{IMG}/cutout-front34.png" alt=""><i></i></span>
 </div>
 <div class="rd"><span style="display:flex;align-items:baseline"><span class="n">2.5×</span><span class="m">Zoom · 1–6×</span></span><span class="m" style="line-height:14px">Front wheel</span></div>
 <div class="note"><i></i><span class="t m">Check the edges</span></div>
 <div class="tbl">
  <div class="r"><span class="nc no">01</span><span class="lb rt">Try again<small>Cut out the car again</small></span><span class="am" style="border-left:0"></span></div>
  <div class="r"><span class="nc no">02</span><span class="lb rt">Choose another photo<small>From Photos</small></span><span class="am" style="border-left:0"></span></div>
 </div>
 {tb("Edges look right?", "Keep " + ARROW)}
 <div class="home"></div>
</div>'''
p04 = review_bg.replace(IDX_EDIT, IDX_EDIT.replace('<div class="home"></div>', "")) + sheet

# ---------- p06 scene used ----------
p06 = editor_body("01 Dusk forecourt · 3200K", "Dusk forecourt", "3200", "18",
                  tb('Scene used · 3200K', "Applied", cls="off"), scene="dusk")

# ---------- p05 library ----------
lib = LB
lib = fix_img(lib)
lib = lib.replace('<span style="font-size:14px" class="x">Filter</span>', '<span></span>')
lib = lib.replace('SC <b>5600→3200K</b> · RF <b>12→18</b> · pending', 'SC <b>5600→3200K</b> · RF <b>12→18</b>')
lib = lib.replace('<span class="sw" style="background:#222326;box-shadow:inset 0 -14px 0 #18191B"><span class="hz"></span></span>',
                  '<span class="sw" style="background:#222326;box-shadow:inset 0 -14px 0 #18191B"><span class="hz"></span><span class="m iu">In use</span></span>')
lib_css = """
.rh{font-size:11px}
.lh{font-size:10px}
.prev .cap,.prev .cap2{font-size:11px}
span.nm.rt small{font-size:11px;line-height:14px;margin-top:3px}
.s.cur .sw{outline:.5px dashed #8B8F96;outline-offset:-.5px}
.s .sw .iu{position:absolute;left:0;right:0;top:13px;text-align:center;font-size:11px;line-height:14px;color:#E6E7E9;letter-spacing:.12em}
"""
lib = lib.replace('<div class="s"><span class="nc no">05</span>', '<div class="s cur"><span class="nc no">05</span>')
lib = lib.replace("</style></head>", lib_css + "</style></head>", 1)
lib = lib.replace("<title>Ledger · Scenes</title>", "<title>p05 · Scene library · pending preview</title>")

files = {
    "p01-processing.html": page(ED_HEAD, "p01 · Processing", p01),
    "p02-slow.html": page(ED_HEAD, "p02 · Slow", p02),
    "p03-failed.html": page(ED_HEAD, "p03 · Failed", p03),
    "p04-review.html": page(ED_HEAD, "p04 · Cutout review", p04, SHEET_CSS),
    "p05-library.html": lib,
    "p06-scene-used.html": page(ED_HEAD, "p06 · Scene used", p06),
}
for k, v in files.items():
    (HERE / k).write_text(v)
print("built", len(files))
