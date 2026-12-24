# Phase 01 · Core editing · independent critique

## Round 1 (2026-12-15)

Scope: 13 renders (`_baseline-editor`, `_baseline-library`, `editor/e01–e07`, `flow/p01–p06`), read against BRIEF.md, 04-UX-ARCHITECTURE §3/§5/§7/§8/§10, ledger-evo/final/SPEC.md and both NOTES.md. I sampled pixels from the PNGs (Pillow) to check plate changes and colours instead of judging by eye. No design files were edited.

### Measured evidence

| Check | Result |
|---|---|
| Plate change, shadow 52 → 64 (e01 vs e02, floor band y 305–325 pt) | mean Δ ≈ 4/255, max 30/255. **Subtle**, only visible side by side. |
| Plate change, light 34° → 48° (e02 vs e03, floor) | mean Δ 0.4/255, max 6/255. **Invisible.** Only the annotation changes. |
| Plate change, reflection 12 → 24 (e03 vs e04, floor) | mean Δ < 1/255, max 11/255. **Invisible.** NOTES says "clearly visible", but it isn't. |
| e07 plate vs e01 | identical (Δ 0). Correct. |
| Ruler marker positions (64, 52, 48/90, 24) | all within 1 px of the value's position on the 68–374 pt ruler. Correct. |
| Angle annotation (34°, 48°) | the drawn rays measure ≈ 33° and ≈ 47°. Correct. |
| Undo glyph | e01, e07, p03 Alloy (139,143,150); e02, e06, p06 bone (230,231,233). Matches §5/ST-21. |
| Orange count | 0 or 1 on every screen (one each in e02–e05 and p05). Pass. |
| Inert action cell | **three variants**: Graphite fill + Alloy text (e01, e06); Carbon fill + Alloy text (p01, p02); Carbon fill + bone text + bone border and divider (p06). |
| Rail `CUTOUT` cell left rule | x ≈ 298 pt with `›` (e01–e07); x ≈ 312 pt with no `›` (p06); x ≈ 240 pt for `CUTOUT · CHECK` (p04). |

### Scores

| Criterion | Weight | Score | Evidence |
|---|---|---|---|
| Ledger visual fidelity | 25% | **80** | The grid, rows, amount column, title-block position, index and plate ticks match the baseline on all S-06 screens, and V-1/V-4/V-6/V-7 are applied cleanly (e02 vs `_baseline-editor`). Points lost: p04 shows spec IDs (`S-05`, `E-05`) in the UI; the p04 mask trace is a ~6 px soft grey halo, which reads as a glow; the p01/p02 step strip is a new component that duplicates the rail; the p03 action band starts its text at x 16, not x 68. |
| Editing usability | 25% | **66** | The rulers, `was` marker, large readout and delta copy are excellent, and the marker positions are true. But the plate, the thing being edited, does not visibly respond to light (Δ max 6/255) or reflection (Δ max 11/255), and shadow only barely does. The core feedback loop rests on numbers and annotation. Other losses: the e01 68 pt dead band; p06 opens row 02 unasked; e05 car-scale jump. |
| Visual craftsmanship | 20% | **73** | e02–e04 are calm and well spaced. Points lost: in p03, `COULDN'T CUT OUT THE CAR` runs to both edges of the 207 pt cell; in e04, the Δ glyph sits about 6 pt from the cell border; the p04 crop is soft and haloed; e05/p01–p03 lose their corner ticks on the white wall; 9 / 8.5 pt Alloy leftovers (caption, list header, ruler ends) look weak next to the new 11 pt sub-lines. |
| Interaction efficiency | 20% | **80** | The 5-tap path stays intact; one Undo plus a 6 s restore; hold-to-compare; in p03 all three recovery actions sit in the thumb zone; row 01 stays live during processing. Points lost: the step strip is redundant with `STEP 2/4`; auto-opening row 02 in p06 adds a collapse step; `RESTORE` in e07 has no arrow, so it reads less like an action than every other action cell. |
| Consistency | 10% | **60** | The two Applied states differ (e06 vs p06); there are three inert action-cell fills; the rail cell differs (p06); collapsed-row title grammar differs (`Shadow · Softness` in p01–p03 vs `Shadow` in e01); the title-block border and tick colours vary by state with no rule; the timer runs backwards (p01 00:12 normal, p02 00:09 "slow"). |
| **Weighted total** | | **73.6** | 20.0 + 16.5 + 14.6 + 16.0 + 6.0 |

### Top 10 defects (ranked by impact)

