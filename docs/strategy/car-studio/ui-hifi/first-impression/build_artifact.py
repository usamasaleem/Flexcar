#!/usr/bin/env python3
"""First Impression review artifact (CSS-only: radios, labels, keyframes; no scripts).
Usage: python3 build_artifact.py <out_dir> <out_name.html>   copies PNGs in as fi-*.png"""
import html, json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT, NAME = sys.argv[1], sys.argv[2]
E = lambda s: html.escape(s, quote=True)
EVAL = json.load(open(os.path.join(HERE, "eval.json")))

def cp(src, key):
    shutil.copy(os.path.join(HERE, src), os.path.join(OUT, "fi-%s.png" % key))
    return "fi-%s.png" % key

PLATE = (0, 80, 390, 420)
ACT = (220, 692, 154, 56)
SKIP = (296, 46, 94, 40)
RULER = (16, 636, 358, 48)
S = [  # key, file, beat title, why, hotspots
 ("01", "D-final/01-launch.png", "Native launch", [
   "Void and one 96 pt mark: crop corners, ground line, the 34° ray. It fits the Android 12 160 dp circle and builds as an iOS LaunchScreen.",
   "Held only as long as the app takes to start."],
  [((0, 120, 390, 560), "02", "First launch"), ((0, 700, 390, 120), "10", "Returning launch")]),
 ("02", "D-final/02-ident.png", "Ident · corners open", [
   "≤ 600 ms, tap skips. The mark's corners fly out to become the plate; its ground line becomes the floor.",
   "The logo literally becomes the frame every photo will live in. This is the one cut-free take starting."],
  [((0, 44, 390, 800), "03", "Ident ends")]),
 ("03", "D-final/03-photo.png", "Welcome · one photo", [
   "An ordinary photo lands in the plate: the user's starting point, not a hero shot.",
   "No big number: nothing is measured yet. The rail shows SC – · SH – · LT –, empty values the take will fill.",
   "Title block names the next act: CUT IT OUT →."],
  [(ACT, "04", "Cut it out"), (PLATE, "04", "Tap the plate"), (SKIP, "08", "Skip")]),
 ("04", "D-final/04-cutout.png", "Cutout · AUTO", [
   "The background lifts off upward and leaves the same car at the same scale (342 pt) on Carbon.",
   "The hero is a word, AUTO: what the user doesn't have to do. HOLD · AS SHOT teaches compare where a real before exists.",
   "The key-light ruler arrives at rest: the app's own control, at its real position."],
  [(ACT, "05", "Light it (plays 0→34°)"), (RULER, "05", "Drag the key light"), (PLATE, "03", "Hold · as shot"), (SKIP, "08", "Skip")]),
 ("05", "D-final/05-drag.png", "Key light · dragging", [
   "The user raises the key light themselves. 1:1 on the ruler band only, clear of the home indicator.",
   "A single angle sits above the ruler. The ray starts at the floor. TEMP lighting simulated in CSS.",
   "D16: 3 orange marks, all the key light, only while it moves."],
  [(RULER, "06", "Release at 34°"), (ACT, "06", "Light it")]),
 ("06", "D-final/06-lit.png", "Key light · set", [
   "At rest on 34°: orange gone, LT settles at 34°. SC 5600K and SH 64 have held since cutout.",
   "The only claim in the take: EDITING IS CALIBRATION."],
  [(ACT, "07", "Your car"), (PLATE, "07", "Tap the plate"), (SKIP, "08", "Skip")]),
 ("07", "D-final/07-next.png", "Get started · your car is next", [
   "The demo car leaves completely; the plate is now empty and labelled NO ENTRIES · PLATE 00.",
   "The ruler folds into the data cell and the action rolls to NEW ENTRY +. Auto-settles after 600 ms; any touch cancels."],
  [(ACT, "08", "New entry / settle"), (PLATE, "08", "Wait 600 ms")]),
 ("08", "D-final/08-settle.png", "Settle into Studio", [
   "560 ms. The rail moves down and uncovers STUDIO / LEDGER, as if the camera tilts up. The plate closes to the Studio plate; the index rises.",
   "The title block never moves: no transition, just the room getting its name."],
  [((0, 44, 390, 800), "09", "Settle ends")]),
 ("09", "D-final/09-studio.png", "Studio · first entry waiting", [
   "Empty Studio (ST-01), identical to the approved spec. The first photo starts here (NEW ENTRY +)."],
  [(ACT, "01", "Restart the take")]),
 ("10", "D-final/10-returning.png", "Returning launch", [
   "90 ms mark fade to Void, then 90 ms into the open entry. No ident, no take.",
   "Studio is the approved home (D17 applied)."],
  [((0, 0, 390, 844), "01", "Restart")]),
]
title = {k: "%s · %s" % (k, t) for k, _, t, _, _ in S}
for k, f, *_ in S:
    cp(f, k)

