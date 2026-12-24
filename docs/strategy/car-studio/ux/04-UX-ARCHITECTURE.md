# 04 · UX architecture: Car Studio (consolidated)

**Revision 2 (2026-12-15).** Applies the 8 fixes from "Review of 04" in `03-REVIEW.md`: (1) Undo opens a 6 s `UNDONE · n CHANGES | RESTORE` window; (2) Export commits pending as a revision; (3) rail `CUTOUT` cell gets a 44 pt hit area and a one-time hint, and V-4 names the cell it replaces (`CAM F34`); (4) the hero entry is the open entry at launch, and 02/03 are disabled only on an empty Studio; (5) double-tap reset works on the readout only; (6) default name `Photo · hh:mm`, rename in MVP; (7) V-8 sheet, V-9 masthead About link, V-10 rename field added; (8) S-04 retired (now ST-07 of S-06); F-04 `Done` label fixed. §11 reduced to the reviewer's 6-item list.

Status: **proposal, single source of truth for UX.** Supersedes 01 and 02 where they differ (both stay unchanged as history). Applies every reconciliation in `03-REVIEW.md` §3 and the reviewer recommendations in §6. Nothing here is approved until the user says so (DECISIONS.md rule). Visual identity is locked (D14, Ledger Refined Final); this document decides structure and behaviour inside it.

**Labels.** **[C]** confirmed requirement · **[P]** proposed · **[UNKNOWN]** depends on an unconfirmed engine or platform capability; every such design has a fallback that works without it.
**IDs (one registry, owned by this doc).** Screens `S-xx`, flows `F-xx`, states `ST-xx`, user decisions `Q-xx`, engineering unknowns `E-xx`. 01's screen numbers are kept; 02's numbers are retired.

---

## 1 · Framing

**Job.** "I took an ordinary photo of a car. Make it look studio-shot in under a minute so I can save or send it." Primary user [P]: one person, one car at a time, on a phone (small dealer, private seller, enthusiast). Not a buyer or listing app.

**Core loop.** `Photo → Cutout (auto) → Scene → Tune (shadow · light · reflection) → Export`. A screen that does not move a photo along this loop, or recover from a loop failure, is not MVP.

| Requirement | Status | Source |
|---|---|---|
| Ordinary car photo in; remove background; replace environment; realistic shadows; adjust lighting; professional result | **C** | CONTEXT.md |
| Pick a new background after removal | **C** | Garnet project memory, 2026-12-04 |
| Approved screens exist: Studio (entry list), Editor (Scene/Shadow/Light/Reflection rows, Apply), Scene library (Use Scene) | **C** for existence and look (D14), **P** for behaviour | BRIEF, D10–D14 |
| Title block with one pending change + `APPLY →`; one orange = pending | **C** | D10–D12 |
| iOS + Android (Flutter); no code in this phase | **C** | CONTEXT.md, D4 |
| "Optionally make a social post" | **P, pending O6** (Car Studio ↔ Garnet relation is open). MVP proxy: aspect presets + system share sheet | Garnet memory; O6 |
| Auto defaults, Apply as checkpoint, Undo, hold-to-compare, Export sheet, cutout review | **P** | this doc |
| Accounts, cloud sync, batch, templates, plate blur, AI relight, video, captions/overlays | **P · later** | BRIEF |

**Processing honesty.** Where each step runs, how long it takes and what it can detect are all **[UNKNOWN]** (§12). Rules that hold either way: never block the UI on processing; show step progress and elapsed time, never a fake bar or ETA; the user can always leave and come back; nothing the user imported is ever deleted by a failure.

---

## 2 · IA tree

```
S-01 Studio                         root · entry list · index 01
├── S-03 Import sheet               Photos · Camera
├── S-11 Entry actions sheet        long-press a row: Rename · Duplicate · Delete
├── S-15 About                      masthead link · privacy, licences (text only)
└── Entry 00nn (the "open entry")
    ├── S-06 Editor                 index 02 · rows 01 Scene · 02 Shadow · 03 Light · 04 Reflection
    │   │                           (processing mode = state ST-07, not a screen; S-04 retired)
    │   ├── S-05 Cutout review      from the rail CUTOUT cell
    │   └── S-09 Export sheet       header Export → system share sheet (S-10)
    └── S-07 Scene library          index 03, or Editor row 01 (same screen)
```