1. **The plate doesn't show light or reflection changes (e03, e04, e06, p06).** Light 34 → 48 changes at most 6/255 on the plate, and reflection 12 → 24 at most 11/255. The ruler and annotation report a change the photo doesn't show, which breaks the brief's "annotations must measure something real".
   *Fix:* make each value change visible on its own. **Reflection:** opacity = value × 1.0 (12 → 0.12, 24 → 0.24) over the full wheel-to-sill mirror, fading out over 48 pt rather than 16 pt. **Light:** offset the contact shadow's soft layer by (value − 45) × 0.6 pt horizontally, so 34 → 48 moves it about 8 pt, and skew the shadow core with it. **Shadow:** at 64, use a soft-layer blur of 24 px and opacity 0.55 (vs 6 px and 0.75 at 52). Re-render, and target a mean Δ ≥ 8/255 in the floor band for each pair. If the engine can't do this (E-07), drop the light ray annotation rather than draw a change that doesn't happen.

2. **Spec text and internal IDs in the UI (p04).** The sheet title `S-05 · CUTOUT REVIEW · 0042` and the annotation `ONLY IF THE ENGINE REPORTS IT · E-05` would ship to users.
   *Fix:* make the title `CUTOUT REVIEW` at x 16, with the right label `0042` kept. Delete the dashed box and its label. Show the note as a plain row: a 5 pt bone square at x 16, then `CHECK THE EDGES` in mono 11 pt bone at x 68, 40 pt tall. Keep the detector condition in NOTES only.

3. **Three inert action-cell styles and two Applied styles (e01, e06, p01, p02, p06).** e01 and e06 fill the action cell with Graphite #2A2C30; p01 and p02 use Carbon #0E0F11; p06 uses Carbon with bone `APPLIED`, a bone border and a bone divider, which looks like an outlined live button.
   *Fix:* use one inert token, Carbon fill, 0.5 pt Graphite border, Alloy Barlow 700 text, no arrow, Alloy ticks, for No change, Disabled and Applied alike. Applied copy: left cell bone `APPLIED · 3 CHANGES` (e06) and `SCENE USED · 3200K` (p06); right cell Alloy `APPLIED`. The bone border and ticks belong only to states with a live action (Pending, Undone, Failed).

4. **The timer contradicts itself (p01 vs p02).** p01 shows `00:12` in the normal state; p02 shows `00:09` as the "> 8 s slow" state.
   *Fix:* set p01 to `00:05` and p02 to `00:12`. The threshold stays 8 s [P].

5. **Unapproved step strip (p01, p02).** The four-cell strip repeats the rail's `STEP 2/4 · CUTOUT` and puts placeholder step names (`Prepare · Scene · Shadow`) in the UI. It is not on the V-list, and §8 ST-07 says "step text + elapsed time" only.
   *Fix:* cut it. Leave the band at 624–680 empty, which is the same dead band e01 uses for an opened ruler, so the layout matches the ready state.

6. **Inconsistent rail `CUTOUT` cell (p06, p04).** In p06 it reads `CUTOUT` with no `›`, and its left rule is at x ≈ 312 pt instead of ≈ 298.
   *Fix:* use the e02 cell exactly: `CUTOUT ›`, bone 500, 11 pt, 0.5 pt Graphite left rule, right edge x 374. In p04, keep `CUTOUT · CHECK` but put the `›` on it too: `CUTOUT · CHECK ›`.

7. **A row opens unasked after Use Scene (p06).** Row 02 Shadow is open with its ruler at was 52, although nothing was tapped. This contradicts e01's reasoning ("no row active by default") and §7 (a row becomes active on tap).
   *Fix:* render p06 with all four rows collapsed, matching e01's layout, with the band at 624–680 empty. Row 04 reads `Reflection` / `FLOOR`, `18%`.

8. **The p03 error cell is cramped and the band breaks alignment.** `COULDN'T CUT OUT THE CAR` fills the 207 pt cell to within about 5 pt of both edges at .08em, and the action band text starts at x 16, off the x 68 text column.
   *Fix:* keep the approved ST-09 copy but wrap it: left cell `COULDN'T CUT OUT` / `THE CAR` (bone, 11 pt, 2 lines, at least 12 pt inner padding). Move the known cause to the rail as `CUTOUT · NO CONNECTION · 00:31`, which replaces `STOPPED`, a word that suggests the user cancelled. In the two-cell band, indent the text 12 pt inside each cell (x 28 and x 207), or make them two 56 pt rows with the text at x 68, matching p04's `01 Try again` / `02 Choose another photo` pattern. The second option is preferred, because S-05 and ST-09 then offer the same actions in the same form.

9. **The p04 mask trace reads as a glow, and the crop is soft.** The tyre edge has a roughly 6 px blurred grey halo, not the "1 px Alloy line" in the notes. The 4× raster is visibly blurry.
   *Fix:* draw the trace as a 1 pt Alloy #8B8F96 stroke with no blur and no spread. Render the crop at 2.5× from the highest-resolution source until a full-resolution mask exists, and show `2.5×`.

