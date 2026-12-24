# Phase 01 · Core editing experience · brief (2026-12-15)

Design the core editing experience in hi-fi, inside the approved Ledger Refined Final identity (D14) and UX architecture (D15).
No Flutter, no production assets, no new features, no redesign of approved screens, no surrounding screens (Studio, Import, Export, About).

## Read first
- `../../ux/04-UX-ARCHITECTURE.md` §3, §5, §7, §8, §10, §12 (behaviour, states, V-1–V-10, unknowns). It is the single source of truth.
- `../ledger-evo/final/SPEC.md` (tokens) and `../ledger-evo/final/editor.html` + `library.html` (approved markup; copy and modify, don't restart).
- `../../DECISIONS.md` D10–D15.

## Scope (what's in the approved architecture)
| Brief item | Approved form | Out (not approved) |
|---|---|---|
| Primary editor | S-06, rows 01 Scene · 02 Shadow softness · 03 Light (key azimuth) · 04 Reflection (floor) | new rows/parameters |
| Background removal | ST-07 processing mode, ST-08 slow, ST-09 failed, S-05 cutout review (look + Try again · Choose another photo · Keep), ST-10 with/without detectors | cutout brush (S-13) |
| Scene selection | S-07 library: tap = live preview, `USE SCENE`, Filter removed (V-2), fixed Kelvin order | filter/sort, custom scenes |
| Shadow | row 02 ruler, `was` marker, double-tap readout reset | |
| Lighting | row 03 "Light", key azimuth. Never call it relight (E-07) | AI relight |
| Colour grading | **not in the approved architecture: excluded** | any grade/colour control |
| Comparison | hold photo = original as shot, caption `ORIGINAL · AS SHOT` | split wipe |
| History | one header Undo + 6 s `UNDONE · n CHANGES \| RESTORE` | history list, redo (S-14) |

## Mandatory changes vs approved editor (V-list, D15)
V-1 Undo glyph 44 pt left of Export (disabled = Alloy, never orange) · V-4 rail `CUTOUT` cell replaces `CAM F34`; `EDGES 98%` only labelled as needing a real score · V-5 `CANCEL` replaces Undo+Export while processing · V-6 caption = scene name `05 GRAPHITE CYC · 5600K`, drop `PLATE 07`; row 01 sub-line `Graphite cyc` · V-7 mono sub-lines and rail 11 pt (check rail fits 390) · V-8 sheet: square, Void fill, 0.5 px Graphite top rule, list-header title, no grabber pill.
Entry name: `0042 · Photo 14:02` (default `Photo · hh:mm`).

## Rules
- 390×844, tokens from SPEC.md. One orange (#FF4F12) max per screen and only for the pending datum. Never for errors, selection or ruler.
- Annotations must measure something real (angle = azimuth value; reflection % = visible reflection strength; shadow softness = visible blur).
- Plain error copy, no codes. Processing: step text + elapsed time, never a fake bar/ETA.
- Images: `../../../img/cutout-front34.png` (cutout), `../../../img/hero-front34.png` (original as shot, same car). Fonts: same Google Fonts import as the approved files.
- Render: `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=2 --window-size=390,844 --virtual-time-budget=4000 --screenshot=<abs png> file://<abs html>`; view every PNG with Read; compare with `_baseline-editor.png` / `_baseline-library.png`.
