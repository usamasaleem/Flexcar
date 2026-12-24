import os,re
D=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(D,'editor.html')).read()
base=src.split('<style>')[1].split('.hd{')[0]
SB=re.search(r'<div class="sb">.*?</div>',src,re.S).group(0)
I='../../../img/'
X='''
.spine{position:absolute;left:0;top:44px;bottom:82px;width:22px;border-right:1px solid #2A2C30;z-index:6;background:#050506}
.spine span{position:absolute;left:4px;transform:rotate(-90deg);transform-origin:left top;font-size:8px;color:#8B8F96;white-space:nowrap}
.hd{position:relative;z-index:6;height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 16px 0 34px}
.hd>*{min-height:44px;display:flex;align-items:center}
.bleed{position:absolute;left:22px;right:0;overflow:hidden}
.bleed img{position:absolute;filter:grayscale(.15) contrast(1.05)}
.ghost{position:absolute;font-family:'Barlow Condensed';font-weight:800;font-style:italic;line-height:.8;letter-spacing:-.03em;color:transparent;-webkit-text-stroke:1.2px rgba(230,231,233,.5)}
.log{position:absolute;left:22px;right:0;z-index:5}
.lr{height:44px;display:grid;grid-template-columns:40px 1fr auto;align-items:center;padding:0 16px 0 12px;border-bottom:1px solid rgba(230,231,233,.16);background:rgba(5,5,6,.55);backdrop-filter:blur(6px)}
.lr .no{font-size:9px;color:#8B8F96}.lr .lb{font-size:14px;color:#8B8F96}
.lr .v{font-family:'Barlow Condensed';font-weight:800;font-style:italic;font-size:26px;line-height:1}
.lr.on{background:rgba(5,5,6,.2);border-bottom-color:#E6E7E9}.lr.on .lb,.lr.on .no{color:#E6E7E9}
'''
def page(t,body,on):
    nav=''.join(f'<a class="{"on" if i==on else ""}"><span class="n">0{i}</span><span class="l">{l}</span></a>' for i,l in [(1,'Studio'),(2,'Edit'),(3,'Scenes')])
    return f'<!doctype html><html><head><meta charset="utf-8"><title>Ledger X · {t}</title><style>{base}{X}</style></head><body>{SB}{body}<nav class="idx">{nav}</nav><div class="home"></div></body></html>'
def spine(lbls):
    return '<div class="spine m">'+''.join(f'<span style="top:{y}px">{s}</span>' for y,s in lbls)+'</div>'