10. **Small leftovers at 9 / 8.5 pt, and disappearing ticks (all S-06 and library screens; e05, p01–p03).** The plate caption, list header (`NO ENTRY AMOUNT`) and ruler end labels (`0 · HARD`, 8.5 pt Alloy) now sit beside 11 pt sub-lines and read as a lower, faint tier. On the photo as shot, the top-left and bottom-left plate ticks vanish on the white wall.
   *Fix:* raise the plate caption and ruler end labels to 11 pt, and the list header to 10 pt (Alloy, .12em). Check that `MIRROR · 100` still fits at the right of the ruler. On as-shot plates, give the 4 pt ticks a 1 pt Void #000 outline. This makes them visible on any image without new colour.

**Also noted, lower impact:**
- e07 `RESTORE` lacks the → arrow that every other live action cell has; add it.
- p01–p03 collapsed rows use `Shadow · Softness` as the title, while e01 uses `Shadow` / `SOFTNESS`. Use the e01 grammar with the sub-line `SOFTNESS · AFTER CUTOUT`.
- e04/e05: the Δ glyph in the change cell sits about 6 pt from the border. Set a 12 pt minimum inner padding in the change cell and cap the delta copy at 23 characters. Don't abbreviate parameter names; if a longer name doesn't fit, drop the `· +n` count rather than the name.
- e06: the active row shows `WAS 24` while the value is 24. When at was, show `DRAG THE RULER` only, since the filled marker already says "at was".
- e05: the as-shot photo is about 9 % larger than the cutout. Map it to the cutout's coordinates so hold-to-compare doesn't jump.
- e01 68 pt dead band: acceptable as the ruler reserve, but it reads as unfinished. Keep it, and say so in the hand-off, so it isn't "fixed" later by moving the title block.

### Checks requested

- **One-orange rule:** pass on all 13. No orange on errors, selection, the ruler, Undo or Applied.
- **Disabled vs enabled affordances:** Undo passes (Alloy vs bone, correct per state). The title block fails (defect 3). p03 Export is disabled in Alloy, which is a defensible reading of ST-09 (Keep original → then Export). Keep it, but note it in NOTES as a decision.
- **editor/ vs flow/ consistency:** the header is consistent. The rail cell (defect 6), the Applied state (defect 3) and row titles are inconsistent. Caption style is consistent: 9 pt bone on the scene, plus a Void tag on as-shot.
- **Annotations measure something real:** the rulers, angle rays and `WAS` values are all true to their values. The plate does not reflect light or reflection (defect 1).
- **Plate reflects values:** shadow is weak (max Δ 30/255); light and reflection fail.
- **Internal IDs or spec notes visible:** p04 (defect 2); p01/p02 placeholder step names (defect 5).
- **Contradictions with 04-UX-ARCHITECTURE:** Undo enablement after undo is correct (e07 disabled, because defaults is the first revision). Export after failure is disabled, which is acceptable. p06's auto-opened row contradicts §7. The p01/p02 timer contradicts ST-08. The step strip exceeds ST-07.
- **Unapproved additions to cut:** the step strip, and the dashed "engine reports" box. Keep the Void caption tag, the mask trace (once fixed to 1 pt), the locator, `IN USE`, the outline numerals for disabled amounts and the restore timer rule: each measures or explains something real. Submit them for approval as listed in flow/NOTES.

### Preserve

1. **The ruler grammar from e02–e04:** a hollow `was` marker, an 8 pt drag thumb, and a large 60 pt readout with `WAS n · DRAG THE RULER`. The markers sit exactly on their values, and the pattern is the clearest part of the set.
2. **The title block as the one status/commit slot, pinned at y 692:** one orange datum only for pending (e02–e05, p05), `UNDONE · 3 CHANGES | RESTORE` with the 1 pt time-left rule (e07), and `TRY AGAIN →` as the main recovery action (p03).
3. **Honest processing and compare:** step text and elapsed time with no fake bar (p01), plain error copy with a known cause only (p03), hold-to-compare with the `ORIGINAL · AS SHOT` Void tag and the measurement guides hidden (e05), and Undo disabled in Alloy, never orange (e01, e07).

## Round 2 (2026-12-16)

Re-viewed all 13 Round 2 renders and read the "Round 2" sections of both NOTES.md files. I accept the designers' measurement that the light change (1.2/255) and the reflection change (0.5/255) on the plate can't be read. Their reason holds: the stand-in cutout has a baked black background. Not faking the change was the right call, but the gap still counts against usability, because the mock still doesn't show that the photo responds.

