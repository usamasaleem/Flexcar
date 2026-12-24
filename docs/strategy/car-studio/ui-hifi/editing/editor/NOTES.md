# Editor states (S-06) · Phase 01 hi-fi notes

These seven screens are built from a copy of `../../ledger-evo/final/editor.html`. Its CSS is kept as is, and a `<style id="editing">` block adds the changes on top. All seven use the same geometry: status bar 0–44, header 44–88, rail 88–112, plate 112–376, list header 376–400, rows from 400 (56 pt, active row 112 pt), title block pinned at y 692–748, index from 764. The number column is 52 pt, text starts at x 68, and the amount column runs from x 290 to 374. Rendered at 390×844 @2x.

## Per screen

**e01-ready** shows the state right after the cutout, with the automatic defaults applied (52 / 34° / 12, scene 05 Graphite cyc). Nothing is pending, so the title block is in its no-change state: Graphite border, Alloy ticks, the one-line reason `NO CHANGES TO APPLY`, and the action cell filled with Graphite and Alloy text. The two-cell shape stays recognisable, but there is no bone fill and no orange. Undo is disabled (Alloy) because there is no revision before the defaults. The rail shows `0042 ··· TAP CUTOUT TO CHECK | CUTOUT ›`, and the hint is shown once.
*No row is active.* The defaults are the result, so we don't invite tuning. Opening Shadow by default would also put a ruler and a `was` marker on a screen with nothing to compare. The title block stays at y 692 rather than moving up to 12 pt under row 04. This leaves a 68 pt empty band, which is exactly where a ruler opens, so tapping a row never moves the title block or the index.
*Interaction:* tap `CUTOUT` to open S-05. Tap a row 02–04 to open its ruler. Tap row 01 to open the library.

**e02-shadow** is the approved state with V-1, V-4, V-6 and V-7 applied. Shadow · Softness is active and being dragged from 52 to 64. The thumb square grows from 6 to 8 pt to show the drag; the hollow `was` marker sits at 52. The title block shows `Δ SOFTNESS 52 → 64` with the orange datum, and Undo is enabled (it would discard the pending change). The soft shadow layer follows the value: 52 is a 6 px blur over a 300 pt spread, and 64 is a 19 px blur over 378 pt, which is the approved look.
*Interaction:* drag the ruler for a relative change, tap either side for ±1, double-tap 64 to go back to was.

**e03-light** has Light · Key azimuth active, changed from 34° to 48°. The ruler runs from 0 (side) to 90 (front). The plate angle annotation draws the 48° ray and hatched wedge, the was 34° as a dashed Alloy ray, and the label `WAS 34°`. The light change shows on the plate in two places only: the contact shadow moves away from the key in proportion to the change, and a very faint floor fall-off follows the azimuth. Both are present at every value, not only after the edit. There is no relight wording. Row 02 collapses to `SOFTNESS · WAS 52`. The title block shows `Δ AZIMUTH 34 → 48 · +1`.
*Ruler range rationale:* the light is a 2D adjustment over a fixed photo, so it can only plausibly move across the side the photo is lit from. 0–90 also gives about 3.4 pt per degree on the 306 pt ruler, which matches the about 3 pt per unit drag rate and the 0–100 ruler grammar. A 0–360 range would be 0.85 pt per degree and would imply relighting from behind the car.

**e04-reflection** has Reflection · Floor active, changed from 12 to 24. A mirrored copy of the cutout sits under the floor line, fades with distance, and its opacity is value / 100. *Round 2 correction:* the measured change from e03 to e04 is too small to read; see Round 2 item 1. The ruler runs from `0 · NONE` to `MIRROR · 100`. The title block shows `Δ REFLECTION 12 → 24 · +2`.

**e05-compare** shows press-and-hold (150 ms, < 6 pt movement). The plate shows `hero-front34.png` cropped to the plate, with the car scaled to roughly the cutout's footprint. The caption `ORIGINAL · AS SHOT` sits on a Void label because the photo's concrete floor is too light for bone text. The angle annotation, the floor and axis guides are hidden while held, because they measure the edit, not the photo. Everything else is identical to e04, including the pending datum. No hold indicator was added: the caption and the photo change already say it, and a press timer would measure only the 150 ms threshold, which has passed by then.

**e06-applied** is the 1.2 s state after tapping APPLY with 3 pending. There is no orange. The left cell shows `APPLIED · 3 CHANGES` in bone, and the action cell goes to its disabled look because nothing is left to apply. After 1.2 s the block falls back to e01's no-change state. `was` now equals the current value, so the ruler marker is filled (ST-12 "at was") and the `· WAS n` suffixes on the sub-lines are gone. Undo is enabled (it would undo this revision).

