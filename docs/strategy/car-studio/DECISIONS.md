# DECISIONS

Only the user approves decisions. Agents may propose changes, and anything new goes under "Open" until the user approves it.

## Approved, by the user

| # | Decision | Source |
|---|---|---|
| D1 | **Telemetry is the selected creative direction** for Car Studio | User brief: "Expand the selected creative direction, TELEMETRY" |
| D2 | **Preserve Telemetry's original visual DNA** while exploring its potential | Same brief |
| D3 | **Use Midjourney (V9) only for moodboarding and visual discovery.** No application interfaces, final production assets or Flutter code from it | Same brief |
| D4 | **The phase is creative exploration.** No functional app, backend or Flutter code | Every brief |
| D5 | **Avoid:** generic racing aesthetics, gaming UIs, excessive HUD, meaningless technical annotations, cyberpunk, unnecessary neon, clutter, conventional SaaS, generic AI aesthetics, excessive cards or pills, unmotivated gradients, glassmorphism and generic typography | Exploration and Telemetry briefs |
| D6 | **Quality gate:** originality, sophisticated art direction, technical precision, editorial composition and premium automotive aesthetics. Target 90/100 with honest scoring | Briefs |
| D7 | **GPT Astra continues the project.** Handoffs must be self-contained | Handoff briefs |

## Rejected, or not selected

| Direction or idea | Status | Why |
|---|---|---|
| **B · Darkroom** (analogue, test strips, grease pencil, warm silver) | Not selected; kept on file | The user chose Telemetry. The critic rated its test-strip interaction as the strongest product idea, which could be reused later only if the user asks |
| **C · Atelier** (light editorial, Bodoni plus script, cyclorama) | Not selected; kept on file | The user chose Telemetry. It moved furthest from the reference |
| **Hybrid "Darkroom interaction on Telemetry finish"** | Suggested by the critic, never approved | No decision made. Don't adopt it without the user |
| **Directly copying the reference** | Rejected | Original brief |
| **Three concepts as colour variations** | Rejected | Original brief |

## Treated as rejected in round 1 review

These are evaluation outcomes, not formal user decisions:
- Warm or sepia grading inside Telemetry (B1 drift), because it belongs to Darkroom.
- Perspective floor grids and synthwave-style line fields (B2).
- Dense fake annotation and extra red lines (F4), which break P.01 and the single signal.

## Open: proposed, awaiting user approval

| # | Proposal | Evidence |
|---|---|---|
| O1 | The datum as an object or punctuation (full stop, gauge block, sample point) rather than a floating square | F3, E4, B4, E3 |
| O2 | A material track: Telemetry through physical precision instruments | E2, E4, B4 |
| O3 | At most one silhouette image per moodboard | F2, E1, E3 converge |
| O4 | Telemetry v2 moodboard selection (F1, F3, E2, E3, E4, B4 and B1 after re-roll) | `handoff/09` |
| O5 | A brand-safe body description and brand negatives for anything shared | F1, B2, B4 brand marks |
| O6 | How Car Studio relates to the Garnet / Garnet Studio brand in `docs/brand/` | Never discussed |
| O7 | Whether proof-mode grayscale stays, given that listings need true paint colour | Telemetry weakness |

## 2026-12-15 · Superseding brief

- **D8 · Approved direction.** The user named Telemetry v2 the approved creative direction in the UI exploration brief. Use the eight-plate Round 2 board as the visual baseline. This supersedes O4's older proposed selection. The brief does not individually ratify O1–O3 or O5 as universal requirements. O6 and O7 remain open.
- **D9 · UI exploration authorized.** Three GPT Image Generation studies of the shared Shadow editor are in scope. Continue to exclude implementation and final production assets. The new five-part UI rubric applies to this comparison.
- **O8 · Selection pending.** A Bench, B Sector, C Roll. No winner approved.

## 2026-12-15 · Apply button