**Fixed and verified on the renders:**
- No internal IDs or spec text in p04. The edge trace is a crisp 1 pt line, and the crop is now 2.5×.
- One inactive action-cell token: Carbon fill, Alloy text, Graphite border, Alloy ticks (e01, e06, p01, p02, p06).
- Timers now read 00:05 (p01) and 00:12 (p02).
- The step strip is gone.
- The rail cell reads `CUTOUT ›` in p06 and `CUTOUT · CHECK ›` in p04.
- p06 opens with all rows collapsed.
- `RESTORE →` has its arrow.
- The p03 error text is wrapped and padded.
- Corner ticks are outlined and visible on the white wall.
- Caption and ruler-end labels are 11 pt; the list header is 10 pt.
- e05 matches the car's scale.
- The at-was sub-line drops the redundant `WAS n` (e06).

| Criterion | Weight | R1 | R2 | Evidence |
|---|---|---|---|---|
| Ledger visual fidelity | 25% | 80 | **87** | IDs, the glow and the step strip are gone, and there is one inactive token. Points lost: in p03 the plate shrinks to 208 pt, off the editor's 264 pt grid; e05 is now a letterboxed photo inside Carbon margins. |
| Editing usability | 25% | 66 | **70** | Shadow now reads (7.4/255). Light and reflection still don't show on the plate, so two of the three rulers move only numbers and an annotation. e06 shows `APPLIED · 3 CHANGES \| APPLIED`, saying it twice. |
| Visual craftsmanship | 20% | 73 | **82** | Padding, ticks, label sizes and the p04 trace are all clean. In p03 the `ORIGINAL · AS SHOT` tag sits on the front bumper, and the photo's car is cropped tight at 208 pt. |
| Interaction efficiency | 20% | 80 | **84** | The redundant strip and the auto-opened row are gone, and the three recovery actions sit in the thumb zone. |
| Consistency | 10% | 60 | **80** | The inactive token, rail cell and timers now agree. Remaining drift: the p03 plate height; `KEY AZIMUTH` (e01, e06, p06) vs `AZIMUTH` (p01, p03); the recovery rows are numbered in p04 but not in p03; `REFLECT` (title block) vs `Reflection` (row). |
| **Weighted total** | | **73.6** | **80.5** | 21.75 + 17.5 + 16.4 + 16.8 + 8.0 |

### Remaining top 5

1. **The plate still doesn't show light or reflection (e03, e04, e06).**
   *Fix:* make a true-alpha stand-in, using `hero-front34.png` with its background removed to a transparent PNG, and re-render with the existing value-driven reflection and shadow code. Target ≥ 8/255 mean Δ on the floor for each pair.
   Until then, label the e03 and e04 plates in NOTES as "renderer-dependent (E-07)". Don't add new visual effects to cover the gap.
2. **The p03 plate drops to 208 pt (p01 is 264), so the screen jumps when the cutout fails.** It also crops the car and puts the caption on the bumper.
   *Fix:* keep the plate at 264 pt (y 112–376). Put `Choose another photo` and `Keep original` back in a two-cell band at y 624–680: 56 pt tall, a 0.5 pt Graphite divider at x 195, text inset 12 pt (x 28 and x 207), and Inter Tight 15 pt bone titles with 11 pt Alloy sub-lines. The six-row form doesn't fit the 264 pt plate.
3. **e06 and p06 say "Applied" twice, or show a dead label.** e06 reads `APPLIED · 3 CHANGES | APPLIED`.
   *Fix:* the right cell shows the e01 inactive label `APPLY` (Alloy, no arrow), so the action cell always names its action. The left cell carries the confirmation: `APPLIED · 3 CHANGES` and `SCENE USED · 3200K`.
4. **The title block abbreviates the parameter (e04, e05).** `Δ REFLECT 12 → 24 · +2` doesn't match the row name `Reflection`.
   *Fix:* drop the count, not the name: `Δ REFLECTION 12 → 24`, which is 20 characters at .12em with 12 pt padding. Show `· +n` only when it fits within 23 characters.
5. **Sub-line and row grammar drift (p01, p03, p04 vs e01, e06, p06).**
   *Fix:*
   - Use `AZIMUTH` as the Light sub-line everywhere, including e01, e06 and p06, so `AZIMUTH · AFTER CUTOUT` and `AZIMUTH · NO CUTOUT` fit the 222 pt column.
   - Number the recovery actions the same way on both screens. Number them in neither: p04's `01 Try again` / `02 Choose another photo` drop to unnumbered rows. The number column is reserved for parameters and scenes.

### Preserve (unchanged from Round 1)
The ruler, `was` marker and readout pattern; the title block as the single status and commit slot with one orange datum; honest processing and error copy.
