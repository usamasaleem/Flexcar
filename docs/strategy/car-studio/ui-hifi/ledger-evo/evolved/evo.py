import os
D=os.path.dirname(os.path.abspath(__file__));I='../../../img/'
CSS='''@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,700;1,800&family=Inter+Tight:wght@600&family=Martian+Mono:wght@400;500&display=block');
*{box-sizing:border-box;margin:0;padding:0}html,body{width:390px;height:844px;background:#050506;color:#E6E7E9;overflow:hidden}
body{position:relative;font-family:'Inter Tight';font-weight:600}
.n{font-family:'Barlow Condensed';font-weight:800;font-style:italic}.b{font-family:'Barlow Condensed';font-weight:700;text-transform:uppercase}
.m{font-family:'Martian Mono';text-transform:uppercase;letter-spacing:.12em;font-size:9px;color:#8B8F96}
.sb{position:absolute;top:0;left:0;right:0;height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 28px 0 32px;font-size:15px;z-index:5}
.ph{position:absolute;left:0;right:0;top:0;overflow:hidden;background:#0B0C0E}.ph img{position:absolute;width:100%;height:100%;object-fit:cover}
.ph:after{content:'';position:absolute;inset:0;background:linear-gradient(#05050699,transparent 22%,transparent 55%,#050506)}
.rail{position:absolute;left:0;top:44px;bottom:0;width:44px;border-right:1px solid #2A2C30;z-index:4;background:#050506;display:flex;flex-direction:column}
.rail a{flex:0 0 auto;height:96px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;border-bottom:1px solid #2A2C30;color:#8B8F96;position:relative}
.rail a .n{font-size:20px;color:transparent;-webkit-text-stroke:1px #8B8F96}.rail a.on{color:#E6E7E9}.rail a.on .n{color:#E6E7E9;-webkit-text-stroke:0}
.rail a.on:before{content:'';position:absolute;right:-1px;top:0;bottom:0;width:2px;background:#E6E7E9}
.rail a span.m{writing-mode:vertical-rl;transform:rotate(180deg);font-size:8.5px}.rail a.on span.m{color:#E6E7E9}
.sheet{position:absolute;left:0;right:0;bottom:0;background:#050506;border-top:1px solid #E6E7E9;z-index:3}
.grab{height:22px;display:flex;align-items:center;justify-content:center}.grab i{width:36px;height:3px;background:#8B8F96}
.row{display:grid;grid-template-columns:34px 1fr 1px 104px;align-items:center;height:58px;border-top:1px solid #2A2C30;padding-left:16px}
.row .no{font-size:10px}.row .lb{font-size:15px}.row .lb small{display:block;font-family:'Martian Mono';font-size:8.5px;letter-spacing:.12em;text-transform:uppercase;color:#8B8F96;margin-top:4px;font-weight:400}
.row .vr{height:100%;background:#2A2C30}.row .v{text-align:right;padding-right:16px;font-size:34px;line-height:1}.row .v u{text-decoration:none;font-size:15px;color:#8B8F96;margin-left:2px}
.colh{display:grid;grid-template-columns:34px 1fr 1px 104px;padding-left:16px;height:22px;align-items:center}.colh span:last-child{text-align:right;padding-right:16px}
.tb{display:grid;grid-template-columns:58% 42%;height:56px;border:1px solid #E6E7E9;margin:12px 16px 0}
.tb .d{display:flex;align-items:center;justify-content:center;font-size:10px;font-family:'Martian Mono';text-transform:uppercase;letter-spacing:.1em;gap:8px}.tb .d i{width:6px;height:6px;background:#FF4F12}
.tb .a{background:#E6E7E9;color:#050506;display:flex;align-items:center;justify-content:center;font-family:'Barlow Condensed';font-weight:700;font-size:22px;text-transform:uppercase}
.home{position:absolute;bottom:8px;left:50%;width:134px;height:5px;margin-left:-67px;border-radius:3px;background:#E6E7E9;z-index:9}
.crop{position:absolute;width:12px;height:12px;border:solid #E6E7E9;opacity:.8;z-index:2}
'''
SB='<div class="sb"><span>9:41</span><span class="m" style="color:#E6E7E9">100%</span></div>'
def rail(on):
  L=[('01','Studio'),('02','Edit'),('03','Scenes')]
  return '<nav class="rail">'+''.join(f'<a class="{"on" if a==on else ""}"><span class="n">{a}</span><span class="m">{b}</span></a>' for a,b in L)+'<div style="flex:1"></div><span class="m" style="writing-mode:vertical-rl;transform:rotate(180deg);padding:14px 0;align-self:center">5600K · 34°</span></nav>'
