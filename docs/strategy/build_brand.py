"""Builds brand-directions.html. Edit here, then run: python3 build_brand.py"""
import pathlib, math

DEFS='''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".38" stop-color="#fff" stop-opacity=".08"/><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9fb2c0"/><stop offset=".45" stop-color="#222c36"/><stop offset="1" stop-color="#10161d"/></linearGradient>
<radialGradient id="rim"><stop offset="0" stop-color="#fff"/><stop offset=".75" stop-color="#b8bec5"/><stop offset="1" stop-color="#6d747c"/></radialGradient>
<radialGradient id="floor"><stop offset="0" stop-color="#000" stop-opacity=".38"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<linearGradient id="cloth" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbfbfb"/><stop offset=".6" stop-color="#c4c7ca"/><stop offset="1" stop-color="#8f9397"/></linearGradient>
</defs></svg>'''

def wheel(x):
    spokes=''.join(f'<path d="M{x} 168L{x+29*math.cos(math.radians(a)):.1f} {168+29*math.sin(math.radians(a)):.1f}"/>' for a in range(-90,270,36))
    return f'<circle cx="{x}" cy="168" r="43" fill="#15171a"/><circle cx="{x}" cy="168" r="31" fill="url(#rim)"/><circle cx="{x}" cy="168" r="26" fill="#2a2f35"/><g stroke="#d9dde2" stroke-width="5" stroke-linecap="round">{spokes}</g><circle cx="{x}" cy="168" r="29" fill="none" stroke="#e8ebee" stroke-width="3"/><circle cx="{x}" cy="168" r="7" fill="#eef0f2"/>'

BODY='M28 150C28 128 38 119 70 113C110 105 150 100 187 96C226 67 264 52 326 50C394 48 434 63 480 94C522 98 556 102 568 116C577 129 577 151 568 164L540 169H522A50 50 0 0 0 422 169H190A50 50 0 0 0 90 169L46 168C34 166 28 160 28 150Z'
def car(cls=''):
    return f'''<svg class="car {cls}" viewBox="0 30 600 192" role="img" aria-label="Illustration of a sedan"><ellipse cx="305" cy="209" rx="296" ry="12" fill="url(#floor)"/>
<path d="{BODY}" style="fill:var(--paint)"/><path d="{BODY}" fill="url(#shade)"/>
<path d="M202 97C234 74 266 61 320 59L324 96ZM334 59C388 58 422 69 461 95L337 96Z" fill="url(#glass)"/>
<path d="M58 124C190 108 420 104 562 119" stroke="#fff" stroke-opacity=".55" stroke-width="2.5" fill="none"/><path d="M194 152H420L416 167H196Z" fill="#000" opacity=".38"/>
<path d="M200 100C196 130 198 148 206 160M329 99L331 160M452 99C458 112 458 120 452 128" stroke="#000" stroke-opacity=".35" stroke-width="1.5" fill="none"/>
<path d="M290 112h24M406 112h24" stroke="#fff" stroke-opacity=".7" stroke-width="4" stroke-linecap="round"/><path d="M196 96l-4-11 22-3 3 14Z" style="fill:var(--paint)"/>
<path d="M33 129L76 118L68 129L35 139Z" fill="#f4fbff"/><path d="M542 108L570 119L571 130L540 119Z" fill="#c9252d"/><path d="M33 152h40l-6 12H42Z" fill="#101215"/>{wheel(140)}{wheel(472)}</svg>'''

