# Flow: processing, failure, cutout review, scene choice (p01–p06)

Built from copies of the approved `ledger-evo/final/editor.html` and `library.html`. `_build.py` copies the approved CSS into each page and adds a `<style id="flow">` delta, so every HTML file is self-contained. Run `_render.sh` to render the PNGs (Chrome headless, 390×844 @2x). Grid is unchanged: plate 112–376, list header 376–400, 56 pt rows, title block 692–748, index from 764, text at x=68, amounts on x=374.

## Screens

**p01-processing (S-06 · ST-07).** The photo fills the plate as shot. Caption `ORIGINAL · AS SHOT` is the same caption hold-to-compare uses. Rail reads `STEP 2/4 · CUTOUT · 00:12`: step text and elapsed time, no bar, no ETA. `CANCEL` replaces Undo and Export (V-5). Row 01 Scene stays live, so you can choose a scene while you wait. Rows 02–04 are disabled: titles in Alloy, sub-line `AFTER CUTOUT`, and the default values as outline numerals, the index's inactive style. Those values are what will be applied, not live values. The band the active row normally takes (624–680) holds a 4-cell step strip. Done is a filled Alloy square, now is a bone square with the 2 pt bar, to-do is a hollow square. The title block is disabled, `CUTOUT IN PROGRESS`, with a Graphite outline and an Alloy `APPLY →` on Carbon. No orange.
Interaction: wait; tap row 01 → S-07; `‹` → Studio, where the row keeps its timer; `CANCEL` → entry kept as ORIGINAL ONLY.

**p02-slow (ST-08).** Same as p01 at 00:09, which is past the > 8 s threshold. The title-block status cell becomes `TAKING LONGER` (bone) / `YOU CAN LEAVE` (Alloy). The title block is the screen's status slot, so the message goes there. It does not repeat in the rail.
Interaction: the `‹` back is the leave route. Nothing new is added.