radios = "".join('<input type="radio" name="scr" id="r-%s"%s>' % (k, " checked" if i == 0 else "") for i, (k, *_) in enumerate(S))
strip = "".join('<label for="r-%s" class="th th-%s"><img src="fi-%s.png" alt=""><span><b>%s</b> %s</span></label>' % (k, k, k, k, E(t)) for k, _, t, _, _ in S)
panels, on = [], []
for k, f, t, why, hot in S:
    hs = "".join('<label for="r-%s" class="hs" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"><i>%s</i></label>' % (to, x, y, w, h, E(l)) for (x, y, w, h), to, l in hot)
    taps = "".join('<li><label for="r-%s"><b>%s</b> → %s</label></li>' % (to, E(l), E(title[to])) for _, to, l in hot)
    panels.append('<section class="pn pn-%s"><div class="dev"><img src="fi-%s.png" alt="%s">%s</div><div class="tx"><div class="cd">%s / 10</div><h3>%s</h3><ul>%s</ul><div class="tp">Try</div><ul class="taps">%s</ul><p class="sm"><a href="fi-%s.png">Full-size PNG</a> (780 × 1688)</p></div></section>'
                  % (k, k, E(t), hs, k, E(t), "".join("<li>%s</li>" % E(w) for w in why), taps, k))
    on.append("#r-%s:checked~.proto .pn-%s{display:flex}#r-%s:checked~.strip .th-%s{outline:2px solid #FF4F12}" % (k, k, k, k))

# autoplay take
seq = [("01", 1.0), ("02", .7), ("03", 2.2), ("04", 2.2), ("05", .9), ("06", 2.2), ("07", 1.6), ("08", .6), ("09", 2.4)]
T = sum(d for _, d in seq); f = .25 / T * 100; kf, t0 = [], 0
for i, (k, d) in enumerate(seq):
    a, b = t0 / T * 100, (t0 + d) / T * 100
    if i == 0:
        st = "0%%{opacity:1}%.2f%%{opacity:1}%.2f%%{opacity:0}%.2f%%{opacity:0}100%%{opacity:1}" % (b, b + f, 100 - f)
    elif i == len(seq) - 1:
        st = "0%%{opacity:0}%.2f%%{opacity:0}%.2f%%{opacity:1}%.2f%%{opacity:1}100%%{opacity:0}" % (a - f, a, 100 - f)
    else:
        st = "0%%{opacity:0}%.2f%%{opacity:0}%.2f%%{opacity:1}%.2f%%{opacity:1}%.2f%%{opacity:0}100%%{opacity:0}" % (a - f, a, b, b + f)
    if k == "07":
        st = st.replace("%.2f%%{opacity:1}%.2f%%{opacity:0}" % (b, b+f), "%.2f%%{opacity:1}%.2f%%{opacity:0}" % (b-2*f, b-f))
    kf.append("@keyframes k%d{%s}.ap .f%d{animation:k%d %.1fs infinite linear}" % (i, st, i, i, T)); t0 += d
ap = "".join('<img class="f%d" src="fi-%s.png" alt="">' % (i, k) for i, (k, _) in enumerate(seq))
tl = "".join('<span style="flex:%s"><b>%s</b>%ss</span>' % (d, k, d) for k, d in seq)
# key-light loop (04 -> 05 -> 06)
kl = "".join('<img class="g%d" src="fi-%s.png" alt="">' % (i, k) for i, k in enumerate(["04", "05", "06"]))
klcss = ("@keyframes q0{0%{opacity:1}30%{opacity:1}36%{opacity:0}94%{opacity:0}100%{opacity:1}}"
         "@keyframes q1{0%,30%{opacity:0}36%{opacity:1}60%{opacity:1}66%{opacity:0}100%{opacity:0}}"
         "@keyframes q2{0%,60%{opacity:0}66%{opacity:1}94%{opacity:1}100%{opacity:0}}"
         ".kl .g0{animation:q0 4s infinite}.kl .g1{animation:q1 4s infinite}.kl .g2{animation:q2 4s infinite}")