def covered():
    return '''<svg class="car" viewBox="0 20 600 205" role="img" aria-label="Car under a silver cover"><ellipse cx="305" cy="210" rx="296" ry="13" fill="url(#floor)"/><circle cx="145" cy="188" r="25" fill="#17191c"/><circle cx="470" cy="188" r="25" fill="#17191c"/>
<path d="M22 196C30 148 52 122 104 110C148 101 172 94 200 79C240 49 292 40 342 43C408 47 446 70 488 91C546 99 574 122 584 196L552 188L530 205L498 183L455 193L420 207L372 188L318 204L262 187L214 206L178 184L120 190L88 207L58 186Z" fill="url(#cloth)"/>
<g stroke="#7f848a" stroke-opacity=".45" stroke-width="3" fill="none" stroke-linecap="round"><path d="M104 113C96 140 92 170 88 202M200 82C196 120 182 155 178 182M262 52C250 100 270 150 262 184M342 46C350 100 318 160 318 200M420 61C405 115 425 165 420 203M488 94C506 130 492 165 498 180M545 115C540 145 536 175 530 201"/></g></svg>'''

def blueprint():
    return '''<svg class="plan" viewBox="0 0 200 250" role="img" aria-label="Top view line drawing"><g fill="none" stroke="currentColor" stroke-width="1.2"><path d="M70 12C86 4 114 4 130 12C145 22 148 46 148 70V196C148 224 142 238 128 242C110 247 90 247 72 242C58 238 52 224 52 196V70C52 46 55 22 70 12Z"/><path d="M63 80C84 68 116 68 137 80L130 108C110 102 90 102 70 108ZM70 178C90 184 110 184 130 178L136 206C116 214 84 214 64 206ZM70 108V178M130 108V178M52 94L38 98V108L52 106M148 94L162 98V108L148 106M66 18C74 38 74 58 70 68M134 18C126 38 126 58 130 68"/><rect x="76" y="118" width="19" height="24" rx="6"/><rect x="105" y="118" width="19" height="24" rx="6"/><rect x="76" y="150" width="48" height="22" rx="6"/><path d="M22 6V243M18 6h8M18 243h8M52 130H148" stroke-dasharray="3 3"/></g></svg>'''

def phone(label,cls,body):
    return f'<figure><div class="phone {cls}"><div class="status"><span>9:41</span><i></i></div>{body}</div><figcaption>{label}</figcaption></figure>'
def tiles(items,cls='tiles'): return f'<div class="{cls}">'+''.join(f'<div><small>{a}</small><b>{b}</b></div>' for a,b in items)+'</div>'
def swatches(items): return '<div class="sw">'+''.join(f'<div><i style="background:{c}"></i><b>{n}</b><small>{c}</small></div>' for n,c in items)+'</div>'

def option(key,num,name,line,idea,pal,type_,voice,phones,poster,good,risk,logo,domain):
    return f'''<section class="opt {key}" id="{key}"><div class="inner">
<div class="head"><div><p class="num">Option {num}</p><h2>{name}</h2><p class="line">{line}</p><p>{idea}</p></div><div class="logo">{logo}</div></div>
<div class="kit">{swatches(pal)}<div class="type"><span class="aa">Aa</span><p><b>{type_}</b><br>{voice}</p></div></div>
<div class="row">{phones}<figure><div class="poster">{poster}</div><figcaption>Social post from the studio app</figcaption></figure></div>
<div class="verdict"><p><b>Works because</b> {good}</p><p><b>Watch out</b> {risk}</p><p><b>Name check</b> {domain}</p></div></div></section>'''

