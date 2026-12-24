#!/usr/bin/env python3
"""Build the Car Studio concept gallery.

python3 docs/strategy/car-studio/build_gallery.py            # repo page: gallery/index.html (+ render)
python3 docs/strategy/car-studio/build_gallery.py --inline DIR  # Orca inline copy (local JPEGs, no web fonts)
"""
import shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CONCEPTS = [
    dict(key="telemetry", letter="A", name="Telemetry", tone="Dark · technical · calibrated",
         line="Editing is calibration. The interface is an engineering drawing: dashed construction lines, a protractor for light, odometer readouts for every value.",
         type="Barlow Condensed (italic 800 values, 700 words) · Martian Mono labels · Instrument Serif italic sign-off",
         palette=[("#050506", "Void"), ("#0E0F11", "Carbon"), ("#2A2C30", "Graphite"), ("#8B8F96", "Alloy"), ("#E6E7E9", "Bone"), ("#FF4F12", "Datum 0.5%")],
         sig=["Odometer readout: live value with ghosted ±1 neighbours", "Hatched protractor arc that sets light angle on the photo", "One 6px orange datum marks what you are adjusting"],
         ui="Editor with shadow readout · environments listed by Kelvin and gloss · A/B compare with change log"),
    dict(key="darkroom", letter="B", name="Darkroom", tone="Black · silver gelatin · analogue",
         line="Develop, not edit. The photo emerges from black like a print in the tray: test strips replace sliders, contact sheets replace galleries.",
         type="Archivo (width 62) display · IBM Plex Mono edge codes · Caveat Brush grease-pencil notes",
         palette=[("#0B0A09", "Developer"), ("#161411", "Tray"), ("#2E2A25", "Selenium"), ("#8C857A", "Fixer"), ("#CFC8BA", "Baryta"), ("#EEEAE1", "Fibre"), ("#D2301E", "Safelight, while working")],
         sig=["Test strip stepper: pick from 7 real renders, not a slider", "Grease-pencil marks for select / reject / approve", "Film-edge rails and frame numbers as navigation; red only while processing"],
         ui="Test-strip shadow editor · background lift progress · contact sheet of environments"),
    dict(key="atelier", letter="C", name="Atelier", tone="Light · editorial · couture",
         line="Every car photo deserves a cover. The car is the model, the edit is the styling, the export is a magazine cover on a bone cyclorama.",
         type="Bodoni Moda masthead · Mrs Saint Delafield model-name script · Schibsted Grotesk + IBM Plex Mono captions",
         palette=[("#F7F6F3", "Cyclorama"), ("#ECE9E3", "Bone"), ("#D8D5CF", "Paper"), ("#A8A49D", "Silver"), ("#5B5955", "Graphite"), ("#141413", "Ink"), ("#9A1F1A", "Rouge pin")],
         sig=["The car breaks the masthead: every export is a cover", "Tailor's-tape sliders with a single rouge pin", "Plates, folios and script signatures turn a garage into an edition"],
         ui="Shadow tapes · set & light sweeps with key-light angle · cover export templates"),
]