def table(head, rows):
    return "<table><tr>%s</tr>%s</table>" % ("".join("<th>%s</th>" % E(h) for h in head), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % E(str(c)) for c in r) for r in rows))

# exploration
TR = [("A", "A-unveiling", "The Unveiling", "Studio lights come up on a covered car, cue by cue.", ["03-splash-k2", "05-cue01-cutout", "07-cue03-light", "08-house-lights"], "Kept: \"YOUR CAR / IS NEXT.\" and hold-to-compare. Dropped: the cover (misrepresents the cutout) and the giant cue numerals (louder than the car)."),
      ("B", "B-one-take", "One Plate, One Take", "One plate persists from the mark to the Studio; no cuts.", ["02-open", "03-photo", "06-light", "08-settle"], "Spine. Kept: the plate, constant car scale, ruler-in-title-block, masthead tilt. Dropped: the meaningless 1 / 0 numerals and full-screen scrub."),
      ("C", "C-calibration", "Calibration", "The user drags the key light to 34° to light a dark car.", ["03-welcome", "04-drag", "05-lit", "06-sheet"], "Kept: the drag-the-light beat, the rolling readout, \"Editing is calibration\", the tap alternative. Dropped: readout over the car, ruler on the home indicator.")]
expl = []
for code, d, name, idea, shots, verdict in TR:
    imgs = "".join('<img src="%s" alt="">' % cp("%s/%s.png" % (d, s), "%s-%s" % (code, s[:2])) for s in shots)
    sc = EVAL["round1"][code]
    expl.append('<div class="tr"><div class="trh"><b>%s · %s</b> <span>%s</span><em>%s / 100</em></div><div class="trs">%s</div><p class="sm">%s</p></div>' % (code, E(name), E(idea), sc, imgs, E(verdict)))
# before/after
cp("../onboarding/o01-welcome.png", "b-o01"); cp("../onboarding/o02-cutout.png", "b-o02"); cp("../onboarding/o03-studio.png", "b-o03")
BA = [("Welcome", "b-o01", "03", "A cinematic stock car and a slogan → the user's own kind of photo, in the plate it will live in."),
      ("Cutout", "b-o02", "04", "A split-screen diagram → the background actually lifts off the same car; one word, AUTO."),
      ("Light", "b-o03", "05", "A static 34° drawing → the user sets the key light with the real ruler.")]
ba = "".join('<div class="ba"><div class="bah"><b>%s</b> %s</div><div class="bai"><figure><img src="fi-%s.png" alt=""><figcaption>Before · O13 three-slide intro</figcaption></figure><figure><img src="fi-%s.png" alt=""><figcaption>After · one take</figcaption></figure></div></div>' % (E(t), E(n), b, a) for t, b, a, n in BA)

motion = table(["Transition", "Time", "Easing", "What moves", "Reduced motion"], [
    ["Launch → ident", "520 ms", "cubic(.2,0,0,1)", "Corners fly to the plate, ground line becomes the floor", "150 ms crossfade"],
    ["Ident → photo", "320 ms", "cubic(.2,0,0,1)", "Photo drops 12 pt into the plate; rail and title block fade in", "Appears"],
    ["Photo → cutout", "640 ms", "cubic(.3,0,0,1)", "Background clips upward from the floor line; the car stays; AUTO rises 12 pt", "200 ms crossfade"],
    ["Key light", "finger 1:1 · tap 900 ms", "cubic(.16,1,.3,1)", "Lit side, ray and reflection follow the angle; readout rolls per degree; haptic every 10°, snap at 34° ± 3; orange only while moving", "Three crossfades 0 / 18 / 34"],
    ["Car leaves", "420 ms", "cubic(.3,0,0,1)", "Car fades out before the caption; ruler folds into the data cell; action rolls to NEW ENTRY +", "200 ms crossfade"],
    ["Settle into Studio", "560 ms (+200 index)", "cubic(.3,0,0,1)", "Rail and plate move as one, masthead uncovered (never faded), index rises", "200 ms crossfade"],
    ["Returning launch", "180 ms", "linear", "Mark out, open entry in", "Same"]])