**e07-undone** shows the state after Undo. Values are back at the previous revision (52 / 34° / 12), and the plate matches e01. The title block shows `UNDONE · 3 CHANGES | RESTORE`. A 1 pt bone rule over a Graphite track (inset 8 pt in the left cell) shows the time left in the 6 s restore window, drawn here at 70 %, about 4.2 s. Undo is disabled because the defaults revision is the first one. Restore is the only way forward, and there is no redo.

## Changes vs the approved editor

- **V-1**: Undo glyph in a 44 pt box, 4 pt left of `Export`, with a 1.5 pt square-cap stroke. It is bone when enabled and Alloy when disabled, never orange.
- **V-4**: `CAM F34 · EDGES 98%` is replaced by a `CUTOUT ›` cell (0.5 pt Graphite left rule, bone 500, ending at x 374). The tap target is 44 pt and reaches 20 pt into the plate's top margin; this isn't drawn. `EDGES` is dropped because no real score exists (E-04). The one-time hint `TAP CUTOUT TO CHECK` is in Alloy and appears in e01 only.
- **V-6**: the caption is `05 GRAPHITE CYC · 5600K` and `PLATE 07` is gone. The row 01 sub-line is `GRAPHITE CYC`.
- **V-7**: row sub-lines and the rail go from 9 to 11 pt (sub-line line height 14 pt, still inside 56 pt rows). The rail fits with the longest content (the e01 hint), with a dashed leader still showing. `0042 · CUTOUT · EDGES 98%` is shorter, so it also fits.
- Header name is `‹ 0042 · PHOTO 14:02` (D15 default name).
- **State additions (from §5 and §8, not new features):**
  - The no-change, applied and undone title-block variants.
  - The filled `was` marker for "at was".
  - The 8 pt thumb while dragging.
  - The plate angle `was` ray.
  - The restore-window timer rule.
  - The original-photo plate.
- **Row copy grammar:** a collapsed row shows its name in the title and the parameter in the sub-line, adding `· WAS n` when that row is pending. An active row shows `Name · Parameter` and `WAS n · DRAG THE RULER`, which is the approved pattern.
- **Title block:** it is pinned at y 692 in every state. Change-cell tracking goes from .12em to .08em on all states. This is needed because `Δ REFLECTION 12 → 24 · +2` (25 characters) overflowed the 207 pt cell at .12em.
- **Plate rendering:** the soft shadow layer's blur, spread and opacity, the reflection opacity and the floor fall-off are now driven by the values. At 64 the shadow matches the approved look.

**Rejected:**
- A hold or press indicator ring on e05.
- Showing the 44 pt hit area visually.
- A seconds count next to the restore rule (the rule alone measures it).
- Opening the Shadow row by default in e01.
- A 0–360 azimuth ruler.
- Any history, redo, colour, extra row or relight wording.

## Open issues

1. **Softness is hard to see.** The 52 → 64 difference reads as a tighter dark band versus a wider haze, but it is subtle. That is because the cutout already contains dark under-body pixels and the floor is dark. The real renderer needs to make softness obvious at a glance, or the ruler will feel disconnected from the photo.
2. **Copy budget.** At .08em the title-block change cell holds about 25 characters. Longer parameter names would overflow, so either cap the delta copy or confirm .08em as the token.
3. **Sizes still at 9 pt.** The plate caption, list header and ruler end labels are still 9 pt (8.5 pt for the ruler ends), because V-7 covers only sub-lines and the rail. Should they also go to 11 pt for consistency?
4. **Light on the plate.** The floor fall-off gradient breaks the "no gradients except the shadow" rule, as the brief allows. It is very faint, and it should be kept only if the engine actually renders a key fall-off (E-07).
5. **e05 is very bright.** The original photo is far brighter than the rest of the UI, and the corner ticks disappear on the white wall. That may be correct for "as shot", but consider a 0.5 pt Void halo on the ticks.
6. **Applied action cell.** In e06 the action cell is disabled for 1.2 s. If Apply renders slowly (E-06), a Saving state is needed before it (ST-11). It isn't drawn here.
7. **The mirrored reflection is a flat flip of a ¾ view,** so the geometry is only approximate. It's fine for a mock, but it isn't what a real reflection pass would produce.

---

## Round 2 changes (critic score 73.6, fixes from ../CRITIQUE.md "Round 1")