**One meaning per number.** `0042` = entry · index `01–03` = section · Editor `01–04` = parameter · Library `01–06` = scene specimen (fixed Kelvin order, never re-sorted). No revision numbers, no error codes.

---

## 3 · Navigation architecture

### Bottom index (approved labels kept)

| Item | Empty Studio (no entries) | Any entry exists |
|---|---|---|
| 01 Studio | active | returns to the list; the entry stays open |
| 02 Edit | **disabled**: a tap shows the rail line `ADD A PHOTO FIRST`; a11y "Edit, unavailable, add a photo first" | S-06 for the open entry |
| 03 Scenes | **disabled** (same) | S-07 for the open entry, never browse-only |

"Open entry" = at launch, the **hero entry** (the newest, visible on screen); afterwards, the entry last opened. Deleting it makes the next hero entry the open entry.

### One route per destination

| Destination | Route | Second route (same screen, same behaviour) |
|---|---|---|
| Entry | tap its row in S-01 | index 02 once open |
| Scene library | Editor row 01 | index 03 |
| Export | Editor header `Export` | none (Studio swipe and index routes removed) |
| Cutout review | Editor rail `CUTOUT` cell (44 pt hit area into the plate's top margin; one-time hint `TAP CUTOUT TO CHECK`) | none (never auto-opened) |
| Undo | Editor header `Undo` | none (no shake, no gesture-only undo) |
| Entry actions | long-press Studio row | VoiceOver/TalkBack custom actions |

### Header slots

| Screen | Left | Right |
|---|---|---|
| S-01 Studio | masthead (approved) | approved slot unchanged |
| S-06 Editor | `‹` back | **`Undo` glyph (44 pt) + `Export`** · while processing: `CANCEL` replaces both |
| S-07 Library | `‹` back | `Filter` **removed** (6 scenes) |

### Back (iOS chevron = iOS edge swipe = Android system/predictive back)

| From | Goes to | Pending changes |
|---|---|---|
| S-06 (incl. processing mode) | S-01 | kept as draft, no dialog; processing continues if the platform allows (E-08) |
| S-07 | S-06 | a previewed but unused scene is discarded; the draft is untouched |
| S-05, sheets | the screen that opened them | untouched |
| S-01 | exits (Android) | — |

---

## 4 · Flows

### F-01 · First use

```mermaid
flowchart TD
  A[Launch] --> B["S-01 empty · ST-01<br/>Photograph a car. We do the studio.<br/>NEXT · 0001 | NEW ENTRY +"]
  B -->|NEW ENTRY| C[S-03 Import sheet]
  C -->|Photos| D[System photo picker]
  C -->|Camera| E{Camera allowed?}
  E -->|yes| F[System camera]
  E -->|no| G["ST-04 Camera is off · Open Settings · Use Photos"]
  G --> D
  D --> H[F-02]
  F --> H
```

No tour, no account. Two one-time hints in the rail: `DRAG THE RULER`, `HOLD PHOTO · ORIGINAL`.

> **Proposed amendment (O13, 2026-12-16, not approved):** before `A[Launch]`, add S-17 Splash (every launch) and, on first launch only, S-17b ident → S-18 Intro 01 Photo · 02 Cutout · 03 Studio (Skip on 01–02, Start on 03) → T-01 transition → ST-01. Returning launches: S-17 → S-01 with the open entry. Still no account and no permission prompt before the first photo. Spec and screens: `ui-hifi/onboarding/SPEC.md`. If approved, this replaces "No tour" above.

### F-02 · Import → cutout → first result

```mermaid
flowchart TD
  A[Photo chosen] --> B["Entry created at once<br/>S-06 in processing mode · ST-07<br/>photo shown as shot · steps + elapsed time in rail"]
  B -->|Back| S["S-01 · row: CUTOUT · 00:14"]
  B -->|CANCEL| K["Entry kept as ORIGINAL ONLY"]
  B --> C{Cutout}
  C -->|done| D["Defaults applied automatically<br/>first finished result in S-06"]
  C -->|failed / timeout / offline| X["ST-09 Couldn't cut out the car<br/>Try again · Choose another photo · Keep original"]
  D --> R{"Engine flags a problem?<br/>UNKNOWN"}
  R -->|no flag or no detector| E[Ready to tune or export]
  R -->|flag| F["Rail CUTOUT cell reads CHECK · user may open S-05"]
  F --> E
  E -.->|first result only| H["One-time rail hint TAP CUTOUT TO CHECK"]
```

### F-03 · Edit loop

```mermaid
flowchart TD
  A[S-06 Editor] -->|row 01 or index 03| L[S-07 Library · tap = live preview]
  L -->|USE SCENE| V[New revision · back to S-06]
  L -->|Back| A
  A -->|row 02–04| R["Row active · ruler + was marker"]
  R --> P["Drag / tap ±1 · live preview<br/>title block pending · orange datum"]
  P -->|double-tap readout| W[That parameter back to was]
  P -->|other rows| R
  P -->|APPLY| V
  V --> A
  A -->|Undo| U["Revert last group<br/>title block UNDONE · n CHANGES | RESTORE · 6 s"]
  U -->|RESTORE| A
  U --> A
  A -->|hold photo| O[Original photo while held]
  O --> A
```

### F-04 · Export / share

```mermaid
flowchart TD
  A[Editor header Export] --> B["S-09 sheet · formats<br/>01 Original · 02 Square 1:1 · 03 Portrait 4:5 · 04 Story 9:16<br/>rail: INCLUDES 2 PENDING when relevant"]
  B -->|"SAVE →"| C[ST-15 Saving]
  C -->|ok| D["ST-16 Saved to Photos · Share<br/>pending committed as a revision"]
  C -->|fail| E["ST-17 Not saved · reason · Try again · Save smaller"]
  D -->|Share| F[S-10 system share sheet]
  D -->|Done| G["S-06 · entry marked EXPORTED"]
```

### F-05 · Return and manage

```mermaid
flowchart TD
  A[Launch] --> B["S-01 · hero = newest entry = open entry"]
  B -->|tap row| C{Entry state}
  C -->|processing| D[S-06 processing mode]
  C -->|draft| E[S-06 · pending restored]
  C -->|applied / exported| F[S-06 at last revision]
  B -->|long-press row| G[S-11 Rename · Duplicate · Delete]
  G -->|Delete| H["Row removed · title block: 0041 DELETED | UNDO · 6 s"]
  G -->|Duplicate| I[New entry, same photo and settings]
  G -->|Rename| J["Rename field · 40 chars · V-10"]
```

---

## 5 · Core editing workflow

### Tap count (photo already on the phone)

| # | Tap | Where |
|---|---|---|
| 1 | `NEW ENTRY +` | S-01 |
| 2 | Photos | S-03 |
| 3 | the photo | system picker |
| — | cutout + defaults run automatically | S-06 |
| 4 | `Export` | S-06 header |
| 5 | `SAVE →` (format = last used; first time 4:5) | S-09 |

**5 taps, no required decisions.** New scene: +2 (row 01, a scene) +1 `USE SCENE`. Tuning: a drag, Apply optional.

### Rules

| Topic | Rule |
|---|---|
| Defaults [P] | After cutout, apply one existing library scene (Q-06), a contact shadow, light 34°, reflection 12. A cutout on black is not a result. Values are placeholders until tuned |
| Pending | Any parameter differing from the last revision. Preview is always live; switching rows never asks anything |
| Apply [P, model C] | **Optional mid-session checkpoint.** Commits all pending changes as one revision. Not a gate: pending is autosaved with the entry |
| Export commits [P] | A successful save **commits pending as a revision**: the orange datum clears and the entry reads `EXPORTED`. Users who never tap Apply still get checkpoints |
| Use Scene | The library's Apply: commits the scene as its own revision. Rule: every title block commits what its screen shows |
| Title block copy | 1 change: `Δ SOFTNESS 52 → 64`. Several: `Δ SOFTNESS 52 → 64 · +2` (last change + count). One orange datum either way. Change cell not tappable in MVP; the pending rows show `WAS 52` in their sub-lines |
| was | Value at the last revision; before any revision, the default (`DEFAULT 52`). Shown as the ruler marker. Proposed answer to D10's open item, needs approval |
| Undo [P] | One `Undo` in the Editor header. Unit = one group (Apply, Use Scene or Export revision). If pending changes exist, Undo discards them all (back to was); otherwise it restores the previous revision. **Every Undo opens a 6 s restore window in the title block: `UNDONE · 3 CHANGES \| RESTORE`** (same pattern as delete). Disabled when nothing to undo. **No redo, no history in MVP** |
| Per-parameter reset | Double-tap the **readout** (large number) → was. Not on the ruler, so tap ±1 has no delay. The only step-level undo |
| Default name [P] | `Photo · 14:02` (capture time from EXIF, else import time). DATE column unchanged. Rename in MVP (S-11, 40 chars). Body-type/angle names (`Coupe · front ¾`) only if a classifier exists (E-12) |
| Compare | Press and hold the photo = **original photo, as shot**. Caption reads `ORIGINAL · AS SHOT` while held. Screen-reader toggle "Show original" |

---

## 6 · Screen inventory

| ID | Screen | Purpose | Entry | Priority | In Ledger Final |
|---|---|---|---|---|---|
| S-01 | Studio | list entries, start one | launch; index 01; back | MVP | **yes** (+ ST-01 empty variant) |
| S-03 | Import sheet | Photos or Camera | `NEW ENTRY +` | MVP | no |
| S-05 | Cutout review | look closely at edges; Try again · Choose another photo · Keep | Editor rail `CUTOUT` cell (44 pt hit area) | MVP (review only) | no |
| S-06 | Editor | tune, Apply, compare, Undo | row tap; index 02 | MVP | **yes** (+ Undo glyph) |
| S-07 | Scene library | preview and choose a scene | Editor row 01; index 03 | MVP | **yes** (− Filter) |
| S-09 | Export sheet | format, save, share | Editor header `Export` | MVP | no |
| S-10 | System share sheet | send / post | S-09 after save | MVP (system UI) | n/a |
| S-11 | Entry actions sheet | rename (V-10 field), duplicate, delete | long-press Studio row | MVP | no |
| S-15 | About | privacy, licences | Studio masthead link (V-9) | MVP (text only) | no |
| S-13 | Cutout brush | manual edge repair | S-05 | Later | no |
| S-14 | History | browse and restore revisions, redo | S-06 | Later | no |
| S-16 | Numeric entry | type an exact value | readout | Later | no |
| S-12 | Scene filter / sort | many scenes | S-07 | Later (when scenes > 12) | no |
| S-17 | Splash **[P · O13]** | native launch screen, plate mark | every cold launch | MVP (platform) | no |
| S-17b | Ident **[P · O13]** | first-launch motion, mark opens into the welcome photo | first launch only | MVP | no |
| S-18 | Intro 01 Photo · 02 Cutout · 03 Studio **[P · O13]** | show the core loop once; Skip / Start | first launch only | MVP | no |
| T-01 | Intro → Studio transition **[P · O13]** | plate shrinks into the ST-01 plate; title block and index stay in place | Start / Skip | MVP | n/a (motion) |

S-04 is retired: processing is ST-07 of S-06. New MVP surfaces (S-03, S-05, S-09, S-11, S-15) reuse ledger rows, title block, photo plate and data rail, plus one new component, the **sheet** (V-8). The rename field is V-10.

---

## 7 · Interaction and gesture spec

| Element | Input | Result |
|---|---|---|
| Editor row 01 | tap | opens S-07 |
| Editor rows 02–04 | tap | row becomes active, ruler shows; previous active row collapses (one open) |
| Ruler (active row) | horizontal drag | relative change, ~3 pt per unit, after 8 pt horizontal slop; tick haptic per unit (every 5 when fast); hard stop at 0/100 |
| Ruler | tap left / right of marker | −1 / +1 |
| Readout (large number) | double-tap | reset to was (detent haptic). The ruler itself has no double-tap |
| Ruler | screen reader | adjustable slider: "Shadow softness, 64 percent, was 52"; swipe up/down ±1; custom action "Reset to was" |
| Ruler hit area | — | whole active row + band (invisible enlargement; band unchanged). Android: gesture-exclusion rect on the band only |
| Photo plate | press and hold (150 ms, < 6 pt movement) | original photo while held; release returns |
| Photo plate | pinch / double-tap | zoom 1–4× / toggle 1× ↔ 2.5× (S-05 up to 6×) |
| Rail `CUTOUT` cell | tap (44 pt hit area, extends into the plate's top margin) | opens S-05. One-time hint after the first result: `TAP CUTOUT TO CHECK` |
| Title block action | tap | Apply / Use Scene / New entry. No change: inert with a one-line reason, never silent |
| Header `Undo` | tap | revert last group; 6 s `UNDONE · n CHANGES \| RESTORE` (§5) |
| Studio row | tap / long-press | open entry / S-11 sheet (same actions as screen-reader custom actions) |
| Scene row | tap | live preview, title block pending `SC 5600 → 3200K` |
| Index | tap | §3; tapping the active item scrolls to top |

Targets ≥ 44 pt (iOS) / 48 dp (Android). Motion: 120 ms micro, 220 ms structural, platform push/pop; reduced motion = crossfade or instant. Orange only for the pending datum; never for errors, selection or the ruler. Removed from 02: fine-tune drag, hold auto-repeat, snap detents, tap-readout numeric sheet, row long-press menu, swipe cells, split wipe, shake undo.

---

## 8 · States and edge cases

Copy is shown in the approved mono uppercase. Plain words, no codes. Every error has a next action.

| ID | State | Where | Shows | Next action |
|---|---|---|---|---|
| ST-01 | Empty Studio | S-01 | empty plate `NO ENTRIES`, one line "Photograph a car. We do the studio.", title block `NEXT · 0001 \| NEW ENTRY +` | New entry |
| ST-02 | Row status | S-01 | sub-line `CUTOUT · 00:41` · `DRAFT · 2 PENDING` · `ORIGINAL ONLY` · `EXPORTED` | open |
| ST-03 | Photos access off / limited | S-03 | `PHOTOS ACCESS IS OFF` (limited: picked subset + `MANAGE ACCESS`) | Open Settings · Camera |
| ST-04 | Camera off | S-03 | `CAMERA IS OFF` | Open Settings · Use Photos |
| ST-05 | File can't be used | S-03 | `THIS FILE TYPE ISN'T SUPPORTED · USE JPG, HEIC OR PNG`. HEIC, P3, Live Photo accepted silently | Choose another |
| ST-06 | Size | S-06 | very large: downscaled silently, original kept for export. Small (< 1 600 px [P]): `LOW RESOLUTION · EXPORT UP TO 1024 PX`, never blocks | Continue |
| ST-07 | Cutout running (processing mode; replaces S-04) | S-06 | photo as shot; rail `STEP 2/4 · CUTOUT · 00:12`; rows 02–04 disabled `AFTER CUTOUT`; row 01 choosable; title block disabled `CUTOUT IN PROGRESS`; header `CANCEL` | Wait · Back · Cancel (keeps entry) |
| ST-08 | Cutout slow | S-06 | > 8 s `TAKING LONGER · YOU CAN LEAVE`; Studio row keeps the timer | Back to Studio |
| ST-09 | Cutout failed (error, timeout, offline) | S-06 | `COULDN'T CUT OUT THE CAR` + cause only if known (`NO CONNECTION`, `TOO DARK`) | Try again · Choose another photo · Keep original |
| ST-10 | Cutout may be wrong [UNKNOWN detectors] | S-06 → S-05 | if the engine reports it: rail `CUTOUT · CHECK` and a one-line note (`CHECK THE EDGES`, `CAR TOUCHES THE FRAME`, `MORE THAN ONE CAR`, `NO CAR FOUND`). Without detectors: rail always reads `CUTOUT`, tappable; the user judges by eye | S-05: Try again · Choose another photo · Keep |
| ST-11 | Title block | S-06, S-07 | No change · Pending 1 · Pending n · Pressed · Saving (only if Apply renders, [UNKNOWN]) · Applied (1.2 s) · Disabled (reason) · Error `COULDN'T APPLY · TRY AGAIN` (pending kept) | per state |
| ST-12 | Ruler | S-06 | active · dragging · at was (marker fills) · at limit (reject haptic) | — |
| ST-13 | Preview slow | S-06, S-07 | readout updates at once; after 2 s photo caption `UPDATING PREVIEW` | keep editing |
| ST-14 | Scene didn't load | S-07 | swatch empty, sub-line `DIDN'T LOAD · TAP TO RETRY` | Retry |
| ST-15 | Export saving | S-09 | `SAVING · 00:03` | Cancel |
| ST-16 | Export saved | S-09 | `SAVED TO PHOTOS · 2160 × 2700`; pending committed as a revision, datum clears, entry `EXPORTED` | Share · Done |
| ST-17 | Export failed | S-09 | `NOT SAVED · STORAGE FULL` (or `NO PERMISSION TO SAVE`); checked before writing, never a half file | Try again · Save smaller · Settings |
| ST-18 | Offline (only if server processing) | all | rail `OFFLINE`; imports wait `WAITING FOR CONNECTION`; editing of finished entries works | auto-resume |
| ST-19 | App closed mid-edit | S-06 | draft autosaved per change; reopen shows `DRAFT RESTORED · 2 PENDING`; interrupted cutout restarts | — |
| ST-20 | Entry deleted | S-01 | title block `0041 DELETED \| UNDO` for 6 s | Undo |
| ST-21 | Undo | S-06 | after Undo: title block `UNDONE · 3 CHANGES \| RESTORE` for 6 s. Nothing to undo: glyph disabled (Alloy, never orange) | Restore |
| ST-22 | Long names | S-01, S-06 | one line, middle truncation; number never truncated; full name in a11y label | — |
| ST-23 | Many entries | S-01 | lazy list, thumbnails decoded at display size; 4-digit numbers to 9999 | — |
| ST-24 | Large text | all | rows grow from 56 pt; sub-lines wrap to 2; title block cells stack at the largest sizes; hero numerals capped | — |
| ST-25 | App backgrounded during cutout | S-06 | continue if the platform allows (E-08), else `PAUSED · RESUMES WHEN OPEN` | reopen |
| ST-26 | Index tap on empty Studio | S-01 | 02/03 disabled; tap shows rail line `ADD A PHOTO FIRST` | New entry |

---

## 9 · MVP vs future

| MVP | Later |
|---|---|
| Import (picker + camera), permissions | Cutout brush (S-13), after measuring how often cutouts are flagged or retried |
| Auto cutout, processing mode, Try again / Keep | Revision history, redo (S-14) |
| Auto defaults | Numeric entry (S-16), fine-tune gestures |
| Scene library (6, fixed order) | Scene filter/sort, custom scenes |
| Shadow, Light, Reflection rulers | Multi-car selection, glass tint, old-shadow removal (need detectors) |
| Apply checkpoint, one Undo, double-tap reset, hold-to-compare | Social post beyond share sheet: captions, overlays, templates, direct posting (O6) |
| Export sheet: 4 ratios, save, system share | Accounts, cloud sync, batch, presets, plate blur, AI relight, video |
| Entry list, rename, duplicate, delete, local autosave | Search, monthly grouping, notifications |
| Cutout review S-05 (look + actions), About | Import queue |

---

## 10 · Visual-identity impact (each needs approval)

Kept to the minimum. Everything else reuses approved components unchanged.

| # | Change | Screen | Why |
|---|---|---|---|
| V-1 | `Undo` glyph (44 pt) left of `Export` | editor.png | one undo needs a home |
| V-2 | `Filter` removed from header | library.png | 6 scenes; avoids a dead control. `06 · KELVIN ↑` stays a static label |
| V-3 | Index 02/03 shown disabled **only on an empty Studio** | home.png (empty variant) | no dead tabs |
| V-4 | Rail cell `CUTOUT` (or `CUTOUT · CHECK`) **replaces `CAM F34`** (no user meaning); 44 pt hit area into the plate's top margin; one-time hint `TAP CUTOUT TO CHECK`. `EDGES nn%` stays only with a real score | editor.png | route to S-05 that works without detectors |
| V-5 | Header `CANCEL` replaces Undo/Export while processing | editor.png | one exit during processing |
| V-6 | **Fix, not a change:** default scene caption `STUDIO 04 · CYC · 5600K` is not in the library; use `05 Graphite cyc · 5600K`. Caption = scene name; drop `PLATE 07` | editor.png, home.png | corrects the approved mock |
| V-7 | Mono sub-lines and rail 9 → 11 pt (check the rail still fits 390 pt with `0042 · CUTOUT · EDGES 98%`) | all | legibility; already open in D14 |
| V-8 | **Sheet** component: square corners, Void fill, 0.5 px Graphite top rule, list-header title, no grabber pill | new (S-03, S-05, S-09, S-11) | platform sheets are rounded; none exists in the approved screens |
| V-9 | Tappable masthead link to About | home.png | store requirement (privacy, licences) |
| V-10 | Text field for Rename: mono, 0.5 px underline | new (S-11) | rename in MVP |

**Rejected from 02 (not proposed):** swipe cells, bottom undo bar, split-wipe handle, A/B car outlines, hatched error swatch, monthly section headers, `R08` revision numbers, `ERR` codes, redo glyph, 48 pt ruler band, pinned title-block rule.

---

## 11 · Decisions for the user

Six decisions. Items 1–4 block Editor hi-fi.

| # | Decision | Recommendation |
|---|---|---|
| 1 | Index (Q-01) | keep approved labels; open entry at launch = hero entry; 02/03 disabled only on an empty Studio |
| 2 | Apply + Undo (Q-02, Q-03) | optional Apply; Export commits pending; one Undo with a 6 s restore |
| 3 | Compare (Q-04) | hold shows the original photo |
| 4 | Visual changes | approve V-1 to V-10 |
| 5 | Default scene and caption (Q-06, Q-07) | `05 Graphite cyc · 5600K`; caption = scene name, drop `PLATE 07` |
| 6 | Default entry name | `Photo · hh:mm`; rename in MVP |

**Accept as recommended in one answer:** Q-05 export as a sheet (Original, 1:1, 4:5, 9:16) · Q-08 social post = share sheet + crops until O6 is decided · Q-09 cutout review + retry, no brush · Q-10 long-press row sheet · Q-12 plain error language, no codes · Q-13 fixed Kelvin order.

---

## 12 · Engineering unknowns

| # | Unknown | Design works without it by |
|---|---|---|
| E-01 | Cutout on-device or server | step progress + elapsed time; ST-18 only if server |
| E-02 | Latency per step (cutout, scene composite, shadow, light, export) | never blocking; leave-and-return; ST-08, ST-13 |
| E-03 | Real progress reported | step text only; no bar unless real |
| E-04 | Confidence score | hide `EDGES nn%`; rail `CUTOUT` always tappable |
| E-05 | No-car / multiple-car / partial-car / old-shadow / glass detection | user judges in S-05; Try again / Choose another photo / Keep |
| E-06 | Live preview resolution and frame rate | preview may be a proxy; readout always immediate; Apply/Export render full quality (ST-11 Saving) |
| E-07 | Relight capability (2D adjust vs real relight) | call it "Light"; never promise relight |
| E-08 | Background processing (iOS limits; Android foreground service) | `PAUSED · RESUMES WHEN OPEN` |
| E-09 | HEIC decoding on all Android devices; max input size | ST-05, ST-06 |
| E-10 | Storage per entry (original + mask + thumbnails) | parameters stored, not pixels; free-space check before export |
| E-11 | Flutter haptics and accessibility slider fidelity per platform | buttons and custom actions always present; haptics optional |
| E-12 | Body-type / angle classifier for entry names | default `Photo · hh:mm`; rename |

---

## 13 · Hi-fi design sequence

After §11 items 1–4 are answered. Design each screen with its states; check against `final/SPEC.md` tokens and one-orange.

1. **S-06 Editor states:** ST-11 title block (all), ST-12 ruler, ST-21 Undo + restore window, hold-to-compare, rail `CUTOUT` cell + hint.
2. **S-06 processing mode (ST-07) + S-05 cutout review:** ST-07–ST-10, with and without detectors; V-8 sheet spec.
3. **S-09 Export sheet:** ST-15–ST-17, share, export-commits-pending.
4. **S-01 Studio:** ST-01 empty + ST-26 disabled index, ST-02 row statuses, ST-20 delete undo, V-9 masthead link; S-11 sheet with V-10 field.
5. **S-03 Import sheet:** ST-03–ST-06.
6. **S-07 Library variant:** Filter removed, ST-14, pending preview.
7. **S-15 About;** then large-text (ST-24) pass across all screens.

**Proposed addition (O13, 2026-12-16, not approved):**

0. **First launch** (S-17 splash, S-17b ident, S-18 intro 01–03, T-01, ST-27 returning launch, ST-28 reduced motion). Concept screens exist in `ui-hifi/onboarding/`; if approved, they are refined after Phase 01 approval and before step 4, so that ST-01 (step 4) is designed as the landing of T-01.