def page(name,body):
  open(os.path.join(D,name+'.html'),'w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>Ledger Evolved · {name}</title><style>{CSS}</style></head><body>{SB}{body}<div class="home"></div></body></html>')
def row(no,lb,sm,v,u): return f'<div class="row"><span class="m no">{no}</span><span class="lb">{lb}<small>{sm}</small></span><span class="vr"></span><span class="n v">{v}<u>{u}</u></span></div>'
crops='<span class="crop" style="left:56px;top:56px;border-width:1px 0 0 1px"></span><span class="crop" style="right:12px;top:56px;border-width:1px 1px 0 0"></span>'
# HOME
page('home',f'''<div class="ph" style="height:470px"><img src="{I}hero-front34.png"></div>{rail("01")}{crops}
<div style="position:absolute;left:60px;top:330px;z-index:2"><span class="m">Entry 0042 · Sedan · Plate 07</span><div class="b" style="font-size:44px;line-height:.95;margin-top:8px">Studio 04,<br><span style="color:#8B8F96">ready to apply.</span></div></div>
<div class="sheet" style="height:400px;left:44px"><div class="grab"><i></i></div><div class="colh m"><span>No</span><span>Last entries</span><span></span><span>Amount</span></div>
{row('41','Rear 3/4','Dusk · 2h ago','82','%')}{row('40','Side · Red','Cyc · Mon','91','%')}{row('39','Revealed','Mist · Sun','77','%')}
<div class="tb"><div class="d"><i></i>4 drafts open</div><div class="a">New entry →</div></div></div>''')
# EDITOR
page('editor',f'''<div class="ph" style="height:464px"><img src="{I}cutout-front34.png" style="object-fit:contain;top:40px"></div>{rail("02")}{crops}
<span class="m" style="position:absolute;left:60px;top:60px;z-index:2;color:#E6E7E9">0042 · Sedan</span><span class="m" style="position:absolute;right:16px;top:60px;z-index:2">Export</span>
<span class="m" style="position:absolute;left:60px;top:430px;z-index:2">Edges 98% · Plate 07</span>
<div class="sheet" style="height:380px;left:44px"><div class="grab"><i></i></div><div class="colh m"><span>No</span><span>Entry</span><span></span><span>Amount</span></div>
{row('01','Scene','Studio 04 cyc','5600','K')}
<div class="row" style="height:72px;background:#0B0C0E;border-left:2px solid #E6E7E9"><span class="m no" style="color:#E6E7E9">02</span><span class="lb">Shadow<small>⇠ drag amount ⇢ · was 52</small></span><span class="vr"></span><span class="n v" style="font-size:48px">64<u>%</u></span></div>
{row('03','Light','Key azimuth','34','°')}{row('04','Reflection','Floor','12','%')}
<div class="tb"><div class="d"><i></i>Δ 52 → 64</div><div class="a">Apply →</div></div></div>''')
# LIBRARY
imgs=['hero-front34','rear34','side-red','revealed-side','taillight-in-mist']
rows=''.join(f'''<div style="display:grid;grid-template-columns:34px 1fr 1px 104px;align-items:center;height:{150 if k==0 else 66}px;border-top:1px solid #2A2C30;padding-left:16px;position:relative;overflow:hidden">
{f'<img src="{I}{im}.png" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:brightness(.45)">' if k==0 else ''}
<span class="m" style="position:relative;font-size:10px;{'color:#E6E7E9' if k==0 else ''}">{42-k:04d}</span>
<span style="position:relative;display:flex;align-items:center;gap:10px">{'' if k==0 else f'<img src="{I}{im}.png" style="width:56px;height:40px;object-fit:cover">'}<span style="font-size:15px">{['Sedan','Rear 3/4','Side · Red','Revealed','Mist'][k]}<small class="m" style="display:block;margin-top:4px;font-size:8.5px">{['Live · Studio 04','Dusk','Cyc','Mist','Night'][k]}</small></span></span>
<span style="height:100%;background:#2A2C30;position:relative"></span><span class="n" style="text-align:right;padding-right:16px;font-size:30px;position:relative">{[88,82,91,77,69][k]}<u style="text-decoration:none;font-size:14px;color:#8B8F96">%</u></span></div>''' for k,im in enumerate(imgs))
page('library',f'''{rail("03")}<div style="position:absolute;left:44px;right:0;top:44px"><div style="padding:16px"><span class="m">Ledger · 42 entries · Score col.</span><div class="b" style="font-size:40px;line-height:1;margin-top:6px"><span style="color:#8B8F96">All plates,</span> one ledger.</div></div>
<div class="colh m"><span>No</span><span>Entry · preview live</span><span></span><span>Score</span></div>{rows}</div>''')
