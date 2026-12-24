# Ledger evolution: critique

Independent critic. I viewed all 12 PNGs (the baseline `ui-hifi/ledger/` v3 and the three variations) and read each NOTES.md. Coordinates are PNG pixels (780×1688).

Rubric: Ledger identity 20 · type & composition 25 · originality/evolution 20 · mobile usability 20 · craft 15. Target 95. The scores are strict; none comes close to 95. **The direction is the user's decision. The recommendation below is advice.**

| Variant | Identity /20 | Type & comp /25 | Orig/evo /20 | Mobile /20 | Craft /15 | **Total** | Self |
|---|---|---|---|---|---|---|---|
| Baseline (Ledger v3) | 18 | 20 | 12 | 17 | 12 | **79** | n/a |
| Refined | 19 | 21 | 13 | 17 | 13 | **83** | 84 |
| Evolved | 14 | 18 | 17 | 13 | 10 | **72** | 80 |
| Experimental | 15 | 19 | 18 | 14 | 9 | **75** | 78 |

(The baseline scored 82 on the old rubric. On the new rubric it is 79, because "evolution" is near zero by definition.)

---

## Refined: 83
- **Identity 19.** Everything that makes it Ledger stays, and sharpens: a larger "0042" entry hero (home y≈860–940), tabular figures, and the telemetry rail on all three screens.
- **Type & comp 21.** Removing Length/Opacity frees the editor's shadow row. But the freed space just becomes a dead band between row 04 and the title block (y≈1315–1380). Still dense overall.
- **Orig/evo 13.** A polish pass, not an evolution.
- **Mobile 17.** Same as the baseline: rows about 56 pt, the title block about 55 pt, a 3-tab index.
- **Craft 13.** The thumbnails now share one treatment (cutouts on graphite, y≈1025–1345), and the Salt flat swatch is no longer bright. The Concrete bay swatch (y≈1215–1310) is now the brightest. The "REV 02 · SHEET 1/1" tag sits tight against the title block's corner tick (y≈1378).
- **Violations:** "REV 02 · SHEET 1/1" is an annotation that measures nothing; the library still has no Use Scene title block.
- **Regressions vs baseline:** none of substance.
- *Verdict:* the safest and best-finished option, with every baseline fix kept. It is a tidier v3, not a new idea.

## Evolved: 72
- **Identity 14.**
  - The "Amount" column with a vertical rule (editor y≈1020–1510) is a genuinely Ledger idea, and it reads well.
  - But the home and library amounts (82%, 91%, 77%, 88%, "SCORE") are numbers that measure nothing stated, which is a DNA violation.
  - The library is no longer a scene library: it lists projects 0038–0042, so the Background/Scene step has disappeared.
  - The editor loses the ground line, the 34° protractor and the tolerance ruler.
- **Type & comp 18.**
  - The "STUDIO 04, / READY TO APPLY." headline is set over the car body (home y≈720–880).
  - The library hero row lays "0042 Sedan LIVE · STUDIO 04" over the photo (y≈540–590), where it is hard to read.
  - The library's bottom 40% is empty (y≈1240–1640).
- **Orig/evo 17.** The rail used as navigation and the money-column metaphor are real evolutions.
- **Mobile 13.**
  - The rail labels are vertical mono at about 8.5 pt, so they are hard to read.
  - Moving navigation to the left edge collides with the system back-swipe.
  - The drag affordance is text only ("← DRAG AMOUNT →"), with no ruler.
  - The library has no commit action.
- **Craft 10.** The home photo is back to the bright white wall (y≈0–890), a regression from v3's cutout on Carbon. The car is cut at the left edge of the editor plate (y≈480–700). There is no orange on the library.
- **Violations:** meaningless amount and score numbers; text over the photo; small rail labels; back-swipe conflict; library with no action and no orange.
- **Regressions vs baseline:** the white-wall home photo returns; the scene library is lost; the editor's construction lines are gone; there is no ruler.
- *Verdict:* the Amount column is the best single new idea in the set. Almost everything around it breaks function or DNA.

## Experimental: 75
- **Identity 15.**
  - The outline "64" behind the car (editor y≈250–590) is a striking, Ledger-adjacent way to show the value.
  - But 64% now appears three times on one screen (outline, top-right y≈290, row y≈925).
  - The home New Entry block lost its mono change cell. It is a single white block (y≈1390–1500), which breaks the two-cell Title block from D10–D12.
- **Type & comp 19.**
  - The outline "0042" on home crosses the car (y≈715–1030) and competes with it.
  - In the library, the outline "S·02" collides with the "SELECTED · DUSK OFFER" text (y≈385).
- **Orig/evo 18.** The most daring set: an outline numeral behind the subject, a folio spine, and a vellum feel.
- **Mobile 14.** Rows are about 44 pt. The spine text is vertical mono at about 7–8 pt and is decoration. The library has no Use Scene action and no preview of the user's car on the scene.
- **Craft 9.**
  - A blurred dark strip sits behind the editor's Shadow row (y≈895–955). It is soft-glass, a DNA violation.
  - The home photo is the bright white wall again.
  - The library thumbnails are back to photos of other cars (y≈435–1455), a regression from the baseline's environment plates.
  - The car is cut at the right edge of the editor (x≈780).
- **Violations:** glass/blur strip; single-cell Title block; triple-redundant 64; the library with no orange and no action; outline text colliding with the caption; tiny spine text.
- **Regressions vs baseline:** the white-wall photo; car-photo scene thumbs; the loss of the two-cell Title block on home; no library preview.
- *Verdict:* the most memorable editor, and the outline numeral is worth keeping. Home and library go backwards on function and on craft.

---

## Recommendation (the user decides)
Develop **Refined as the base**: it is the only variant with no regressions and it keeps every function. Graft two ideas onto it:
1. **From Evolved:** the editor's right-hand **Amount column** behind a vertical rule, plus the inline "was 52" in the active row. Use it only where the values are real parameters. Do not use the rail navigation, the home/library amount numbers, or the project-list library.
2. **From Experimental:** the **outline value numeral behind the car**, on the editor only. Keep it at low contrast and show it once: drop the duplicate top-right 64. Do not use the blur strip, the spine or the single-cell button.

Then give the library a Use Scene title block and fill the editor's dead band. That hybrid could reasonably reach the high 80s. 95 would also need a real shadow render tied to the value, and full-quality scene plates.
