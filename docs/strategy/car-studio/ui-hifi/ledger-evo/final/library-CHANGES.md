# Library (Scene Library): final changes

Base: refined/library.html (baseline `_baseline/library.png`). No new direction and no major blocks moved: header, data rail, preview, count row, six rows and index keep their order.

## Improved
- **Use Scene title block added** (y 692–748, full width inside the 16 pt margins). Two cells: a mono change cell `SC 5600 → 3200K` with the orange datum (a change is pending), and a bone action cell with black Barlow 700 `USE SCENE →`. Corner tick squares as on the other screens. The screen now has a commit action.
- **One orange only.** The orange square on the selected row's name is removed; the title-block datum is the single signal.
- **All six rows fit above the index.** Rows went from 62 to 56 pt (0.5 px Graphite rules). The number column is now 32 pt (outline numerals at 28 pt), and swatches are 84×40 with their right edge on x = 374. Layout on a 4 pt grid: rail 88–112, preview 112–312, count row 312–344 (32 pt), rows 344–680, title block 692–748, index from 762.
- **Selected row clearly marked without orange:** full-bleed Carbon fill, bone 3 pt left bar, filled bone numeral, 1 px bone swatch outline and a small mono `SELECTED` tag.
- **Concrete bay swatch tamed:** from #8B8F96 (the brightest element in the list) to #45484D wall / #2F3135 floor. Mist hall's top band dropped from #6A6D73 to #4A4D52, Salt flat recut, and the Wet asphalt photo tinted down 45%. Every swatch is now below Alloy, so the car stays the brightest thing on screen.
- **Photo plate matched to the shared system:** crop brackets replaced with corner tick squares, the floor band on Graphite/Carbon, and a tighter two-layer contact shadow (a sharp 5 pt dark line plus a soft 20 pt spread). The car is 300 pt wide, centred, in its true red. A mono caption `PREVIEW · 01 DUSK FORECOURT` states which scene is shown.
- **The "REV 02 · SHEET 1/1" rule was removed** from the stylesheet (it measured nothing).

## Preserved
Header row (44 pt) with the rail directly under it; the rail's pending values; the dusk scene behind the car; the outline-numeral Ledger rows; the count/sort row; the bottom index (unchanged, 58 pt targets).

## Rejected / reverted during the pass
- A second preview caption at the bottom right (`3200 K · Refl 18%`). It collided with the top caption and duplicated row 01's data, so I removed it.
- A darker preview sky (brightness 0.42). The dusk scene stopped reading as dusk, so it is back to 0.5.

## Known gaps
- `Sort: Kelvin ↓` while the list runs 3200 → 6500 K (ascending). This is inherited and the arrow semantics are ambiguous; I left it unchanged.
- The Wet asphalt tint uses a flat CSS `linear-gradient` overlay (a uniform colour, with no visible gradient).
- Swatches are still flat stand-ins, not real scene plates.

## Round 2: cross-screen consistency (critique top 5)
Round-1 copies are kept in `_r1/`. Positions were measured in the DOM: title block 692–748, index 764–844, entry text x=68.
- **Index:** height 82 → 80, so the top is y=764. The title block was already at 692–748.
- **Plate corners:** the preview ticks went from 5 pt inset 8 to 4 pt inset 10, the same as Studio and Editor.
- **Swatch value ladder** (nothing is brighter than Alloy):
  - Salt flat #6E7176 / #5C5F64 (lightest)
  - Concrete bay #55585D / #45484D
  - Mist hall #4A4D52 band over #35383C
  - Graphite cyc #222326 / #18191B (darkest)

  The Dusk and Wet asphalt photo crops are unchanged. Both are dark navy or near-black, well below Alloy.
- **Row grammar:** outline 28 pt numerals are replaced by the shared token (Barlow 800 italic 22 pt tabular, Alloy; selected 01 in bone). Number column 52 pt, text starts at x=68. The "SELECTED" tag is removed: the bar, fill, bone numeral and outline already mark the selection.
- **Filter:** Alloy → bone, the same as Editor's Export.
- **Compared with r1:** you can now tell the swatches apart by value, and Salt flat reads as the brightest scene. Nothing was reverted.
- **Not done:** the smaller follow-ups ("Sort: Kelvin ↓" against a list that is not sorted, the selected outline at x=375, the caption gap above the roof) were outside the top 5.

## Round 3: critic round 2 top 5 + row titles
Round-2 copies are kept in `_r2/`. Measured in the DOM.
- **True sort:** the rows are reordered by ascending Kelvin and renumbered: 01 Dusk 3200, 02 Wet asphalt 4100, 03 Mist hall 4800, 04 Concrete bay 5000, 05 Graphite cyc 5600, 06 Salt flat 6500.
- **List header:** the count/sort row is replaced by the shared mono header (Martian Mono 9 pt Alloy, 24 pt tall, 0.5 px rule). It reads NO at x=16, SCENE at x=68 and "06 · KELVIN ↑" right-aligned at 374.
- **Preview:** height 200 → 208, using the 8 pt freed by the shorter header. Everything is bottom-anchored, so the car sits 8 pt lower and the caption has more air. Rows still end at 680 and the title block stays at 692.
- **Selected swatch:** the outline is now drawn inset (1 px bone border inside the swatch), so its right edge is 374.
- **Row titles:** Barlow Condensed caps → Inter Tight 600 15 pt, mixed case. The sub-line is Martian Mono 9 pt Alloy.
- **Compared with r2:** the sort label is now true and the list matches the other two screens. The swatch values no longer step monotonically, because Graphite cyc (5600) is darkest yet sits 5th. That is accepted, because the sort is by Kelvin, not by value. Nothing was reverted.
