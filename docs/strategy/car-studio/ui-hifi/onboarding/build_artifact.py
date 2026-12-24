#!/usr/bin/env python3
"""First-launch (O13) review artifact. CSS-only (radios, labels, keyframes), no scripts.
Usage: python3 build_artifact.py <out_dir> <out_name.html>  (copies PNGs in as fl-<id>.png)"""
import html, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT, NAME = sys.argv[1], sys.argv[2]
E = lambda s: html.escape(s, quote=True)

S = [  # id, png, code, title, why, hotspots (x,y,w,h,to,label)
 ("s17", "s17-splash.png", "S-17", "Splash", [
   "Every cold launch, only as long as the app takes to start. Never padded with a timer.",
   "The plate mark: four crop corners, the ground line and the 34° light ray in Alloy. It is the empty plate the app fills.",
   "Built to fit both platforms: iOS LaunchScreen, and the Android 12+ splash icon (fits the 160 dp safe circle).",
   "No orange: nothing is changing yet."],
  [(0, 44, 390, 720, "s17b", "First launch"), (0, 764, 390, 80, "home", "Returning launch")]),
 ("s17b", "s17b-ident.png", "S-17b", "Ident (keyframe)", [
   "First launch only, 0.9 s. The mark's corners open out to the plate's corners as the welcome photo fades up.",
   "This is the one cinematic beat: the logo becomes the frame of the first image.",
   "Returning launches skip it and cut straight to the Studio."],
  [(0, 44, 390, 800, "o01", "Ident ends")]),
 ("o01", "o01-welcome.png", "S-18 · 01", "Intro · Photo", [
   "Full-bleed photo under the status bar, one raking light (Telemetry DNA). The car is the only object.",
   "The headline is the approved ST-01 line, so the promise and the empty Studio say the same thing.",
   "Same grid as every Ledger screen: rail 560, title block 692–748, index 764. The intro is built from the app's own parts.",
   "Progress is the bottom index, named after the loop: Photo, Cutout, Studio."],
  [(296, 44, 94, 44, "t01", "Skip"), (220, 692, 154, 56, "o02", "Next"), (0, 44, 390, 516, "o02", "Swipe left")]),
 ("o02", "o02-cutout.png", "S-18 · 02", "Intro · Cutout", [
   "The same car, as shot and cut out, split by a wipe. It shows the app's main trick without a word of explanation.",
   "On arrival the wipe runs once left → right (1.2 s) and settles at 52%.",
   "D16: one orange mark, the live square at the wipe head, because the cutout is the thing happening.",
   "The left-cell reads CUTOUT · AUTO: what the user doesn't have to do."],
  [(296, 44, 94, 44, "t01", "Skip"), (220, 692, 154, 56, "o03", "Next"), (0, 88, 390, 472, "o03", "Swipe left")]),
 ("o03", "o03-studio.png", "S-18 · 03", "Intro · Studio", [
   "The car in the default scene, 05 Graphite cyc · 5600K, with the light protractor. Editing is calibration.",
   "On arrival the ray rises 0° → 34° (0.8 s) and the value counts up; one tick haptic when it lands.",
   "D16: two orange marks, the ray and its value, which is the allowed Light pattern.",
   "No Skip here; START is the end. NEXT · 0001 previews the user's first entry number."],
  [(220, 692, 154, 56, "t01", "Start")]),
 ("t01", "t01-transition.png", "T-01", "Into the Studio (keyframe)", [
   "0.52 s. The plate shrinks into the Studio plate, the car fades, STUDIO LEDGER fades in.",
   "The title block and the index never move: START becomes NEW ENTRY +, and Photo · Cutout · Studio become Studio · Edit · Scenes.",
   "So the hand-off reads as the same instrument changing its words, not a new page."],
  [(0, 44, 390, 800, "t02", "Transition ends")]),
 ("t02", "t02-landing.png", "S-01 · ST-01", "Landing: empty Studio", [
   "The approved empty state from 04 §8: 00 entries, NO ENTRIES · PLATE 00, the one line, NEXT · 0001 | NEW ENTRY +.",
   "02 Edit and 03 Scenes disabled until the first photo (V-3).",
   "Preview only: ST-01 hi-fi is roadmap step 4; this shows where T-01 lands."],
  [(220, 692, 154, 56, "s17", "New entry → (import sheet, Phase 05). Restart")]),
 ("home", "../ledger-evo/final/home.png", "ST-27", "Returning launch", [
   "Splash → Studio with the open entry. No ident, no intro.",
   "This is the approved home.png, unchanged (D14)."],
  [(0, 0, 390, 844, "s17", "Restart")]),
]
for sid, png, *_ in S:
    shutil.copy(os.path.join(HERE, png), os.path.join(OUT, "fl-%s.png" % sid))
