# B · One Plate, One Take (First Impression, 2026-12-16, proposal, internal only)

**Device in one sentence:** one plate never leaves the screen and the camera never cuts: the launch mark's crop corners open into a plate, an ordinary photo lands in it, you drag a tolerance ruler to measure the take (shot → cutout → light → 0001), and the same ruler becomes the `NEXT · 0001 | NEW ENTRY +` title block while the camera tilts up to reveal the Studio that was above it all along.

## Screens (journey order)
| # | File | What it shows | Orange |
|---|---|---|---|
| 01 | `01-launch` | Native launch: Void, 96 pt plate mark (4 crop corners + plate ticks, ground line, 34° ray in Alloy) inside the 160 dp safe circle, `CAR STUDIO` at the bottom. Buildable as iOS LaunchScreen / Android 12 icon. | 0 |
| 02 | `02-open` | Ident keyframe (62%): corners travel to the take plate (y 112–536), ground line becomes the floor, ruler draws in from the left. | 0 |
| 03 | `03-photo` | Welcome. The photo lands in the plate as a print. Rail `AS SHOT · SC — · SH — · LT —` (values not set yet). `ONE PHOTO. AS SHOT.` + huge `1`. Ruler at SHOT. `SKIP`. | 1 (ruler thumb) |
| 04 | `04-lift` | Mid-scrub keyframe: the background is lifted upward off the car (bone wipe line with ticks); the numeral rolls 1 → 0 in its odometer window. | 2 (segment + thumb) |
| 05 | `05-cutout` | Car on Carbon, nothing else. `BRUSH STROKES. NONE NEEDED.` + `0`. | 2 |
| 06 | `06-light` | Floor, two-pass contact shadow, 12% reflection, 34° hatched protractor, caption `05 GRAPHITE CYC · 5600K`; rail values fill in `SC 5600K · SH 64 · LT 34°`. `KEY LIGHT. MEASURED.` + `34°`. | 2 |
| 07 | `07-yours` | Get Started. The car lifts out of its own shadow (14% ghost, rising); plate becomes `NO ENTRIES · PLATE 00`; rail `0000 · NO ENTRIES`; outline `0001` + `YOUR FIRST ENTRY.`; the ruler has compressed into the left cell and the bone `NEW ENTRY +` cell has landed. | 0 |
| 08 | `08-settle` | Transition keyframe (60%): plate closes to y 184–424, rail descends to 160 and uncovers the masthead above it (camera tilt), `0001` shrinks onto its slot, label rides its baseline, index rises. | 0 |
| 09 | `09-studio` | Landing = ST-01, content unchanged (caption moved 8 pt right to clear the corner tick). | 0 |
| 10 | `10-returning` | Returning launch keyframe: the mark's corners fly straight to the open entry's plate; the approved home (iframe of `ledger-evo/final/home.html`) fills in around it. | 0 |

Constants that never move between 03 and 09: title-block frame y 692–748 (ruler → title block), car scale (342 pt, x 24–366) from photo to cutout to studio, floor line, plate ticks, rail grammar.

