# First Impression · independent critique (2026-12-16, internal only)

Scope: A-unveiling (11 PNG), B-one-take (10 PNG), C-calibration (10 PNG), baseline `onboarding/` (o01, o02, o03, t02). Checked against BRIEF.md, CREATIVE-DIRECTION (P.01–P.04, D16 orange, D17 no serif) and `ledger-evo/final/home.png` and `editor.png`. Every PNG was viewed. Scoring is strict: 95 means shippable as a flagship app's first impression.

## Scores

| | Craft /25 | Originality /20 | Ledger fidelity /20 | Story & motion /20 | Usability /15 | **Total** |
|---|---|---|---|---|---|---|
| Baseline (O13 3-slide) | 19 | 8 | 14 | 9 | 13 | **63** |
| A · Unveiling | 18 | 16 | 15 | 15 | 11 | **75** |
| B · One take | 19 | 17 | 17 | 16 | 11 | **80** |
| C · Calibration | 18 | 17 | 14 | 17 | 11 | **77** |

None is above 80. Each has one great idea and at least one defect that breaks a principle.

## Baseline (before)
- o01: competent poster (car + `CAR / STUDIO`, two-tone headline), but it is a slide. The `01 Photo / 02 Cutout / 03 Studio` pager reuses the app's index bar, so on the first screen the nav bar means "page".
- o02: the split AS SHOT / CUTOUT is the clearest product proof in the whole set. Its orange datum sits on the split handle (correct D16).
- o03: `34°` is set as a large orange numeral and the ray is orange too, so the orange becomes a large display element. The ray ends in empty air above the roof and lights nothing.
- t02: the reference ST-01.

## A · The Unveiling
Good:
- 04-welcome: the cue sheet uses the editor's exact row grammar. `STANDBY · CUE 01 | GO →` makes the title block feel like a real lighting desk.
- 08-house-lights: `YOUR CAR / IS NEXT.` is the best Get Started line in all three treatments.
- 05–07: the live row gets a bone bar and a datum, and each frame keeps to 1–2 orange marks (correct D16).

Defects:
- 05/06/07: the giant `01`/`02`/`03` cue numerals with their outlined ghosts fill about 40% of the stage and are louder than the car (P.02). A cue number is a step count, not a measurement (P.04 is about values).
- 03–08: the 34° ray ends on a lamp square sitting on the front fender, so a construction line lies on the car body. The photo's light is a soft overhead glow, not a raking key from the upper left, so the ray overstates what the image shows.
- 05: "Cutout" is shown as a cover being pulled off, so the user never sees an ordinary photo become a clean car. The metaphor misrepresents the product's main act.
- 06 → 07: Scene and Light differ only by brightness and reflection, so the light cue doesn't read as light.
- 03/04: the covered car is near-black on Void. The unlit cue values (`5600K`, `34°` in Graphite) are unreadable.
- Usability: four GO taps to reach Studio. "Hold plate · compare" on a demo car teaches a gesture with nothing real to compare. The hint row at y 772 sits where the ST-01 index lands.
- 09: in the transition still, row 03 runs under the title block and the index labels overlap the home indicator.
- 11: the ray crosses the `0042` numeral during the crossfade.

## B · One Plate, One Take
Good:
- 03 → 05: the only treatment that shows the truth of the product. An ordinary daylight photo with a blue sky lands in the plate and the background lifts off the same car at the same scale. A first-time user understands "my photo, cleaned" in one beat.
- Constants: the car stays at the same scale from 03 to 07, the title-block frame stays at 692–748, and the rail grammar holds throughout.
- 06: the rail fills in with real defaults (`SC 5600K · SH 64 · LT 34°`).
- 08-settle: the rail descends and uncovers `STUDIO / LEDGER` (a camera tilt). It is the most elegant arrival into ST-01 of the three.
- The car is the only object in the plate. Numerals live below it, never on it.

Defects:
- 03 `1` and 05 `0` (`BRUSH STROKES. NONE NEEDED.`) are heroes that measure nothing (P.01, P.04).
- 04: the mid-roll numeral is clipped by the title-block top edge and reads as a render glitch.
- 06: the car's pixels are the same as in 05. "KEY LIGHT. MEASURED." adds only floor and reflection; the protractor sits in the corner, unattached to any visible light. This is the least honest light in the set.
- 06: the caption `05 GRAPHITE CYC · 5600K` repeats the rail's `SC 5600K`.
- 07: a 25% ghost car sits under the caption `NO ENTRIES · PLATE 00`. The still contradicts itself and reads as "my car vanished".
- 03: the ruler thumb is orange at rest, before anything is changing (D16).
- 02: the dashed travel lines are invisible, there is a stray dot at x 17 / y 693 pt, and ruler labels float without the frame.
- 09: the `NO ENTRIES · PLATE 00` caption is moved 8 pt right (x 48 instead of 32), so it no longer matches ST-01.
- Gestures: "horizontal drag anywhere, and vertical scroll also scrubs" collides with Android edge-back, a future hold-to-compare and plain scrolling expectations. The ruler takes over the title-block frame for four stages, so the button grammar disappears until 07.