title = {s[0]: s[2] + " " + s[3] for s in S}

radios = "".join('<input type="radio" name="scr" id="r-%s"%s>' % (s[0], " checked" if i == 0 else "") for i, s in enumerate(S))
strip = "".join('<label for="r-%s" class="th th-%s"><img src="fl-%s.png" alt=""><span><b>%s</b> %s</span></label>' % (s[0], s[0], s[0], E(s[2]), E(s[3])) for s in S)
panels, css_on = [], []
for sid, png, code, ttl, why, hot in S:
    hs = "".join('<label for="r-%s" class="hs" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"><i>%s</i></label>' % (t, x, y, w, h, E(l)) for x, y, w, h, t, l in hot)
    taps = "".join('<li><label for="r-%s"><b>%s</b> → %s</label></li>' % (t, E(l), E(title[t])) for x, y, w, h, t, l in hot)
    panels.append('<section class="pn pn-%s"><div class="dev"><img src="fl-%s.png" alt="%s">%s</div><div class="tx"><div class="cd">%s</div><h3>%s</h3><ul class="why">%s</ul><div class="tp">Tap targets</div><ul class="taps">%s</ul></div></section>'
                  % (sid, sid, E(ttl), hs, E(code), E(ttl), "".join("<li>%s</li>" % E(w) for w in why), taps))
    css_on.append("#r-%s:checked~.proto .pn-%s{display:flex}#r-%s:checked~.strip .th-%s{outline:2px solid var(--foreground,#111)}" % (sid, sid, sid, sid))

# autoplay: splash 1.2, ident .9, o01 3, o02 3, o03 3, t01 .6, t02 2.6 (s)
seq = [("s17", 1.2), ("s17b", .9), ("o01", 3), ("o02", 3), ("o03", 3), ("t01", .6), ("t02", 2.6)]
T = sum(d for _, d in seq)
kf, t0 = [], 0.0
f = 0.3 / T * 100
for i, (sid, d) in enumerate(seq):
    a, b = t0 / T * 100, (t0 + d) / T * 100
    if i == 0:
        steps = "0%%{opacity:1}%.2f%%{opacity:1}%.2f%%{opacity:0}%.2f%%{opacity:0}100%%{opacity:1}" % (b, b + f, 100 - f)
    elif i == len(seq) - 1:
        steps = "0%%{opacity:0}%.2f%%{opacity:0}%.2f%%{opacity:1}%.2f%%{opacity:1}100%%{opacity:0}" % (a - f, a, 100 - f)
    else:
        steps = "0%%{opacity:0}%.2f%%{opacity:0}%.2f%%{opacity:1}%.2f%%{opacity:1}%.2f%%{opacity:0}100%%{opacity:0}" % (a - f, a, b, b + f)
    kf.append("@keyframes k%d{%s}.ap .f%d{animation:k%d %.1fs infinite linear}" % (i, steps, i, i, T))
    t0 += d
ap_imgs = "".join('<img class="f%d" src="fl-%s.png" alt="">' % (i, sid) for i, (sid, _) in enumerate(seq))
tl = "".join('<span style="flex:%s"><b>%s</b>%ss</span>' % (d, E(title[sid].split(" ", 1)[0] if sid not in ("o01", "o02", "o03") else sid.replace("o0", "Intro 0")), d) for sid, d in seq)

def table(head, rows):
    return "<table><tr>%s</tr>%s</table>" % ("".join("<th>%s</th>" % E(h) for h in head), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % E(c) for c in r) for r in rows))

