import re, html, os, shutil, sys
S=open('04-UX-ARCHITECTURE.md').read()
OUT=sys.argv[1]; NAME=sys.argv[2]
for f in ['F-01','F-02','F-03','F-04','F-05']: shutil.copy(f'flows/{f}.svg',f'{OUT}/cs-{f}.svg')
for s in ['home','editor','library']: shutil.copy(f'../ui-hifi/ledger-evo/final/{s}.png',f'{OUT}/cs-{s}.png')
def sec(n): return S.split(f'## {n} ·')[1].split('\n## ')[0]
def tab(text,pat):
  return [[c.strip() for c in re.split(r'(?<!\\)\|',l.strip())[1:-1]] for l in text.splitlines() if re.match(pat,l)]
def md(s):
  s=html.escape(s.replace('\\|','|'))
  s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s); s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
  s=s.replace('[UNKNOWN]','<i class=unk>UNKNOWN</i>').replace('[P]','<i class=p>P</i>').replace('[C]','<i class=c>C</i>')
  return s
req=tab(sec(1),r'\| (?!Requirement|---)')
inv={r[0]:r for r in tab(sec(6),r'\| S-')}
gest=tab(sec(7),r'\| (?!Element|---)')
states=tab(sec(8),r'\| ST-')
mvp=tab(sec(9),r'\| (?!MVP|---)')
vis=tab(sec(10),r'\| V-')
dec=tab(sec(11),r'\| \d')
acc=sec(11).split('**Accept as recommended in one answer:**')[1].split('\n')[0]
unk=tab(sec(12),r'\| E-')
seq=[l[3:].strip() for l in sec(13).splitlines() if re.match(r'\d\. ',l)]
taps=tab(sec(5),r'\| [\d—] ')
rules=tab(sec(5),r'\| (?!Topic|#|---|[\d—] )')
nav_idx=tab(sec(3).split('### One route')[0],r'\| (?!Item|---)')
routes=tab(sec(3).split('### One route')[1].split('### Header')[0],r'\| (?!Destination|---)')
hdr=tab(sec(3).split('### Header slots')[1].split('### Back')[0],r'\| (?!Screen|---)')
back=tab(sec(3).split('### Back')[1],r'\| (?!From|---)')
flows=re.findall(r'### (F-0\d) · ([^\n]+)\n(.*?)(?=\n### |\Z)',sec(4),re.S)
def T(rows,heads,cls=''):
  return f'<table class="{cls}"><tr>'+''.join(f'<th>{h}</th>' for h in heads)+'</tr>'+''.join('<tr>'+''.join(f'<td>{md(c)}</td>' for c in r)+'</tr>' for r in rows)+'</table>'
# sitemap nodes
def node(sid,label,sub,img=None,depth=0,extra=''):
  r=inv.get(sid)
  info=''
  if r: info=f'<dl><dt>Purpose</dt><dd>{md(r[2])}</dd><dt>Entry</dt><dd>{md(r[3])}</dd><dt>Priority</dt><dd>{md(r[4])}</dd><dt>In Ledger Final</dt><dd>{md(r[5])}</dd></dl>'
  pic=f'<img class=shot src="cs-{img}.png" alt="{label}">' if img else ''
  pr='mvp' if (r and r[4].startswith('MVP')) else 'later'
  return f'<details class="node d{depth} {pr}"><summary><span class=id>{sid}</span><span class=nm>{label}</span><span class=sb>{sub}</span></summary><div class=nb>{pic}<div>{info}{extra}</div></div></details>'
