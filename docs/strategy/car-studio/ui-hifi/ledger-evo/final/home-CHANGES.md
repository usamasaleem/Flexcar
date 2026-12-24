# Studio (home): final pass changes

Baseline: `_baseline/home.png`. Output: `home.png` (390 × 844 at 2x). All edits are in `home.html`, in a `<style id="final">` block plus small markup changes. The composition is unchanged.

## Vertical grid (pt, all multiples of 4)
Status 0–44 · masthead 44–160 · data rail 160–184 · plate 184–424 · 0042 hero 424–488 · column header 488–512 · rows 512–680 (3 × 56) · Title block 692–748 · index from 762.

## Improved
- **Rhythm.** Rows went from 60 to 56 pt and the masthead from about 119 to 116 pt. The plate gained 14 pt (226 to 240) and the hero gained height, while the Title block still clears the index by 14 pt. Every block boundary now sits on the 4 pt grid.
- **Photo presence.** The car is now seated on a Graphite floor plane (solid #16171A with a 0.5 px rule), not floating over a 55% grey wash with a dashed edge. It has a two-layer contact shadow: a tight dark line at the tyres and a soft spread. True paint colour is kept, and corner tick squares (4 pt, bone) replace the L-crop brackets, as the spec asks.
- **0042 hero.** Raised from 58 to 68 pt Barlow 800 italic with optical left alignment (−3 px), so it is clearly the screen's second focal point after the car. "Shadow 64%" was removed from the hero caption because it repeated SH 64 from the rail. The caption is now "SEDAN · STUDIO 04".
- **Right edge.** The 42 count, the RF 12 rail value, the hero caption, the dates and the Title block all end at x = 374. Dates are now Barlow 800 italic tabular figures in Alloy, so the rows read as a ledger with an amount-style column. Alloy keeps them below the bone entry numbers.
- **Rules.** The rail, column header, row and Title block borders are all 0.5 px Graphite (the Title block border is bone).
- **Title block.** It reads "NEXT · 0043 | NEW ENTRY +", with the 0043 value in bone mono. There is no orange, and the screen has zero orange elements.
- **Removed "REV 02 · SHEET 1/1"**, which measured nothing.
- **Thumbnails.** Each car now sits on its own floor band with a contact line. 0039 is mirrored so it no longer duplicates the 0040 plate exactly. 0041 was relabelled from "rear ¾" to "front ¾" so the label matches the only available cutout, which is front ¾.
- Added alt text to the hero plate.

## Preserved
Masthead type and two-tone STUDIO/ledger, the data rail content, the Instrument Serif "in progress" note, the column headers, the row content, the two-cell Title block layout, and the bottom index (58 pt targets, outline numerals).

## Rejected / deviations
- **32 pt number column.** Not used. Four-digit entry IDs at 22 pt Barlow italic need about 46 pt. At 32 pt they would either collide with the thumbnail or shrink below the row title's weight. I used 52 pt instead, which leaves an 8 pt gutter before the plate.
- **Grayscale thumbnails** (from the refined CSS). Not used, because the spec calls for true paint colour on car plates. The previous override already showed colour, so nothing visibly changed.
- **Bigger car (edge-to-edge).** Tried at width 378 in the baseline. It crowded the corner ticks, so I kept 370 with 10 pt side air.
- **Bone dates.** I considered this but did not render it. Bone dates would give the row two equal-weight ends, so the dates stay Alloy.

## Known gaps
- The contact shadow is subtle at 1x on dark Carbon. It reads at 2x but is not dramatic.
- Only two car cutouts exist, so the thumbnails still repeat the hero vehicle. Real entries would carry distinct plates.

## Round 2: cross-screen consistency (critique top 5)
Round-1 copies are kept in `_r1/`. Positions were measured in the DOM: title block 692–748, index 764–844, entry text x=68.
- **Index:** height 82 → 80, so the top is now y=764, on the 4 pt grid. The title block was already at 692–748.
- **Plate corners:** the tick squares stay 4 pt but the inset changed from 8 to 10 pt. This now matches Editor and Library exactly.
- **Row grammar:** number column 52 pt, using the shared token: Barlow Condensed 800 italic, tabular, 22 pt, in Alloy. Bone is reserved for selected or primary items, and on Studio the primary item is the 0042 hero. Entry text now starts at x=68, the same as Editor and Library. To make that possible, the plate thumbnail moved to the right-hand column (84×40, matching the Library swatch column), and the header now reads No. · Entry · Date · Plate.
- **Dates:** back to Inter Tight 600 12 pt, mixed case, Alloy ("Dec 14"). They no longer compete with the entry numbers.
- **Compared with r1:** the list is quieter and the row grammar matches Library. The hero, plate and title block are unchanged. Nothing was reverted.

## Round 3: critic round 2 top 5 + row titles
Round-2 copies are kept in `_r2/`. Measured in the DOM.
- **Right column:** the thumbnails are now 72×40 and right-aligned in the shared 290–374 column (thumbnail x 302–374). The car is at 85% scale (61 pt) on the Graphite floor, so the red stack is quieter. Dates are right-aligned at x=270, and the DATE header aligns with them.
- **Header:** "NO." → "NO". PLATE is right-aligned at 374.
- **Hero car:** now runs x 24–366, so it clears the tick squares. Its tyre line is unchanged.
- **Row titles:** Inter Tight 600 15 pt, mixed case, bone. The sub-line is Martian Mono 9 pt, uppercase, Alloy.
- **Row numbers:** I kept them Alloy (the shared token). With bone titles and Alloy mono sub-lines, they read as secondary metadata, not disabled, so I did not add a Studio-only bone exception.
- **Compared with r2:** the list is calmer and the hero leads more clearly. Nothing was reverted.