# A  GARNET
mA='<svg viewBox="0 0 48 48" width="52" height="52" aria-hidden="true"><rect width="48" height="48" rx="15" fill="#E5333B"/><path d="M31 18a10 10 0 1 0 2 8h-9" fill="none" stroke="#fff" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
navA='<div class="nav"><span class="on">Home</span><span>Search</span><span>Visits</span><span>Me</span></div>'
a1=f'<div class="body"><small>Good morning</small><h3>Find your<br>next drive</h3><div class="seg"><i class="on">Buy</i><i>Rent weekly</i></div><div class="chips"><i class="on">All cars</i><i>SUV</i><i>Sedan</i><i>Truck</i></div><div class="promo"><small>JUST ARRIVED</small><b>Charger<br><em>R/T 2019</em></b>{car()}</div><div class="hd"><b>Available</b><small>View all ›</small></div><div class="card">{car()}<b>2019 Dodge Charger R/T</b><div class="hd"><small>91,522 mi · Auto</small><strong>$22,900</strong></div></div></div>{navA}'
a2=f'<div class="hero"><span class="back">‹</span><small>DODGE</small><h1>Charger</h1><small>R/T · 2019</small>{car()}</div><div class="body"><div class="thumbs"><i class="on">{car()}</i><i>{car()}</i><i>{car()}</i><i>+12</i></div><b>Specifications</b>'+tiles([('Mileage','91,522'),('Drive','RWD'),('Gearbox','Auto'),('Fuel','Gas'),('Seats','5'),('Engine','5.7 V8')])+'<div class="buy"><div><small>Price</small><strong>$22,900</strong></div><span class="cta">Test drive →</span></div></div>'
a3=f'<div class="body"><div class="hd"><b>Garnet Studio</b><small>3 / 12</small></div><h3>Looking<br>sharp.</h3><small>Original</small><div class="stage lot">{car()}</div><small>Studio</small><div class="stage studio">{car()}</div><div class="ok">✓ Car unchanged · background only</div><span class="cta wide">Make a post →</span></div>'
pA=f'<small>JUST ARRIVED</small><h1>Charger</h1><p>R/T · 2019 · 91,522 mi</p>{car()}<div class="pf"><strong>$22,900</strong><span class="cta">Book a drive</span></div><div class="pl">{mA.replace("52","28")}<b>garnet</b></div>'
A=option('garnet',1,'Garnet','Bold marketplace energy.','Off-white showroom, black type, one confident red. Big model names, a floating pill bar and chunky spec tiles. Closest to your first reference.',
[('Garnet red','#E5333B'),('Ink','#121214'),('Showroom','#F4F3F1'),('Card','#FFFFFF')],'Manrope, extra bold headlines','Voice: quick and upbeat. "Find your next drive."',
phone('Home','',a1)+phone('Car page','',a2)+phone('Studio sub-app','',a3),pA,
'it is easy to read on a sunny lot, the red button is never missed, and posts stand out in a feed.','many car apps use this look, so the logo, photography and layout have to make it ours. Red must stay away from payment and credit messages, where it reads as a warning.',
f'<div class="mark">{mA}<b>garnet</b></div><small>garnet studio · sub-app</small>','drivegarnet.com and garnetdrive.com showed unregistered.')