inter = table(["Input", "Where", "Result"], [
    ["Tap", "Title-block action or the plate", "Next beat"],
    ["Drag (horizontal)", "Ruler band only, y 636–684 (48 pt), 80 pt above the home indicator", "Sets the key light; no full-screen scrub"],
    ["Hold", "The plate on 04–06", "Shows the photo as shot (the app's real compare gesture)"],
    ["Skip", "Top right on 03–06", "Straight to the settle"],
    ["Back (Android)", "Any beat", "Previous beat; on 03 leaves the app"],
    ["Screen reader", "Ruler", "Adjustable: \"Key elevation, 0°, target 34\""]])
assets = table(["Asset", "Used on", "Status", "Final generation spec"], [
    ["As-shot photo", "03", "TEMP · hero-front34.png", "Ordinary daylight phone photo of an unbranded mid-size sedan, front three-quarter, eye level, plain wall, 1:1, no plates, badges or text"],
    ["Cutout (pixel-matched)", "04–06", "TEMP · cutout-front34.png", "The same frame cut out on pure black, identical pose and scale, so the lift has no jump; clean edges, no fringe"],
    ["Key-light exposure set", "04–06", "TEMP · framing drift, CSS in use", "Same camera and car on the graphite cyc: key off, key at 18°, key at 34° elevation from upper left; 2.3:1; matched framing; no text"],
    ["Launch mark", "01, 02, 10", "Final as vector (code)", "None; export as a vector drawable and LaunchScreen asset"],
    ["Studio thumbnails", "10", "TEMP (as in D14)", "Covered by the Studio asset set"]])
ev_rows = [[r[0]] + r[1:] for r in EVAL["table"]]
evt = table(["Version", "Craft /25", "Originality /20", "Ledger /20", "Story & motion /20", "Usability /15", "Total"], ev_rows)
issues = "".join("<li>%s</li>" % E(x) for x in EVAL["remaining"])