def page(img, fonts=True, scores=None):
    font_link = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?'
                 'family=Barlow+Condensed:ital,wght@0,600;1,800&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">') if fonts else ""
    cols = []
    for c in CONCEPTS:
        sw = "".join(f'<div class="sw"><i style="background:{h}"></i><b>{h}</b><span>{n}</span></div>' for h, n in c["palette"])
        sig = "".join(f"<li>{s}</li>" for s in c["sig"])
        sc = (scores or {}).get(c["key"])
        score = f'<div class="score"><em>{sc[0]}</em><span>/100 independent critic</span><p>{sc[1]}</p></div>' if sc else ""
        cols.append(f'''<section class="col">
  <div class="tag"><span class="sq"></span>Direction {c["letter"]}</div>
  <h2>{c["name"]}</h2><div class="tone">{c["tone"]}</div>
  <img class="cover" src="{img(c["key"], "board-cover")}" alt="{c["name"]} cover">
  <p class="line">{c["line"]}</p>
  <h3>Type</h3><p class="small">{c["type"]}</p>
  <h3>Palette</h3><div class="pal">{sw}</div>
  <h3>Signatures</h3><ul>{sig}</ul>
  <h3>Interface</h3><p class="small">{c["ui"]}</p>
  {score}
  <details><summary>Full concept board</summary><img class="board" src="{img(c["key"], "board")}" alt="{c["name"]} full board"></details>
</section>''')
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Car Studio Concepts</title>{font_link}
<style>
.cs{{--k:#060607;--b:#E6E7E9;--m:#7d8087;--l:#25272b;background:var(--k);color:var(--b);font-family:"IBM Plex Mono",ui-monospace,Menlo,monospace;padding:28px 24px 40px;border-radius:var(--radius,10px);
background-image:linear-gradient(var(--l) 1px,transparent 1px);background-size:100% 120px}}
.cs header{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1px dashed #3a3c41;padding-bottom:16px;margin-bottom:22px;gap:16px;flex-wrap:wrap}}
.cs h1{{font:italic 800 clamp(40px,6vw,84px)/.86 "Barlow Condensed",Impact,"Arial Narrow",sans-serif;margin:0;letter-spacing:-.01em;text-transform:uppercase}}
.cs h1 span{{color:var(--m)}}
.cs .meta{{font-size:10px;letter-spacing:.18em;text-transform:uppercase;color:var(--m);text-align:right;line-height:1.7}}
.cs .grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}}
@media (max-width:820px){{.cs .grid{{grid-template-columns:1fr}}}}
.cs .col{{border-top:1px solid var(--b);padding-top:12px;min-width:0}}
.cs .tag{{font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:var(--m);display:flex;align-items:center;gap:8px}}
.cs .sq{{width:6px;height:6px;background:#FF4F12;display:inline-block}}
.cs h2{{font:600 clamp(34px,3.6vw,54px)/.9 "Barlow Condensed",Impact,"Arial Narrow",sans-serif;margin:8px 0 2px;text-transform:uppercase}}
.cs .tone{{font-size:11px;color:var(--m);margin-bottom:12px}}
.cs img.cover{{width:100%;aspect-ratio:16/10;object-fit:cover;display:block;border:1px solid #2a2c30}}
.cs .line{{font-size:12.5px;line-height:1.55;margin:12px 0 4px}}
.cs h3{{font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:var(--m);font-weight:500;margin:16px 0 6px;border-top:1px dashed #33353a;padding-top:8px}}
.cs .small{{font-size:11.5px;line-height:1.5;margin:0}}
.cs .pal{{display:grid;grid-template-columns:repeat(7,1fr);gap:4px}}
.cs .sw i{{display:block;height:34px;border:1px solid #2f3136}}
.cs .sw b{{display:block;font-size:9px;font-weight:500;margin-top:4px}}
.cs .sw span{{display:block;font-size:9px;color:var(--m);line-height:1.3}}
.cs ul{{margin:0;padding-left:16px;font-size:11.5px;line-height:1.55}}
.cs .score{{margin-top:16px;border:1px solid #3a3c41;padding:12px}}
.cs .score em{{font:italic 800 46px/1 "Barlow Condensed",Impact,sans-serif}}
.cs .score span{{font-size:10px;color:var(--m);margin-left:6px}}
.cs .score p{{font-size:11px;line-height:1.5;margin:6px 0 0;color:#b9bcc2}}
.cs details{{margin-top:14px}}
.cs summary{{cursor:pointer;font-size:10px;letter-spacing:.2em;text-transform:uppercase}}
.cs img.board{{width:100%;display:block;margin-top:10px}}
.cs footer{{margin-top:26px;border-top:1px dashed #3a3c41;padding-top:12px;font-size:10px;color:var(--m);display:flex;justify-content:space-between;letter-spacing:.14em;text-transform:uppercase}}
</style></head><body style="margin:0;background:#060607">
<div class="cs">
<header><h1>Car Studio<br><span>Three directions</span></h1>
<div class="meta">Creative exploration · moodboard phase<br>Reference: monochrome cinematic poster<br>Not a functional build</div></header>
<div class="grid">{"".join(cols)}</div>
<footer><span>Exploration 01</span><span>2026©</span></footer>
</div></body></html>'''


SCORES = {  # independent critic, round 1 (before the fix round)
    "telemetry": (81, "Most coherent and buildable; safest. Fixed since: faint ghost numerals, clipped cover phone, sub-10px UI text."),
    "darkroom": (77, "Strongest idea: test strips and contact sheets change how editing works. Fixed since: clipped numerals, overused handwriting, label collisions."),
    "atelier": (75, "Most premium-feeling and most distinct, furthest from the reference. Fixed since: masthead legibility, see-through glass, added construction-line nod."),
}


def main():
    if "--inline" in sys.argv:
        out = Path(sys.argv[sys.argv.index("--inline") + 1])
        for c in CONCEPTS:
            for n in ("board-cover", "board"):
                subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "72",
                                *(["-Z", "1400"] if n == "board-cover" else []),
                                str(ROOT / c["key"] / f"{n}.png"), "--out", str(out / f"cs-{c['key']}-{n}.jpg")],
                               check=True, capture_output=True)
        (out / "car-studio-concepts-3d.html").write_text(page(lambda k, n: f"cs-{k}-{n}.jpg", fonts=False, scores=SCORES))
        return
    g = ROOT / "gallery"; g.mkdir(exist_ok=True)
    (g / "index.html").write_text(page(lambda k, n: f"../{k}/{n}.png", scores=SCORES))
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=6000",
                    "--window-size=1600,1500", f"--screenshot={g / 'gallery.png'}", f"file://{g / 'index.html'}"],
                   capture_output=True)


if __name__ == "__main__":
    main()