## C · Calibration
Good:
- 03 → 05: the user performs the product's core gesture and earns the line `EDITING IS / CALIBRATION.` (05). It is the strongest emotional beat of the three.
- 04/05: the beam is the photo's own light, so it is the most cinematic dark → light arc.
- 03: `KEY 00° · TARGET 34° | LIGHT IT →` is a well-made tap alternative inside the approved title block.
- 03: orange is 0 at rest and appears only while dragging, which is the most correct reading of D16.
- 06: the spec sheet is the editor, to the pixel: rows, Amount column, ruler under the live row.

Defects:
- 03/04/05: the huge `00°`/`18°`/`34°` readout sits on the car's windscreen and roof (text over car, P.02). The ±1 ghosts are cut into slivers that look like artifacts: the `17` tops at y 85–120, the `33`/`35` fragments across the bonnet in 05.
- Ruler semantics: it reads `0 · SIDE … FRONT · 90` (azimuth), while the plate mini-protractor and the photo show elevation from the upper right. So 34° is a label, not a geometry you can see.
- Light honesty: the beam never moves; only exposure rises, so 18° reads as "dimmer", not "light at 18°".
- 03–05: the ruler band sits at y 776–816, right on the iOS home indicator. A horizontal drag there triggers the app switcher, a hard gesture conflict.
- 05 → 06: auto-advances after 1.2 s while the finger may still be on the ruler.
- 06: the plate crop cuts the car at the status bar and `9:41` sits on glare. The orange on the plate ray and the row-04 segment stays on a static recap where nothing is changing (D16 drift). The bottom 80 pt is empty.
- Different car: a grayscale black coupe in proof mode, while the product (home, editor) is about true paint. The story never shows a cutout, only a row that says AUTO.

## Synthesis

**Spine: B (One take).** It is the only treatment that shows the user's real before → after, keeps the car as the only object, holds the Ledger constants, and arrives in ST-01 through the masthead tilt (08), which nobody else matched. Its weak beat is exactly C's strong beat (light), and its weak copy is exactly A's strong copy.

