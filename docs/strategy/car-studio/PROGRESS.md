# PROGRESS

## Completed

| Date | Work | Output |
|---|---|---|
| 2026-12-15 | Analysed the reference poster | `handoff/01-reference-analysis.md` |
| 2026-12-15 | Explored three directions in parallel (Telemetry, Darkroom, Atelier) as rendered HTML concept boards | `telemetry/`, `darkroom/`, `atelier/` (`index.html`, `board.png`, `board-cover.png`) |
| 2026-12-15 | Independent critique (81 / 77 / 75), then one fix round on each board | Scores in `handoff/06-comparative-evaluation.md` |
| 2026-12-15 | Built the side-by-side concept gallery | `gallery/index.html`, `gallery/gallery.png`, `build_gallery.py` |
| 2026-12-15 | GPT Astra handoff v1: concept files, shared comparison screen spec and 15 prompts | `handoff/README.md`, `handoff/02`–`07` |
| 2026-12-15 | The user selected Telemetry | `DECISIONS.md` D1 |
| 2026-12-15 | Wrote 12 Midjourney V9 discovery prompts across three levels | `handoff/08-telemetry-midjourney-v9.md` |
| 2026-12-15 | The user ran round 1; 12 images received, scored and reviewed (6 keep, 5 re-roll, 1 reference only); round-2 prompts written | `handoff/09-telemetry-mj-round-1-review.md`, `midjourney/round-1/` |
| 2026-12-15 | Consolidated this handoff package and curated the references folder | `AGENTS.md`, `CONTEXT.md`, `CREATIVE-DIRECTION.md`, `VISUAL-REFERENCES.md`, `DECISIONS.md`, `HANDOFF.md`, `PROGRESS.md`, `references/` |

## Remaining

- [x] Adapt the round-2 prompts with Codex ImageGen and score all results.
- [x] Explore open proposals O1–O3 visually, with and without each proposed rule.
- [x] Produce unbadged versions of F1 and B4 (O5).
- [x] Present a candidate Telemetry v2 moodboard.
- [x] Telemetry v2 approved as the baseline. See D8 for the scope of approval.
- [ ] Settle O6 (Car Studio vs the Garnet brand) and O7 (proof-mode grayscale vs true paint) with the user.
- [ ] Re-score the refined Telemetry against the 90/100 concept gate.
- [x] Explore the shared Shadow editor as three UI concepts.
- [ ] Await user selection before any further product design.

## Never run

- The 15 GPT Astra prompts in `handoff/07` have no results in this project.
- Nobody re-scored the three boards after the fix round.

## 2026-12-15 · Round 2 visual discovery