# B  DATUM
mB='<svg viewBox="0 0 48 48" width="52" height="52" aria-hidden="true"><g fill="none" stroke="#3450E8" stroke-width="3"><path d="M8 8h14c11 0 18 6 18 16s-7 16-18 16H8Z"/><path d="M2 24h20" /></g><circle cx="25" cy="24" r="4" fill="#3450E8"/></svg>'
dots='<div class="dots">'+''.join(f'<button type="button" style="background:{c}" data-paint="{c}" aria-label="{n} paint"></button>' for n,c in [('Silver','#c9cdd3'),('Graphite','#5a616b'),('Blue','#1f5f8f'),('Navy','#14284a'),('Sand','#c9a373'),('Red','#8d2f27'),('Black','#17181b')])+'</div>'
b1=f'<div class="body"><div class="hd"><b class="word">DATUM</b><small>Menu</small></div><div class="search">Search 23 cars</div><div class="chips"><i class="on">All</i><i>Under $15k</i><i>Trucks</i></div>'+''.join(f'<div class="item" style="--paint:{c}"><div class="hd"><div><b>{n}</b><small>{m}</small></div><strong>{p}</strong></div>{car()}</div>' for n,m,p,c in [('Charger R/T','2019 · 91,522 mi','$22,900','#5a616b'),('Altima 2.5 SV','2018 · 116k mi','$10,500','#17181b'),('Versa SV','2020 · 116k mi','$9,900','#8d2f27')])+'</div>'
b2=f'<div class="body paintable"><div class="hd"><small>‹ Back</small><small>Save</small></div><h3>Charger R/T</h3><small>2019 sports sedan</small><div class="price">$22,900</div>'+tiles([('Mileage','91,522'),('Power','370 hp'),('Drive','RWD')],'tiles three')+f'<div class="turn">{car()}</div>{dots}<small class="c">Colour preview. Not available colours.</small>'+tiles([('Gearbox','Automatic'),('Seats','5'),('Doors','4'),('Fuel','Gasoline')],'tiles two')+'<span class="cta wide">Book a test drive</span></div>'
b3=f'<div class="body"><div class="hd"><b class="word">DATUM STUDIO</b><small>Report</small></div><h3>Measured,<br>not retouched.</h3><div class="draw">{blueprint()}<ul><li><small>Background</small><b>Replaced</b></li><li><small>Paint</small><b>Kept</b></li><li><small>Wheels</small><b>Kept</b></li><li><small>Marks</small><b>2 noted</b></li></ul></div><div class="stage studio">{car()}</div><span class="cta wide">Approve photo</span></div>'
pB=f'<div class="hd"><b class="word">DATUM</b><small>New listing</small></div><h1>Charger R/T</h1><p>2019 sports sedan</p>{car()}'+tiles([('Mileage','91,522'),('Power','370 hp'),('Drive','RWD')],'tiles three')+'<div class="pf"><strong>$22,900</strong><span class="cta">Details</span></div>'
B=option('datum',2,'Datum','Precise, transparent, technical.','Cool pale blue, navy ink and electric blue. Fine lines, spec tiles, a turntable arc and top-view drawings. It makes "here are the facts" the look. Follows your third reference. Try the colour dots.',
[('Signal blue','#3450E8'),('Navy ink','#171B30'),('Mist','#EEF2FA'),('Tile','#E3E8F3')],'Instrument Sans, regular weight, generous space','Voice: calm and exact. "Every number, up front."',
phone('Inventory','',b1)+phone('Car page','',b2)+phone('Studio sub-app','',b3),pB,
'it fits the honest-price and car-unchanged promises, and it will carry over cleanly to the website.','it can feel cool and corporate to a first-time buyer, and thin text needs care in bright light. Drawings need data we may not have for every used car.',
f'<div class="mark">{mB}<b class="word">DATUM</b></div><small>DATUM STUDIO · sub-app</small>','datumauto.com, datumcars.com and drivedatum.com showed unregistered.')