## Gesture and motion
- **Scrub:** horizontal drag anywhere (or on the ruler) maps 1:1 to ruler units 0–30; vertical scroll maps the same way. Tap = advance to the next major tick (420 ms, cubic-bezier(.2,0,0,1)). Release between stages snaps to the nearest stage (240 ms, same curve). Back-drag rewinds; nothing auto-advances inside the take.
- **01 → 02 (launch → ident):** 0 ms hold beyond app start; corners translate to plate corners 520 ms cubic-bezier(.2,0,0,1); mark ray fades 160 ms; floor line scales from the mark's ground line; ruler ticks draw left → right 360 ms, 30 ms stagger per major. Reduced motion: 200 ms crossfade to 03.
- **02 → 03 (photo lands):** print drops 12 pt into place with opacity 0 → 1, 320 ms cubic-bezier(.2,0,0,1). Reduced motion: appears.
- **03 → 05 (lift, scrub 0–10):** clip edge rises from floor to top of print with the finger; numeral rolls vertically (odometer, 1:1 with scrub). Reduced motion: 200 ms crossfade, no roll.
- **05 → 06 (studio, scrub 10–20):** floor fades in 0–30%, shadow passes (occlusion → core → fall-off) 30–70%, reflection 50–80%, protractor ray sweeps 0 → 34° 70–100%; rail values replace dashes as each lands. Reduced motion: end state.
- **06 → 07 (yours, scrub 20–30):** car lifts 28 pt and fades out; its shadow holds for 40% of the segment, then fades; ruler compresses into the left cell and the bone cell wipes in from the right edge when the thumb hits 30.
- **07 → 09 (settle):** starts by itself 600 ms after the thumb reaches 30 (or on SKIP, or on NEW ENTRY +, which also opens the import sheet S-03). 560 ms cubic-bezier(.3,0,0,1): plate edges, rail and numeral move as one; masthead is uncovered (never fades); line fades in over the last 30%; index rises 24 pt, 200 ms, delay 360 ms. Reduced motion: 200 ms crossfade.
- **SKIP (03–06):** runs the settle from the current state (560 ms). Android back = rewind one stage; on 03 it leaves the app.
- **Returning launch (10):** splash shows only while the app starts; corners → home plate 360 ms, ledger fades in 240 ms. Never the take again (a Replay row in About is optional, later).
- No account, no permission prompt anywhere; camera permission is asked at first camera use (ST-04).

## Temp images (TEMP · needs final image generation)
- `img/hero-front34.png` (03, 04): TEMP · needs final image generation. Spec: ordinary phone-quality photo of a non-branded mid-size sedan, front three-quarter, eye level, outdoors in daylight against a plain wall, square 1:1, car fills 95% of width in the lower 55%, no plates, badges, logos or text.
- `img/cutout-front34.png` (04–07, 10): TEMP · needs final image generation. Spec: the same car, pixel-registered cut-out of the photo above (same pose and scale), on pure black, 2.3:1, no shadow baked in, no plates/badges/text.
- `img/cutout-side-red.png` (10, via approved home): TEMP, unchanged from the approved screen.

## Self-score (gate) · 82 / 100
- **Craft 20/25:** 4 pt grid, one row grammar, numerals measured (cap top 586, baseline 680, 12 pt above the title block); car scale identical across 03–07. Lost points: 04's mid-roll numeral reads as a glitch in a still; 02 is sparse and its dashed travel lines are near-invisible.
- **Originality 16/20:** ruler-that-becomes-the-button and the camera tilt that uncovers the masthead are new; values filling in on the rail is real telemetry. But a big-numeral + caption stack is a familiar editorial move.
- **Ledger fidelity 18/20:** rail, plate ticks, title block, index, D16 ruler orange (≤ 2 marks), D17 respected. The take's 424 pt plate and the 132 pt numeral are new scales not in the approved system.
- **Cinematic story & motion 16/20:** truly one take, nothing cuts; but 03–06 hold the plate still and rely on content change, so stills undersell it.
- **Usability 12/15:** Skip everywhere, tap fallback, auto-settle, no prompts, returning users skip it. "Drag the ruler" must be discovered; a 4-stage scrub is longer than a single welcome.

## Three honest weaknesses
1. The car leaving in 07 (ghost at 14% over its shadow) is muddy as a still and may read as "my car disappeared"; it only works in motion.
2. `0 · BRUSH STROKES` is the weakest beat: a zero as hero is abstract, and 04/05 repeat the same words.
3. The lift relies on the cutout being pixel-registered to the photo; true for these stand-ins, not guaranteed by an engine (E-unknown), and the stills show little camera movement until 08.

Build: `python3 _build.py && ./_render.sh` · contact sheets `_cs1–4.png` (`_sheet.sh`).