audit = table(["Where", "What the approved docs say", "Gap"], [
    ["04 §4 F-01", "Launch → empty Studio. \"No tour, no account.\" Two one-time rail hints", "No splash, no brand moment, nothing shows what the app does before the first photo"],
    ["04 §6 inventory", "S-01 with an empty variant (ST-01)", "No screen IDs for splash or intro"],
    ["04 §13 roadmap", "7 hi-fi steps, starting with the Editor", "The opening isn't in the sequence"],
    ["Phase 01", "Editor and cutout flow only", "None"]])
count = table(["Frame", "Teaches", "Why it earns a screen"], [
    ["01 Photo", "An ordinary photo is enough", "The welcome, with the approved ST-01 line"],
    ["02 Cutout", "The background is removed for you", "The step people expect to do by hand"],
    ["03 Studio", "Light, shadow and scene are numbers you set", "The Telemetry idea: editing is calibration"]])
left_out = "Export and share (standard pattern) · a permissions screen (the picker needs none; camera asks at first use) · an account (none in MVP) · a feature list · a final \"You're ready\" screen. Two frames would skip the cutout, the app's main trick. A fourth would repeat one of the three."
inv = table(["ID", "Screen", "When", "Priority"], [
    ["S-17", "Splash (launch screen)", "Every cold launch, never padded", "MVP"],
    ["S-17b", "Ident (motion)", "First launch only, 0.9 s", "MVP"],
    ["S-18", "Intro 01 Photo · 02 Cutout · 03 Studio", "First launch only; never again once completed or skipped", "MVP"],
    ["T-01", "Intro → Studio transition", "Start or Skip, 0.52 s", "MVP"],
    ["ST-27", "Returning launch", "Splash → Studio with the open entry", "MVP"],
    ["ST-28", "Reduced motion", "200 ms crossfades; wipe and ray shown at their end state", "MVP"],
    ["None", "Replay intro row in About", "Optional", "Later"]])
motion = table(["Move", "Time", "Note"], [
    ["Splash → ident", "0 ms", "Flutter's first frame matches the native splash"],
    ["Ident", "900 ms", "Corners open to the plate; photo fades up"],
    ["Frame → frame", "420 ms", "Push with 0.6× photo parallax; follows the finger"],
    ["02 wipe", "1 200 ms", "Once, settles at 52%; live mark rides the head"],
    ["03 ray", "800 ms", "0° → 34°, value counts, one tick haptic"],
    ["T-01", "520 ms", "Plate shrinks, car fades, words change in place"]])
road = table(["Step", "Roadmap (04 §13)", "Status"], [
    ["Phase 01", "S-06 Editor states, processing mode, S-05 cutout review", "Designed · awaiting approval (O12)"],
    ["0 · new", "First launch: S-17, S-17b, S-18, T-01, ST-27, ST-28", "Concept here · awaiting O13"],
    ["3", "S-09 Export sheet", "Next"],
    ["4", "S-01 Studio incl. ST-01 (designed as T-01's landing)", "Later"],
    ["5–7", "S-03 Import · S-07 Library variant · S-15 About + large text", "Later"]])

