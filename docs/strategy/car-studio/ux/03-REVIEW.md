# 03 · Independent UX review of 01-ARCHITECTURE and 02-INTERACTION-STATES

Status: **review, not a decision.** Reviewer wrote neither document. Nothing here is approved; every resolution below is a recommendation for the user (DECISIONS.md rule).
Inputs: `ux/BRIEF.md`, `ux/01-ARCHITECTURE.md` (A), `ux/02-INTERACTION-STATES.md` (B), `DECISIONS.md` D10–D14, `ui-hifi/ledger-evo/final/{home,editor,library}.png`, `SPEC.md`, `CRITIQUE.md`, `CREATIVE-DIRECTION.md` (palette check).

---

## 1 · Scores (target 95, not inflated)

Scored as **one combined UX package**, because that is what a designer would build from. Per-document notes follow.

| Criterion | Max | Score | Why (specific) |
|---|---|---|---|
| Simplicity & usability | 25 | **18** | A is lean: 5 taps photo → saved image, smart defaults, hold-to-compare, no tour. B piles **seven inputs onto the ruler/readout** (relative drag, fine-tune by dragging 40 pt down, tap ±1, hold auto-repeat, snap, double-tap readout = reset, tap readout = numeric sheet) plus a long-press row menu that duplicates two of them. Undiscoverable and redundant. B's `ERR 101 / 201 / 401` codes are meaningless to a seller and drift toward D5's "meaningless technical annotation". |
| Workflow efficiency | 25 | **19** | A's core loop and Model C Apply (checkpoint, never a gate, Export includes pending) are the right shape. Lost points: the two docs give **three different paths to Export** (A index 03, B header `Export`, B Studio swipe `EXPORT`), **two to Scene library** (B keeps row 01 + tab 03), **two Studio row-action patterns** (A long-press sheet, B swipe). A auto-opens Cutout review on "low confidence or old shadow detected" without marking that detection as unknown. |
| Product coherence | 20 | **11** | The two docs are not one product yet: **screen IDs and state IDs collide** (S-03 = Import in A, Scene library in B; ST-05 = cutout failed in A, HEIC in B; ST-09 = export rendering in A, cutout processing in B), the index means different things, the header right slot differs, "before" differs, and undo granularity differs. A designer cannot build from both as written. |
| Consistency with Ledger (D14) | 15 | **10** | Both respect one-orange, square cells, mono rail, title block grammar, ruler + was. But both propose **changes to approved screens without flagging them as visual changes** (list in §4). B adds new components (bottom undo bar, swipe cells, split-wipe handle, A/B car outlines, hatched error swatch, header ↶ ↷, monthly section headers) and a fourth numbering system (`R08` revisions) next to entry, row and specimen numbers. |
| Completeness & scalability | 15 | **12** | B's state table (28 states incl. Dynamic Type, limited Photos access, app-kill restore, 9 999-entry list) and processing UX (step progress, no fake ETA, cancel keeps entry) are strong. A's MVP/later split is clean. Gaps: no rename flow in A, no first-result loading for scene swatches in A, no definition of what `PLATE 07` means, the default scene name `Studio 04` does not exist in the six-scene library, and scene row numbers become unstable if B's sort cycle (Kelvin ↑/↓/Name) ships. |
| **Total** | 100 | **70** | Below target by 25. Most of the gap is reconciliation, not missing thinking. |

Per document (for reference): **A ≈ 80** (clear, opinionated, honest about MVP; loses on unflagged nav/header changes to approved screens and an unmarked detection assumption). **B ≈ 72** (thorough states and accessibility; loses on gesture bloat, ID collisions, platform assumptions, many new components).

---

## 2 · Contradictions between A and B