- **D10 · Apply button: Title block approved.** The user approved Concept 1 in `ui-exploration/apply-button-concepts.md`: a right-aligned, outlined, square-cornered two-cell block (about 300 × 56 pt, columns 2–6). The data cell shows the pending change in mono with the orange datum while a change is unapplied. The action cell reads `APPLY →`. States: no change, pending, pressed, applied, focus, as specified. Concepts 2 (Datum rule) and 3 (Calibration seal) are not selected. Function is unchanged, and the rest of the screen is unchanged. Still open: show `52 → 64` only if the app stores the pre-edit value, otherwise `SOFTNESS 64`. This does not select among the A/B/C Shadow studies (O8).

- **D11 · Full-width Title block.** The user requested the full width and no orange slider accent. Bench and Roll now span all six columns inside the 16 pt margins. This supersedes the width in D10. Only the pending button carries orange.

- **D12 · Approved Apply treatment and secondary font.** Keep the full-width Title block with a white enabled action cell, black APPLY text and arrow, and the existing mono change cell. Use Inter Tight SemiBold (600) for secondary UI text in Bench and Roll, matching the reviewed type test. This supersedes the earlier general mono label rule in the editor. The large primary numerals remain Barlow Condensed. No study selection implied.

## 2026-12-15 · Hi-fi UI exploration

- **O9 · Selection pending.** Ledger, Protractor or Contact Strip (`ui-hifi/index.html`). No winner approved; the design system is not finalized. O8 (A Bench / C Roll) remains open.
- **O10 · Ledger evolution pending.** Refined / Evolved / Experimental or the recommended hybrid (`ui-hifi/ledger-evo/`). Not selected. The brief calls Ledger "selected", but O9 had no recorded approval; recorded here as the user's chosen direction for exploration only.
- **D13 · Ledger — Refined selected.** The user selected the Refined variation as the direction to finalize (Ledger evolution brief). Supersedes O9/O10 for direction. Refined Final (`ui-hifi/ledger-evo/final/`) was approved in D14; its layout tokens in `final/SPEC.md` are proposals, not approved.

## 2026-12-15 · Refined Final approved

- **D14 · Ledger — Refined Final approved.** The user approved the Refined Final direction (`ui-hifi/ledger-evo/final/`: Studio, Editor, Scene library, critic score 90). It is the visual baseline for design-system extraction. Its layout values in `final/SPEC.md` become the starting tokens, still subject to the open items below. Not approved by this: Flutter implementation, production assets, a finished design system.
- **Open from the final critique (not decided):** 9 pt sub-lines (11 pt proposed); a real 44 pt sort control and the Filter sheet; behaviour at other widths, Dynamic Type and long strings; pending, ruler, selection, empty, loading and error states; four typefaces and their licences; real environment plates, a value-driven shadow and a brand-checked car; contrast of Alloy labels.

## 2026-12-15 · UX architecture

- **O11 · UX architecture (closed by D15).** `ux/04-UX-ARCHITECTURE.md` §11: six decisions (index meaning, Apply + Undo, compare, V-1..V-10, default scene and caption, default entry name) plus Q-05, Q-08–Q-10, Q-12, Q-13 as recommended. Items 1–4 block Editor hi-fi. Approved in D15.

## 2026-12-15 · UX architecture approved

- **D15 · UX architecture approved with all recommendations.** The user approved `ux/04-UX-ARCHITECTURE.md` revision 2 and every recommendation in it. This closes O11. Specifically:
  1. **Index:** keep the approved labels 01 Studio / 02 Edit / 03 Scenes. The hero (newest) entry is the open entry at launch; 02/03 are disabled only on an empty Studio.
  2. **Apply + Undo:** Apply is an optional checkpoint; Export commits pending changes as a revision; one Undo in the Editor header reverts the last Apply group, with a 6 s `UNDONE · n CHANGES | RESTORE` window. No redo or history in MVP.
  3. **Compare:** press and hold the photo shows the original as shot.
  4. **Visual changes V-1 to V-10** to the approved screens (Undo glyph, Filter removed, disabled index items, tappable 44 pt `CUTOUT` rail cell replacing `CAM F34`, `CANCEL` while processing, default-scene caption fix, 11 pt sub-lines, sheet, masthead About link, rename field). This also resolves D14's 9 pt sub-line item (11 pt).
  5. **Default scene and caption:** `05 Graphite cyc · 5600K`; caption = scene name; `PLATE 07` dropped.
  6. **Default entry name:** `Photo · hh:mm`; rename in MVP.
  Also accepted as recommended: Q-05 Export as a sheet (Original, 1:1, 4:5, 9:16); Q-08 social post = share sheet + crops until O6 is decided; Q-09 cutout review + retry, no brush in MVP; Q-10 long-press row sheet; Q-12 plain error language, no codes; Q-13 fixed Kelvin order.
  Unchanged by this: O6 (Garnet relation) stays open; engineering unknowns E-01–E-12 stay unknown; no Flutter, production assets or finished design system.

