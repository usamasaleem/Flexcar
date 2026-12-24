# D · Final first impression (B spine + C light + A copy) · 2026-12-16 · proposal, internal only

**Narrative:** one plate, one take, no cuts. The launch mark opens into a plate. Your kind of photo lands in it, its background lifts off the same car at the same scale, you raise the key light to 34° yourself, and the plate empties for your car while the rail tilts down to uncover the Studio.

**Opener graft from A (covered car): skipped.** A cover pulled off misrepresents the cutout (critique) and would add a beat before the product's real act. The ordinary photo is the stronger opener.

## Screens (390×844, journey order)
| # | File | Beat | Orange |
|---|---|---|---|
| 01 | `01-launch` | Native launch: Void, 96 pt plate mark inside the 160 dp circle, `CAR STUDIO` at the bottom | 0 |
| 02 | `02-ident` | Ident keyframe (≤ 600 ms, tap skips): corners open to the plate, ground line becomes the floor. No travel lines, no stray marks | 0 |
| 03 | `03-photo` | Welcome: the as-shot photo in the plate. `ONE PHOTO. / AS YOU SHOT IT.` No hero number (nothing measured yet). Title block `ENTRY 0001 · AS SHOT \| CUT IT OUT →` | 0 |
| 04 | `04-cutout` | Settled cutout on Carbon, same scale. Hero word `AUTO` (upright Barlow 700). Hint `HOLD · AS SHOT`. Full exposure, SC 5600K · SH 64 already set. Key off. Ruler at rest. `KEY OFF · TARGET 34° \| LIGHT IT →` | 0 |
| 05 | `05-drag` | Dragging the key to 18°: lit side grows from upper left, ray at 18°, readout `18°`, rail `LIGHT · SC 5600K · SH 64 · LT 18°` | 3 (ruler segment, thumb, plate ray: all the key light) |
| 06 | `06-lit` | At rest on 34°. Rail holds SC and SH as LT settles at `SC 5600K · SH 64 · LT 34°`. `EDITING IS CALIBRATION.` `KEY 34° · SET \| YOUR CAR →` | 0 |
| 07 | `07-next` | Get Started. The plate empties cleanly (no ghost), `NO ENTRIES · PLATE 00`, `YOUR CAR / IS NEXT.`, ruler folded into `NEXT · 0001 \| NEW ENTRY +` | 0 |
| 08 | `08-settle` | Keyframe 60%: rail descends and uncovers `STUDIO / LEDGER`, plate closes to y 184–424, headline gives way to `0001 · YOUR FIRST ENTRY`, index rises | 0 |
| 09 | `09-studio` | ST-01: a copy of `onboarding/t02-landing.html`, identical content and positions | 0 |
| 10 | `10-returning` | Returning launch: 90 ms to Void, then 90 ms into approved home (no corner flight over a populated home) | 0 |

Constants 03→09: car 342 pt wide at x 24 (photo, cutout, lit); title block y 692–748 (always a button); rail grammar; plate ticks. Key-light ruler band y 636–684 (48 pt hit area), 80 pt clear of the home indicator. Readout window 544–624 ends 12 pt above the ruler.

## Gestures
- Advance: tap the title-block action, or tap the plate (next beat). Hold the plate = as shot (taught on 04, where a real before exists).
- Light: one horizontal drag on the ruler band only (1:1). Light haptic every 10°, snap within ±3° of 34. `LIGHT IT →` plays 0→34 in 900 ms. Accessibility: adjustable slider "Key elevation, 0°, target 34".
- No full-screen scrub, no vertical scrub, no auto-advance inside the take. SKIP top right on 03–06 (→ settle). Android back = previous beat; on 03 it leaves the app.

## Motion
| Transition | ms | Easing | What moves | Reduced motion |
|---|---|---|---|---|
| 01→02 ident | 520 | cubic(.2,0,0,1) | corners to the plate, ground line to the floor, mark ray fades 160 | 150 crossfade |
| 02→03 photo lands | 320 | cubic(.2,0,0,1) | print drops 12 pt, 0→1; rail and title block fade 200 | appears |
| 03→04 lift | 640 | cubic(.3,0,0,1) | the photo's background clips upward from the floor line and leaves the car in place; floor fades in; `AUTO` rises 12 pt | 200 crossfade |
| 04→05→06 key | finger 1:1 (tap: 900) | cubic(.16,1,.3,1) | lit matte and ray follow the angle; readout rolls per degree (90 settle); reflection grows; orange only while touched/arriving, fades 200 after release | 3-step crossfade 0/18/34 |
| 06→07 car leaves | 420 | cubic(.3,0,0,1) | the car fades fully before the caption arrives; ruler folds into the data cell; words roll to `NEW ENTRY +` (240) | 200 crossfade |
| 07→09 settle | 560 (+ index 200, delay 360) | cubic(.3,0,0,1) | rail and plate move as one, masthead is uncovered (never fades), headline gone by 40%, then at 50% reveal `0001` line | 200 crossfade |
| auto-settle | starts 600 ms after 07 lands; any touch cancels | | | |
| returning | 180 | linear | mark out, home in | same |

## TEMP images: needs final image generation (internal only)
- `img/hero-front34.png` (03): TEMP · needs final image generation. Ordinary daylight phone photo of an unbranded mid-size sedan, front three-quarter, eye level, plain wall, square 1:1, no plates, badges or text.
- `img/cutout-front34.png` (04–06, 10): TEMP · needs final image generation. **Pixel-matched pair:** the same frame as the as-shot photo, cut out on pure black, same pose and scale, so the lift has no jump.
- **Matched-exposure set for the light beat** (replaces the CSS fake): same camera, same car, graphite cyc, key off (ambient only) / key at 18° / key at 34° elevation from the upper left, 2.3:1, no text. Today the light is faked with CSS: a full-exposure base plus a brightened copy masked along the light direction. The ray points at the side that brightens, but the body highlights don't move like real light.
- `cutout-side-red.png` via the approved home (10): TEMP as in D14.

TEMP · internal only. See ../gen/ for ambient, 18, 34, photo and cutout PNGs with matching prompt files. Framing varies across exposures and the square pair shifts at the roof and wheels. Neither set is in use.

## Round 2 self-score (gate) · 86 / 100
Craft 21/25 · Originality 17/20 · Ledger fidelity 19/20 · Story & motion 17/20 · Usability 12/15.

Fixed from CRITIQUE (all 12): the fake `1`/`0` heroes (now none / `AUTO` / the key readout); no half-rolled glyph; ray points along the brightening side; one quantity `KEY ELEVATION` with ends `0° · FLOOR`/`OVERHEAD · 90°`; ruler out of the home-indicator zone; ruler-only scrub; orange 0 at rest; no duplicate scene caption; no ghost car; exact ST-01; clean ident; no in-take auto-advance, SKIP everywhere.

**Honest weaknesses**
1. The light is still a CSS matte on one photo. The 18° and 34° frames differ in how much of the car is lit, not in where the highlights fall, so the beat only becomes honest with the matched-exposure set.
2. Five taps or drags to reach Studio (cut out, light, your car, new entry/settle). Fewer stops than A, but more than C. SKIP mitigates it.
Round 3 comparison: _r3-compare.png · build with python3 _build.py && ./_render.sh
