import os
D=os.path.dirname(os.path.abspath(__file__))
CSS='''
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,700;1,800&family=Inter+Tight:wght@600&family=Martian+Mono:wght@400;500&family=Instrument+Serif:ital@1&display=block');
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:390px;height:844px;background:#050506;color:#E6E7E9;overflow:hidden}
body{position:relative;font-family:'Inter Tight',sans-serif;font-weight:600}
.b{font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase}
.n{font-family:'Barlow Condensed';font-weight:800;font-style:italic}
.m{font-family:'Martian Mono';font-weight:400;text-transform:uppercase;letter-spacing:.12em}
.alloy{color:#8B8F96}.graph{color:#2A2C30}
.sb{height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 28px 0 32px;font-size:15px;font-family:-apple-system,'Inter Tight';font-weight:600}
.sb i{display:inline-block;width:24px;height:11px;border:1px solid #E6E7E9;border-radius:3px;position:relative}
.sb i:after{content:'';position:absolute;inset:1.5px;background:#E6E7E9;border-radius:1px}
.rule{border-top:1px solid #2A2C30}
.dash{border-top:1px dashed #2A2C30}
.tk{position:absolute;width:5px;height:5px;background:#E6E7E9}
.crop{position:absolute;width:12px;height:12px;border-color:#E6E7E9;border-style:solid;opacity:.85}
.c1{top:10px;left:10px;border-width:1px 0 0 1px}.c2{top:10px;right:10px;border-width:1px 1px 0 0}
.c3{bottom:10px;left:10px;border-width:0 0 1px 1px}.c4{bottom:10px;right:10px;border-width:0 1px 1px 0}
.idx{position:absolute;left:0;right:0;bottom:0;height:82px;background:#050506;border-top:1px solid #2A2C30;display:grid;grid-template-columns:1fr 1fr 1fr}
.idx a{display:block;padding:12px 16px 0;height:58px;color:#8B8F96;text-decoration:none;border-right:1px solid #2A2C30;position:relative}
.idx a:last-child{border-right:0}
.idx a .n{font-size:22px;line-height:1;display:block;color:#2A2C30;-webkit-text-stroke:1px #8B8F96;color:transparent}
.idx a .l{font-size:12px;letter-spacing:.02em;margin-top:4px;display:block}
.idx a.on{color:#E6E7E9}
.idx a.on .n{color:#E6E7E9;-webkit-text-stroke:0}
.idx a.on:before{content:'';position:absolute;left:0;right:0;top:-1px;height:2px;background:#E6E7E9}
.home{position:absolute;bottom:8px;left:50%;width:134px;height:5px;margin-left:-67px;border-radius:3px;background:#E6E7E9}
.rh{height:24px;display:flex;align-items:center;gap:10px;padding:0 16px;font-size:9px;color:#8B8F96;border-top:1px solid #2A2C30;border-bottom:1px solid #2A2C30;white-space:nowrap}
.rh b{font-weight:500;color:#E6E7E9}.rh i{flex:1;border-top:1px dashed #2A2C30;font-style:normal}
.tb{display:grid;grid-template-columns:58% 42%;height:56px;border:1px solid #E6E7E9;position:relative}
.tb .d{display:flex;align-items:center;justify-content:center;font-size:10.5px;position:relative}
.tb .d .dt{position:absolute;top:7px;left:7px;width:6px;height:6px;background:#FF4F12}
.tb .a{background:#E6E7E9;color:#050506;display:flex;align-items:center;justify-content:center;gap:10px;font-size:22px;letter-spacing:.02em}
.tb .t1{position:absolute;top:-3px;left:-3px;width:5px;height:5px;background:#E6E7E9}
.tb .t2{position:absolute;bottom:-3px;right:-3px;width:5px;height:5px;background:#E6E7E9}
'''
SB='<div class="sb"><span>9:41</span><span style="display:flex;gap:6px;align-items:center"><svg width="17" height="11"><rect x="0" y="7" width="3" height="4" fill="#E6E7E9"/><rect x="4.5" y="5" width="3" height="6" fill="#E6E7E9"/><rect x="9" y="2.5" width="3" height="8.5" fill="#E6E7E9"/><rect x="13.5" y="0" width="3" height="11" fill="#E6E7E9"/></svg><i></i></span></div>'
def idx(on):
    names=['Studio','Edit','Scenes']
    s='<nav class="idx">'
    for i,nm in enumerate(names):
        s+=f'<a class="{"on" if i==on else ""}"><span class="n">0{i+1}</span><span class="l">{nm}</span></a>'
    return s+'</nav><div class="home"></div>'