**Grafts**
1. From C 03–05, the light beat. Replace B 06's passive scrub stage with C's calibration: drag the key light 0 → 34° on B's plate, with the readout in B's numeral slot below the plate (never over the car). End on C 05's headline `EDITING IS / CALIBRATION.`
2. From C 03, the title-block tap alternative `KEY 00° · TARGET 34° | LIGHT IT →`. It replaces B's free-floating `DRAG THE RULER / OR TAP` hint and keeps the button grammar alive during the take.
3. From C 03/04, the orange discipline: 0 marks at rest, up to 3 marks only during the drag.
4. From A 08, the copy `YOUR CAR / IS NEXT.` for B 07, instead of the ghost car plus `YOUR FIRST ENTRY.`
5. From A 05, the hold-the-plate-for-as-shot gesture (D15), taught on B 05 where there is a real before to compare against.
6. From A 11, the 180 ms crossfade note for returning launches (B 10 is fine but shouldn't fly corners across a populated home).

**Concrete defects to fix in the refined version (≤ 12)**
1. B 03 / 05: delete the `1` and `0` heroes. Let the rail and plate carry the beat. If a numeral is needed, use a true one from the editor rail, `EDGES 98%`.
2. B 04: the odometer window must end ≥ 12 pt above y 692. Never show a half-rolled glyph in a keyframe; show the settled state.
3. B 06 (new light stage): use matched generated exposures (key off / 18° / 34°, C's spec), so the light on the body changes. The protractor ray must point along the light that is visible in the photo. State in NOTES what is faked.
4. Ruler semantics: one quantity, one picture. Label it `KEY ELEVATION` with ends matching the plate protractor (fix C's `SIDE / FRONT` azimuth mismatch).
5. Ruler position: keep it inside the title-block band (y 692–748) or the row band above it, never at y 764+ (C 03–05 home-indicator conflict). Hit area ≥ 44 pt.
6. Gestures: scrub only on the ruler band. Tap on the plate = next stage, hold on the plate = as shot. Remove the "drag anywhere" and "vertical scroll scrubs" mappings (B NOTES).
7. B 03: the ruler thumb is bone at rest and turns orange only while touched. Per frame, ≤ 3 marks, all on the light.
8. B 06: drop the `05 GRAPHITE CYC · 5600K` plate caption. The rail already says `SC 5600K`.
9. B 07: no ghost car under `NO ENTRIES · PLATE 00`. The car leaves fully before the caption arrives, with `YOUR CAR / IS NEXT.` above the title block.
10. B 09: restore the ST-01 caption to x 32 (exact t02 content and position). Move the corner tick, not the caption.
11. B 02: remove the stray dot at (17, 693), drop the invisible dashed travel lines, keep the ident ≤ 600 ms and tap-to-skip.
12. Auto-advance: there is none inside the take. B 07 → 09's 600 ms auto-settle may stay but must cancel on touch. SKIP stays top right on every take frame (B 03–06).

Target for the refined spine: ≥ 88. Remaining risk is the stand-in imagery: the lift and the light both depend on pixel-registered generated plates (TEMP · needs final image generation).

## Round 2 · D-final (B spine + C light + A copy)

Viewed 01–10 and `_compare.png`; read NOTES.md.

| | Craft /25 | Originality /20 | Ledger fidelity /20 | Story & motion /20 | Usability /15 | **Total** |
|---|---|---|---|---|---|---|
| D · Final | 21 | 17 | 19 | 17 | 13 | **87** |

Self-score was 86; I agree within a point. It clearly beats A, B, C and the baseline (`_compare.png`: same plate, same car scale, one button grammar from 03 to 09).

**Status of the 12 round-1 defects:** 9 fixed, 3 partly fixed.
- Fixed: #2 (no half-rolled glyph), #4 (one quantity, `KEY ELEVATION` 0° floor / 90° overhead), #5 (ruler y 636–684, clear of the home indicator), #6 (scrub on the ruler only, tap or hold the plate), #7 (orange 0 at rest; 05 has 3 marks, all on the key), #8 (scene caption removed), #9 (07 has no ghost car and uses `YOUR CAR / IS NEXT.`), #10 (09 is identical to t02), #11 (02 clean), #12 (no in-take auto-advance, SKIP on 03–06).
- Partly fixed:
  - #1: the `1`/`0` heroes are gone, but 04 puts a 104 pt word `AUTO` in the numeral slot (P.04: numbers are the hero).
  - #3: the ray now matches the light direction, but the car body is nearly identical in 05 and 06, so the light still reads as a line, not light on paint.

**Still wrong (≤ 8)**
1. 05/06 light honesty: the 18° and 34° frames differ only by the ray and a little reflection. Use the matched-exposure set (key off / 18° / 34°, same camera) so highlights move along the bonnet and flank. Until then, label the frames TEMP-faked in review.
2. 04 key-off dims a daylight cutout whose sun is baked in. "Key off" is not physically true, and it undersells the cutout. Show 04 at full exposure, and let the light beat add the key on top (or use the generated ambient-only plate).
3. 05/06 protractor: its baseline is at y 288 in empty air, 154 pt above the floor line (y 442). Elevation must be measured from the ground plane. Put the origin square on the floor line at the car's front, and keep the ray clear of the body.
4. 05/06 ghost numerals: `19/17` and `35/33` sit in a separate column to the right of the readout, so they read as stray numbers. Stack ±1 in the same column above and below inside the 544–624 window (odometer), or drop them. They fail at this size anyway (known weakness).
5. 04 `AUTO` hero: replace it with a true measured value in Barlow 800 italic, e.g. `98%` + `EDGES` (the editor rail's real value), and keep `AUTO` as the small status word.
6. 08 settle: `YOUR CAR / IS NEXT.` is still visible under `0001 · YOUR FIRST ENTRY` (double layer). The headline should exit in the first 40% (fade, 8 pt down) before `0001` starts at 50%.
7. 10 returning: the launch corners and ray are drawn over the car's bumper and the `0042` numeral. Make the crossfade sequential: mark out 0–90 ms, home in 90–180 ms. No frame should hold both.
8. 05 rail: `LIGHT · ARRIVING` stays bold with `SC — · SH —` still dashed, then 06 fills all three at once, so SC and SH appear without a beat that set them. Fill SC and SH at 04 (the studio default, honestly "auto"), so only `LT` changes during the drag.

**Does it reach 95? No.** On stills with stand-in imagery the ceiling is about 90. To close the gap:
- Real light: the matched exposures, which fixes #1–2 (+3 craft and story).
- The geometry and type fixes in #3–5 (+2 fidelity and craft).
- A rendered motion prototype of 02→09 at real timing, to prove the one take, the lift and the masthead tilt, which only exist on paper today (+2 story).
- Final generated plates with a clean roof edge on the cutout (+1 craft).

Usability is at its ceiling (3 taps + a cancellable auto-settle, SKIP, tap alternative, accessible slider).

## Round 3 · D-final · 2026-12-16 · self-assessed

The full-exposure cutout on 04 makes the grille and wheel detail readable before the light moves. SC and SH stay fixed through 06. Removing the neighbours makes the degree value easier to scan. The floor ray has at least 12 pt of clearance but now occupies only 26 pt horizontally. At phone size the ruler carries most of the explanation. AUTO stays because E-04 is unresolved.

08 separates the headline exit from the entry number. 10 shows the populated Studio alone. These stills and the review loop cannot establish the quality of the continuous motion. The generated studies shift the car across frames, so 05 and 06 still simulate lighting with CSS. The highlights remain fixed on the bonnet. No rescore. The last independent result was 87/100.
