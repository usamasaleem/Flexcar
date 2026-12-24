# Ledger Refined Final: independent critique

I am an independent critic and did not design these screens. I read SPEC.md and the three *-CHANGES.md files, and viewed `_baseline/{home,editor,library}.png` and the final `{home,editor,library}.png`. Coordinates are given in pt (PNG px ÷ 2, 390 × 844).

Rubric: fidelity to Refined (the direction plus SPEC.md) 25 · typography & composition 25 · mobile usability 20 · craft 20 · premium automotive 10. The target is 95. I have not inflated the scores.

## Scores

| Set | Fidelity /25 | Type & comp /25 | Mobile /20 | Craft /20 | Premium /10 | **Total** |
|---|---|---|---|---|---|---|
| Baseline (Refined) | 19 | 19 | 15 | 14 | 7 | **74** |
| Final | 22 | 20 | 17 | 16 | 8 | **83** |

By screen (final): Studio 84 · Editor 82 · Library 81. None is close to 95.

### Baseline: 74
- **Fidelity 19.** This is the Refined direction itself, but it misses its own spec. It still has "REV 02 · SHEET 1/1" on Studio and Editor. Library has no commit action. Library has orange on the row name *and* would need a second orange for any action. It uses L-crop brackets, not tick squares.
- **Type & comp 19.** The Editor has a dead band between row 04 and the title block (y≈658–690). The ghost 63/65 numerals add two extra large numerals. Studio rows are 60 pt, which is off rhythm.
- **Mobile 15.** On Library you cannot commit a scene. Targets are otherwise fine (rows ≥ 56, index 58).
- **Craft 14.** It mixes 1 px and 0.5 px rules, and the vertical stops are off the grid. The Studio plate uses a 55% grey wash with a dashed floor edge. The Concrete bay swatch (#8B8F96) is the brightest object in the Library list.
- **Premium 7.** The red car photographs well. The plates feel like placeholders.

### Final: 83
- **Fidelity 22 (+3).** Most of the spec is done: REV removed everywhere, 0.5 px rules, a full-width two-cell title block on all three screens, one orange at most per screen (Studio 0, Editor 1, Library 1), the Amount column with its x=300 rule, "was 52" inline, the ruler restored, all six Library rows above the index, and Concrete bay tamed. Deductions: the Editor still uses **L-crop brackets** (y≈122–134 and 344–356) while Studio and Library use tick squares. The number column is 52 pt on Studio, a mono 32 pt on Editor and outline 32 pt on Library (the spec says 32 everywhere). The index starts at y=762, which is **not a multiple of 4**.
- **Type & comp 20 (+1).** Gains: the Amount column gives the Editor a real ledger structure, Studio's 56 pt rows and 68 pt "0042" hero read clearly, and the right edge at x=374 holds on all three screens. Losses: (a) Rows use **three number treatments** (Barlow italic solid, Martian Mono, Barlow outline) and **three row-title treatments** (Inter mixed case on Studio and Editor, Barlow Condensed caps on Library), with entry text starting at x=138, 48 and 64. (b) The Editor's active "64%" is now the same size as "5600K" (≈46 pt), so the active row is marked only by text colour and the ruler. (c) The outline "64" behind the car reads as stray curves (visible at x≈180–375, y≈125–300) rather than a numeral. (d) Studio dates are now Barlow 800 italic caps ("DEC 14"). They look like a second set of entry numbers and give the row two loud ends, which the change log said it wanted to avoid.
- **Mobile 17 (+2).** Library now has USE SCENE, and every row is ≥ 56 pt. The ruler has labelled ends ("0 · HARD / SOFT · 100") and a "was" marker. Deductions: Library swatches 03–06 now look almost identical (see Regressions), which makes them harder to choose between. The 9 pt Alloy mono labels are at the limit of legibility. The Editor ruler band is only ≈27 pt tall, so the whole row must be the drag target, and that is not specified.
- **Craft 16 (+2).** The 4 pt grid holds inside each screen, the rules are consistent at 0.5 px and the contact shadows are cleaner. Deductions: the title block sits at **688–744 on Editor but 692–748 on Studio and Library**. The gap between rows and block is 16 / 12 / 12 pt, and between block and index 18 / 14 / 14 pt. The selected swatch outline in Library overshoots to x≈375. The Editor cutout still touches the plate edges (x≈14–376). The Library preview caption sits ≈10 pt above the roofline.
- **Premium 8 (+1).** Studio's car on a Graphite floor plane with a tyre contact line now looks like a real studio plate, and the 68 pt "0042" adds confidence. Held back by: the same red sedan in every thumbnail, flat stand-in swatches, a slight cutout fringe on the roof edges and a subtle CSS contact shadow.

## Cross-screen consistency

| Check | Studio | Editor | Library | Verdict |
|---|---|---|---|---|
| Side margins 16 | ✓ | ✓ (ruler starts at 48 by design) | ✓ (selected fill is full-bleed) | OK |
| Header | Masthead (root) | 44 pt back + Export (bone) | 44 pt back + Filter (**Alloy**) | Action colour differs with no state reason |
| Data rail | 160–184, five values | 88–112, CAM/EDGES | 88–112, pending values | Weight matches. There is no content rule (what belongs in a rail?) |
| Row height 56 | ✓ | ✓ (active 112) | ✓ | OK |
| Number column | 52 pt Barlow solid | ≈32 pt Martian Mono | 32 pt Barlow outline | **Fails** |
| Right edge 374 | ✓ | ✓ | ✓ (selected outline 375) | OK, one off-by-one |
| Title block | 692–748 | **688–744** | 692–748 | **Fails** |
| Plate corners | Tick squares | **L brackets** | Tick squares | **Fails** |
| Plate caption | Below the plate, right | Inside, bottom-left | Inside, top-left | Inconsistent |
| Orange ≤ 1 | 0 | 1 (pending datum) | 1 (pending datum) | ✓ |
| Index nav | 762, 58 pt, outline numerals | Same | Same | ✓ identical (but off the 4 pt grid) |

## Regressions vs baseline
1. **Library swatches lost their scene identity.** Mist hall, Graphite cyc, Concrete bay and Salt flat are now four near-identical dark greys (≈#2F–#4A). Salt flat (6500 K, the brightest and most open scene) now reads as dark as Graphite cyc. The spec asked to tame Concrete bay only.
2. **The title block lost its cross-screen lock.** All three baseline blocks sat at the same y. The final Editor block is 4 pt higher than the other two.
3. **A new plate-corner inconsistency.** Studio and Library moved to tick squares and the Editor kept L brackets.
4. **The Editor active row lost its hierarchy.** The baseline's 112 pt "64%" was the screen's signature. The final 46 pt readout is no bigger than inactive amounts. The outline "64" that replaces it does not read as a number.
5. **Studio dates compete with entry numbers.** Inter "Dec 14" became Barlow italic "DEC 14". A date is not an amount, so it should not share the amount style.
6. **Minor:** the Library "SELECTED" mono tag floats mid-row (x≈220–274) and repeats what the bar, fill, filled numeral and outline already show. The Editor rail no longer carries the SC/SH/LT/RF summary that Studio uses, so the rail means different things on different screens.

## Top 5 fixes (small, precise)
1. **Lock the title block and index on all screens.** On Editor, move the title block to 692–748 (make the gap below row 04 20 pt, or move rows down 4 pt so the gap is 12 like the others). Set the index top to 764 on all three (block-to-index gap 16), so every stop is on the 4 pt grid.
2. **Use tick squares on the Editor plate.** Replace the four L-crop brackets with the 4 pt bone tick squares, inset 10 pt as on Studio and Library.
3. **Give the Library swatches a value ladder, all ≤ Alloy.** Salt flat lightest (wall #6E7176 / floor #5C5F64), then Concrete bay (#55585D / #45484D), Mist hall (#4A4D52 band over #35383C), Graphite cyc darkest (#222326 / #18191B). Keep Dusk's blue and Wet asphalt's texture. That gives about 8–10 L* between neighbours.
4. **Restore the Editor's active-row hierarchy and drop the outline 64.** Active readout 60 pt, inactive amounts 36 pt, same right edge and baseline grid. Remove the outline "64" behind the car, because at Graphite low contrast it reads as noise. If it stays, it needs at least 1.5 px #2E3035 and must clear the roofline.
5. **Unify the row grammar.** Choose one number token (recommended: Barlow 800 italic 22 pt; inactive in Alloy outline, active in solid bone) and one text start (x=68) for all three ledgers. Revert Studio dates to Inter 15 Alloy mixed case. Remove the Library "SELECTED" tag.

Smaller follow-ups: make Filter bone (or document it as a disabled state). Fix "Sort: Kelvin ↓" against an ascending list. Add 8 pt between the Library preview caption and the roof. Clip the selected swatch outline to x=374. Pull the Editor cutout in to x 20–370.

## Open concerns before design-system extraction or Flutter
- **Token conflicts are unresolved.** The number column (32 in the spec, 52 or mono in the screens), the row-title style (Inter or Barlow caps), plate caption placement and the rail's content rule each need one decision in DECISIONS.md before extraction. Otherwise the system will encode three variants.
- **Absolute positioning.** The screens are hand-placed at 390 × 844 (`top:206px`, x=300 and x=374 fixed). Nothing has been tested at 375 or 430 wide, with Dynamic Type or with longer locale strings. Flutter needs constraint rules (Amount column min width, a right edge tied to the margin), not fixed coordinates.
- **Four typefaces.** These are Barlow Condensed, Inter Tight, Martian Mono and Instrument Serif. Instrument Serif appears once ("in progress"). Decide whether it earns its bundle weight and licence check.
- **A dormant orange token.** `#FF4F12` is defined in home.html but not rendered. The "orange only when pending" rule needs a state model (what counts as pending, and what happens when two changes are pending).
- **Interaction is unspecified.** This covers ruler drag (hit area, step, snap, haptics, the "was" reset), the selection pattern (bar, fill, numeral and outline, which need consolidating) and the title-block disabled state when nothing is pending.
- **No real states.** There are no empty, loading, error or long-list states, and the scroll behaviour of the title block against the index is undefined.
- **Imagery pipeline.** There is a single stand-in sedan cutout with a slight roof fringe, the contact shadow is a CSS approximation and the swatches are flat colour. Real scene plates and a render-based shadow are needed before the screens can show premium automotive quality. The stand-in car appears to be a real production model, so per AGENTS.md keep these renders internal unless the car is checked for brand marks.
- **Contrast.** 9 pt Alloy mono on black passes AA for size but is fragile in sunlight. The outline numerals (Library 02–06, inactive tabs) are low-contrast identifiers, so check them against WCAG non-text contrast.

---

## Round 2

I re-viewed the final `{home,editor,library}.png` against `_r1/` and `_baseline/`, and read the "Round 2" sections of each *-CHANGES.md. The rubric and strictness are the same. Coordinates are in pt.

### Scores

| Set | Fidelity /25 | Type & comp /25 | Mobile /20 | Craft /20 | Premium /10 | **Total** |
|---|---|---|---|---|---|---|
| Baseline (Refined) | 19 | 19 | 15 | 14 | 7 | **74** |
| Round 1 | 22 | 20 | 17 | 16 | 8 | **83** |
| Round 2 | 23 | 21 | 18 | 18 | 8 | **88** |

By screen: Studio 86 · Editor 89 · Library 88. This is still below 95.

- **Fidelity 23 (+1).** All five round-1 fixes landed. Deductions: the Amount rule is at x≈270 (the spec says ≈300) and the number column is 52 pt on all screens (the spec says 32). Both are now consistent, but SPEC.md and DECISIONS.md do not record them yet. On Studio, the thumbnail and date columns swapped places. That is a composition move the spec did not ask for ("do not move major blocks").
- **Type & comp 21 (+1).** Gains: the Editor hierarchy is restored ("64%" at 60 pt against 36 pt inactive amounts, with bone 02 and Alloy 01/03/04), all three lists share the number token, and entry text starts at x=68 everywhere. Studio dates are quiet again. Remaining: row titles are still split (Inter mixed case on Studio and Editor, Barlow Condensed caps on Library). There are three list-header styles: mono "NO." on Studio, mono "NO" on Editor, and Inter "Scenes · 06 specimens / Sort" on Library. On Studio, the dates now float mid-row (right edge x≈274) with no rule or column logic.
- **Mobile 18 (+1).** The swatches can now be told apart (Salt flat lightest, Graphite cyc darkest). Filter is bone. Still wrong: **the Library list is not sorted by Kelvin** (…4800, **5600, 5000**, 6500) even though the label says "Sort: Kelvin ↓", so the sort label is untrue.
- **Craft 18 (+2).** The grid now holds across screens: title block 692–748 and index 764 on all three, tick squares inset 10, entry x=68, every gap 12. Remaining: the selected swatch outline still overshoots to x≈375. The Library caption is still ≈10 pt above the roof. The Editor and Studio cutouts run to x≈14–376 and overlap the tick-square columns at x 10–14.
- **Premium 8 (0).** The plates and imagery have not changed. The three larger thumbnails stacked on the right add a column of saturated red (see R1 below).

### Regressions vs round 1 (unrequested changes flagged)
1. **R1, Studio thumbnails moved right (unrequested).** The plate column now matches the Library swatch column (290–374, 84×40), which is good for the system. The costs:
   - The three thumbnails are larger, and all show the same red car, stacked along the right edge. They compete with the hero plate and the 0042 numeral.
   - The Studio list now looks like a scene picker, not an entry history.
   - The date column sits in no-man's-land between the entry text and the thumbnails.

   I rate this net neutral: +consistency, −composition. It should be an explicit decision, not a side effect.
2. **R2, Editor Amount column widened 74 → 104 (unrequested).** The reason is valid (a 36 pt "5600K" does not fit), but:
   - it moves the rule off the spec (≈300 → ≈270);
   - it cuts the entry text column to 68–262 (194 pt), so "Shadow · Softness" already uses about 95% of it and longer labels or locales will truncate;
   - the right columns no longer match: Amount is 104 wide from x 270, while the Studio thumbnails and Library swatches are 84 wide from x 290.
3. **R3, Studio row numbers to Alloy (unrequested on Studio).** This is consistent with the shared token. But Studio is the root screen, and its ledger now has no bone numerals. Only the titles stay bone, so 0041–0039 look disabled next to the bone 0042 hero. The cost is minor, and it follows from the token, but it reduces the Ledger signature on the screen that introduces the app.
4. **No reverts or breakages otherwise.** The removed outline "64", the SELECTED tag and the moved Filter colour are all clean.

### Next top 5 small fixes
1. **Make the Library sort true.** Reorder the rows by ascending Kelvin (3200, 4100, 4800, **5000 Concrete bay, 5600 Graphite cyc**, 6500) and renumber them, then change the label to "Kelvin ↑". The swatch value ladder then rises almost monotonically too.
2. **Use one right-column width.** Set the Editor's inactive amounts to 32 pt and the unit to 60%. Put the Amount rule at x=286, so the Amount, thumbnail and swatch columns all span 290–374 (84 wide). That restores a 218 pt entry column and one shared token.
3. **Calm the Studio right column.** Make thumbnails 72×40 (right edge still 374) with the car at 85% scale on the Graphite floor. Right-align the dates to a fixed x=270 so they sit against the plate column, not in empty space. Alternatively, record the swap as an approved decision.
4. **Use one list header.** Restyle the Library count/sort row as the shared mono header (Martian Mono 9 pt Alloy, 24 pt tall, 0.5 px rules): `NO · SCENE` on the left and `06 · KELVIN ↑` on the right. On Studio, change "NO." to "NO".
5. **Plate craft pass.** Inset the Studio and Editor cutouts to x 24–366 so they clear the tick squares. Move the Library car down 8 pt to give its caption 16 pt of air. Draw the selected swatch outline as an inset so its right edge stays at 374.

Still open from round 1: the row-title split (Inter or Barlow caps) needs one decision. SPEC.md needs updating for the 52 pt number column, the Amount/right-column width and the Studio column order before design-system extraction. The other open concerns (absolute layout, typefaces, pending-state model, interaction spec, missing states, single stand-in car and its brand check, contrast) are all unchanged.

---

## Round 3 · Final

I re-viewed the final `{home,editor,library}.png` against `_r2/` and `_baseline/`, and read the "Round 3" sections of each *-CHANGES.md. The rubric and strictness are the same.

### Scores

| Set | Fidelity /25 | Type & comp /25 | Mobile /20 | Craft /20 | Premium /10 | **Total** |
|---|---|---|---|---|---|---|
| Baseline (Refined) | 19 | 19 | 15 | 14 | 7 | **74** |
| Round 1 | 22 | 20 | 17 | 16 | 8 | **83** |
| Round 2 | 23 | 21 | 18 | 18 | 8 | **88** |
| **Round 3 · Final** | 24 | 22 | 17 | 19 | 8 | **90** |

By screen (final): **Studio 90 · Editor 91 · Library 89.** It does not reach 95. The remaining gap is mainly imagery (premium) and small-type usability, not layout.

Evidence:
- **Fidelity 24.** The cross-screen system now holds on every check:
  - title block at 692–748, index at 764 and tick squares inset 10 on all three screens;
  - number token, text start x=68 and a shared right column at 290–374 (Editor rule at x=286, Studio thumbnails 302–374, Library swatches 290–374);
  - row titles in Inter Tight 600 15 bone with Martian Mono sub-lines, and the mono list header on all three screens;
  - orange count 0 / 1 / 1.

  The only deduction is that SPEC.md still says a 32 pt number column and an Amount rule at x≈300.
- **Type & comp 22.** On Studio, the hero car at x 24–366 now has air and the list is calmer: thumbnails are 72×40 and dates are right-aligned at x=270. The Editor hierarchy holds: 64% at 60 pt against 32 pt inactive amounts. The Library row grammar now matches. Deduction: every row sub-line is now tracked uppercase mono, which adds 13 telemetry-style lines across the three screens. That leans toward the "excessive technical annotation" that AGENTS.md warns against.
- **Mobile 17 (−1).** The sort is now true: 3200 → 6500, "KELVIN ↑". However, sort lost its control look: "06 · KELVIN ↑" is a 24 pt mono header label with no affordance and is below 44 pt. Secondary row information dropped from Inter ≈13 pt to 9 pt mono Alloy, which is harder to read in daylight.
- **Craft 19.** The selected swatch outline is inset (right edge 374), the Library caption has ≈17 pt of air above the roof, and both cars clear their ticks. Minor: on Library, Graphite cyc (row 05) breaks the swatch value ladder. That is accepted, because the list is sorted by Kelvin.
- **Premium 8.** Unchanged. There is a single stand-in sedan in four places, a CSS contact shadow and flat swatches.

### Regressions vs round 2
1. **Sub-lines moved to 9 pt mono caps on all screens.** This was unrequested beyond "row titles". It is consistent, but readability dropped and the HUD feel increased.
2. **The Library sort lost its affordance.** It is now a column-header label, not a visible, ≥ 44 pt sort control.
3. **The Editor's active title is no longer differentiated.** All row titles are bone now, so the active row relies on the numeral, the 60 pt readout and the ruler. That is sufficient, but it is one cue fewer.

No other regressions. Nothing was reverted that should have stayed.

### From the CHANGES files
- **Improved:** a locked cross-screen grid (title block, index, ticks, x=68, the 290–374 right column), a true Kelvin sort, the Editor hierarchy (60/32 pt), distinct swatch values, quieter Studio thumbnails and dates, cars clear of their ticks, an inset selected outline, a Use Scene action, and a single pending orange.
- **Preserved:** the composition of all three screens (masthead, rail, plate, 0042 hero, the two-cell title block, the bottom index), the protractor, the ruler with its "was" marker, the "in progress" serif note, and the Alloy number token with no Studio-only exception.
- **Intentionally rejected:** the outline "64" and the ghost 63/65, the SELECTED tag, a row fill or left bar on the Editor's active row, grayscale thumbnails, bone dates, an edge-to-edge hero car, a darker dusk sky, a second preview caption, and RES/Key duplicates in the rail.

### Remaining weaknesses and open concerns before design-system extraction or Flutter
1. **Update SPEC.md and DECISIONS.md first.** Record the 52 pt number column, the 88 pt Amount column with its rule at x=286, the Studio column order (No · Entry · Date · Plate), Inter titles with mono sub-lines, plate captions and the rail content per screen. Otherwise the extraction encodes undocumented deviations.
2. **Small type.** Decide the minimum sub-line size (I recommend 11 pt mono, or Inter 13 for prose sub-lines such as "drag the ruler"). Check the 9 pt Alloy labels against Dynamic Type and daylight.
3. **Sort and filter controls.** Give the Library sort a ≥ 44 pt hit area and a pressed state. Define the Filter sheet.
4. **Layout is absolute** (390 × 844, fixed x=68/286/374). There is no evidence yet for 375 or 430 wide, larger text, localisation or long titles. Flutter needs constraint rules: a fixed 84 pt right column, a flexible entry column and ellipsis behaviour.
5. **State model.** Define what counts as "pending" (one or many changes), title-block states (disabled, pending, done), ruler interaction (hit area, step, snap, haptics, reset to "was") and the selection pattern. Also design the empty, loading and error states and how the list scrolls under the title block.
6. **Typefaces.** There are four families. Instrument Serif appears once, so confirm it earns its bundle weight and licence. Confirm the licences for Barlow Condensed, Inter Tight and Martian Mono for app embedding.
7. **Imagery pipeline.** There is one stand-in cutout with a slight roof fringe, a CSS shadow approximation and flat swatches. Real per-entry plates, scene thumbnails and a render-based contact shadow are needed for premium automotive quality. The stand-in looks like a real production car, so keep these renders internal (AGENTS.md) until it is checked or replaced.
8. **Contrast.** Check the outline numerals on the index and the Alloy numerals and labels against WCAG non-text and text contrast at their real sizes.