site=''.join([
 node('S-01','Studio','root · entry list · index 01','home',0),
 node('S-03','Import sheet','Photos · Camera',None,1),
 node('S-11','Entry actions sheet','long-press a row',None,1),
 node('S-15','About','masthead link',None,1),
 '<div class="node d1 grp"><span class=id>00nn</span><span class=nm>Open entry</span><span class=sb>newest entry at launch</span></div>',
 node('S-06','Editor','index 02 · rows 01–04','editor',2,'<p class=note>Processing is state ST-07 of this screen, not a separate screen (S-04 retired).</p>'),
 node('S-05','Cutout review','rail CUTOUT cell',None,3),
 node('S-09','Export sheet','header Export',None,3),
 node('S-10','System share sheet','after save',None,4),
 node('S-07','Scene library','index 03 or Editor row 01','library',2),
])
later=''.join(node(k,inv[k][1],inv[k][3]) for k in ['S-13','S-14','S-16','S-12'])
# flows tabs
ftabs=''.join(f'<input type=radio name=fl id=fl{i} {"checked" if i==0 else ""}><label for=fl{i}><b>{f}</b>{html.escape(t)}</label>' for i,(f,t,b) in enumerate(flows))
fpanes=''
for i,(f,t,b) in enumerate(flows):
  note=re.sub(r'```mermaid.*?```','',b,flags=re.S).strip()
  fpanes+=f'<div class="fp p{i}"><img src="cs-{f}.svg" alt="{f} flowchart"><p class=note>{md(note) if note else ""}</p></div>'
# tap stepper
stp=''.join(f'<input type=radio name=tp id=tp{i} {"checked" if i==0 else ""}><label for=tp{i}><span>{r[0]}</span>{md(r[1])}</label>' for i,r in enumerate(taps))
stpd=''.join(f'<div class="tpd q{i}"><b>{md(r[1])}</b> on <b>{md(r[2])}</b></div>' for i,r in enumerate(taps))
# states grouped
groups=[('Studio & import',['S-01','S-03']),('Processing & cutout',['ST-07','ST-08','ST-09','ST-10','ST-25','ST-18']),('Editing',['S-06','S-07']),('Export',['S-09']),('Resilience & scale',['all'])]
def stgroup(r):
  if r[0] in ('ST-07','ST-08','ST-09','ST-10','ST-25','ST-18'): return 1
  if r[0] in ('ST-19','ST-22','ST-23','ST-24'): return 4
  if 'S-09' in r[2]: return 3
  if r[2].startswith('S-01') or r[2].startswith('S-03'): return 0
  return 2
gnames=['Studio & import','Processing & cutout','Editing','Export','Resilience & scale']
sttabs=''.join(f'<input type=radio name=st id=st{i} {"checked" if i==0 else ""}><label for=st{i}>{g} <em>{sum(1 for r in states if stgroup(r)==i)}</em></label>' for i,g in enumerate(gnames))
stp_=''
for i in range(5):
  stp_+=f'<div class="sp s{i}">'+''.join(f'<details class=st><summary><span class=id>{r[0]}</span><span class=nm>{md(r[1])}</span><span class=sb>{md(r[2])}</span></summary><dl><dt>Shows</dt><dd>{md(r[3])}</dd><dt>Next</dt><dd>{md(r[4])}</dd></dl></details>' for r in states if stgroup(r)==i)+'</div>'