# C  UNVEIL
mC='<svg viewBox="0 0 48 48" width="52" height="52" aria-hidden="true"><circle cx="24" cy="24" r="24" fill="#0d0d0f"/><path d="M13 31c3-14 8-18 11-18s8 4 11 18l-6-3-5 4-5-4Z" fill="#f2f2f2"/></svg>'
plate='<div class="plate"><small>STOCK</small><b>UV 0142</b></div>'
c1=f'<div class="body"><div class="mid"><b class="word">unveil</b><small>◂ Wynn Road, Las Vegas</small></div><div class="stagec">{covered()}</div><h3 class="c">New arrival.<br>Friday.</h3><div class="two"><div class="dark"><b>Get first look</b><small>We tell you when the cover comes off</small></div><div><b>Book a visit</b><small>Pick a time that suits you</small></div></div><div class="list">Cars under $15k<span>›</span></div><div class="list">Weekly rentals<span>›</span></div></div>'
c2=f'<div class="body"><div class="mid"><b class="word">unveil</b></div><p class="c">Your car is</p><h3 class="c big">ready to see</h3><small class="c">4625 Wynn Road · Today 2:00</small><div class="stagec">{car()}<div class="rope"><i></i><i></i></div></div><div class="sheet"><div class="hd"><div><b>Dodge</b> <small>Charger R/T</small></div>{plate}</div><div class="hd"><small>Price</small><strong>$22,900</strong></div><span class="cta wide">I am on my way</span></div></div>'
c3=f'<div class="body"><div class="mid"><b class="word">unveil studio</b><small>photo 3 of 12</small></div><div class="reveal"><div class="stage studio">{car()}</div><div class="stage lot">{car()}</div><input type="range" min="0" max="100" value="48" id="rv" aria-label="Reveal studio photo"></div><small class="c">Drag to compare</small><h3 class="c">take the<br>cover off.</h3><div class="list">Car unchanged<span>✓</span></div><span class="cta wide">Make a post</span></div>'
pC=f'<div class="mid"><b class="word">unveil</b></div><h1>charger</h1><p>2019 R/T · 91,522 miles</p><div class="stagec">{car()}</div><div class="pf">{plate}<strong>$22,900</strong></div><span class="cta wide">Come see it</span>'
C=option('unveil',3,'Unveil','Quiet premium with a reveal moment.','Silver studio, black buttons, large light lowercase type and a plate-style stock tag. A covered car announces arrivals; lifting the cover is how studio photos appear. Follows your cover and valet references.',
[('Black','#0D0D0F'),('Graphite','#4A4B4F'),('Silver','#D9DADC'),('Studio white','#F6F6F6')],'Urbanist, light and large','Voice: short and assured. "your car is ready to see."',
phone('Arrivals','',c1)+phone('Visit ready','',c2)+phone('Studio sub-app','',c3),pC,
'it is the most distinctive of the three and the reveal gives the studio app and social posts a repeatable idea.','it depends on excellent photos, and a luxury mood can put off budget or rebuilding-credit buyers. With no accent colour, buttons and states need strict rules.',
f'<div class="mark">{mC}<b class="word">unveil</b></div><small>unveil studio · sub-app</small>','unveilcars.com and unveilauto.com showed unregistered.')