CSS = """
.fl{font-family:var(--font-sans,system-ui);color:var(--foreground,#171717)}
.fl h2{font-size:18px;margin:22px 0 8px}.fl p{margin:6px 0;line-height:1.5;font-size:14px}
.note{font-size:12px;color:var(--muted-foreground,#666);border-left:3px solid #FF4F12;padding:4px 10px;margin:8px 0}
.fl table{border-collapse:collapse;width:100%;font-size:13px;margin:6px 0 4px}
.fl th,.fl td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--border,#ddd);vertical-align:top}
.fl th{font-weight:600;color:var(--muted-foreground,#666);font-size:12px}
.play{display:flex;gap:22px;align-items:flex-start;flex-wrap:wrap}
.ap{position:relative;width:234px;height:506px;border-radius:var(--radius,10px);overflow:hidden;background:#050506;padding:0;flex:none;box-shadow:0 0 0 6px #1b1c1f}
.ap img{position:absolute;inset:0;width:100%;height:100%;opacity:0}
.tl{display:flex;width:100%;max-width:520px;font-size:11px;gap:2px;margin-top:8px}
.tl span{background:var(--muted,#eee);padding:4px 5px;border-radius:3px;overflow:hidden;white-space:nowrap}.tl b{display:block;font-weight:600}
.fl input{position:absolute;opacity:0;pointer-events:none}
.strip{display:flex;flex-wrap:wrap;gap:10px;margin:8px 0 14px}
.th{width:74px;cursor:pointer;font-size:10.5px;line-height:1.25;border-radius:4px;outline-offset:2px}
.th img{width:74px;display:block;border-radius:4px}.th span{display:block;margin-top:4px}
.pn{display:none;gap:22px;align-items:flex-start;flex-wrap:wrap}
.dev{position:relative;width:390px;height:844px;flex:none;border-radius:var(--radius,10px);overflow:hidden;background:#050506}
.dev img{width:390px;height:844px;display:block}
.hs{position:absolute;cursor:pointer;border:1.5px dashed rgba(255,79,18,.0)}
.hs:hover{border-color:#FF4F12;background:rgba(255,79,18,.08)}
.hs i{display:none;position:absolute;left:4px;top:4px;font:600 11px var(--font-sans,system-ui);font-style:normal;background:#FF4F12;color:#050506;padding:2px 6px;border-radius:3px;white-space:nowrap}
.hs:hover i{display:block}
.tx{flex:1;min-width:260px;max-width:520px}.cd{font:12px var(--font-mono,monospace);color:var(--muted-foreground,#666)}
.tx h3{margin:2px 0 8px;font-size:17px}.why li,.taps li{font-size:13.5px;line-height:1.5;margin:4px 0}
.tp{font-size:12px;font-weight:600;margin-top:12px;color:var(--muted-foreground,#666)}
.taps label{cursor:pointer;text-decoration:underline;text-underline-offset:2px}
.choice{display:grid;grid-template-columns:1fr 1fr;gap:10px}.choice div{border:1px solid var(--border,#ddd);border-radius:var(--radius,8px);padding:10px 12px;font-size:13px;line-height:1.45}
.choice b{display:block;margin-bottom:4px}
"""

page = """<!doctype html><html><head><meta charset="utf-8"><title>Car Studio · first launch (O13)</title><style>%s%s%s</style></head><body style="margin:0;background:var(--background,#fff)">
<div class="fl">
<h2 style="margin-top:0">Car Studio · first launch, proposal O13</h2>
<div class="note">Internal only. Concept for review, not approved. The cars are stand-in images, not brand-checked. Approved screens and the Ledger Refined direction are unchanged.</div>
<p>The approved architecture opens straight on the empty Studio ("No tour", D15). This adds a splash on every launch and, on first launch only, a three-frame intro that runs the core loop once (<b>Photo → Cutout → Studio</b>), then hands over to the Studio without changing the grid.</p>
<h2>Play the opening</h2>
<div class="play"><div class="ap">%s</div><div style="flex:1;min-width:240px"><p>A loop of the rendered frames, about %ss. Hand-made crossfades stand in for the real motion; the timings are in the motion table below.</p><div class="tl">%s</div></div></div>
%s
<h2>Click through</h2><p>Pick a frame, then click its hotspots (they show on hover). The frames are 390 × 844 at 1×.</p>
<div class="strip">%s</div>
<div class="proto">%s</div>
<h2>Audit</h2>%s
<h2>Why three frames</h2>%s<p style="font-size:13px"><b>Left out:</b> %s</p>
<h2>Inventory additions</h2>%s
<h2>Motion</h2>%s
<h2>Roadmap</h2>%s
<h2>Your call</h2>
<div class="choice"><div><b>A · Three-frame intro (recommended)</b>Splash, a 0.9 s ident, then Photo · Cutout · Studio, with Skip, on first launch only. It shows the main trick before you need a photo, and it replaces "No tour" in F-01.</div><div><b>B · No intro</b>Splash, then straight to the empty Studio, as approved in D15. The fastest start, but nothing shows what the app does until the user has a photo.</div></div>
</div></body></html>"""
html_out = page % (CSS, "".join(css_on), "".join(kf), ap_imgs, round(T, 1), tl, radios, strip, "".join(panels), audit, count, E(left_out), inv, motion, road)
# radios must precede .strip/.proto as siblings
open(os.path.join(OUT, NAME), "w").write(html_out)
print("ok", len(html_out))
