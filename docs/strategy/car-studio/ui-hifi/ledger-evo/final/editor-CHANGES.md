# Editor: final changes vs refined baseline (_baseline/editor.png)

## Improved
- **Amount column (adapted from Evolved).** A 0.5 pt Graphite vertical rule at x = 300 runs through the four real parameter rows, with a mono `NO · ENTRY · AMOUNT` head (24 pt). Every value sits on one right edge at x = 374 in Barlow 800 italic with tabular figures. Evolved's rail navigation, its cell fills and its amounts that measured nothing were left out.
- **Active row.** Row 02 reads "Shadow · Softness / was **52** · drag the ruler". The readout is 64% at 46 pt in the Amount cell. This is the only solid 64 on the screen.
- **Drag ruler restored.** It runs from 0 to 100 across x 48–374. A bone needle and filled baseline sit at 64, and a hollow Alloy marker with a dashed tick sits at 52 (the "was" value). Mono end labels read `0 · HARD` and `SOFT · 100`, so the scale measures something.
- **Outline numeral (adapted from Experimental).** A single 244 pt outline "64" in Graphite (1 px stroke, no fill) sits behind the car at the top right, under the cutout. It is shown once. The ghost 63/65 and the old 112 pt readout were removed.
- **De-duplicated rail.** The rail now reads `0042 ---- CAM F34 · EDGES 98%`. It no longer repeats the four values in the table. "Edges 98%" moved here from the plate caption.
- **Contact shadow tied to the value.** The soft layer is wider and more diffuse (blur 19, 44 pt tall), and the contact line is tighter (blur 2). It now reads as about 64% soft, not hard.
- **Dead band filled.** The rows end at y 672, the title block sits at 688–744 with a 16 pt gap on each side, and the index starts at 762. Every vertical stop is on the 4 pt grid (plate 112–368, rows 56/112/56/56).
- **"REV 02 · SHEET 1/1" removed.** All rules are now 0.5 px, including the title block border and the rail.

## Preserved
- The header, back title and Export. The plate with crop marks, the 34° protractor, the ground line and the axis.
- The numbered rows, the full-width two-cell title block (mono change cell, bone APPLY → cell), the single orange datum (pending) and the bottom index.

## Rejected
- **The ghost 63/65 neighbours.** With the ruler and the outline numeral, they made a third and fourth large numeral and added noise.
- **A brighter or further-left outline 64** (considered, not rendered). Moving it left would have collided with the protractor, and a brighter stroke would break the spec. It stays at Graphite low contrast and grew from 212 to 244 pt so more of it clears the roofline. The trade-off: it reads as a texture first and a "64" second.
- **"Key 34° · 5600 K" in the plate caption.** It duplicated the Amount values. The caption is back to "Plate 07 · Studio 04".
- **"RES 2048" in the rail.** It measured nothing the user acts on.
- **Evolved's row fill and left bar on the active row.** Bone text and the ruler already mark the active row, and a fill would come close to a card.

## Remaining weaknesses
- The outline 64 is only partly legible.
- The cutout still touches the plate edges at x 14–376.
- The shadow is a CSS approximation, not a real render.

## Round 2: cross-screen consistency (critique top 5)
Round-1 copies are kept in `_r1/`. Positions were measured in the DOM: title block 692–748, index 764–844, entry text x=68.
- **Title block lock:** plate height 256 → 264 and the gap above the block 16 → 12, so the block sits at 692–748 like the other screens and every gap is 12. Index height 82 → 80, so the top is y=764.
- **Plate corners:** the four L-crop brackets are replaced by 4 pt bone tick squares inset 10 pt. The caption moved to x=20 so it clears the tick.
- **Hierarchy:** the active readout "64%" is 60 pt and the inactive amounts are 36 pt, on the same right edge (x=374). The outline "64" behind the car is removed.
- **Amount column:** widened from 74 to 104 pt, so the vertical rule is now at x≈270 instead of ≈300. A 36 pt "5600K" does not fit in 74 pt.
- **Row grammar:** Martian Mono 10 pt numbers are replaced by the shared token (Barlow 800 italic 22 pt tabular, Alloy; active 02 in bone). Number column 52 pt, text starts at x=68. The ruler was remapped to run from 68 to 374, and its "0 · Hard" label starts at 68.
- **Export:** already bone, unchanged.
- **Compared with r1:** the active row reads as the clear focus again and the plate is cleaner. Nothing was reverted.

## Round 3: critic round 2 top 5 + row titles
Round-2 copies are kept in `_r2/`. Measured in the DOM.
- **Right column:** the Amount column is 88 pt, so the rule is at x=286 and the values end at 374, sharing the 290–374 column with Studio and Library. Inactive amounts are 32 pt with units at 19 pt (60%). The active "64%" stays 60 pt. The entry column is back to 68–286 (218 pt).
- **Plate car:** now runs x 24–366 and clears the tick squares. Its tyre line is unchanged.
- **Row titles:** Inter Tight 600 15 pt, mixed case, now bone on every row. The active state is carried by the bone numeral, the 60 pt readout and the ruler. The sub-line is Martian Mono 9 pt Alloy ("WAS **52** · DRAG THE RULER", with 52 in bone).
- **Compared with r2:** the 5600K and 64% values still read clearly, and the hierarchy holds. Nothing was reverted.