def page(title,body,extra=''):
    return f'<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=390"><title>{title}</title><style>{CSS}{extra}</style></head><body>{SB}{body}</body></html>'

# ---------- EDITOR ----------
ruler=''
for i in range(0,101,2):
    x=16+i*3.58
    h=14 if i%10==0 else 7
    ruler+=f'<line x1="{x:.1f}" y1="{22-h}" x2="{x:.1f}" y2="22" stroke="{"#8B8F96" if i%10==0 else "#2A2C30"}" stroke-width="1"/>'
px=16+64*3.58
ruler+=f'<line x1="{px:.1f}" y1="0" x2="{px:.1f}" y2="26" stroke="#E6E7E9" stroke-width="2"/><rect x="{px-3:.1f}" y="-1" width="6" height="6" fill="#E6E7E9"/>'
ed_extra='''
.hd{height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 16px}
.hd .t,.hd .x{min-height:44px;display:flex;align-items:center;gap:4px}
.hd .t{font-size:18px;letter-spacing:.02em}
.hd .x{font-size:14px}
.plate{position:relative;height:254px;overflow:hidden;background:#0E0F11}
.plate img{position:absolute;left:14px;top:56px;width:362px;z-index:2}
.plate .fl{position:absolute;left:0;right:0;top:192px;bottom:0;background:#2A2C30;opacity:.55}
.plate .sh{position:absolute;left:22px;width:350px;top:172px;height:34px;border-radius:50%;background:#000;filter:blur(14px);opacity:.75}
.plate .sh2{position:absolute;left:58px;width:290px;top:184px;height:9px;border-radius:50%;background:#000;filter:blur(3px);opacity:.95;z-index:1}
.plate .cap{position:absolute;left:16px;bottom:14px;font-size:9px;color:#E6E7E9}
.plate .cap2{position:absolute;right:16px;bottom:14px;font-size:9px;color:#8B8F96}
.plate .gl{position:absolute;left:0;right:0;top:192px;border-top:1px dashed rgba(230,231,233,.28)}
.plate .ax{position:absolute;top:0;bottom:0;left:50%;border-left:1px dashed rgba(230,231,233,.18)}
.lg{padding:0 16px}
.row{height:44px;display:grid;grid-template-columns:34px 1fr auto;align-items:center;border-bottom:1px solid #2A2C30}
.row .no{font-size:10px;color:#8B8F96}
.row .lb{font-size:14px;color:#8B8F96}
.row .lb small{font-size:12px;color:#2A2C30;margin-left:8px;color:#5b5e64}
.row .v{font-size:26px;line-height:1;color:#E6E7E9}
.row .v u{text-decoration:none;font-size:15px;margin-left:2px;color:#8B8F96;font-style:italic}
.act{border-bottom:1px solid #2A2C30;padding:12px 0 14px;position:relative}
.act .top{display:grid;grid-template-columns:34px 1fr auto;align-items:baseline}
.act .lb{font-size:14px;color:#E6E7E9}
.act .sub{font-size:12px;color:#8B8F96}
.big{display:flex;align-items:flex-end;justify-content:flex-end;gap:10px;margin-top:-6px;height:96px}
.big .g{font-size:52px;line-height:1;color:transparent;-webkit-text-stroke:1px #2A2C30;margin-bottom:8px}
.big .main{font-size:112px;line-height:.86;letter-spacing:-.01em}
.big .main u{text-decoration:none;font-size:36px;color:#8B8F96}
.ends{display:flex;justify-content:space-between;font-size:12px;color:#8B8F96;margin-top:2px}
.sub2{display:grid;grid-template-columns:34px 1fr 1fr;font-size:12px;color:#8B8F96;margin-top:10px}
.sub2 b{font-family:'Inter Tight';font-weight:600;font-size:18px;color:#E6E7E9;margin-left:6px;font-variant-numeric:tabular-nums}
'''
editor=f'''
<div class="hd"><span class="b t">‹ 0042 · Sedan</span><span class="x">Export</span></div>
<div class="rh m"><b>0042</b><i></i>SC <b>5600K</b> · SH <b>64</b> · LT <b>34°</b> · RF <b>12</b></div><div class="plate">
 <img src="../../img/cutout-front34.png" alt=""><div class="fl"></div><div class="sh"></div><div class="sh2"></div>
 <div class="gl"></div><div class="ax"></div>
 <span class="crop c1"></span><span class="crop c2"></span><span class="crop c3"></span><span class="crop c4"></span>
 <svg style="position:absolute;left:18px;top:18px" width="64" height="50" viewBox="0 0 64 50">
  <defs><pattern id="h" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(34)"><line x1="0" y1="0" x2="0" y2="3" stroke="#E6E7E9" stroke-width=".6"/></pattern></defs>
  <path d="M2 48 L44 48 A42 42 0 0 0 36.8 24.5 Z" fill="url(#h)" opacity=".6"/>
  <line x1="2" y1="48" x2="60" y2="48" stroke="#E6E7E9"/><line x1="2" y1="48" x2="50" y2="15.6" stroke="#E6E7E9"/>
 </svg>
 <span class="n" style="position:absolute;left:70px;top:16px;font-size:20px">34°</span>
 <span class="m cap">Plate 07 · Studio 04 · 5600 K</span>
 <span class="m cap2">Edges 98%</span>
</div>
<div class="lg">
 <div class="row"><span class="m no">01</span><span class="lb">Scene <small>Studio 04 cyc</small></span><span class="n v">5600<u>K</u></span></div>
 <div class="act">
  <div class="top"><span class="m no" style="font-size:10px;color:#E6E7E9">02</span><span class="lb">Shadow <span class="sub">· Softness</span></span><span class="sub" style="color:#E6E7E9">⇠ drag ⇢</span></div>
  <div class="big"><span class="n g">63</span><span class="n main">64<u>%</u></span><span class="n g">65</span></div>
  <svg width="358" height="26" style="display:block;margin-left:-16px;overflow:visible">{ruler}</svg>
  <div class="sub2"><span></span><span>Length<b>1.4 m</b></span><span>Opacity<b>0.71</b></span></div>
 </div>
 <div class="row"><span class="m no">03</span><span class="lb">Light <small>Key azimuth</small></span><span class="n v">34<u>°</u></span></div>
 <div class="row"><span class="m no">04</span><span class="lb">Reflection <small>Floor</small></span><span class="n v">12<u>%</u></span></div>
 <div class="tb" style="margin-top:12px"><span class="t1"></span><span class="t2"></span><div class="d m"><span class="dt"></span>Δ Softness 52 → 64</div><div class="a b">Apply <span style="font-family:Inter Tight">→</span></div></div>
</div>
{idx(1)}
'''
open(f'{D}/editor.html','w').write(page('Ledger · Editor',editor,ed_extra))

