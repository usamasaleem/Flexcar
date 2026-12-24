# First launch · proposal (O13, not approved)

2026-12-16. Extends the approved UX architecture (D15, `ux/04-UX-ARCHITECTURE.md`) with the app's opening. Uses the approved Ledger Refined Final identity (D14) and the D16 orange rule unchanged. No approved screen is modified. Images are stand-ins, **internal only**.

## Audit

| Source | What it says about the opening | Gap |
|---|---|---|
| `ux/04` §4 F-01 | Launch → empty Studio (ST-01). "No tour, no account." Two one-time rail hints | No splash or launch screen; no brand moment; nothing shows what the app does before the first photo |
| `ux/04` §6 inventory | S-01 has an ST-01 empty variant; nothing before it | No S-xx for splash or intro |
| `ux/04` §13 hi-fi sequence | 7 steps, starting at the Editor | Opening is not in the sequence |
| `ux/02` ST-01 | Empty Studio "no sample-car tour" | Same |
| Phase 01 (`ui-hifi/editing/`) | Editor and cutout flow only | — |

**Conflict to decide:** D15 approved "No tour" in F-01. This proposal adds a short intro on first launch only, so it needs the user's approval (O13). The zero-intro option (splash → empty Studio) is kept as the alternative.

## How many screens: three

The intro shows the core loop once, one act per screen, and stops: **01 Photo → 02 Cutout → 03 Studio**. Each screen teaches one thing the user cannot guess from the empty Studio:

| Screen | Teaches | Why it earns a screen |
|---|---|---|
| 01 Photo | the promise: an ordinary photo is enough | the welcome; the approved line "Photograph a car. We do the studio." |
| 02 Cutout | the background is removed for you | the step people expect to do by hand |
| 03 Studio | light, shadow and scene are numbers you set | the Telemetry idea ("editing is calibration") |

Left out on purpose: export/share (a standard pattern), a permissions screen (the photo picker needs none; camera asks at first use, ST-04), account (none in MVP), a feature list, a final "you're ready" screen. A fourth screen would repeat; two would skip the cutout, the app's main trick.

## Inventory additions (proposed)

| ID | Screen / state | When | Priority |
|---|---|---|---|
| S-17 | Splash (launch screen) | every cold launch, only as long as the app takes to start; never padded | MVP (platform) |
| S-17b | Ident (motion, Flutter) | first launch only, ≤ 0.9 s, then intro 01 | MVP [P] |
| S-18 | Intro, frames 01–03 | first launch only; once completed or skipped it never shows again | MVP [P] |
| T-01 | Intro → Studio transition | Start or Skip | MVP [P] |
| ST-27 | Returning launch | splash → Studio with the open entry (approved home.png, unchanged) | MVP |
| ST-28 | Reduced motion | all motion becomes 200 ms crossfades; wipe and ray appear at their end state | MVP |
| — | "Replay intro" row in About (S-15) | optional | Later |

IDs: S-02 and S-08 are not reused because they meant other screens in `ux/02`.

## Screens

| File | What it shows | Orange (D16) |
|---|---|---|
| `s17-splash` | Void, the plate mark (four crop corners, ground line, 34° ray in Alloy), `CAR STUDIO` at the bottom. Works as iOS LaunchScreen and as the Android 12+ SplashScreen icon (mark fits the 160 dp safe circle) | 0 |
| `s17b-ident` | keyframe: the mark's corners have opened out to the plate's corners while the welcome photo fades up | 0 |
| `o01-welcome` | full-bleed photo under the status bar, plate corners, `CAR / STUDIO` masthead, rail `01 · PHOTO`, headline, title block `UNDER A MINUTE \| NEXT →`, progress index `01 Photo · 02 Cutout · 03 Studio`, `SKIP →` | 0 |
| `o02-cutout` | the same car, as shot (left) and cut out on Carbon (right), split by a bone wipe line | 1: live mark at the wipe head (cutout running) |
| `o03-studio` | the car in `05 Graphite cyc · 5600K` with the light protractor; title block `NEXT · 0001 \| START →` | 2: light ray + value (D16 Light) |
| `t01-transition` | keyframe: plate shrinks to the Studio plate, car fades, masthead `STUDIO LEDGER` fades in, index relabels | 0 |
| `t02-landing` | empty Studio per ST-01 (04 §8): `00 entries`, `NO ENTRIES · PLATE 00`, outline `0001`, the one line, `NEXT · 0001 \| NEW ENTRY +`, 02/03 disabled | 0 |

### Shared rules

- Same grid as every Ledger screen: plate 0–560, rail 560–584, headline 600–680, **title block 692–748**, index 764–844. The title block and the index never move between intro and Studio, so the hand-off is one object changing its words, not a new page.
- **Progress = the bottom index.** Three cells named after the loop, in the approved index style (bone top bar on the current step, outline numerals for steps ahead). On Start they become `01 Studio · 02 Edit · 03 Scenes`.
- Skip: top right on 01–02, 44 pt target, goes straight to T-01. 03 has Start instead. Swipe left/right also moves between frames. No auto-advance timer. Android back on 01 leaves the app; on 02–03 it goes back a frame.
- Copy: Barlow Condensed 700 headline, two lines (bone / Alloy), max 4 words a line. Mono rail and title-block text at 11/10 pt (V-7).
- No account, no permission prompt, no notifications ask, no ratings ask.

### Motion (all ease-out, platform curves)

| Move | Duration | Notes |
|---|---|---|
| Splash → ident | 0 ms (same frame) | Flutter's first frame matches the native splash exactly |
| Ident: corners open from the mark to the plate, photo fades up | 900 ms | first launch only; returning launches cut to Studio |
| Frame → frame | 420 ms horizontal push; photo moves at 0.6× (parallax); index top bar slides to the next cell | follows the finger when swiped |
| 02 wipe | 1 200 ms once on arrival, left → right, settles at 52 %; the live mark rides the wipe head | |
| 03 ray | 800 ms, ray rises 0° → 34° while the value counts up; one tick haptic on landing | |
| T-01 | 520 ms: plate shrinks to y 184–424, car fades, masthead in, title-block words cross-fade, index relabels | |
| Reduced motion | 200 ms crossfades; wipe at 52 % and ray at 34° from the start | ST-28 |

## Open

- The welcome photo is a generated stand-in; it must be brand-checked or replaced before anything is shared outside the team.
- The splash mark is not an app icon; the icon is not designed yet.
- Hi-fi of S-01 ST-01 is roadmap step 4; `t02-landing` is a preview of that state from the 04 §8 spec, not its final design.