1. **Plate follows the values.** The renders were sampled pixel by pixel in Chrome canvas, as mean / max absolute difference out of 255 across the full plate width:

   | Pair | Floor band y 305–325 | Whole floor y 308–376 | Verdict |
   |---|---|---|---|
   | e01 vs e02 (shadow 52 → 64) | 5.0 / 36 | **7.4** / 36 | readable, just under the 8/255 target |
   | e02 vs e03 (light 34 → 48) | 1.6 / 5 | 1.2 / 5 | **does not read** |
   | e03 vs e04 (reflection 12 → 24) | 0.1 / 17 | 0.5 / 17 | **does not read** |
   | e01 vs e07 | 0 | 0 | correct (identical) |

   - **Shadow.** At 52 the soft layer is tight: 6 px blur, 0.94 opacity, 300 × 24 pt. At 64 it is 24 px blur, 0.55 opacity and 390 × 60 pt, reaching onto the visible floor.
   - **Light.** The soft layer moves (value − 45) × 0.6 pt and skews (value − 45) × 0.5°, so it sits at −6.6 pt at 34° and +1.8 pt at 48°. The floor fall-off centre is 10 + value × 1.2 %, at 0.16 alpha.
   - **Reflection.** Opacity is value / 100, the fade runs over 48 pt, the reflection is drawn above the contact shadow with a screen blend, and it is visible on close inspection.
   - **Honest finding: light and reflection can't read with this asset.** `cutout-front34.png` is not transparent: it has a baked near-black background, with average alpha about 245 in every row. Within 48 pt of the mirror axis the reflection therefore holds only tyres and dark background. Doubling the fade to 96 pt gave only 1.6 / 22. A 14° azimuth change on a 2D composite mostly changes the car's own shading, and we can't change that without relighting (E-07). I didn't fake either change with an effect that has no physical meaning. The plate needs a true alpha cutout and a real reflection or shadow pass before these annotations can be shown to match the photo.
2. **One inactive action-cell token.** It has a Carbon #0E0F11 fill, a 0.5 pt Graphite rule on the left, Alloy Barlow 700 text and no arrow. In this state the block border is Graphite and the ticks are Alloy. The bone border and ticks appear only when there is a live action (Pending, Undone). e01: `NO CHANGES TO APPLY | APPLY`. e06: `APPLIED · 3 CHANGES` in bone, then `APPLIED` in Alloy.
3. **e07.** The action reads `RESTORE →`.
4. **Change-cell padding.** The cell tracking is back to the approved .12em (the round-1 .08em is reverted). e04 and e05 use `Δ REFLECT 12 → 24 · +2`, which leaves about 15 pt on the left and 14 pt on the right, measured on the render.
5. **Type sizes.** The plate caption and the ruler end labels are now 11 pt, and the list header is 10 pt. All of them fit: the longest is `MIRROR · 100`, right-aligned at 374.
6. **e05.**
   - **Corner ticks:** they have a 1 pt #050506 outline.
   - **Photo scale:** the original photo is now 359 pt wide at (15, −109), so the car matches the cutout car's size and position. I checked this with a 50 % overlay and saw no visible doubling, so it is within 2 %.
   - **Margins:** at this scale the photo doesn't cover the plate. Carbon margins of 15 pt show at the sides and 14 pt at the bottom, and the photo bleeds off the top. This is accepted: an honest crop, and the ticks now sit on Carbon.
7. **At-was sub-line.** In e06, an active row whose value equals was drops the redundant `WAS n` and reads `DRAG THE RULER`. The same rule applies to e07. I read "normal collapsed sub-line" this way because using `FLOOR` under the title `Reflection · Floor` would repeat itself.

**Orange count:** one in e02–e05, none in e01, e06 and e07.

## D16 · Orange = what has changed or is live (2026-12-16)

This section replaces the "Orange count" line above. There are at most 3 marks per screen, and every mark is about the same change. A ruler segment and its thumb are joined into one shape, so they count as one ruler mark. The plate ray and its value are counted the same way. The pre-D16 versions are in `../_r2-one-orange/editor/`. The patch is `../orange/_apply_d16.py`, which reads those backups, so it can be run again.

| Screen | Marks | What |
|---|---|---|
| e01 | 0 | Nothing has changed. |
| e02 | 2 | Datum · ruler mark (orange 2 pt segment from was 52 to 64, plus the needle and the 8 pt drag thumb). There is no row 02 mark: row 02 is already the open, bone-numbered row with its ruler, so the mark would add no information. Leaving it out also keeps e02 consistent with e03–e05. |
| e03 | 3 | Datum · ruler mark 34→48 · plate ray + `48°` (1.5 pt). The `was 34°` ray stays Alloy and dashed. There are no row marks, because two rows are pending. |
| e04 | 2 | Datum · ruler mark 12→24. No row marks (three rows pending). |
| e05 | 2 | Same as e04. The plate shows the original photo, so it has no ray. |
| e06 | 0 | Applied, so nothing is pending. |
| e07 | 1 | The time-left rule of the 6 s restore window (2 pt). RESTORE stays bone. |

Orange covers at most 0.15% of pixels (e03). Non-red check: `../orange/e03-light-grey-check.png` uses a greyscale car. The orange ray and `48°` read more clearly there than on the red stand-in.