**p03-failed (ST-09).** Rail `CUTOUT · STOPPED · 00:31`. Title block: `COULDN'T CUT OUT THE CAR` / `NO CONNECTION` (cause shown only because it's known) | **`TRY AGAIN →`**. The other two actions, `Choose another photo` and `Keep original`, go in a two-cell band at 624–680, where the step strip was.
*Why there:* the title block is always the one place a screen's main action lives. Try again is the most likely fix, and it keeps the photo and the chosen scene. All three actions sit together in the thumb zone (624–748) at full width, and each cell is at least 56 pt tall. The parameter rows keep their meaning (disabled, `NEEDS A CUTOUT`) instead of being taken over as action rows. That also means nothing jumps when Try again puts the screen back into p01. Header: Undo and Export are disabled (Alloy). No orange, no codes, and no red: the error is said in words.

**p04-review (S-05 as a V-8 sheet, ST-10 detector variant).** The editor behind is dimmed to 22 %, and its rail shows `CUTOUT · CHECK`. Sheet: square corners, Void fill, 0.5 pt Graphite top rule, a list-header title (`S-05 · CUTOUT REVIEW · 0042`), no grabber. The crop is 4.0× (relative to the 1× plate) around the front wheel. It sits on plain Carbon with no checkerboard. A 1 px Alloy line traces the mask's alpha edge so the cut is readable (you can see the rough ground edge under the tyre). A 64×28 locator in the corner shows where the crop is. The readout line shows `4.0× ZOOM · 1–6×` / `FRONT WHEEL`. The note `CHECK THE EDGES` sits in a dashed annotation box labelled `ONLY IF THE ENGINE REPORTS IT · E-05`. Without detectors the box isn't there and the rows move up. Actions: `01 Try again`, `02 Choose another photo` as ledger rows, and the title block `EDGES LOOK RIGHT? | KEEP →` at 692.
Interaction: pinch or double-tap to zoom (1–6×), drag to pan. Keep, back or swipe-down closes the sheet with nothing changed.

**p05-library (S-07 pending preview).** This is the approved library with only these changes: `Filter` removed (V-2), `06 · KELVIN ↑` as a static label, rail and sub-lines at 11 pt (V-7), and `PENDING` dropped from the rail so it fits. The orange datum already says it's pending. The tapped scene previews live at the top. The current scene `05 Graphite cyc` is marked with a dashed Alloy outline on its swatch and a bone `IN USE` label, not orange. The title block reads `SC 5600 → 3200K | USE SCENE →` and holds the one orange datum on the screen.
Interaction: tap a row to preview it; `USE SCENE` commits it as a revision; `‹` throws away the preview.

**p06-scene-used (back in S-06).** The plate shows the Dusk forecourt scene, captioned `01 DUSK FORECOURT · 3200K` (V-6 caption = scene name). Row 01 reads `Dusk forecourt` / 3200K. Row 04 reflection is 12 → 18, the scene's own value, matching the library rail `RF 12→18`. The rail is `0042 ---- | CUTOUT`, the V-4 cell, with no EDGES % (E-04). The title block is in its 1.2 s Applied state, `SCENE USED · 3200K | APPLIED`: an inert Carbon cell, no orange. Undo is enabled (bone). Row 02 stays active at was 52 (the marker is filled and under the needle).

## Changes vs approved screens (V-list)
- V-1 Undo glyph (44 pt) left of Export: p03 (disabled, Alloy), p04, p06.
- V-2 Filter removed: p05.
- V-4 rail `CUTOUT` cell replaces `CAM F34`; `EDGES 98%` dropped (no real score): p04 (`· CHECK`), p06.
- V-5 `CANCEL` in the header while processing: p01, p02.
- V-6 caption = scene name, `PLATE 07` gone: p04, p06. Processing uses `ORIGINAL · AS SHOT`.
- V-7 rail and mono sub-lines at 11 pt: all screens. The library rail still fits only after dropping `· PENDING`.
- V-8 sheet: p04.
- New, not on the V-list (need approval): the **step strip** (p01/p02), the **two-cell action band** (p03), **outline numerals for disabled amounts**, the **disabled title-block** styling, the **Void caption tag** on photos as shot (a bright photo makes a bone caption unreadable), the **mask-edge trace and locator** in S-05, and the `IN USE` swatch mark.

## Rejected
- A progress bar, percentage or ETA (E-03). A spinner or scanning line (fake progress).
- An orange error colour or a red tint. A hatched error swatch (rejected in 02).
- Putting the failure actions in rows 02–04. It hides what those rows mean, and the layout jumps on retry.
- A checkerboard behind the cutout (too busy; the brief asks for plain ground). A glow outline (DNA forbids glow); a flat 1 px offset trace was used instead.
- A `CLOSE` label on the sheet: Keep and back already close it.
- A `BACK TO STUDIO` title-block action in p02. The title block commits what its screen shows, and the header's back already does this.

## Open issues
- **Library row mismatch:** the brief said "row 03 (3200K)", but in the approved, Kelvin-sorted library 3200K is **row 01 Dusk forecourt** (row 03 is Mist hall at 4800K). The mock uses row 01 to stay true to the approved data. Please confirm.
- **Car scale jump:** the photo as shot is full-bleed (390 pt wide), so the car is drawn about 9 % larger and about 4 pt higher than the cutout in p06. A real build should map the cutout to the photo's own coordinates, or crossfade between them.
- The plate's tick squares disappear against the white wall in p01–p03.
- The step names `Prepare · Cutout · Scene · Shadow` are placeholders [P]. They depend on the real pipeline (E-01/E-03).
- The 4× crop is a raster upscale of a 900 px stand-in and looks soft. A real build zooms the full-resolution mask.
- In p03, should Export stay disabled, or allow exporting the original? For now: disabled. Keep original, then Export.
- p02's message replaces `CUTOUT IN PROGRESS` instead of adding to it, so the rail is the only place that still says what is happening.
- Plate captions stay at 9 pt, because V-7 names only sub-lines and the rail.

## [UNKNOWN] dependencies
- **E-01** on-device vs server: decides whether `NO CONNECTION` can ever appear (p03) and whether ST-18 is needed.
- **E-02** latency: the 8 s slow threshold (p02) is a placeholder.
- **E-03** real progress: only step text and elapsed time are shown. The step count of 4 and the names are assumed.
- **E-04** confidence score: the `EDGES nn%` cell is left out everywhere.
- **E-05** detectors: the `CUTOUT · CHECK` rail and the `CHECK THE EDGES` note (p04) appear only if the engine reports them. Without detectors the rail reads `CUTOUT` and the user judges by eye.

---

## Round 2 (critic score 73.6 → fixes; round-1 PNGs kept in `_r1/`)
Library question settled: the approved data stays, so 3200K = row 01 Dusk forecourt.
1. **p04:** title is `CUTOUT REVIEW` with `0042` on the right. The `S-05` ID, the dashed box and the `E-05` tag are removed. The detector note is now a plain row: a 5 pt bone square at x 16 and `CHECK THE EDGES` (11 pt mono, bone) at x 68. Crop is 2.5× (readout `2.5×`). The edge trace is an SVG filter: alpha thresholded, dilated 1 px, minus the original, flooded Alloy. The result is a crisp 1 pt line with no blur or halo. The detector-dependency note is only here, not on screen.
2. **One inactive action-cell style:** Carbon fill, 0.5 pt Graphite border, Alloy text, Alloy corner ticks, no arrow. Used in p01/p02 (`APPLY`), the dimmed editor behind p04, and p06 (`SCENE USED · 3200K | APPLIED`). Bone border and ticks appear only with a live action: p03 Try again, p04 Keep, p05 Use scene. The title block is pinned at y 692, as in editor/e01.
3. **Timers:** p01 00:05, p02 00:12 (past the 8 s threshold).
4. **Step strip cut.** The band above the title block stays empty, as in e01.
5. **Rail cell** copied from e02 (`.cell`, `CUTOUT ›` with its 0.5 pt divider): p06 `CUTOUT ›`, p04 (dimmed) `CUTOUT · CHECK ›`.
6. **p06:** all rows collapsed, nothing opened automatically, empty band.
7. **p03:**
   - Left cell is two lines, `COULDN'T CUT OUT` / `THE CAR`, with 12 pt side padding.
   - Rail reads `CUTOUT · NO CONNECTION · 00:31`.
   - `Choose another photo` / `Keep original` are now two 56 pt ledger rows with text at x 68. Six rows only fit if the plate drops to 208 pt, the approved library preview height. That is a deviation from the editor's 264, so please flag it if that's not acceptable.
   - Undo and Export are disabled (no revision yet).
8. **e01 row wording:** `Shadow / SOFTNESS · AFTER CUTOUT`, `Reflection / FLOOR · AFTER CUTOUT`. Light uses `AZIMUTH · AFTER CUTOUT`, because `KEY AZIMUTH · AFTER CUTOUT` wraps at 11 pt in the 222 pt text column. p03 uses `· NO CUTOUT`.
9. **Photo corner ticks** have a 1 pt Void outline and read on the white wall now. Plate and preview captions are 11 pt, list headers 10 pt (editor and library), and the sheet title 10 pt.

Still open: the car-scale jump between the photo and the cutout; the 208 pt plate in p03; the shortened Light sub-line; the soft raster crop (stand-in image).

## D16 · Orange = what has changed or is live (2026-12-16)

The rule is at most 3 marks per screen, all about the same change or live process. The pre-D16 versions are in `../_r2-one-orange/flow/`. The patch is `../orange/_apply_d16.py`. **Note:** `_build.py` here still generates the pre-D16 markup. If you run it again, re-run `../orange/_apply_d16.py` afterwards, and point the patch at the new build rather than the backups.

| Screen | Marks | What |
|---|---|---|
| p01 | 2 | A 5 pt live square and the elapsed time `00:05` in the rail, both about the running cutout. |
| p02 | 2 | The same, with `00:12`. |
| p03 | 0 | Failure. The `00:31` stays Alloy because the process is no longer live. |
| p04 | 0 | Review sheet. Nothing is pending. |
| p05 | 2 | Title-block datum · a 5 pt mark before row 01 (the previewed scene is the pending change). The swatch outline stays bone, because orange there would read as selection. `IN USE` stays dashed Alloy. |
| p06 | 0 | Applied. |