CSS='''
/* a committed light page: neutral gallery wall, each option paints its own room */
:root{--page:#e9eaec;--pink:#17181a;color-scheme:light}
*{box-sizing:border-box}body{margin:0;background:var(--page);color:var(--pink);font:16px/1.55 Manrope,system-ui,sans-serif}
.inner{max-width:1200px;margin:auto;padding-block:56px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
h1,h2,h3,p,figure{margin:0}h2{font-size:clamp(46px,9vw,92px);line-height:1;letter-spacing:-.04em}.top h1{font-size:clamp(30px,5vw,52px);letter-spacing:-.03em;line-height:1.05;max-width:18ch;margin-bottom:12px}.top p{max-width:66ch}
nav.jump{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}nav.jump a{color:inherit;text-decoration:none;font-weight:700;background:#fff;border-radius:99px;padding:9px 18px}:focus-visible{outline:3px solid #3450E8;outline-offset:2px}
.opt{--paint:#c92b33}.head{display:flex;flex-wrap:wrap;justify-content:space-between;gap:28px;align-items:flex-end}.head>div:first-child{max-width:60ch;display:grid;gap:10px;min-width:0}.num{font-weight:700;opacity:.6}.line{font-size:22px;font-weight:700}
.logo{display:grid;gap:8px;justify-items:start}.mark{display:flex;align-items:center;gap:12px}.mark b{font-size:40px;letter-spacing:-.03em}
.kit{display:flex;flex-wrap:wrap;gap:28px;margin:32px 0;align-items:center}.sw{display:flex;flex-wrap:wrap;gap:12px}.sw div{display:grid;font-size:12.5px;width:96px}.sw i{height:62px;border-radius:14px;border:1px solid #0002;margin-bottom:6px}.type{display:flex;gap:16px;align-items:center}.aa{font-size:64px;line-height:1;font-weight:800}
.row{display:flex;gap:22px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 2px 16px;align-items:flex-start}.row figure{flex:none;scroll-snap-align:start;width:min(272px,86vw)}figcaption{font-size:13px;font-weight:700;text-align:center;margin-top:10px}
.phone{height:588px;border-radius:40px;border:6px solid #fff;box-shadow:0 18px 40px #0002;overflow:hidden;display:flex;flex-direction:column;position:relative;font-size:12px;line-height:1.35}
.status{display:flex;justify-content:space-between;padding:12px 20px 4px;font-weight:700;font-size:12px;position:relative;z-index:2}.status i{width:44px;height:10px;border-radius:9px;background:currentColor;opacity:.8}
.body{padding:8px 14px 14px;display:flex;flex-direction:column;gap:8px;min-height:0;flex:1}.phone small{display:block;opacity:.65;font-size:11px}.car{width:100%;display:block;height:auto}.hd{display:flex;justify-content:space-between;align-items:center;gap:8px}.c{text-align:center}
.chips,.seg,.thumbs{display:flex;gap:6px}.chips i,.seg i{font-style:normal;font-weight:700;padding:6px 11px;border-radius:99px;background:#fff;white-space:nowrap}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}.tiles.two{grid-template-columns:1fr 1fr}.tiles div{padding:7px 8px;border-radius:11px}.tiles b{display:block}
.cta{display:inline-block;font-weight:700;border-radius:99px;padding:10px 15px;white-space:nowrap}.cta.wide{display:block;text-align:center;margin-top:auto}
.stage{height:96px;border-radius:14px;display:flex;align-items:flex-end;padding:8px 14px}.stage.lot{background:linear-gradient(#a9bcc6 52%,#8b8175 52%)}.stage.studio{background:linear-gradient(#fbfbfb 62%,#dcdee1 62%)}
.poster{aspect-ratio:4/5;border-radius:22px;padding:20px;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 18px 40px #0002;overflow:hidden;font-size:12px}.poster h1{font-size:44px;line-height:1;letter-spacing:-.03em}.pf{display:flex;justify-content:space-between;align-items:center;gap:8px}.pf strong{font-size:24px}.pl{display:flex;gap:8px;align-items:center;font-size:16px}
.verdict{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:22px;margin-top:26px;font-size:14.5px}.verdict b{display:block}
/* Garnet */
.garnet{background:#d9dcdf;--r:#E5333B}.garnet .phone{background:#f4f3f1;color:#121214}.garnet h3{font-size:27px;line-height:1.02;font-weight:800;letter-spacing:-.03em}.garnet .chips .on{background:#121214;color:#fff}.garnet .seg{background:#fff;border-radius:99px;padding:3px}.garnet .seg i{flex:1;text-align:center}.garnet .seg .on{background:var(--r);color:#fff}
.garnet .promo{background:linear-gradient(120deg,#0e1114,#26333a);color:#fff;border-radius:18px;padding:12px;display:grid;grid-template-columns:1fr 1.5fr;align-items:end;--paint:#59626b}.garnet .promo small{grid-column:1/-1}.garnet .promo b{font-size:19px;line-height:1.05}.garnet .promo em{font-style:normal;opacity:.55;font-size:13px}
.garnet .card,.garnet .tiles div,.garnet .buy{background:#fff;border-radius:14px}.garnet .card{padding:8px 10px}.garnet .card .car{width:78%;margin:auto}.garnet strong{font-size:17px;font-weight:800}
.garnet .nav{position:absolute;left:14px;right:14px;bottom:12px;background:#1c1d20ee;color:#fff;border-radius:99px;display:flex;justify-content:space-between;align-items:center;padding:5px 18px 5px 5px;font-weight:700;font-size:11px}.garnet .nav .on{background:var(--r);border-radius:99px;padding:10px 16px}
.garnet .hero{margin-top:-34px;padding:44px 16px 6px;background:linear-gradient(165deg,#bcd9ee,#f6f7f8 55%,#dedfe0)}.garnet .hero h1{font-size:46px;line-height:1;font-weight:800;letter-spacing:-.045em}.back{display:inline-grid;place-items:center;width:30px;height:30px;background:#fff9;border-radius:50%;margin-bottom:6px;font-size:20px}
.thumbs i{flex:1;font-style:normal;height:40px;background:#fff;border-radius:10px;display:grid;place-items:center;padding:4px;font-weight:700}.thumbs .on{outline:2px solid var(--r)}
.garnet .buy{display:flex;justify-content:space-between;align-items:center;padding:8px 8px 8px 12px;margin-top:auto}.garnet .cta{background:var(--r);color:#fff}.ok{background:#fff;border-radius:12px;padding:10px;font-weight:700}
.garnet .poster{background:linear-gradient(165deg,#fff,#e4e4e3);color:#121214}.garnet .poster small{color:var(--r);font-weight:800}
/* Datum */
.datum{background:linear-gradient(175deg,#8ea3c9,#e7ecf6);font-family:"Instrument Sans",system-ui,sans-serif;color:#171B30;--paint:#5a616b}.datum h2,.datum h3,.datum h1{font-weight:500}.datum .aa{font-weight:500}.datum .phone,.datum .poster{background:#EEF2FA;color:#171B30}.word{letter-spacing:.12em}.datum h3{font-size:25px;line-height:1.1}
.datum .search{border:1px solid #c6cfe0;border-radius:6px;padding:9px 11px;opacity:.75}.datum .chips i{background:#E3E8F3;border-radius:4px}.datum .chips .on{background:#171B30;color:#fff}.datum .item{background:#fff;border-radius:8px;padding:8px 10px}.datum .item .car{width:72%;margin:2px auto 0}.price{font-size:20px}
.datum .tiles div{background:#E3E8F3;border-radius:4px}.datum .tiles b{font-weight:500;font-size:13px}.datum .turn{position:relative;padding-bottom:10px}.datum .turn:after{content:"";position:absolute;left:4%;right:4%;bottom:0;height:34px;border-bottom:1px solid #9aa8c4;border-radius:50%}
.dots{display:flex;justify-content:center;gap:7px}.dots button{width:20px;height:20px;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1px #9aa8c4;cursor:pointer;padding:0}
.datum .cta{background:#3450E8;color:#fff;border-radius:5px}.draw{display:grid;grid-template-columns:1.1fr 1fr;gap:8px;align-items:center;color:#4d5a80}.plan{width:100%;height:190px}.draw ul{list-style:none;margin:0;padding:0;display:grid;gap:12px;color:#171B30}
/* Unveil */
.unveil{background:linear-gradient(180deg,#a9abae,#e6e6e7);font-family:Urbanist,system-ui,sans-serif;color:#0d0d0f;--paint:#e9eaec}.unveil h2,.unveil h3,.unveil .poster h1{font-weight:300}.unveil .aa{font-weight:300}.unveil .word{letter-spacing:-.01em;font-weight:600;font-size:16px}.unveil .mark .word{font-size:46px;font-weight:300}
.unveil .phone,.unveil .poster{background:radial-gradient(120% 70% at 50% 35%,#fff,#d6d7d9);color:#0d0d0f}.mid{display:grid;justify-items:center}.unveil h3{font-size:28px;line-height:1.05}.unveil h3.big{font-size:34px}.stagec{position:relative;padding:14px 0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:7px}.two>div{background:#fff;border-radius:16px;padding:12px;min-height:84px}.two .dark{background:#3f4044;color:#fff}.list{display:flex;justify-content:space-between;padding:9px 4px;border-bottom:1px solid #0002;font-weight:600}
.unveil .cta{background:#0d0d0f;color:#fff;border-radius:9px}.sheet{background:#fff;border-radius:18px;padding:12px;display:grid;gap:9px;margin-top:auto}.plate{border:1.5px solid #0d0d0f;border-radius:4px;padding:2px 9px;display:flex;gap:8px;align-items:center;background:#fff}.plate small{font-weight:700}.plate b{letter-spacing:.08em}
.rope{position:absolute;left:30%;right:30%;bottom:8px;height:40px;border-top:3px solid #c9252d;display:flex;justify-content:space-between}.rope i{width:5px;height:46px;margin-top:-8px;background:linear-gradient(90deg,#777,#eee,#777);border-radius:3px}
.reveal{position:relative;--v:48%}.reveal .stage{height:150px;--paint:#b8bcc2}.reveal .lot{position:absolute;inset:0;clip-path:inset(0 0 0 var(--v));border-radius:14px}.reveal input{width:100%;accent-color:#0d0d0f;margin:6px 0 0}.reveal .lot{height:150px}
.unveil .poster .stagec{padding:0}.unveil .poster h1{font-size:58px;text-align:center}.unveil .poster p{text-align:center}
.compare{background:#fff}.scroll{overflow-x:auto;margin-top:18px}table{border-collapse:collapse;width:100%;min-width:640px;font-size:14.5px}th,td{text-align:left;vertical-align:top;padding:12px 14px;border-bottom:1px solid #e4e4e6}.compare h2{font-size:36px}.compare p{max-width:70ch;margin-top:14px}
@media (prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}
'''
rows=[('Feels like','Lively car marketplace','Spec sheet you can trust','Premium valet'),('Best for','Everyday buyers and social posts','Transparency and the future website','Standing out and arrival launches'),('Photo quality needed','Medium','Medium, plus clean data','High'),('Build effort','Lowest','Medium','Highest'),('Studio sub-app fit','Strong for posts','Strong for proof','Strong for the reveal'),('Main risk','Looks generic','Feels cold','Feels expensive')]
table='<div class="scroll"><table><thead><tr><th></th><th>1 · Garnet</th><th>2 · Datum</th><th>3 · Unveil</th></tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{"<b>"+c+"</b>" if i==0 else c}</td>' for i,c in enumerate(r))+'</tr>' for r in rows)+'</tbody></table></div>'
JS='''document.querySelectorAll('[data-paint]').forEach(b=>b.addEventListener('click',()=>b.closest('.paintable').style.setProperty('--paint',b.dataset.paint)));
const rv=document.getElementById('rv');rv.addEventListener('input',()=>rv.parentElement.style.setProperty('--v',rv.value+'%'));'''
html=f'''<title>FlexRate Brand Directions</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;700&family=Manrope:wght@400;700;800&family=Urbanist:wght@300;400;600;700&display=swap">
<style>{CSS}</style>{DEFS}
<header class="top"><div class="inner"><h1>Three brand directions for the rebuild</h1><p>All three follow your references: the car as hero on a studio backdrop, big type, soft cards and one clear action. Each covers the dealer app, the photo studio sub-app and a social post. Pick one and I will build the full brand system from it.</p><p style="margin-top:8px;opacity:.7">Concepts only. Cars are drawings standing in for real photos. Prices and some specs are samples. Names are candidates with no trademark search yet, and they replace the earlier "Sunlane" working name if you prefer one.</p><nav class="jump"><a href="#garnet">1 · Garnet</a><a href="#datum">2 · Datum</a><a href="#unveil">3 · Unveil</a><a href="#compare">Compare</a></nav></div></header>
{A}{B}{C}
<section class="compare" id="compare"><div class="inner"><h2>Which one</h2>{table}<p><b>My recommendation: 1, Garnet,</b> as the base. This client sells used cars to everyday buyers, and it is the clearest on a phone outdoors and the quickest to build well. I would borrow two things: the covered-car reveal from Unveil for new arrivals, and the proof layout from Datum inside the studio app.</p><p>Name and look can be chosen separately. Any name here can wear any of the three styles.</p></div></section>
<script>{JS}</script>'''
pathlib.Path(__file__).with_name('brand-directions.html').write_text(html); print(len(html))