| # | Topic | A says | B says | Conflict type |
|---|---|---|---|---|
| X1 | Screen and state IDs | S-01 Studio, S-03 Import, S-04 Processing, S-05 Cutout, S-06 Editor, S-07 Library, S-09 Export; ST-01…11 | S-01 Studio, S-02 Editor, S-03 Library, S-04 Import/processing, S-05 Inspect, S-06 History, S-07 Numeric, S-08 Export; ST-01…28 | Same IDs, different meanings |
| X2 | Bottom index | Remove from Studio; inside an entry relabel to `01 Cutout · 02 Edit · 03 Export` (fallback: keep approved) | Keep `01 Studio / 02 Edit / 03 Scenes` as tabs with per-tab stacks | Navigation model |
| X3 | Header right slot (Editor) | `Export` → `Undo` | `↶ ↷` added left of `Export` | Component + approved screen |
| X4 | Where Scene library lives | Pushed only from row 01; index hidden; `Filter` dropped | Pushed from row 01 **and** tab 03; browse-only with no entry; `Filter`/sort becomes a real control | Redundant path vs single path |
| X5 | Undo granularity | Undo reverts last **revision** (Apply); `was` resets one param before Apply | Undo per **step** (each ruler release); undo after Apply creates a *new pending* reversal; redo; history sheet | Model |
| X6 | Compare "before" | Hold = **original photo** | Hold = **previous revision** by default; original via toggle in S-05 | Meaning of one gesture |
| X7 | Multi-pending title block | `Δ 2 CHANGES · SH · LT` | `Δ SOFTNESS 52 → 64 · +2`; change cell tappable → pending list | Copy + new interaction |
| X8 | Export surface | Full step screen S-09 with 4 format rows, title block `4:5 · 2160 × 2700 · SAVE →` | S-08 Export **sheet**; plus Studio-row swipe `EXPORT` | Surface + redundant path |
| X9 | Studio row actions | Long-press → sheet Duplicate · Delete; undo in **title block** 5 s | Swipe left → Duplicate · Export · Delete, second-tap confirm; **bottom bar** above title block 6 s | Pattern + new component |
| X10 | Processing surface | S-04 Processing screen; back leaves, processing continues | Step ledger in the list area; header `CANCEL`; Editor usable for Scene during processing (ST-28) | Compatible but unmerged |
| X11 | Low-confidence handling | Auto-route to S-05 Cutout review (review only; brush later) | Rail `EDGES 71%` in bone + `CHECK EDGES`, user opens S-05 Inspect with **brush** (labelled proposed) | Auto vs opt-in; brush MVP vs later |
| X12 | Empty Studio copy | One line `Photograph a car. We do the studio.` | Placeholder row `0001 · Your first entry / ADD A CAR PHOTO` | Copy/structure |
| X13 | Apply semantics | Model C: commits all pending as one revision; `USE SCENE` commits scene directly | Same in effect (Apply / Use Scene = revision) | **Agree.** Only the undo layer (X5) differs |

---

## 3 · Reconciliation list (one resolution each)