CSS = """
.fi{font-family:var(--font-sans,system-ui);color:var(--foreground,#171717)}
.fi h2{font-size:18px;margin:26px 0 8px}.fi p{margin:6px 0;line-height:1.5;font-size:14px}.sm{font-size:12.5px!important;color:var(--muted-foreground,#666)}
.note{font-size:12px;color:var(--muted-foreground,#666);border-left:3px solid #FF4F12;padding:4px 10px;margin:8px 0}
.fi table{border-collapse:collapse;width:100%;font-size:12.5px;margin:6px 0}
.fi th,.fi td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--border,#ddd);vertical-align:top}
.fi th{font-weight:600;color:var(--muted-foreground,#666);font-size:12px}
.row{display:flex;gap:22px;flex-wrap:wrap;align-items:flex-start}
.ap,.kl{position:relative;width:234px;height:506px;border-radius:var(--radius,10px);overflow:hidden;background:#050506;flex:none}
.ap img,.kl img{position:absolute;inset:0;width:100%;height:100%;opacity:0}
.tl{display:flex;width:100%;font-size:10.5px;gap:2px;margin-top:8px}.tl span{background:var(--muted,#eee);padding:3px 4px;border-radius:3px;overflow:hidden;white-space:nowrap}.tl b{display:block}
.fi input{position:absolute;opacity:0;pointer-events:none}
.strip{display:flex;flex-wrap:wrap;gap:10px;margin:8px 0 14px}
.th{width:70px;cursor:pointer;font-size:10.5px;line-height:1.25;border-radius:4px;outline-offset:2px}.th img{width:70px;display:block;border-radius:4px}.th span{display:block;margin-top:4px}
.pn{display:none;gap:22px;align-items:flex-start;flex-wrap:wrap}
.dev{position:relative;width:390px;height:844px;flex:none;border-radius:var(--radius,10px);overflow:hidden;background:#050506}.dev img{width:390px;height:844px;display:block}
.hs{position:absolute;cursor:pointer;border:1.5px dashed transparent}.hs:hover{border-color:#FF4F12;background:rgba(255,79,18,.08)}
.hs i{display:none;position:absolute;left:4px;top:4px;font:600 11px var(--font-sans,system-ui);font-style:normal;background:#FF4F12;color:#050506;padding:2px 6px;border-radius:3px;white-space:nowrap}.hs:hover i{display:block}
.tx{flex:1;min-width:260px;max-width:520px}.cd{font:12px var(--font-mono,monospace);color:var(--muted-foreground,#666)}.tx h3{margin:2px 0 8px;font-size:17px}.tx li{font-size:13.5px;line-height:1.5;margin:4px 0}
.tp{font-size:12px;font-weight:600;margin-top:12px;color:var(--muted-foreground,#666)}.taps label{cursor:pointer;text-decoration:underline;text-underline-offset:2px}
.story{display:flex;gap:6px;overflow:hidden;flex-wrap:wrap}.story figure{margin:0;width:118px}.story img{width:118px;display:block;border-radius:4px}.story figcaption{font-size:11px;line-height:1.3;margin-top:4px}
.tr{margin:12px 0}.trh{font-size:14px}.trh span{color:var(--muted-foreground,#666);font-size:13px;margin-left:6px}.trh em{float:right;font-style:normal;font-weight:600}
.trs{display:flex;gap:6px;margin:6px 0}.trs img{width:110px;border-radius:4px}
.ba{margin:12px 0}.bah{font-size:13px;margin-bottom:6px}.bai{display:flex;gap:12px}.bai figure{margin:0}.bai img{width:180px;display:block;border-radius:4px}.bai figcaption{font-size:11px;color:var(--muted-foreground,#666);margin-top:4px}
.fi ul.iss li{font-size:13px;line-height:1.5}
"""
story = "".join('<figure><img src="fi-%s.png" alt=""><figcaption><b>%s</b> %s</figcaption></figure>' % (k, k, E(t)) for k, _, t, _, _ in S[:9])
page = f"""<!doctype html><html><head><meta charset="utf-8"><title>Car Studio · First impression</title><style>{CSS}{''.join(on)}{''.join(kf)}{klcss}</style></head><body style="margin:0;background:var(--background,#fff)">
<div class="fi">
<h2 style="margin-top:0">Car Studio · first impression</h2>
<div class="note">Internal only · proposal awaiting creative approval. Cars are stand-in images (marked TEMP below), not brand-checked. Ledger Refined, D16 orange and D17 (no serif italic) are unchanged.</div>
<p><b>One plate, one take, no cuts.</b> The launch mark opens into a plate. An ordinary photo lands in it, its background lifts off the same car, the user raises the key light to 34° with the app's own ruler, and the plate empties for their car while the camera tilts up into the Studio. Three treatments were explored, criticised independently and merged into this one.</p>
<h2>The take, end to end</h2>
<div class="row"><div class="ap">{ap}</div><div style="flex:1;min-width:260px"><p>Loop of the rendered keyframes, about {round(T,1)} s at the tap pace of an unhurried first-time user. Crossfades stand in for the real moves in the motion table.</p><div class="tl">{tl}</div>
<h2 style="font-size:15px">Key-light beat (04 → 05 → 06)</h2><div class="row"><div class="kl" style="width:180px;height:389px">{kl}</div><p class="sm" style="flex:1;min-width:160px">The one hands-on moment. Orange appears only while the light moves (05) and is gone at rest (06).</p></div></div></div>
<h2>Story sequence</h2><div class="story">{story}</div>
<h2>Click through</h2><p class="sm">Pick a frame, then use its hotspots (shown on hover) or the Try links. Frames are 390 × 844; each has a full-size PNG link.</p>
{radios}<div class="strip">{strip}</div><div class="proto">{''.join(panels)}</div>
<h2>Motion</h2>{motion}
<h2>Interaction</h2>{inter}
<p class="sm">No account and no permission prompt: the photo picker needs none and the camera asks at first use (approved architecture). Five touches to Studio, or one Skip.</p>
<h2>Exploration: three treatments</h2>{''.join(expl)}
<h2>Before and after</h2>{ba}
<h2>Independent evaluation</h2>{evt}<p class="sm">{E(EVAL['verdict'])}</p><ul class="iss">{issues}</ul>
<h2>Final imagery needed</h2>{assets}
<h2>Your call</h2><p>Approve the one-take journey as the first impression (it replaces the O13 three-slide intro), ask for changes, or pick another treatment above.</p>
</div></body></html>"""
open(os.path.join(OUT, NAME), "w").write(page)
print("ok", len(page))
