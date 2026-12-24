#!/usr/bin/env python3
"""Build the Phase 01 core-editing artifact (CSS-only, clickable hotspots).
Usage: python3 build_artifact.py <out_dir> <out_name.html>
Copies every screen PNG into out_dir as ce-<id>.png and writes one HTML page."""
import html, json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT, NAME = sys.argv[1], sys.argv[2]
DATA = json.load(open(os.path.join(HERE, "artifact-data.json")))

def esc(s):
    return html.escape(s, quote=True)

screens = DATA["screens"]
for s in screens:
    shutil.copy(os.path.join(HERE, s["png"]), os.path.join(OUT, "ce-%s.png" % s["id"]))
for k, p in DATA.get("extra", {}).items():
    shutil.copy(os.path.join(HERE, p), os.path.join(OUT, "ce-%s.png" % k))

radios = "".join('<input type="radio" name="scr" id="r-%s"%s>' % (s["id"], " checked" if i == 0 else "")
                 for i, s in enumerate(screens))

# journey strip
stages, strip = [], []
for s in screens:
    if not stages or stages[-1][0] != s["stage"]:
        stages.append((s["stage"], []))
    stages[-1][1].append(s)
for name, ss in stages:
    cells = "".join('<label for="r-%s" class="th th-%s"><img src="ce-%s.png" alt=""><span><b>%s</b> %s</span></label>'
                    % (s["id"], s["id"], s["id"], esc(s["code"]), esc(s["title"])) for s in ss)
    strip.append('<div class="stg"><div class="stn">%s</div><div class="ths">%s</div></div>' % (esc(name), cells))

panels = []
for s in screens:
    hs = "".join('<label for="r-%s" class="hs" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"><i>%s</i></label>'
                 % (h["to"], h["x"], h["y"], h["w"], h["h"], esc(h["label"])) for h in s.get("hot", []))
    taps = "".join('<li><label for="r-%s"><b>%s</b> → %s</label></li>' % (h["to"], esc(h["label"]), esc(next(t["code"] + " " + t["title"] for t in screens if t["id"] == h["to"])))
                   for h in s.get("hot", []))
    why = "".join("<li>%s</li>" % esc(w) for w in s["why"])
    panels.append('''<section class="pn pn-%s"><div class="dev"><img src="ce-%s.png" alt="%s">%s</div>
<div class="inf"><div class="k">%s · %s</div><h2>%s</h2><p class="st">%s</p>
<h3>Why it looks like this</h3><ul class="why">%s</ul>
<h3>Try it: tap the outlined areas</h3><ul class="tap">%s</ul>
<a class="full" href="ce-%s.png">Open full-size PNG (780 × 1688)</a></div></section>'''
                  % (s["id"], s["id"], esc(s["title"]), hs, esc(s["code"]), esc(s["stage"]), esc(s["title"]),
                     esc(s["state"]), why, taps, s["id"]))

sel = "\n".join("#r-%s:checked~.wrap .pn-%s{display:grid}#r-%s:checked~.wrap .th-%s{outline:2px solid var(--foreground,#171717);outline-offset:2px}"
                % (s["id"], s["id"], s["id"], s["id"]) for s in screens)

