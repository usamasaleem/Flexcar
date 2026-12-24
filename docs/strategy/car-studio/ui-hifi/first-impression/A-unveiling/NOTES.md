# A · The Unveiling (First Impression, proposal, internal only)

**Device:** opening Car Studio is walking into a dark studio where a stage manager calls the lights one cue at a time; each cue is one product step (01 Cutout, 02 Scene, 03 Light), and cue 04 "House lights" hands the lit room to you.

## Screens (390×844, journey order)
1. `01-launch` · native launch. Void, the mark (bone lamp square, 34° ray, floor line, hatched angle) in a 128×76 box inside the 160 dp circle, mono `CAR STUDIO` footer. Static, buildable as LaunchScreen / Android 12 icon.
2. `02-splash-k1` · ident ≈320 ms. The ray slides up its own 34° line; the lamp stays put and becomes the point where light touches the car; the covered car is a ghost.
3. `03-splash-k2` · ident ≈700 ms. `CUE 00 · WORK LIGHT`: one raking light on the covered car; title fading in.
4. `04-welcome` · cue 00, standby. Covered car, `CAR / STUDIO`, two lines of copy, the cue sheet (all cues unlit), `STANDBY · CUE 01 | GO →`, Skip.
5. `05-cue01-cutout` · cover gone, car alone on Void (the follow spot = the cutout). Giant `01` with ghost `02` (rolling readout).
6. `06-cue02-scene` · the cyc comes up in grey around the car; caption `05 GRAPHITE CYC · 5600K` (the real default scene).
7. `07-cue03-light` · key light at full colour; the 34° ray and its value turn orange.
8. `08-house-lights` · Get Started. Brightest frame; `YOUR CAR / IS NEXT.`; all cues fired; `CUE 04 · HOUSE LIGHTS | STUDIO →`.
9. `09-transition-k1` · ≈260 ms of 520: the demo car fades, the stage folds into the ST-01 plate, masthead + index arrive. Title block never moves.
10. `10-studio-landing` · ST-01 empty Studio, content unchanged (copy of the O13 landing).
11. `11-returning` · returning launch: native launch → 180 ms crossfade → approved home.png. No ident, no cues.

## One continuous scene
Frames 04–08 share one stage (0–508), one cue sheet (rows 508–676, 56 pt), one title block (692–748). Only light, the numeral and row states change. Tap **GO** (or the plate) fires the next cue; **press and hold the plate** drops back to the previous cue, which teaches the real compare gesture (D15: hold = as shot). Swipe right = previous cue. Skip top right on 04–07 → T-01. No timers; nothing auto-advances.

## Motion
| From → to | ms · easing | What moves | Reduced motion |
|---|---|---|---|
| 01 → 02 → 03 | 700 total, cubic-bezier(.2,0,0,1) | ray slides along its 34° line (never rotates); floor line widens 144→310 pt then turns dashed; covered car fades 0→.4 brightness; title rises 8 pt and fades in | 200 ms crossfade 01 → 04 |
| 03 → 04 | 240, ease-out | cue sheet rows and title block fade up from 8 pt below, 40 ms stagger | fade only |
| cue n → n+1 | 420, cubic-bezier(.3,0,0,1) | stage brightness ramps like a dimmer (cover lifts upward 200 ms in cue 01); numeral rolls up one place like an odometer (ghost becomes solid); live row bar slides down 56 pt | cross-dissolve 200 ms, numeral swaps |
| hold plate | 160 in / 160 out | previous cue's light state, numeral unchanged | instant swap |
| 08 → 09 → 10 | 520, cubic-bezier(.2,0,0,1) | stage 0–508 contracts to plate 184–424 (0–240 ms); car fades to 0; masthead + `00 entries` fade 200–480 ms; rows sink 24 pt and fade; title block cross-fades its words in place; index rises 80 pt | 200 ms crossfade to 10 |
| returning | 180 crossfade | launch mark out, home in | same |
Haptic: light tick on each GO (lighting-desk "go" click).

## Orange (D16: live / changing only)
01–04: 0 · 05: 1 (datum on the live cue row: cutout running) · 06: 1 (datum on the live row) · 07: 2 (the 34° ray + value, D16 Light) · 08–11: 0 (11 shows the approved home, 0).

## Temp images: TEMP · needs final image generation
- `covered-side.png` · TEMP. Same sedan under a dark fitted cover, pure side profile, dark graphite studio, single raking key from upper left at 34°, black floor with faint reflection; portrait 3:4 with 60% empty darkness above the car; no text, logos, badges or plates.
- `revealed-side.png` · TEMP. Same car, same camera and light, uncovered, true paint; portrait 3:4 matching the covered frame pixel for pixel (cue frames cross-dissolve); no text/logos/plates.
- `cutout-side-red.png` · TEMP. Clean alpha cutout of that exact frame, no white fringe on the roof edge.
- Also a cyc-only plate of the same set (no car), for cue 02's room light. Landscape stand-ins force a top feather mask; the 3:4 generation removes it.

## Self-score (gate) · 80 / 100
- Craft 19/25: grid, 56 pt rows, title block and index match Ledger; the roll numerals are crisp. Stand-in fringe on the cutout roof; feathered top on the landscape photo; welcome's unlit row values (Graphite) are deliberately near-invisible.
- Originality 17/20: cue sheet + rolling cue numerals + the mark-lamp becoming the light's touch point is not a carousel and belongs to this brand; "house lights" as Get Started is a real theatre idea, not a metaphor pasted on.
- Ledger fidelity 17/20: same rows, rail-less sheet, title block at 692, index; adds a hint row at 772 and a giant numeral not in the approved kit.
- Cinematic story & motion 15/20: four distinct light states read in sequence; cue 02 → 03 difference is mostly brightness/colour and could be bolder.
- Usability 12/15: skip everywhere, one obvious GO, no account; but 4 taps to reach Studio and "hold to compare" is only taught as text.

**Weaknesses:** (1) the giant numeral is louder than the car on 05–07, which bends P.02 "the car is the only object"; (2) cue 02 (Scene) and 03 (Light) are too close visually with these stand-ins, the light cue needs a visible key/fill change, not just a brighter photo; (3) the welcome's cue sheet shows the whole plan before anything happens, so the reveal is partly pre-announced and the upcoming values are too dim to read.