Reviewed the poster and all 12 curated images. Filed ten original Codex generations in `references/astra-round-1/` (7 keep, 2 controls, 1 rejected for duplicate orange signals). Verified byte equality with generator outputs. Added an editable F3 study. See [scores and recommendations](VISUAL-REFERENCES.md#4-round-2-review--2026-12-15).

[Eight plates and three comparisons](round-2/index.html) · [Public review](https://car-studio-telemetry-r2.vercel.app/) verified in fresh browser contexts at 390 and 1200 px with all images loaded. Separate static Vercel project car-studio-telemetry-r2 in the muzmesh-creative account, no Git integration. Publish only the review HTML with relative paths rebased to references/, round-2 keep and reference-only images, and round-1 E3.

Next, collect O1–O5 decisions individually. No approved rules changed. No UI, Flutter changes or concept rescore.

## 2026-12-15 · Telemetry v2 Shadow UI exploration

The new brief approved the v2 direction and authorized three static UI studies. Completed four passes including alignment and export checks. [Public gallery](https://car-studio-telemetry-ui.vercel.app/) · [Sources and evaluation](ui-exploration/README.md). Independent visual review scored Bench 91, Sector 91 and Roll 92. Gesture usability remains untested.

Verified at 390 and 1280 px in fresh browser contexts. Checked both comparison modes, enlarged navigation, matching top-region pixel hashes and byte-identical public downloads of all three 1179 × 2556 PNGs. Only gallery files were deployed to the separate car-studio-telemetry-ui project under muzmesh-creative. No Flutter changes, commits or production assets. Await the user's choice of A, B or C.

## 2026-12-15 · Collaborative creative review

GPT-6.3 Astra and the existing Claude Opus 5.5 Low agent completed one exchange and challenge cycle via Orca. [Joint visual review](https://car-studio-telemetry-review.vercel.app/) · [Local findings and evidence](creative-review/README.md) · [Proposed brief](creative-review/index.html#brief). Both final scores were 79/100 against the new six-part system rubric. The original 90 target remains unmet. Opus advises against Sector. Astra keeps it as a conditional experiment. No selection was made.

Verified public HTML, all six reused images, score totals and layout at 390 and 957 px. No new mockups, production assets, Flutter or decision changes. Await approval of the brief and choice of one study before testing numeric boundaries, meaningful units, paint fidelity and tyre contact. Defer further screens.

## 2026-12-15 · Secondary typography test

[Interactive comparison](https://telemetry-type-study.vercel.app/) · [Source](type-test/index.html). Bench used only as a fixed type fixture. Compared the existing Martian Mono 400 condensed with full-width 600, IBM Plex Sans Condensed 600 and Inter Tight 600. Recommend Inter Tight 14 px for tools and labels, 12 px for status and scale ends, 18 px upright for small values. Use the italic toggle to isolate labels. Verified public page, desktop and 390 px layouts, font loading and 0/9/64/99/100 boundaries. Await selection. No change to approved typography or UI direction.

2026-12-15 · Apply label in the type test now uses Barlow Condensed 900 at 25 px, up from 700 at 22 px. Verified live at the original 50 px button height.

2026-12-15 · [Apply comparison](https://telemetry-type-study.vercel.app/#action). Tested a 54 px action with Inter Tight Bold, uppercase 18 px with a checkmark or title case 21 px, alongside the previous button. Verified desktop, mobile and temporary Applied feedback. Preview only. No edit is applied to the photo.

## 2026-12-15 · Apply button

Three Apply button concepts written with standalone Astra prompts (`ui-exploration/apply-button-concepts.md`). The user approved Concept 1, Title block (D10). No images were generated and no Flutter code was written. Next, if the user asks: run Prompt 1 on the chosen base screen (A or C) and check states and the 44 pt touch target.

## 2026-12-15 · D10 implemented in the previews

[Interactive Bench](https://telemetry-type-study.vercel.app/#action) and [Bench and Roll exports](https://car-studio-telemetry-ui.vercel.app/). Title block uses a session-local baseline of 52 and pending 64. Confirmed all five states, 64 → 100 after applying 64, and minimum 44 px target at 320 px. Compared both 1179 × 2556 exports against before-d10. Only the button and idle datum changed. Sector is byte-identical. No Flutter, real photo editing or study selection.

2026-12-15 · D11 extends the Title block to 361 × 56 pt in Bench and Roll. Both sliders are neutral. Pixel checks found orange only in the pending button. Sector unchanged.

2026-12-15 · Bench and Roll now use a white enabled APPLY cell with black text and arrow. Public CSS and both gallery exports verified. Only the right cell changed.

2026-12-15 · D12 recorded. Bench and Roll use the same secondary.css as the Inter Tight default in the type test. Re-rendered both screens and compared pixels. The approved button, car and primary values stayed unchanged. Sector remains the earlier study.

## 2026-12-15 · Hi-fi UI exploration (three concepts)

Three high-fidelity mobile concepts inside Telemetry v2, each with Studio, Editor and Scene library screens at 390×844 (rendered at 2x): 01 Ledger (vertical log), 02 Protractor (radial angles), 03 Contact Strip (horizontal tape). Three Opus designer agents and one independent critic; three refinement rounds. Final critic scores: Ledger 82, Protractor 80, Strip 81 (v1 75/71/70, v2 78/77/77). The 90 target was not reached. Files: `ui-hifi/` (`index.html` comparison site, `CRITIQUE.md`, `BRIEF.md`, per-concept `CONCEPT.md`, `_v1/` and `_v2/` snapshots). Earlier explorations untouched. No Flutter, no production assets, no winner selected. Shared gaps: real environment plates, three-pass shadow, measured scene data.

## 2026-12-15 · Ledger evolution

Three evolutions of the Ledger hi-fi concept on the same three screens (`ui-hifi/ledger-evo/`): Refined, Evolved, Experimental. Three Opus designer agents plus the independent critic; new rubric (identity 20, type & composition 25, evolution 20, mobile 20, craft 15; target 95, not reached). Critic scores: baseline 79, Refined 83, Evolved 72, Experimental 75. Recommendation (not a decision): Refined as base plus Evolved's Amount column and Experimental's low-contrast outline numeral on the editor only. Gallery `ui-hifi/ledger-evo/index.html`; `CRITIQUE.md`; per-variation `NOTES.md`. Previous files untouched. No Flutter.

## 2026-12-15 · Ledger — Refined Final

The user selected Ledger — Refined. Consolidated it into one Refined Final direction (`ui-hifi/ledger-evo/final/`): Studio, Editor, Scene library. Three Opus screen designers, a consistency designer and the independent critic; three refinement rounds with snapshots (`_baseline`, `_r1`, `_r2`). Critic scores: baseline 74 → 83 → 88 → final 90 (Studio 90, Editor 91, Library 89); target 95 not reached. Borrowed only Evolved's Amount column and "was 52"; Experimental's outline numeral was tried and removed. Before/after page `final/index.html`; tokens in `final/SPEC.md`; `CRITIQUE.md`; per-screen `*-CHANGES.md`. No Flutter, no production assets, no design system. Awaiting final visual approval.

## 2026-12-15 · Refined Final approved

The user approved Ledger — Refined Final (D14). Next, if the user asks: extract the design system from `ui-hifi/ledger-evo/final/SPEC.md`, resolving the open items listed in D14 first. No Flutter yet.

## 2026-12-15 · UX architecture (proposal)

`ux/01-ARCHITECTURE.md`: product framing, IA and navigation, flows F-01–F-05 (mermaid), editing workflow and Apply model, screen inventory S-01–S-15 with states ST-01–ST-11, MVP vs later, hi-fi design sequence. Key proposals awaiting the user: bottom index becomes the entry's steps (01 Cutout · 02 Edit · 03 Export), Scenes pushed from Editor row 01, no index on Studio, Apply as a global checkpoint (pending never lost; Export includes it). Visual identity unchanged. No decisions recorded.

## 2026-12-15 · UX architecture

UX architecture for Car Studio inside the approved Ledger — Refined Final (D14). Specialist docs `ux/01-ARCHITECTURE.md` (IA, flows, inventory) and `ux/02-INTERACTION-STATES.md` (gestures, compare, undo, 28 states) were reviewed (`ux/03-REVIEW.md`: 70/100, conflicting), consolidated into `ux/04-UX-ARCHITECTURE.md` (86/100), then revised once with the reviewer's eight fixes (revision 2, not re-scored). Gallery `ux/index.html` with flow diagrams `ux/flows/F-01..05.svg`. Visual identity unchanged; ten small visual changes V-1..V-10 listed for approval. No Flutter. Awaiting UX architecture approval.

## 2026-12-15 · UX architecture artifact

Interactive Orca artifact of the UX architecture (no new decisions): sitemap with expandable screen previews, five flow tabs, 5-tap stepper and editing rules, navigation, 15 interactions, 26 states in five tabs plus engineering unknowns, MVP vs later, decision checklist, roadmap. Generated from `ux/04-UX-ARCHITECTURE.md` rev 2 by `ux/build_artifact.py`; copy at `ux/index-artifact.html`. CSS-only interactivity (radio tabs, details), no scripts.

## 2026-12-15 · UX architecture approved

The user approved the UX architecture with all recommendations (D15). Next, if the user asks: hi-fi design in the roadmap order (`ux/04-UX-ARCHITECTURE.md` §13), starting with the Editor states, applying V-1–V-10.

## 2026-12-16 · Phase 01 · Core editing experience

- Brief `ui-hifi/editing/BRIEF.md`. Two Opus design agents + one independent Opus critic, 2 refinement rounds.
- Screens (HTML + PNG, 390×844): `editor/e01-ready … e07-undone` (first result, shadow, light, reflection, hold-to-compare, Applied, Undone + Restore); `flow/p01-processing … p06-scene-used` (cutout running, slow, failed, cutout review sheet, library preview, scene used). Applies V-1, V-2, V-4–V-8 from D15. Round-1 renders kept in `flow/_r1/`.
- Critique `ui-hifi/editing/CRITIQUE.md`: 73.6 → 80.5. Biggest gap: light and reflection don't visibly change the photo (stand-in cutout has a baked black background; not faked).
- Interactive artifact: `ui-hifi/editing/index.html` (+ `build_artifact.py`, `artifact-data.json`); clickable hotspots through the journey.
- Not done: round 3 fixes (p03 plate height, e06 double "Applied", Δ REFLECT wording, sub-line wording). Awaiting approval (O12) before Phase 02.

## 2026-12-16 · Experiment · more orange (not approved)

- The user felt orange was underused. `ui-hifi/editing/orange/` tests "orange = what has changed or is live" (several marks per screen, all pointing at one change or process) against D10–D12. Approved screens untouched; `_build.py` patches copies.
- Screens: e01 (control, 0), e02 (4), e02 option B with orange readout (5), e03 (6), e04 (6), e07 (1), p01 (2), p05 (3). All ≤ 0.53% orange pixels.
- View in `orange/NOTES.md`: keep the ruler segment and thumb, the e03 plate ray, the p01 live clock and the e07 countdown. Drop option B, the p05 swatch outline (reads as selection) and the multi-row markers (dilute the datum). Awaiting the user's decision; D10–D12 unchanged until then.

## 2026-12-16 · D16 orange indicators applied

- User approved the middle orange version (D16). One-orange screens kept in `ui-hifi/editing/_r2-one-orange/`. Applying D16 to all 13 screens in `editor/` and `flow/`, plus a non-red car check.

## 2026-12-16 · D16 applied to Phase 01 screens

- D16 applied in place to `ui-hifi/editing/editor/` and `flow/` (pre-D16 copies in `_r2-one-orange/`; patch `orange/_apply_d16.py`). Marks: e01 0 · e02 2 · e03 3 · e04 2 · e05 2 · e06 0 · e07 1 · p01 2 · p02 2 · p03 0 · p04 0 · p05 2 · p06 0. All PNGs re-rendered and reviewed.
- Non-red check `orange/e03-light-grey-check.png`: the orange ray reads clearly on a grey car.
- Not yet updated: the interactive artifact (`index.html`, `ce-*.png`) still shows pre-D16 screens until `build_artifact.py` is re-run. `flow/_build.py` still emits pre-D16 markup.
- Artifact rebuilt with D16 screens: `ui-hifi/editing/index.html`. Grey-car check passed (`orange/e03-light-grey-check.png`). Note: `flow/_build.py` predates D16; don't re-run it without re-applying `orange/_apply_d16.py`.
- Hosted Orca artifact (internal only, expires 2027-01-14): https://share.orca.dev/a/DB0G9ReC9ZkL — source `ui-hifi/editing/hosted/car-studio-core-editing.html` (1× JPEG screens to fit the 800 KB CLI limit). Update with `orca artifacts update` on the same file.

## 2026-12-16 · First launch audit and proposal (O13)

- Audit: the approved architecture has no splash, welcome or intro; F-01 goes straight to the empty Studio ("No tour", D15). Not in the inventory or the hi-fi sequence.
- Proposed: S-17 splash, S-17b ident, S-18 intro (3 frames: Photo, Cutout, Studio), T-01 transition, ST-27 returning launch, ST-28 reduced motion. Added to `ux/04` §6 and §13 and as an amendment under F-01, all marked [P · O13]; nothing approved was deleted.
- Screens: `ui-hifi/onboarding/` (7 renders, `_build.py`, `_render.sh`, `SPEC.md`). Rendered and inspected; 3 rounds (split registration, headline and rail overflow, ray placement, ident clean-up). Orange per D16: 0/0/0/1/2/0/0.
- Artifact: `ui-hifi/onboarding/index.html`. Awaiting O13 (and O12) approval.

## 2026-12-16 · D17 applied (no serif italic)

- The only rendered use was `in progress` on `ui-hifi/ledger-evo/final/home.html`; now mono upright. Font import removed from final, Phase 01 editing (html + `flow/_build.py`) and onboarding screens. home.png re-rendered and compared with `_pre-d17/home.png`; onboarding re-rendered and its artifact rebuilt. Phase 01 PNGs were not re-rendered (no visible change: the font was loaded but unused).

## 2026-12-16 · First impression (hi-fi, O14)

- Brief `ui-hifi/first-impression/BRIEF.md`. Three Opus design agents in parallel: A-unveiling (11 PNGs), B-one-take (10), C-calibration (10). Independent Opus critic (`CRITIQUE.md`): before (O13) 63 · A 75 · B 80 · C 77.
- Round 2: merged journey `D-final/` (B spine + C light beat + A copy), 10 PNGs, `NOTES.md` (motion, gestures, orange per screen, TEMP images and generation specs), `_compare.png`. Critic round 2: 87/100; 9 of 12 defects fixed, 2 partly; 8 remaining issues listed in CRITIQUE.md and the artifact.
- Not reached: 95. Main blocker is imagery: the key light is faked in CSS until matched key off / 18° / 34° exposures and a pixel-matched as-shot/cutout pair are generated. Budget used: ~45 min (over the 30 min target), 2 refinement rounds.
- Artifact: `ui-hifi/first-impression/index.html` (`build_artifact.py`, `eval.json`). Awaiting creative approval (O14). No Flutter code. Nothing committed.

## 2026-12-16 · First impression round 3 · O14 open

- Revised D-final 04–06, 08 and 10. Full exposure, stable scene and shadow defaults, floor-based ray, single angle, sequential settle and unobstructed returning home. Retained AUTO pending E-04.
- Internal review at ui-hifi/first-impression/index.html and D-final/_r3-compare.png. No independent rescore.
- Five TEMP studies and prompts in ui-hifi/first-impression/gen/. Neither set preserves framing, so the prototype retains its existing images and CSS light. Matched assets, real-time motion review and creative approval remain open.

## 2026-12-16 · D18 approved

User approved the round 3 visual direction in `ui-hifi/first-impression/D-final/`. O14 closed, O13 superseded. Matched imagery and motion validation remain open. Await further direction before implementation.

## 2026-12-16 · D18 motion study

Built ui-hifi/first-impression/motion.html with source in motion/. The approved D-final screens and original review remain unchanged. The launch geometry, background lift, ruler, painted highlights, reflection, handoff to Studio and sequential return now animate. Tested in Chrome with Playwright using touch emulation and desktop controls, including comparison, skip, autoplay and reduced motion. Lighting is simulated on the existing TEMP cutout. Matched assets, physical-device review and motion approval remain open.

## 2026-12-16 · Ledger launch refinement · pending approval

One timing pass in ui-hifi/first-impression/motion/player.js and rebuilt motion.html. The photo begins arriving while the launch corners settle. Removed both fixed holds. Replayed first and returning journeys in the local Orca tab. Chrome checks covered touch interruption, reduced motion, skip and the Studio handoff. Before/after final Studio and returning screenshots were byte-identical. No physical-device or native startup tests. D18 remains the approved baseline.

## 2026-12-16 · Motion overlap cleanup · awaiting creative approval

Replayed motion.html in Orca and inspected Chrome playback at 390×844 and 320×667. Whole-screen blends superimposed the outgoing copy and incoming readout, including in reduced motion. Switched copy in separate phases, delayed the comparison hint, kept the ruler in its own band and composited the departing car over a fixed floor. The rail now reveals complete masthead lines. Narrow review controls have more separation. Rebuilt motion.html and checked first launch, skip, comparison, returning Studio and reduced motion. No physical device testing.

## 2026-12-16 · TEMP studio lighting study · pending approval

motion.html now uses gen/ambient.png for 04–06 with its own floor and tyre contact shadows. Canvas lighting follows the ruler across one fixed frame. The as-shot photo remains a different exposure and is not pixel matched. See lighting-comparison.png. Chrome mobile-sized checks covered 0–90°, 34° snap, compare, skip, playback, reduced motion and returning launch. A faint backdrop join remains. No physical-device verification.

## 2026-12-21 · Vehicle exploration · pending selection

Created first-impression/car-exploration/ with baseline and three existing generated sedan, SUV and truck studies in the cutout screen, rendered at desktop and mobile sizes. Alternatives retain their original white backgrounds and are static review composites. Dark studio treatment and matched scale remain unresolved. Original prototype and assets unchanged. Await selection.

## 2026-12-21 · Vehicle exploration round 2 · pending selection

Created ui-hifi/first-impression/car-exploration-round2/ with the existing red sedan and three Codex-generated fictional alternatives, using the same screen and dark studio framing. Desktop and 390px mobile review screenshots are static composites. A faint horizontal background join remains in some plates. Alternative lighting, actual inventory and physical devices remain unverified. Original prototype and assets unchanged.

## 2026-12-21 · Vehicle comparison review · pending selection

Reviewed the existing round 2 studio studies and built `ui-hifi/first-impression/car-comparison-verified/` with consistent mobile and desktop captures and source notes. The sedan and SUV plate images were composited over the original interface for a consistent export. The preview is static. A faint horizontal backdrop join, slightly different vehicle widths and untested physical-device appearance remain. Existing prototype and default car remain unchanged.

## 2026-12-22 · Phase 01 · O12 round 3 polish (pending approval)

Applied the four HTML/layout round-3 fixes from `ui-hifi/editing/CRITIQUE.md` (`3-B-B`, D16 orange rules preserved):
- `p03-failed.html`: restored 264 pt plate height (`y 112–376`) and moved `Choose another photo` / `Keep original` into a two-cell band at `y 624–680` with `x 195` divider and 12 pt inner padding.
- `e06-applied.html`, `p06-scene-used.html`: right action cell now reads inactive `APPLY` (no double `APPLIED`).
- `e04-reflection.html`, `e05-compare.html`: title-block delta copy updated to `Δ REFLECTION 12 → 24`.
- `e01–e07`, `p04`, `p06`: standardized Light sub-line to `AZIMUTH` and removed row numbers (`01`/`02`) from `p04` recovery actions.

Re-rendered all 10 affected PNGs in headless Chrome at 2×, visually inspected `e04`, `e06`, `p03`, `p04`, `p06`, and rebuilt `ui-hifi/editing/index.html`. Remaining gap from `CRITIQUE.md`: true-alpha cutout stand-in for real light/reflection plate response (E-07); not faked. No independent rescore yet; awaiting O12 approval.