# ---------- HOME ----------
home_extra='''
.mast{padding:10px 16px 12px;display:flex;justify-content:space-between;align-items:flex-end}
.mast h1{font-family:'Barlow Condensed';font-weight:700;font-size:54px;line-height:.9;text-transform:uppercase;letter-spacing:-.005em}
.mast .c{text-align:right;font-size:12px;color:#8B8F96;line-height:1.5}
.mast .c .n{font-size:30px;color:#E6E7E9;display:block;line-height:1}
.lead{position:relative;margin-top:0;height:226px;overflow:hidden;background:#0E0F11}
.lead img{position:absolute;left:6px;top:46px;width:378px;z-index:2}
.lfl{position:absolute;left:0;right:0;top:200px;bottom:0;background:#2A2C30;opacity:.55;border-top:1px dashed rgba(230,231,233,.28)}
.lsh{position:absolute;left:10px;width:380px;top:180px;height:34px;border-radius:50%;background:#000;filter:blur(14px);opacity:.75}
.lsh2{position:absolute;left:44px;width:320px;top:194px;height:9px;border-radius:50%;background:#000;filter:blur(3px);z-index:1}
.lm{display:flex;justify-content:space-between;align-items:flex-end;padding:10px 16px 0}
.lm .n{font-size:46px;line-height:.85}
.lm .m{font-size:9px;color:#8B8F96}
.lm .ser{font-family:Instrument Serif;font-style:italic;font-size:18px;color:#E6E7E9}
.lead .meta{position:absolute;left:16px;right:16px;bottom:12px;display:flex;justify-content:space-between;align-items:flex-end}
.lead .meta .n{font-size:46px;line-height:.85}
.lead .meta .m{font-size:9px}
.lead .ser{font-family:'Instrument Serif';font-style:italic;font-size:20px;position:absolute;right:18px;top:14px;color:#E6E7E9}
.hdr{display:grid;grid-template-columns:62px 70px 1fr auto;padding:12px 16px 6px;font-size:9px;color:#8B8F96;border-bottom:1px solid #2A2C30;margin:0 0}
.lst{padding:0 16px}
.r{display:grid;grid-template-columns:62px 70px 1fr auto;align-items:center;height:60px;border-bottom:1px solid #2A2C30}
.r .no{font-size:22px;color:#E6E7E9}
.r .th{width:58px;height:40px;overflow:hidden;position:relative;background:#0E0F11}
.r .th img{position:absolute;width:100%;height:100%;object-fit:cover;filter:none}
.r .nm{font-size:14px}
.r .nm small{display:block;font-size:12px;color:#8B8F96;margin-top:3px}
.r .dt{font-size:12px;color:#8B8F96;text-align:right}
.new{margin:14px 16px 0}
'''
rows=[('0041','../../img/rear34.png','Coupe · rear ¾','Salt flat · 3 edits','Dec 14'),('0040','../../img/side-red.png','Hatch · profile','Concrete · 7 edits','Dec 12'),('0039','../../img/revealed-side.png','Tourer · profile','Dusk · exported','Dec 09')]
rr=''.join(f'<div class="r"><span class="n no">{a}</span><span class="th"><img src="{b}"></span><span class="nm">{c}<small>{d}</small></span><span class="dt">{e}</span></div>' for a,b,c,d,e in rows)
home=f'''
<div class="mast"><h1>Studio<br><span class="alloy">ledger</span></h1><div class="c"><span class="n">42</span>entries · Dec</div></div>
<div class="rh m"><b>0042</b><i></i>SC <b>5600K</b> · SH <b>64</b> · LT <b>34°</b> · RF <b>12</b></div><div class="lead">
 <div class="lfl"></div><div class="lsh"></div><div class="lsh2"></div><img src="../../img/cutout-front34.png" alt="">
 <span class="crop c1"></span><span class="crop c2"></span><span class="crop c3"></span><span class="crop c4"></span>
 </div>
<div class="lm"><span class="n">0042</span><span style="text-align:right"><span class="ser">in progress</span><br><span class="m">Sedan · Studio 04 · Shadow 64%</span></span></div>
<div class="hdr m"><span>No.</span><span>Plate</span><span>Entry</span><span>Date</span></div>
<div class="lst">{rr}</div>
<div class="new"><div class="tb"><span class="t1"></span><span class="t2"></span><div class="d m" style="color:#8B8F96">Next · 0043</div><div class="a b">New entry <span style="font-family:Inter Tight">+</span></div></div></div>
{idx(0)}
'''
open(f'{D}/home.html','w').write(page('Ledger · Studio',home,home_extra))