def table(rows, head):
    return "<table><tr>%s</tr>%s</table>" % ("".join("<th>%s</th>" % esc(h) for h in head),
            "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % esc(str(c)) for c in r) for r in rows))

scope = table(DATA["scope"], ["Brief item", "Designed as", "Left out (not approved)"])
score = table(DATA["scores"], ["Criterion", "Weight", "Round 1", "Final", "Evidence"])
issues = "".join("<li>%s</li>" % esc(i) for i in DATA["issues"])

page = f'''<!doctype html><html><head><meta charset="utf-8"><title>Car Studio · Phase 01 · Core editing</title><style>
body{{margin:0;background:var(--background,#fff);color:var(--foreground,#171717);font-family:var(--font-sans,-apple-system,system-ui,sans-serif);font-size:14px;line-height:1.5}}
input[type=radio]{{position:absolute;opacity:0;pointer-events:none}}
h1{{font-size:22px;margin:0 0 4px}} h2{{font-size:18px;margin:2px 0 6px}} h3{{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted-foreground,#666);margin:16px 0 6px}}
.lead{{color:var(--muted-foreground,#666);margin:0 0 18px;max-width:760px}}
.k{{font-family:var(--font-mono,ui-monospace,monospace);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted-foreground,#666)}}
.strip{{display:flex;flex-wrap:wrap;gap:14px 18px;padding:6px 2px 12px;border-bottom:1px solid var(--border,#e5e5e5);margin-bottom:20px}}
.stg{{flex:none}} .stn{{font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted-foreground,#666);margin-bottom:6px}}
.ths{{display:flex;gap:8px}}
.th{{width:62px;cursor:pointer;display:block;border-radius:4px}} .th img{{width:62px;display:block;border-radius:4px}}
.th span{{display:block;font-size:10.5px;line-height:1.25;margin-top:4px;color:var(--muted-foreground,#666)}} .th span b{{color:var(--foreground,#171717)}}
.th:hover img{{opacity:.85}}
.pn{{display:none;grid-template-columns:390px minmax(0,1fr);gap:28px;align-items:start}}
.dev{{position:relative;width:390px;height:844px;background:#050506;border-radius:var(--radius,8px);overflow:hidden}}
.dev>img{{width:390px;height:844px;display:block}}
.hs{{position:absolute;cursor:pointer;outline:1.5px dashed rgba(255,255,255,.55);outline-offset:-1.5px}}
.hs i{{position:absolute;left:0;top:-1px;transform:translateY(-100%);font:600 10px/1 var(--font-sans,system-ui);font-style:normal;background:#E6E7E9;color:#050506;padding:3px 5px;white-space:nowrap;opacity:0;transition:opacity .12s}}
.hs:hover{{outline-color:#E6E7E9;background:rgba(230,231,233,.08)}} .hs:hover i{{opacity:1}}
.st{{margin:0;color:var(--muted-foreground,#666)}}
ul{{margin:0;padding-left:18px}} li{{margin:3px 0}}
.tap label{{cursor:pointer;text-decoration:underline;text-underline-offset:3px}}
.full{{display:inline-block;margin-top:16px;color:var(--foreground,#171717)}}
.sec{{margin-top:36px;padding-top:20px;border-top:1px solid var(--border,#e5e5e5)}}
table{{border-collapse:collapse;width:100%;font-size:13px}} th,td{{text-align:left;padding:7px 10px 7px 0;border-bottom:1px solid var(--border,#e5e5e5);vertical-align:top}}
th{{font-size:11px;text-transform:uppercase;letter-spacing:.05em;color:var(--muted-foreground,#666);font-weight:600}}
.ba{{display:flex;gap:20px;flex-wrap:wrap}} .ba figure{{margin:0}} .ba img{{width:300px;display:block;border-radius:var(--radius,8px)}} .ba figcaption{{font-size:12px;color:var(--muted-foreground,#666);margin-top:6px;max-width:300px}}
details{{margin-top:8px}} summary{{cursor:pointer;font-weight:600}}
@media (max-width:760px){{.pn{{grid-template-columns:1fr}}}}
{sel}
</style></head><body>
{radios}
<div class="wrap">
<div class="k">Car Studio · Ledger Refined · Phase 01</div>
<h1>Core editing experience</h1>
<p class="lead">{esc(DATA["lead"])}</p>
<div class="strip">{"".join(strip)}</div>
{"".join(panels)}
<div class="sec"><h3>Approved baseline → Phase 01</h3><div class="ba">
<figure><img src="ce-base-editor.png" alt=""><figcaption>Approved editor (D14).</figcaption></figure>
<figure><img src="ce-e02.png" alt=""><figcaption>Phase 01 Shadow state: Undo glyph (V-1), CUTOUT rail cell (V-4), caption = scene name (V-6), 11 pt sub-lines (V-7).</figcaption></figure>
<figure><img src="ce-base-library.png" alt=""><figcaption>Approved library (D14).</figcaption></figure>
<figure><img src="ce-p05.png" alt=""><figcaption>Phase 01 library preview: Filter removed (V-2), live preview, Use Scene pending.</figcaption></figure>
</div></div>
<div class="sec"><h3>Scope: what was designed and what was left out</h3>{scope}</div>
<div class="sec"><h3>Quality gate (independent critic)</h3>{score}<p class="st">{esc(DATA["score_note"])}</p></div>
<div class="sec"><h3>Open issues</h3><ul>{issues}</ul></div>
</div></body></html>'''
open(os.path.join(OUT, NAME), "w").write(page)
print("wrote", os.path.join(OUT, NAME), len(page), "bytes")