## 2026-12-16 · Phase 01 core editing (open)

- **O12 · Phase 01 core editing hi-fi (not approved).** 13 states in `ui-hifi/editing/` (editor e01–e07, flow p01–p06), artifact `ui-hifi/editing/index.html`. Independent critic 73.6 → 80.5 (target 90 not reached). Needs the user's approval before Phase 02. Open choices inside it: inactive title-block style, restore time-left rule, dark caption tag on bright photos, outline numerals for disabled values, edge trace in cutout review (none on the V-list); light ruler 0–90°; Export disabled after a failed cutout. Colour grading was not designed: it is not in the approved architecture (D15).

## 2026-12-16 · Orange indicators approved

- **D16 · Orange = what has changed or is live (replaces "one orange per screen" from D10–D12).** The user said orange was too scarce, reviewed the indicator experiment (`ui-hifi/editing/orange/index.html`) and approved the recommended middle version ("do it"). Rule:
  - **Up to 3 orange marks per screen, all about the same change or live process.**
  - **Allowed:** the pending datum in the title block; the ruler segment from was to now and the drag thumb on the active row; the current-value ray + value on the plate annotation (Light); a live process mark + elapsed time (processing); the time-left rule of a restore window.
  - **Not allowed:** large orange numerals or fills (option B rejected), orange outlines on swatches or anything that reads as selection, row marks when more than one row is pending (a single pending row may take one row mark only if the total stays ≤ 3), errors, disabled states, decoration, body text.
  - Must be checked on a non-red car before hi-fi sign-off. O12 (Phase 01 screens) stays open.

## 2026-12-16 · First launch (open)

- **O13 · First-launch experience (superseded by D18).** Proposal in `ui-hifi/onboarding/SPEC.md`: S-17 splash on every launch; first launch only, S-17b ident → S-18 intro of three frames (01 Photo · 02 Cutout · 03 Studio) → T-01 transition into the empty Studio (ST-01). Skip on 01–02. No account or permission prompt. Conflicts with "No tour" in the approved F-01 (D15), so it needs the user's choice: (a) three-frame intro (recommended) or (b) splash → empty Studio only. Approved screens are unchanged; Ledger Refined (D14) and D16 apply as is.

- **D17 · No serif italic in the brand (2026-12-16).** User: "remove this italic from the whole branding" (the Instrument Serif italic "in progress" on the Studio screen). Replaced by Martian Mono 500, 11 pt, uppercase, bone. Instrument Serif removed from every current screen and from CREATIVE-DIRECTION ("Annotation" row). Barlow Condensed 800 italic numerals are not affected. Approved home.png re-rendered; previous version in `ui-hifi/ledger-evo/final/_pre-d17/`.

## 2026-12-16 · First impression (closed by D18)

- **O14 · First impression, one-take journey (approved in D18).** `ui-hifi/first-impression/D-final/` (10 screens), artifact `ui-hifi/first-impression/index.html`. Three treatments explored (A Unveiling 75, B One take 80, C Calibration 77; independent critic), merged on B's spine with C's key-light beat and A's "Your car is next". Critic score 87/100 (target 95 not reached). It supersedes the O13 three-slide intro. No account, no permission prompt before the first photo.

- **D18 · First impression round 3 approved (2026-12-16).** The user approved the ten-screen D-final visual direction (“looks good”). The one-take first launch replaces O13 and amends F-01’s no-tour first use. Skip remains available and returning users go straight to Studio. Matched imagery and motion validation remain open. This approval covers the design only.