| # | Recommended single resolution |
|---|---|
| X1 | Adopt **one registry** owned by A (the architecture). Renumber B to: S-01 Studio · S-03 Import · S-04 Processing · S-05 Cutout review (absorbs B's Inspect) · S-06 Editor · S-07 Scene library · S-09 Export · S-11 Entry actions · S-14 History (later) · S-16 Numeric entry (later). Rename B's states `ST-1xx` until merged, then one table. |
| X2 | **Keep the approved index on Studio and Editor (A's fallback), but make 02/03 honest:** disabled without an open entry; 03 opens the library for the current entry only. Do not relabel to Cutout/Edit/Export without user approval, because it changes the words on all three approved screens. Present A's relabel as option B to the user (D-1). |
| X3 | **Keep `Export` in the header** (as approved). Put **one** `Undo` glyph (44 pt) left of it; no redo in MVP. Redo comes with History later. |
| X4 | Library is **pushed from row 01 only** in behaviour; if the index stays, tab 03 is a shortcut to the same pushed screen for the open entry, never browse-only. Remove `Filter` for 6 scenes; make `06 · KELVIN ↑` a **static label**, not a sort cycle (re-sorting renumbers specimens, which breaks "one meaning per number"). |
| X5 | **Revision-level undo only in MVP** (A). Within a pending session the `was` marker / double-tap readout resets a parameter; that is the step-level undo. Undo after Apply restores the previous revision directly (one tap, one result), not a new pending reversal. B's step journal stays as the **autosave** mechanism (ST-23), not as user-facing undo. |
| X6 | Hold = **original photo** (A). It is the question users ask ("what did my photo look like?") and it needs no revision concept. "Vs was" lives only inside the ruler (the was marker already shows it). |
| X7 | Use B's form `Δ SOFTNESS 52 → 64 · +2` (keeps the approved single-change layout). Change cell **not** tappable in MVP; the pending rows themselves show `WAS` in their sub-lines, which is the list. |
| X8 | Export is **one surface: a sheet** (B) reached only from the header `Export`. Content from A: 4 format rows, `SAVE →` title block, pending included automatically (rail `INCLUDES 2 PENDING`), share after save. Drop swipe `EXPORT`. |
| X9 | **Long-press sheet** (A) for Duplicate · Delete; undo-delete shown **in the title block change cell** (`0041 DELETED` · `UNDO`) for 6 s. No swipe cells, no new bottom bar. Accessibility custom actions as B specifies. |
| X10 | Merge: A's S-04 screen *is* the Editor with B's ST-28 behaviour (plate = original, rows 02–04 disabled, Scene choosable, title block `CUTOUT IN PROGRESS`) and B's step ledger in the rail, not the list. Header `CANCEL` only while processing, replacing `Export`. One surface, no extra screen. |
| X11 | **Opt-in, not auto-route** (B): flag in the rail + row note; user taps to open S-05. Auto-routing a user away from a usable result on an unverified score is worse than a flag. Brush stays **later** (A). Only show `EDGES nn%` if the engine reports a score; otherwise hide the field. |
| X12 | A's one line, set in the approved empty plate (B's `NO ENTRIES · PLATE 00` caption). No placeholder row that looks like a real entry. |

---

## 4 · Changes that alter the approved visual identity (D14) — flag to user

Neither document labels these as visual changes. Each needs explicit approval or removal.

| Change | Source | Affects |
|---|---|---|
| Remove bottom index from Studio | A | home.png |
| Relabel index `Cutout / Edit / Export` | A | all three screens |
| Header `Export` → `Undo`; or added `↶ ↷` | A / B | editor.png |
| Drop `Filter` from Library header | A | library.png (reasonable; still a change) |
| Sort label becomes a 44 pt control | B | library.png (critique asked for it; still a change) |
| Ruler band 27 → 48 pt, end labels moved inside | B | editor.png row rhythm |
| 9 → 11 pt mono sub-lines and rail | B | all screens (open item in D14) |
| Title block pinned with Graphite rule over scrolling list | B | all screens |
| Swipe action cells, bottom undo bar, split-wipe handle, A/B car outlines, hatched error swatch, monthly section headers | B | new components, not in the system |
| `R08` revision numbering and `ERR 101` codes | B | adds a 4th and 5th number system to an identity built on "one meaning per number" |

Also flag (pre-existing, both docs inherit): the default scene `STUDIO 04 · CYC · 5600K` in editor.png/home.png is **not one of the six library scenes** (5600K is `05 Graphite cyc`), and `PLATE 07` has no defined meaning.

---

## 5 · Dead ends, redundancy, unsupported assumptions, unconfirmed-as-confirmed

**Dead ends**
- B: tab `03 Scenes` with no entry → `PICK AN ENTRY FIRST` disabled block. A browse screen with no possible outcome.
- B: tab `02 Edit` on empty Studio is disabled (fine), but with entries it silently opens "most recent", a hidden rule.
- A: S-05 for "old shadow / reflection detected" offers no fix in MVP ("cannot be fixed by the user"); the only real actions are Continue or another photo. Acceptable if worded as a disclosure, not a review step.

**Redundant paths**: Export ×3, Scene library ×2, row actions ×2, parameter reset ×3 in B (tap was marker, double-tap readout, long-press menu "Reset to was").

**Unsupported processing / platform assumptions**
- A F-02 branches on "low confidence", "old shadow/reflection detected", "no car / multiple / partial car" without the [?] mark B uses. Each requires a detector nobody has confirmed.
- B ST-12 "tap one of A/B cars" and `KEEP BOTH` require per-instance segmentation.
- B ST-14 `WINDOWS · SEE-THROUGH / TINTED` requires glass segmentation + synthesis.
- B §3: "iOS shake-to-undo and three-finger swipe… free with the standard UndoManager" is not free in Flutter; it needs a platform channel.
- B ST-17 "notify me when done" and ST-27 Android foreground service imply background processing that is only possible if processing is on-device or a server job exists.
- A §4 "Apply is the moment to render full quality" assumes the live preview is a proxy (stated as conditional; fine).

**Unconfirmed items presented as confirmed**
- A marks "Optionally make a social post" as **C**. The source is a Garnet project note; CONTEXT.md says the Car Studio ↔ Garnet relation is **open (O6)**. It is confirmed for the photo tool in BRIEF, so keep C, but add "relation to Garnet open (O6)".
- A marks "Studio = project list" and "Scene library with Use Scene" as C from D14. D14 approves the visual direction, not behaviour; the BRIEF does list them as approved screens, so C is defensible for existence only, not for behaviour.
- B labels the whole title-block section "[C D10–D12]", but the Processing, Disabled, Error and Pending (n) states are new proposals.
- B says `was` stored as a parameter record "resolves D10's open item". It proposes a resolution; D10's item stays open until the user approves.
- Default values (Studio 04, Shadow 52, Light 34°, Reflection 12) in A are read from mock screens; they are placeholders, not tuned defaults.

**Feature bloat for MVP (recommend later)**: numeric entry sheet, fine-tune gesture, hold auto-repeat, long-press row menu, pending-list sheet, history sheet with restore, redo, scene detail long-press, multi-car picker, windows tint, import queue, local notifications, monthly section headers, search.

---

## 6 · Decisions the user must make

| # | Decision | Options | Reviewer recommendation |
|---|---|---|---|
| D-1 | Bottom index meaning | (a) keep approved `Studio/Edit/Scenes`, 02/03 disabled without an entry · (b) relabel to `Cutout/Edit/Export`, no index on Studio | (a) — no visual change; revisit after a prototype |
| D-2 | Editor header right | `Export` only · `Undo` + `Export` · `Undo` only (Export in index) | `Undo` + `Export` |
| D-3 | Apply model | A per-param · B auto-commit · C global checkpoint | C (both docs agree) |
| D-4 | Undo depth in MVP | revision-level · step-level + redo + history | revision-level; history later |
| D-5 | Hold-to-compare shows | original photo · previous revision | original photo |
| D-6 | Export surface and formats | step screen · sheet; which ratios | sheet; Original, 1:1, 4:5, 9:16 |
| D-7 | What "social post" means | share sheet + crop only · captions/overlays/templates · direct posting | share sheet + crop for MVP; define later |
| D-8 | Auto-apply a finished default look after cutout | yes · no (cutout on black) | yes; and pick a default scene that exists in the library |
| D-9 | Cutout fixing in MVP | review + retry only · refine brush | review + retry; brush after measuring flag rate |
| D-10 | Studio row actions | long-press sheet · swipe | long-press sheet |
| D-11 | Approve or reject each visual change in §4 | per item | approve 11 pt labels and a taller ruler band; reject new components and extra number systems |
| D-12 | Error language | coded `ERR 201 · NO CAR FOUND` · plain `NO CAR FOUND · TRY ANOTHER PHOTO` | plain mono, no codes |
| D-13 | Library sorting | fixed Kelvin ↑ · user sort cycle | fixed; numbers stay stable |

**Engineering facts needed (not user taste, but blocking):** on-device vs server processing; latency per step; whether the segmenter returns a confidence score, instance count and frame-touch flags; whether the live preview can run at full resolution.

---

## 7 · Next step

1. User answers D-1 to D-5 (blocking for the Editor states).
2. One author merges A and B into a single doc with the X1 registry and the §3 resolutions; B's state table and accessibility/haptic/contrast sections carry over almost intact.
3. Re-review against this rubric before any hi-fi state screens are drawn.

---

## Review of 04

Scope: `ux/04-UX-ARCHITECTURE.md` alone, same rubric and strictness. 01/02 treated as history only.

### Scores

| Criterion | Max | 01+02 | **04** | Why (specific) |
|---|---|---|---|---|
| Simplicity & usability | 25 | 18 | **22** | Gesture set cut to drag, tap ±1, double-tap reset, hold-to-compare, pinch. Plain error copy, no codes. Lost: the only route to Cutout review is a 24 pt data-rail cell with no button look (R-3). Double-tap on the ruler conflicts with tap ±1 (R-5). Undo has two meanings (R-1). |
| Workflow efficiency | 25 | 19 | **21** | One route per destination, 5 taps, Export includes pending. Lost: a user who never taps Apply keeps the orange datum and `DRAFT · n PENDING` forever, even after export (R-2). At launch the home screen shows two dead index tabs beside a hero entry labelled "in progress" (R-4). For that same user, Undo wipes the whole session. |
| Product coherence | 20 | 11 | **17** | One ID registry, number meanings stated, Apply/Undo/compare unified. Lost: S-04 is both a screen ID and the same thing as ST-07. Entry names are undefined: approved rows say `Coupe · front ¾` and `SEDAN`, which needs a body-type/angle classifier nobody confirmed, and 04 is silent on default names (R-6). |
| Consistency with Ledger | 15 | 10 | **13** | V-1…V-7 is a tight, honest list, and 02's extra components are explicitly rejected. Lost: three changes are missing from the V-list. (a) Five new **sheets** (S-03, S-05, S-09, S-11, Rename); 04 says they "use only existing components", but no sheet exists in the approved screens, and platform sheets are rounded. (b) A tappable masthead link to About on home.png. (c) A text-input field for Rename. |
| Completeness & scalability | 15 | 12 | **13** | 25 states, 11 engineering unknowns each with a fallback, MVP/later split clean. Lost: no post-export state for pending, no default-name rule, no sheet spec, no a11y feedback for disabled tabs beyond a hint. |
| **Total** | 100 | 70 | **86** | +16. Still 9 short of 95. Most of the remaining gap is R-1 to R-4. |

### The three new proposals

| Proposal | Verdict | Problem | Single resolution |
|---|---|---|---|
| **Undo discards all pending before reverting a revision** | Accept with a change | Because Apply is optional, most users will never make a revision. For them, Undo = "erase everything since I opened the entry": one tap, no redo, no confirmation. That is the most destructive action in the app sitting next to Export. It also overlaps double-tap reset. | Keep the rule, but every Undo uses the **same 6 s title-block restore as delete**: `UNDONE · 3 CHANGES \| RESTORE`. No redo glyph and no new component. Also make Export commit pending as a revision (R-2), so Undo has checkpoints even for users who never Apply. |
| **Rename in MVP; default names from date-time** | Accept rename; default naming not specified | 04 does **not** state date-time defaults, so it is missing, not wrong. A date-time title would also repeat the approved DATE column. The approved `Coupe · front ¾` / `SEDAN` titles imply auto classification **[UNKNOWN]**. | Default title = `Photo · 14:02` (capture time from EXIF, else import time); DATE column unchanged. Body-type/angle titles become E-12 (only if a classifier exists). Rename stays in S-11 with a 40-char field. Add the field to the V-list. |
| **Cutout review via the rail `CUTOUT` cell** | Accept the route; fix the affordance | The rail is 24 pt tall (below 04's own 44 pt minimum) and reads as data, not a control. Without detectors it never says `CHECK`, so the only route to S-05 is invisible. It also takes a cell from the approved rail (`CAM F34 · EDGES 98%`) without saying which one. | Give the cell a 44 pt hit area that extends into the plate's top margin. Show the one-time rail hint `TAP CUTOUT TO CHECK` after the first result (same hint pattern as `DRAG THE RULER`). V-4 must state that `CUTOUT` replaces `CAM F34` (CAM has no user meaning) and `EDGES` stays only with a real score. |

### Remaining issues (ranked)

| # | Issue | Resolution |
|---|---|---|
| R-1 | Undo means two things (discard pending, or restore revision) and is irreversible | 6 s `RESTORE` in the title block (above) |
| R-2 | Pending never clears for users who don't Apply; the one orange signal becomes permanent | **Export commits pending as a revision.** The datum clears and the row reads `EXPORTED`. Apply stays an optional mid-session checkpoint |
| R-3 | Cutout review route is hidden and below target size | 44 pt hit area + one-time hint; name the replaced rail cell |
| R-4 | At launch no entry is open, so 02/03 are dead next to a hero marked "in progress"; "disabled" uses the same outline style as "inactive", so taps silently fail | Open entry at launch = the **hero entry** (newest, visible on screen, not a hidden rule). 02/03 are disabled only on an empty Studio, where a tap shows the rail line `ADD A PHOTO FIRST` |
| R-5 | Ruler double-tap vs single tap ±1: every ±1 tap must wait about 300 ms to rule out a double-tap, or the first tap of a reset adds 1 | Double-tap reset **on the readout only**; the ruler keeps tap ±1 with no delay |
| R-6 | Default entry names undefined; approved names need a classifier | `Photo · hh:mm` default; classifier names = E-12 |
| R-7 | Sheets, masthead About link and the Rename field are visual changes not in V-list | Add **V-8 sheet** (square corners, Void fill, 0.5 px Graphite top rule, list-header title, no grabber pill), **V-9** masthead link, **V-10** text field (mono, 0.5 px underline) |
| R-8 | S-04 and ST-07 describe the same thing | Retire S-04; keep ST-07 "processing mode of S-06" |
| R-9 | F-04 `Done` returns to S-06, but the node text says "Studio row shows EXPORTED" | Reword the node: `S-06 · entry marked EXPORTED` |

No contradictions remain between 04's sections on index meaning, header slots, Scene library route, Apply, compare or export surface. Those are resolved.

### V-1 … V-7

| V | Verdict |
|---|---|
| V-1 Undo glyph left of Export | OK. Needs a disabled style (ST-21) that is not orange |
| V-2 Filter removed | OK |
| V-3 Index 02/03 disabled | OK only on an empty Studio (R-4); otherwise drop |
| V-4 Rail `CUTOUT` cell | OK with R-3 (name the replaced cell, 44 pt hit area) |
| V-5 `CANCEL` replaces Undo + Export while processing | OK |
| V-6 Default scene / `PLATE 07` | OK; it corrects inconsistencies in the approved mock, so present it as a fix, not a change |
| V-7 9 → 11 pt mono | OK; already an open D14 item. Re-check that the rail still fits 390 pt with `0042 · CUTOUT · EDGES 98%` at 11 pt |
| Missing | V-8 sheets, V-9 masthead link, V-10 text field (R-7) |

### Mermaid sanity

All five blocks (F-01 to F-05) parse as valid `flowchart TD` syntax. Labels containing `|`, `→`, `<br/>`, `?` or apostrophes are double-quoted. Unquoted labels contain only `·`, `=`, `–` and `/`, which are safe. Edge labels contain no brackets. Node IDs do not use reserved words (`end`, `graph`, `subgraph`). F-01's `"…NEXT · 0001 | NEW ENTRY +"` is safe because it is quoted. No issues except the R-9 wording.

### Minimal decision list (user)

1. **Index (Q-01):** keep the approved labels; open entry at launch = hero entry; 02/03 disabled only on an empty Studio.
2. **Apply + Undo (Q-02, Q-03):** optional Apply; **Export commits pending**; one Undo with a 6 s restore.
3. **Compare (Q-04):** hold shows the original photo.
4. **Visual changes:** approve V-1 to V-7 plus V-8 sheet, V-9 masthead link and V-10 text field.
5. **Default scene and caption (Q-06, Q-07):** `05 Graphite cyc · 5600K`; caption = scene name, drop `PLATE 07`.
6. **Default entry name:** `Photo · hh:mm`, rename in MVP.

Everything else (Q-05, Q-08 to Q-10, Q-12, Q-13) can be approved as recommended in one "accept defaults" answer. Blocking for Editor hi-fi: items 1–4.
