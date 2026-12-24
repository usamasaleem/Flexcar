# Ledger — Refined Final · shared spec (all three screens)

Source of truth: ../refined/*.html (copied into this folder; baseline PNGs in _baseline/). Edit the copies here. Image paths stay ../../../img/.
Rules: ../../BRIEF.md + DECISIONS.md D8–D12. Critique: ../CRITIQUE.md. Do NOT start a new direction or move major blocks.

## Shared system (every screen must match exactly)
- 16 pt side margins; 8 pt baseline rhythm; all vertical positions multiples of 4.
- Header: back/title row 44 pt; data rail directly under it (Martian Mono 9 pt, Alloy, 0.5 px rules).
- Rows: 56 pt, 0.5 px Graphite rules, values right-aligned on one right edge (x = 374), tabular figures.
- Number column (final, round 3): 52 pt (x 16–68). Barlow Condensed 800 italic, 22 pt, tabular lining figures. Alloy by default; bone for the selected, active or primary row.
- Text start: x = 68 on every list.
- Row title (final, round 3): Inter Tight 600, 15/18 pt, mixed case, bone. Sub-line: Martian Mono 400, 9/12 pt, uppercase, .12em tracking, Alloy, 4 pt below; emphasised values in bone 500.
- Right column (final, round 3): x 290–374 (84 pt) on all screens. Studio thumbnail 72×40, right-aligned (x 302–374). Library swatch 84×40. Editor Amount rule at x = 286, inactive amounts 32 pt, active readout 60 pt. Studio dates are Inter Tight 12 pt Alloy, right-aligned at x = 270.
- List header: Martian Mono 9 pt Alloy, 24 pt tall, 0.5 px rules. NO at x = 16 (no period), column label at x = 68, right label right-aligned at 374.
- Plate corners: 4 pt bone tick squares inset 10 pt. Cutouts sit inside x 24–366.
- Title block (full width, D10–D12): y 692–748 on every screen (12 pt below the last row), 56 pt tall, two cells, left mono change cell, right bone action cell with black Barlow 700 text + arrow. Orange datum only when a change is pending. Exactly one orange element per screen max.
- Bottom index 01 Studio / 02 Edit / 03 Scenes: top at y = 764, 80 pt tall, ≥ 44 pt targets.
- Remove "REV 02 · SHEET 1/1" (measures nothing).
- Photo plates: car cutout on Carbon/graphite with a two-layer contact shadow (tight dark line + soft spread), true paint colour, corner tick squares (see above).
- Swatches/thumbnails: no element brighter than Alloy (#8B8F96) except the car, bone text and the bone action cell.
- No glass/blur, no gradients beyond the contact shadow, square corners.

## Per screen
- Studio: keep composition; strengthen photo presence and the 0042 hero; fix spacing rhythm; title block "NEXT · 0043 | NEW ENTRY +" without orange.
- Editor: add the right-hand Amount column (vertical 0.5 px rule at x≈300, values right of it) for real parameters; active row shows inline "was 52"; add a single low-contrast outline "64" behind the car (Graphite stroke, no fill), remove any duplicate 64 elsewhere except the active readout; restore drag ruler (ticks) under the active row; fill the dead band above Apply; shadow softness visibly matches the value.
- Library: rows sorted ascending by Kelvin (header label "KELVIN ↑"); add Use Scene title block "SC 5600 → 3200K | USE SCENE →" (orange datum = pending); tame Concrete bay swatch; all six rows fit above the index; selected row clearly marked.

## Process
Render: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=2 --window-size=390,844 --virtual-time-budget=4000 --screenshot=<abs png> file://<abs html>
View every render with Read; compare against _baseline/<screen>.png; revert any change that does not clearly improve. Write <screen>-CHANGES.md: improved / preserved / rejected, with visual reasons. ~8 minutes. Touch only your screen's files.

## D17 · 2026-12-16
No serif italic. The Studio hero status `in progress` (Instrument Serif italic) is now Martian Mono 500, 11 pt, uppercase, bone, upright (`<style id="d17">` in home.html). Instrument Serif is no longer loaded. Pre-change files: `_pre-d17/`. Barlow Condensed italic numerals are unchanged.