# EDITOR
ed=spine([(140,'Entry 0042'),(330,'Plate 07'),(560,'Fol. 02 / 04')])+f'''
<div class="hd"><span class="b" style="font-size:18px">‹ 0042 · Sedan</span><span style="font-size:14px">Export</span></div>
<div class="bleed" style="top:88px;height:396px;background:#0E0F11">
 <span class="ghost" style="left:-14px;top:8px;font-size:300px">64</span>
 <img src="{I}cutout-front34.png" style="left:-40px;top:150px;width:470px;z-index:2">
 <div style="position:absolute;left:0;right:0;top:330px;border-top:1px dashed rgba(230,231,233,.3)"></div>
 <span class="m" style="position:absolute;right:16px;top:14px;font-size:9px;color:#8B8F96;z-index:3">Shadow · Softness</span>
 <span class="n" style="position:absolute;right:16px;top:30px;font-size:40px;z-index:3">64<span style="font-size:18px;color:#8B8F96">%</span></span>
 <span class="m" style="position:absolute;left:12px;bottom:12px;font-size:9px;z-index:3">Studio 04 · 5600 K</span>
 <span class="m" style="position:absolute;right:16px;bottom:12px;font-size:9px;color:#8B8F96;z-index:3">Edges 98%</span>
</div>
<div class="log" style="top:440px">
 <div class="lr on"><span class="m no">02</span><span class="lb">Shadow <span style="color:#8B8F96;font-size:12px">⇠ drag ⇢</span></span><span class="v">64%</span></div>
 <svg width="368" height="30" style="display:block;background:#050506">{''.join(f'<line x1="{12+i*7.2:.1f}" y1="{6 if i%5==0 else 14}" x2="{12+i*7.2:.1f}" y2="24" stroke="{"#8B8F96" if i%5==0 else "#2A2C30"}"/>' for i in range(48))}<line x1="242" y1="0" x2="242" y2="30" stroke="#E6E7E9" stroke-width="2"/></svg>
 <div style="background:#050506">
 <div class="lr"><span class="m no">01</span><span class="lb">Scene</span><span class="v">5600K</span></div>
 <div class="lr"><span class="m no">03</span><span class="lb">Light · azimuth</span><span class="v">34°</span></div>
 <div class="lr"><span class="m no">04</span><span class="lb">Reflection</span><span class="v">12%</span></div>
 <div style="padding:12px 16px 0 12px"><div class="tb"><span class="t1"></span><span class="t2"></span><div class="d m"><span class="dt"></span>Δ Softness 52 → 64</div><div class="a b">Apply <span style="font-family:Inter Tight">→</span></div></div></div>
 </div>
</div>'''
# HOME
hm=spine([(120,'Log · Vol. 3'),(400,'Entries 0039–0042'),(640,'Fol. 01')])+f'''
<div class="hd"><span class="b" style="font-size:22px">Studio log</span><span class="m" style="font-size:10px;color:#8B8F96">42 entries</span></div>
<div class="bleed" style="top:88px;height:460px;background:#0E0F11">
 <img src="{I}hero-front34.png" style="left:-60px;top:0;height:460px">
 <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,5,6,0) 40%,rgba(5,5,6,.9) 100%)"></div>
 <span class="ghost" style="left:10px;top:250px;font-size:220px;-webkit-text-stroke-color:rgba(230,231,233,.7)">0042</span>
 <span class="m" style="position:absolute;left:12px;top:14px;font-size:9px;background:#050506;padding:4px 6px">Entry 0042 · Sedan · Front 3/4</span>
 <span class="m" style="position:absolute;right:16px;top:14px;font-size:9px;color:#E6E7E9;background:#050506;padding:4px 6px"><i style="display:inline-block;width:6px;height:6px;background:#FF4F12;margin-right:6px"></i>Rendering</span>
</div>
<div class="log" style="top:548px">
 {''.join(f'<div class="lr"><span class="m no">{n}</span><span class="lb">{l}</span><span class="v">{v}</span></div>' for n,l,v in [('0041','Coupe · Side','Done'),('0040','Wagon · Rear','Done'),('0039','Roadster · Dusk','Draft')])}
 <div style="padding:14px 16px 0 12px"><div class="tb" style="grid-template-columns:1fr"><span class="t1"></span><span class="t2"></span><div class="a b">New entry +</div></div></div>
</div>'''
# LIBRARY
sp=[('S·01','Studio cyc','5600K','cutout-front34.png'),('S·02','Dusk offer','3200K','offer-dusk.png'),('S·03','Rain overhead','6500K','rain-overhead.png'),('S·04','Mist taillight','2800K','taillight-in-mist.png'),('S·05','Future tourer','4800K','future-tourer.png'),('S·06','Grey side','5000K','side-grey.png'),('S·07','Performance','4100K','shadowed-performance-car.png')]
rows=''.join(f'''<div style="display:grid;grid-template-columns:40px 1fr 96px;height:{96 if i==1 else 72}px;border-bottom:1px solid {'#E6E7E9' if i==1 else '#2A2C30'};align-items:center;padding:0 16px 0 12px">
<span class="m" style="font-size:9px;color:{'#E6E7E9' if i==1 else '#8B8F96'}">{a}</span><span><span class="b" style="font-size:{22 if i==1 else 17}px;display:block">{b}</span><span class="m" style="font-size:9px;color:#8B8F96">{c} · Specimen</span></span>
<span style="height:{80 if i==1 else 56}px;background:#0E0F11 url({I}{d}) center/cover;filter:grayscale(.2)"></span></div>''' for i,(a,b,c,d) in enumerate(sp))
lb=spine([(150,'Specimens 01–07'),(470,'Fol. 03')])+f'''
<div class="hd"><span class="b" style="font-size:22px">Scenes</span><span class="m" style="font-size:10px;color:#8B8F96">07 specimens</span></div>
<div class="bleed" style="top:88px;height:120px;background:#050506">
 <span class="ghost" style="left:8px;top:-6px;font-size:150px">S·02</span>
 <span class="m" style="position:absolute;right:16px;bottom:10px;font-size:9px">Selected · Dusk offer</span></div>
<div class="log" style="top:208px;background:#050506;border-top:1px solid #2A2C30">{rows}</div>'''
for n,b,o in [('editor',ed,2),('home',hm,1),('library',lb,3)]:
    open(os.path.join(D,n+'.html'),'w').write(page(n,b,o))