# decisions
decs=''.join(f'<li class="{"blk" if int(r[0])<=4 else ""}"><label><input type=checkbox><span class=n>{r[0]}</span><span class=q>{md(r[1])}</span><span class=rc>{md(r[2])}</span>{"<em>blocks Editor hi-fi</em>" if int(r[0])<=4 else ""}</label></li>' for r in dec)
css='''
.cs{--void:#050506;--carbon:#0e0f11;--graphite:#2a2c30;--alloy:#8b8f96;--bone:#e6e7e9;--datum:#ff4f12;background:var(--void);color:var(--bone);padding:24px 20px 40px;border-radius:var(--radius,8px);font:14px/1.5 -apple-system,"Helvetica Neue",sans-serif;overflow:hidden}
.cs *{box-sizing:border-box}.cs h1,.cs h2{font-family:"DIN Condensed","Avenir Next Condensed","Arial Narrow",sans-serif;font-weight:700;text-transform:uppercase;letter-spacing:-.01em;margin:0;line-height:.95}
.cs h1{font-size:clamp(40px,7vw,76px)}.cs h1 i{font:italic 300 .32em Georgia,serif;text-transform:none;color:var(--alloy);margin-left:.3em}
.cs h2{font-size:clamp(30px,4.4vw,46px);display:flex;gap:14px;align-items:baseline}.cs h2 small{font:500 11px "SF Mono",Menlo,monospace;color:var(--alloy);letter-spacing:.12em}
.cs .mono,.cs th,.cs .id,.cs .sb,.cs nav a,.cs code,.cs label em,.cs dt{font-family:"SF Mono",Menlo,monospace;letter-spacing:.06em}
.cs .rail{display:flex;justify-content:space-between;font:11px "SF Mono",Menlo,monospace;color:var(--alloy);border-top:.5px dashed #54565b;border-bottom:.5px solid var(--graphite);padding:8px 0;margin:10px 0 18px;letter-spacing:.1em;text-transform:uppercase}
.cs nav{display:flex;flex-wrap:wrap;gap:0;border-top:.5px solid var(--graphite);border-bottom:.5px solid var(--graphite);margin:18px 0 8px}
.cs nav a{flex:1 1 72px;color:var(--alloy);text-decoration:none;font-size:10.5px;text-transform:uppercase;padding:10px 8px 9px;border-right:.5px solid var(--graphite);min-height:44px}
.cs nav a b{display:block;font:700 20px "DIN Condensed","Avenir Next Condensed",sans-serif;color:var(--bone);letter-spacing:0}.cs nav a:hover{background:var(--carbon);color:var(--bone)}
.cs section{border-top:.5px dashed #575b62;padding-top:18px;margin-top:40px;scroll-margin-top:8px}
.cs p{color:#bec2ca;max-width:72ch;margin:10px 0}.cs .lede{font-size:15px}
.cs code{font-size:.86em;color:var(--bone);background:var(--carbon);padding:1px 4px}
.cs i.unk,.cs i.p,.cs i.c{font:600 9.5px "SF Mono",Menlo,monospace;font-style:normal;padding:1px 5px;border:.5px solid var(--alloy);color:var(--alloy);margin:0 3px;letter-spacing:.08em}.cs i.c{color:var(--bone);border-color:var(--bone)}
.cs table{width:100%;border-collapse:collapse;margin:12px 0;font-size:13px}.cs th{font-size:10px;text-transform:uppercase;color:var(--alloy);text-align:left;font-weight:400;padding:6px 10px 6px 0;border-bottom:.5px solid var(--graphite)}
.cs td{padding:9px 10px 9px 0;border-bottom:.5px solid var(--graphite);vertical-align:top;color:#c9ccd2}.cs td:first-child{color:var(--bone)}
.cs details{border-bottom:.5px solid var(--graphite)}.cs summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:64px 1fr auto 18px;gap:12px;align-items:baseline;padding:12px 0;min-height:44px}
.cs summary::-webkit-details-marker{display:none}.cs summary:after{content:"+";font:300 20px -apple-system,sans-serif;color:var(--alloy);text-align:right}.cs details[open]>summary:after{content:"–";color:var(--bone)}
.cs summary:hover .nm{text-decoration:underline;text-underline-offset:4px}.cs .id{font-size:11px;color:var(--alloy)}.cs .nm{font-weight:600}.cs .sb{font-size:10.5px;color:var(--alloy);text-transform:uppercase;text-align:right}
.cs dl{display:grid;grid-template-columns:110px 1fr;gap:6px 14px;margin:0 0 14px}.cs dt{font-size:10px;color:var(--alloy);text-transform:uppercase;padding-top:3px}.cs dd{margin:0;color:#c9ccd2}
.cs .node .nb{display:flex;gap:20px;align-items:flex-start;padding:2px 0 16px}.cs .shot{width:180px;flex:none;outline:.5px solid var(--graphite)}
.cs .d1{margin-left:22px}.cs .d2{margin-left:44px}.cs .d3{margin-left:66px}.cs .d4{margin-left:88px}.cs .node{position:relative}
.cs .node.d1:before,.cs .node.d2:before,.cs .node.d3:before,.cs .node.d4:before{content:"";position:absolute;left:-14px;top:0;height:22px;width:10px;border-left:.5px dashed var(--alloy);border-bottom:.5px dashed var(--alloy)}
.cs .grp{display:grid;grid-template-columns:64px 1fr auto 18px;gap:12px;padding:12px 0;border-bottom:.5px solid var(--graphite)}.cs .grp .nm{font-style:italic}
.cs .later .nm{color:var(--alloy)}.cs .legend{font:10.5px "SF Mono",Menlo,monospace;color:var(--alloy);text-transform:uppercase;letter-spacing:.08em;margin:8px 0}
.cs input[type=radio]{position:absolute;opacity:0;pointer-events:none}
.cs .tabs{display:flex;flex-wrap:wrap;border-bottom:.5px solid var(--graphite);margin-top:12px}.cs .tabs label{cursor:pointer;padding:10px 14px 10px 0;margin-right:16px;color:var(--alloy);font-size:13px;min-height:44px;border-bottom:2px solid transparent}
.cs .tabs label b{font:11px "SF Mono",Menlo,monospace;margin-right:8px}.cs .tabs label em{font-style:normal;font-size:10px;margin-left:4px}
.cs .fp,.cs .sp,.cs .tpd{display:none}.cs .fp img{display:block;max-width:100%;max-height:640px;margin:16px auto 0;background:var(--carbon);padding:12px}
#fl0:checked~.fps .p0,#fl1:checked~.fps .p1,#fl2:checked~.fps .p2,#fl3:checked~.fps .p3,#fl4:checked~.fps .p4{display:block}
#fl0:checked~.tabs [for=fl0],#fl1:checked~.tabs [for=fl1],#fl2:checked~.tabs [for=fl2],#fl3:checked~.tabs [for=fl3],#fl4:checked~.tabs [for=fl4]{color:var(--bone);border-bottom-color:var(--bone)}
#st0:checked~.sps .s0,#st1:checked~.sps .s1,#st2:checked~.sps .s2,#st3:checked~.sps .s3,#st4:checked~.sps .s4{display:block}
#st0:checked~.tabs [for=st0],#st1:checked~.tabs [for=st1],#st2:checked~.tabs [for=st2],#st3:checked~.tabs [for=st3],#st4:checked~.tabs [for=st4]{color:var(--bone);border-bottom-color:var(--bone)}
.cs .steps{display:grid;grid-template-columns:repeat(6,1fr);border-top:.5px solid var(--graphite);margin-top:14px}.cs .steps label{cursor:pointer;padding:12px 10px 14px 0;border-right:.5px solid var(--graphite);color:var(--alloy);font-size:12.5px;min-height:44px}
.cs .steps label span{display:block;font:italic 700 40px/1 "DIN Condensed","Avenir Next Condensed",sans-serif;color:var(--graphite);margin-bottom:6px}
#tp0:checked~.steps [for=tp0],#tp1:checked~.steps [for=tp1],#tp2:checked~.steps [for=tp2],#tp3:checked~.steps [for=tp3],#tp4:checked~.steps [for=tp4],#tp5:checked~.steps [for=tp5]{color:var(--bone);box-shadow:inset 0 2px var(--bone)}
#tp0:checked~.steps [for=tp0] span,#tp1:checked~.steps [for=tp1] span,#tp2:checked~.steps [for=tp2] span,#tp3:checked~.steps [for=tp3] span,#tp4:checked~.steps [for=tp4] span,#tp5:checked~.steps [for=tp5] span{color:var(--bone)}
#tp0:checked~.tpds .q0,#tp1:checked~.tpds .q1,#tp2:checked~.tpds .q2,#tp3:checked~.tpds .q3,#tp4:checked~.tpds .q4,#tp5:checked~.tpds .q5{display:block}
.cs .tpd{padding:12px 0;color:#c9ccd2;font-size:14px}
.cs .big{font:italic 700 clamp(56px,9vw,96px)/.9 "DIN Condensed","Avenir Next Condensed",sans-serif}.cs .kpi{display:flex;gap:28px;align-items:flex-end;flex-wrap:wrap;margin-top:12px}.cs .kpi div{font:10.5px "SF Mono",Menlo,monospace;color:var(--alloy);text-transform:uppercase;letter-spacing:.08em}
.cs .loop{display:flex;flex-wrap:wrap;align-items:stretch;margin:16px 0;border:.5px solid var(--graphite)}.cs .loop div{flex:1 1 120px;padding:12px;border-right:.5px solid var(--graphite)}.cs .loop div:last-child{border-right:0}
.cs .loop b{display:block;font:700 22px "DIN Condensed","Avenir Next Condensed",sans-serif;text-transform:uppercase}.cs .loop span{font:10px "SF Mono",Menlo,monospace;color:var(--alloy);text-transform:uppercase}
.cs .two{display:grid;grid-template-columns:1fr 1fr;gap:0 28px}.cs .col h3{font:10.5px "SF Mono",Menlo,monospace;letter-spacing:.12em;color:var(--alloy);text-transform:uppercase;border-bottom:.5px solid var(--bone);padding-bottom:8px;margin:14px 0 0}
.cs .col li{list-style:none;border-bottom:.5px solid var(--graphite);padding:9px 0;color:#c9ccd2;font-size:13px}.cs .col ul{padding:0;margin:0}
.cs ol.dec{padding:0;margin:12px 0;list-style:none}.cs .dec li{border-bottom:.5px solid var(--graphite)}.cs .dec label{display:grid;grid-template-columns:24px 34px 1fr 1.6fr;gap:12px;padding:12px 0;cursor:pointer;align-items:baseline;min-height:44px}
.cs .dec .n{font:italic 700 26px/1 "DIN Condensed",sans-serif;color:var(--alloy)}.cs .dec .q{font-weight:600}.cs .dec .rc{color:#c9ccd2;font-size:13px}.cs .dec em{grid-column:3;font:normal 10px "SF Mono",Menlo,monospace;color:var(--bone);letter-spacing:.08em;text-transform:uppercase}
.cs .dec em:before{content:"";display:inline-block;width:6px;height:6px;background:var(--datum);margin-right:7px;vertical-align:1px}
.cs .dec input{appearance:none;width:16px;height:16px;border:.5px solid var(--alloy);margin:0;align-self:center}.cs .dec input:checked{background:var(--bone);border-color:var(--bone)}.cs .dec li:has(input:checked) .q{text-decoration:line-through;color:var(--alloy)}
.cs .road{counter-reset:r;padding:0;margin:14px 0;list-style:none}.cs .road li{counter-increment:r;display:grid;grid-template-columns:56px 1fr;padding:10px 0;border-bottom:.5px solid var(--graphite);color:#c9ccd2}.cs .road li:before{content:counter(r,decimal-leading-zero);font:italic 700 28px/1 "DIN Condensed",sans-serif;color:var(--alloy)}
.cs .note{font-size:13px;color:var(--alloy)}.cs .navd{display:grid;grid-template-columns:repeat(3,1fr);border:.5px solid var(--graphite);margin:14px 0}.cs .navd div{padding:14px;border-right:.5px solid var(--graphite)}.cs .navd div:last-child{border-right:0}

.cs .navd>div>b:first-child{font:italic 700 34px/1 "DIN Condensed",sans-serif;display:block}.cs .navd span b{font:inherit;color:var(--bone)}.cs .navd span{display:block;font:10px "SF Mono",Menlo,monospace;color:var(--alloy);text-transform:uppercase;margin-top:6px;letter-spacing:.06em}
.cs .foot{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;margin-top:36px;padding-top:12px;border-top:.5px dashed #54565b;font:10.5px "SF Mono",Menlo,monospace;color:var(--alloy);text-transform:uppercase;letter-spacing:.08em}
@media(max-width:640px){.cs .two,.cs .navd{grid-template-columns:1fr}.cs .steps{grid-template-columns:repeat(3,1fr)}.cs .node .nb{flex-direction:column}.cs .dec label{grid-template-columns:24px 34px 1fr}.cs .dec .rc{grid-column:3}.cs summary{grid-template-columns:52px 1fr 18px}.cs summary .sb{display:none}}
'''
NAVNOTE=md('"Open entry" = at launch, the hero entry (the newest, visible on screen); afterwards, the entry last opened. Deleting it makes the next hero entry the open entry. Back never asks "discard?"; drafts autosave.')
navl=[('map','01','Sitemap'),('flows','02','Journeys'),('edit','03','Editing'),('nav','04','Navigation'),('touch','05','Interactions'),('states','06','States'),('scope','07','MVP · Later'),('decide','08','Decisions'),('road','09','Roadmap')]
page=f'''<!doctype html><html><head><meta charset=utf-8><style>{css}</style></head><body style="margin:0"><div class=cs>
<div class=rail><span>Car Studio · Ledger — Refined Final</span><span>UX architecture · rev 2 · awaiting approval</span></div>
<h1>The working ledger<i>application structure</i></h1>
<p class=lede>Everything Car Studio does, in one place: screens, journeys, the editing loop, navigation, gestures, states, scope and the decisions waiting on you. Source: <code>ux/04-UX-ARCHITECTURE.md</code> revision 2. Labels: <i class=c>C</i> confirmed · <i class=p>P</i> proposed · <i class=unk>UNKNOWN</i> depends on an unconfirmed engine capability.</p>
<div class=loop><div><span>01</span><b>Photo</b></div><div><span>02 · auto</span><b>Cutout</b></div><div><span>03</span><b>Scene</b></div><div><span>04</span><b>Tune</b><span>shadow · light · reflection</span></div><div><span>05</span><b>Export</b></div></div>
<nav>{"".join(f'<a href="#{i}"><b>{n}</b>{t}</a>' for i,n,t in navl)}</nav>

<section id=map><h2>01 Sitemap <small>{len([k for k in inv if inv[k][4].startswith("MVP")])} MVP screens · tap a node</small></h2>
<p>One meaning per number: <code>0042</code> entry · index <code>01–03</code> section · Editor <code>01–04</code> parameter · Library <code>01–06</code> scene.</p>
<div class=legend>Bone = MVP · Alloy = later · dashed = hierarchy</div>{site}
<p class=legend style="margin-top:22px">Later</p>{later}</section>

<section id=flows><h2>02 Journeys <small>five flows</small></h2>
{"".join(f'<input type=radio name=fl id=fl{i} {"checked" if i==0 else ""}>' for i in range(len(flows)))}
<div class=tabs>{"".join(f'<label for=fl{i}><b>{f}</b>{html.escape(t)}</label>' for i,(f,t,b) in enumerate(flows))}</div>
<div class=fps>{fpanes}</div></section>

<section id=edit><h2>03 Editing workflow <small>tap a step</small></h2>
<div class=kpi><span class=big>5</span><div>taps from a photo on the phone<br>to a saved studio image<br>no required decisions</div></div>
{"".join(f'<input type=radio name=tp id=tp{i} {"checked" if i==0 else ""}>' for i in range(len(taps)))}
<div class=steps>{"".join(f'<label for=tp{i}><span>{r[0]}</span>{md(r[1])}</label>' for i,r in enumerate(taps))}</div>
<div class=tpds>{stpd}</div>
<p class=note>New scene: +2 (row 01, a scene) +1 USE SCENE. Tuning: a drag; Apply optional.</p>
{"".join(f'<details><summary><span class=id>RULE</span><span class=nm>{md(r[0])}</span><span class=sb></span></summary><p>{md(r[1])}</p></details>' for r in rules)}</section>

<section id=nav><h2>04 Navigation <small>bottom index · routes · back</small></h2>
<div class=navd>{"".join(f'<div><b>{r[0].split(" ")[0]}</b>{md(" ".join(r[0].split(" ")[1:]))}<span>Empty Studio · {md(r[1])}</span><span>Any entry exists · {md(r[2])}</span></div>' for r in nav_idx)}</div>
<p class=note>{NAVNOTE}</p>
<div class=two><div class=col><h3>One route per destination</h3>{T(routes,["Destination","Route","Second route"])}</div>
<div class=col><h3>Header slots</h3>{T(hdr,["Screen","Left","Right"])}<h3>Back</h3>{T(back,["From","Goes to","Pending"])}</div></div></section>

<section id=touch><h2>05 Interactions <small>{len(gest)} inputs</small></h2>
{"".join(f'<details><summary><span class=id>{md(r[1].split(" ")[0]).upper()}</span><span class=nm>{md(r[0])}</span><span class=sb>{md(r[1])}</span></summary><p>{md(r[2])}</p></details>' for r in gest)}
<p class=note>Targets ≥ 44 pt (iOS) / 48 dp (Android). Motion 120 ms micro, 220 ms structural; reduced motion = crossfade. Orange only for the pending datum, never for errors, selection or the ruler.</p></section>

<section id=states><h2>06 States &amp; edge cases <small>{len(states)} states · plain language · every error has a next action</small></h2>
{"".join(f'<input type=radio name=st id=st{i} {"checked" if i==0 else ""}>' for i in range(5))}
<div class=tabs>{"".join(f'<label for=st{i}>{g} <em>{sum(1 for r in states if stgroup(r)==i)}</em></label>' for i,g in enumerate(gnames))}</div>
<div class=sps>{stp_}</div>
<details><summary><span class=id>E-01–{unk[-1][0][2:]}</span><span class=nm>Engineering unknowns</span><span class=sb>{len(unk)} · each with a fallback</span></summary>{T(unk,["#","Unknown","Design works without it by"])}</details></section>

<section id=scope><h2>07 MVP · Later</h2><div class=two>
<div class=col><h3>MVP</h3><ul>{"".join(f"<li>{md(r[0])}</li>" for r in mvp if r[0])}</ul></div>
<div class=col><h3>Later</h3><ul>{"".join(f"<li>{md(r[1])}</li>" for r in mvp if len(r)>1 and r[1])}</ul></div></div>
<details><summary><span class=id>REQ</span><span class=nm>Confirmed vs proposed requirements</span><span class=sb>{len(req)} lines</span></summary>{T(req,["Requirement","Status","Source"])}</details></section>

<section id=decide><h2>08 Decisions <small>tick as you decide · local only</small></h2>
<ol class=dec>{decs}</ol><p class=note><b style="color:var(--bone)">Accept as recommended in one answer:</b>{md(acc)}</p>
<details><summary><span class=id>V-01–10</span><span class=nm>Visual changes to approved screens</span><span class=sb>decision 4 · each needs approval</span></summary>{T(vis,["#","Change","Screen","Why"])}</details></section>

<section id=road><h2>09 Roadmap <small>hi-fi design sequence, after decisions 1–4</small></h2>
<ol class=road>{"".join(f"<li><span>{md(x)}</span></li>" for x in seq)}</ol>
<p class=note>Before design-system extraction: also resolve D14's open items — 11 pt sub-lines, sort control, other widths and large text, font licences, real environment plates, value-driven shadow, brand-checked car.</p></section>
<div class=foot><span>Source · ux/04-UX-ARCHITECTURE.md rev 2 · 03-REVIEW.md 86/100 (rev 1)</span><span><a href="#map" style="color:inherit">Back to top ↑</a></span></div>
</div></body></html>'''
open(f'{OUT}/{NAME}','w').write(page)
print(len(page), len(states), len(gest), len(dec), len(seq), len(rules), len(nav_idx))
