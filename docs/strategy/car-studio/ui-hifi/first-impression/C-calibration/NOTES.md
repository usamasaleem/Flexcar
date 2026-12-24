# C · Calibration — first impression (internal only, not approved)

**Device:** the welcome is the app's core gesture: a dark car, and the user drags the key-light ruler from 0° to 34° to light it. The tagline "Editing is calibration" appears only after they have done it.

## Screens (390×844, journey order)
- `01-launch`: native splash. Void, a protractor mark (ground line, 34° ray in Alloy, hatched arc, ~90×80 pt, inside the 160 dp circle), `CAR STUDIO` mono at the bottom. Static vector, so it can be built as an iOS LaunchScreen or an Android 12 splash icon.
- `02-ident-a`: keyframe. The ray falls from 34° to 0° and the hatch empties, so the studio goes dark. The old 34° stays as a dashed "was" line.
- `02-ident-b`: keyframe. The mark shrinks into the plate's lower-left annotation. The car fades up at 24 % exposure. `00°` draws in as an outline.
- `03-welcome`: calibration at rest. A huge `00°` readout with an outline ghost of `01`, the car almost lost in the dark, `THE CAR IS IN THE DARK. / SET THE KEY LIGHT.` A full-width ruler (0 · Side to Front · 90) with the 34 target as an outline square. Title block `KEY 00° · TARGET 34° | LIGHT IT →` is the tap alternative. `SKIP →` at top right.
- `04-drag`: mid-drag at 18°. The readout rolls (17/19 ghosts), light comes in from the upper right, and the rail reads `LIGHT ARRIVING`.
- `05-lit`: lands at 34°. The car is fully lit, the target is absorbed, and the headline becomes `EDITING IS / CALIBRATION.` Title block `NEXT · 0001 | GET STARTED →`.
- `06-sheet`: the Ledger specification sheet, the only explanatory beat. Plate compresses to 280 pt. `YOU SET THE LIGHT. / THE STUDIO DOES THE REST.` Four rows: 01 Cutout AUTO · 02 Scene 5600K · 03 Shadow 64 % · 04 Light 34° (yours). The ruler sits under row 04 exactly as in the Editor. This is the Get Started moment.
- `07-transition`: keyframe at about 60 %. Plate travels to the ST-01 plate and the car goes out. Masthead and index arrive. The action cell words roll from `GET STARTED →` to `NEW ENTRY +` like the odometer.
- `08-landing`: ST-01 empty Studio, unchanged content (copy of `onboarding/t02-landing`).
- `09-returning`: note frame. Later launches go native splash → approved `home.png`. There is no ident, light or sheet.

## Motion (easing: standard = cubic(.2,0,0,1), emphasised = cubic(.16,1,.3,1))
- 01→02a: 0 ms hand-off (the first Flutter frame equals the native splash). The ray falls 34°→0° in 480 ms, standard. Reduced motion (RM): 150 ms crossfade.
- 02a→02b: the mark scales from 1 to 0.4 and travels to the plate corner (560 ms, emphasised). The photo fades to 24 % exposure. The `00°` outline draws in (400 ms). RM: 200 ms crossfade.
- 02b→03: the readout fills from outline to bone (160 ms). Rail, headline, title block and ruler rise 12 pt and fade in, staggered 40 ms (280 ms). The whole ident is ≤ 1.2 s, and a tap anywhere jumps to 03.
- 03→04→05 (drag): follows the finger 1:1, and the 44 pt+ ruler band is the hit area. The readout rolls per degree (90 ms settle). The lit layer's exposure (0.30 → 1.06) and its edge, coming from the upper right, track the angle. A light haptic every 10°, and a magnet snap within ±3° of 34. Landing: medium haptic, then the headline and title-block words roll up (240 ms).
- Tap alternative: `LIGHT IT →` plays the same 0→34 path in 900 ms (emphasised). VoiceOver/TalkBack: the ruler is an adjustable slider ("Key light, 0 degrees, target 34"). RM: no roll, and the photo crossfades between three exposures.
- 05→06: auto after a 1 200 ms hold. The plate compresses 560→280 pt (480 ms, standard) and the rows are dealt in 60 ms steps. Tapping `GET STARTED` during the hold goes straight to 07.
- 06→07→08: 560 ms in total. The plate moves to y 184–424 while its exposure falls to an empty Carbon plate. Rows drop 8 pt and fade (200 ms). The masthead fades in. The index rises to y 764. The title block stays put (692–748). RM: 200 ms crossfade.
- Skip (03/04) → 07 with the dark plate. Android back on 03 leaves the app.

## Orange marks (D16: all about the one live change, the key light)
01 · 0 | 02a · 0 | 02b · 0 | 03 · 0 (nothing has changed yet, and the target is a bone outline) | 04 · 3 (ruler segment 0→18, drag thumb, plate ray) | 05 · 2 (ruler segment 0→34, plate ray) | 06 · 2 (plate ray, row-04 ruler segment) | 07 · 0 | 08 · 0 | 09 · 0.

## Temp images: TEMP · needs final image generation
- `shadowed-performance-car.png` (02b–07): TEMP. Spec: generic, unbranded performance coupe, front three-quarter, portrait 2:3. One raking key light from the upper right through light haze, on a graphite studio floor, crushed blacks. No badges, plates or text. Also deliver **three matched exposures from the same camera**: key off (ambient only), key at 18°, key at 34°. These replace the CSS exposure mask.
- `home.png` thumbnail in 09 (approved screen, uses `cutout-front34.png`): TEMP as in D14.
- The calibration light is faked with CSS (grayscale, brightness and a directional mask on one image). The mask is an exposure matte on the photo's own light, not a visible gradient.

## Self-score (gate) · 81 / 100
- Craft 20/25: grid holds (plate 0–560, rail 560, headline 600, title block 692, ruler/index 764). The readout and title block are crisp. The sheet's ruler labels sit only 4 pt above the title block.
- Originality 16/20: the welcome is a working instrument, not a tour. The odometer roll carries into the title block. But "drag to reveal" is a known pattern.
- Ledger fidelity 17/20: it reuses the rail, rows, Amount rule, title block, plate ticks, index and the Editor ruler. The readout sits over the car's windscreen (P.02 tension).
- Cinematic story & motion 15/20: the act has one clear arc (dark → light → spec → Studio). On stills, the 18° state reads as "brighter", not as light moving.
- Usability 13/15: there is a tap alternative, Skip, a slider for accessibility and no permission prompts. The auto-advance from 05→06 may surprise users.

**Three honest weaknesses**
1. The light is fake. One photo with exposure and a mask means the beam never moves; only its brightness changes. The payoff depends on the three matched generated plates.
2. Azimuth semantics don't match the picture. The ruler says 0 = side and 90 = front (horizontal), but the photo's beam comes from above, so 34° is a label, not a geometry you can see.
3. The ±1 ghosts are thin slivers (about 30 pt) at the top and bottom of the readout window. At 34° the lower ghost crosses the car's headlight. Also, the bottom 80 pt of 06 sits empty before the index arrives in 07.