# ---------- LIBRARY ----------
lib_extra='''
.hd{height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 16px}
.hd .t,.hd .x{min-height:44px;display:flex;align-items:center;gap:4px}
.hd .t{font-size:18px}
.prev{position:relative;height:206px;overflow:hidden}
.prev .sky{position:absolute;inset:0;background:url(../../img/offer-dusk.png) 0% 0%/260% auto no-repeat;filter:grayscale(.3) brightness(.55) blur(2px)}
.prev .floor{position:absolute;left:0;right:0;bottom:0;height:62px;background:#2A2C30;opacity:.7}
.prev .sh{position:absolute;left:40px;width:310px;bottom:50px;height:22px;border-radius:50%;background:#000;filter:blur(9px);opacity:.85}
.prev .sh2{position:absolute;left:64px;width:270px;bottom:56px;height:8px;border-radius:50%;background:#000;filter:blur(2px);z-index:1}
.prev .car{position:absolute;left:30px;width:330px;bottom:50px;z-index:2}
.prev .gl{position:absolute;left:0;right:0;bottom:62px;border-top:1px dashed rgba(230,231,233,.3)}
.prev .m{position:absolute;left:30px;top:16px;z-index:3;font-size:9px}
.sp{padding:0 16px}
.s{display:grid;grid-template-columns:62px 1fr 92px;align-items:center;height:62px;border-bottom:1px solid #2A2C30;position:relative}
.s .no{font-size:36px;line-height:1;color:transparent;-webkit-text-stroke:1px #8B8F96}
.s .nm{font-family:'Barlow Condensed';font-weight:700;font-size:22px;text-transform:uppercase;line-height:1}
.s .nm small{display:block;font-family:'Inter Tight';font-weight:600;font-size:12px;text-transform:none;color:#8B8F96;margin-top:5px;letter-spacing:0}
.s .sw .hz{position:absolute;left:0;right:0;bottom:16px;border-top:1px dashed rgba(230,231,233,.35)}
.s .sw{background-repeat:no-repeat!important;width:92px;height:48px;overflow:hidden;position:relative}
.s .sw img{position:absolute;width:260%;max-width:none;filter:grayscale(.25) brightness(.8)}
.s.on .no{color:#E6E7E9;-webkit-text-stroke:0}
.s.on .nm:after{content:'';position:absolute;left:62px;top:8px;width:6px;height:6px;background:#FF4F12}
.s.on:before{content:'';position:absolute;left:-16px;top:0;bottom:-1px;width:3px;background:#E6E7E9}
.s.on .sw:after{content:'';position:absolute;inset:0;border:1px solid #E6E7E9}
.cnt{display:flex;justify-content:space-between;padding:12px 16px 8px;font-size:12px;color:#8B8F96;border-bottom:1px solid #2A2C30}
'''
specs=[('01','../../img/offer-dusk.png','Dusk forecourt','3200 K · Refl 18%',True),('02','../../img/rain-overhead.png','Wet asphalt','4100 K · Refl 42%',False),('03','../../img/taillight-in-mist.png','Mist hall','4800 K · Refl 6%',False),('04','../../img/shadowed-performance-car.png','Graphite cyc','5600 K · Refl 12%',False),('05','../../img/covered-side.png','Concrete bay','5000 K · Refl 9%',False),('06','../../img/future-tourer.png','Salt flat','6500 K · Refl 3%',False)]
pos={'01':'left:0;top:-10px','02':'left:-150px;top:-10px;width:300%','03':'left:-10px;top:-80px','04':'left:-10px;top:-10px','05':'left:0;top:0','06':'left:0;top:0'}
plates={'01': 'background:url(../../img/offer-dusk.png) 0% 0%/260% auto', '02': 'background:url(../../img/rain-overhead.png) 80% 10%/300% auto', '03': 'background:#3a3c41;box-shadow:inset 0 14px 0 #6a6d73,inset 0 -18px 0 #2A2C30', '04': 'background:#2A2C30;box-shadow:inset 0 -16px 0 #0E0F11', '05': 'background:#8B8F96;box-shadow:inset 0 -14px 0 #5a5d63', '06': 'background:#4a4d52;box-shadow:inset 0 -22px 0 #E6E7E9'}
ss=''.join(f'<div class="s{" on" if on else ""}"><span class="n no">{a}</span><span class="nm">{c}<small>{d}</small></span><span class="sw" style="{plates[a]}"><span class="hz"></span></span></div>' for a,b,c,d,on in specs)
lib=f'''
<div class="hd"><span class="b t">‹ 0042 · Scene</span><span style="font-size:14px" class="alloy">Filter</span></div>
<div class="rh m"><b>0042</b><i></i>SC <b>5600→3200K</b> · RF <b>12→18</b> · pending</div><div class="prev"><div class="sky"></div><div class="floor"></div><div class="gl"></div><div class="sh"></div><div class="sh2"></div><img class="car" src="../../img/cutout-front34.png">
<span class="crop c1"></span><span class="crop c2"></span><span class="crop c3"></span><span class="crop c4"></span></div>
<div class="cnt"><span>Scenes · 06 specimens</span><span>Sort: Kelvin ↓</span></div>
<div class="sp">{ss}</div>
{idx(2)}
'''
open(f'{D}/library.html','w').write(page('Ledger · Scenes',lib,lib_extra))
