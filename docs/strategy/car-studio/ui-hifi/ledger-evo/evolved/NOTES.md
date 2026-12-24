# Ledger · EVOLVED
Source: `evo.py` (regenerates home/editor/library .html; PNGs rendered 390x844 @2x). Old `build.py` kept untouched as baseline copy.

## Breaks from convention (and why)
1. **Data rail becomes the navigation.** Bottom index bar removed; the 44px left rail holds 01 Studio / 02 Edit / 03 Scenes (vertical Martian labels, solid-bone active state) and the live readout (5600K · 34°) at its foot. Frees 82px vertically for the photo and puts nav on the ledger's margin, where a ledger keeps its line numbers.
2. **Photo dominates top ~55%, ledger is a thumb-pulled bottom sheet.** Grab bar + bone top rule; the sheet sits in thumb reach, the photo is never covered by controls at rest.
3. **Amount column.** Values sit in a right-hand column behind a vertical rule, headed "Amount", like a ledger's money column. Eyes scan one vertical for all numbers; labels never collide with values.
4. **Editor: active row expands in place** (taller, 48px value, bone left edge, "was 52") instead of a separate drag panel; Title block Apply unchanged, one orange dot.
5. **Library as ledger.** Entries numbered 0042..0038, each with a thumbnail; the selected row opens to a live full-bleed preview of the car.

## Kept
Numbered entries, ruled rows, big Barlow italic values, square corners, one orange signal, Title block Apply.

## Regressions / risks
Rail vertical labels are small (8.5px); thumbnail pre-selection on library reduces 70% empty-space ideal; ruler ticks from Ledger editor dropped (drag affordance now text only). Hero copy overlaps photo on home.

## Score: 80/100
Identity 17 · Type&comp 20 · Originality 17 · Usability 15 · Craft 11
