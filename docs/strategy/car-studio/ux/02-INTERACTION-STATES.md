# 02 · Interaction, gestures and states (Ledger — Refined Final)

Status: **proposal for review.** Nothing here is approved until the user approves it (see `DECISIONS.md`). Visual identity is locked by D14; this document only specifies behaviour inside it.
Sources: `ux/BRIEF.md`, `CONTEXT.md`, `DECISIONS.md` (D10–D14 + open items), `CREATIVE-DIRECTION.md`, `ui-hifi/ledger-evo/final/{SPEC,CRITIQUE}.md`, `home.png`, `editor.png`, `library.png`.

Labels used below:
- **[C]** confirmed requirement (CONTEXT / BRIEF / D10–D14).
- **[P]** proposed by this document.
- **[?]** depends on an unknown engine fact (on-device or server, latency, confidence output). Design covers both cases.

Screen IDs: S-01 Studio (home.png), S-02 Editor (editor.png), S-03 Scene library (library.png). New surfaces are [P]: S-04 Import / processing, S-05 Inspect (compare + refine), S-06 History sheet, S-07 Numeric entry sheet, S-08 Export sheet.

---

## 0 · Global interaction tokens [P]

| Token | Value | Notes |
|---|---|---|
| Min target | 44 × 44 pt (iOS) / 48 × 48 dp (Android) | Rows are 56 pt, so they already pass. The index is 80 pt. Header actions (Export, Filter, back) need 44 pt hit boxes even though the glyphs are smaller. |
| Press feedback | Immediate (< 1 frame). Row: Carbon `#0E0F11` fill. Bone cell: inverts to Alloy fill | No ripple, no scale bounce (square, engineered identity) |
| Motion: micro | 120 ms, ease-out | Value readouts, before/after crossfade, pressed state |
| Motion: structural | 220 ms, standard ease (0.2, 0, 0, 1) | Row expand/collapse, title-block state change |
| Motion: screen | Platform default push / pop (≈ 350 ms iOS, ≈ 300 ms Android) | Don't override system navigation |
| Confirmation hold | 1 200 ms | "Applied" and "Exported" states, then return to rest |
| Reduced motion (iOS Reduce Motion / Android "Remove animations") | All movement becomes a ≤ 100 ms crossfade or an instant change. No sweeps, no animated progress fill (step text only) | Haptics stay on (they are not motion) |
| Haptics (Flutter `HapticFeedback` / platform APIs) | **Tick** = selection click (iOS `UISelectionFeedbackGenerator`, Android `CLOCK_TICK`/`SEGMENT_TICK`). **Detent** = light impact. **Commit** = medium impact / Android `CONFIRM`. **Reject** = notification error / Android `REJECT` | Ticks rate-limited to ≤ 1 per 30 ms. Respect system haptic setting |
| Orange `#FF4F12` | Only the pending datum in the title block [C, D11–D14] | The ruler, selection and errors never use orange. Errors use bone text + a mono `ERR` code, not red (no second accent colour exists) |

---

## 1 · Gesture and interaction spec per component

### 1.1 Ledger row (Editor parameter rows 01–04, Studio rows, generic)

| Input | Result | Feedback | Target |
|---|---|---|---|
| Tap (Editor 02–04, collapsed) | Row becomes **active**: numeral turns bone, readout grows 32 → 60 pt, the ruler band expands under it. Previous active row collapses (accordion, one open) | 220 ms expand; Tick haptic | Whole row 56 × 358 pt |
| Tap (active row title area) | Collapses the ruler; readout returns to 32 pt | 220 ms | Same |
| Tap (Editor 01 Scene) | Opens S-03 Scene library (Scene is categorical, so it has no ruler) | Push | Same |
| Tap (Studio row) | Opens that entry in S-02 Editor | Push | 56 × 358 pt |
| Long-press (Editor row) [P] | Context menu: Reset to was · Reset to scene default · Type value | Detent haptic at 400 ms | — |
| VoiceOver / TalkBack | Row is one element: "Shadow softness, 64 percent, was 52. Adjustable." Swipe up/down = ±1 (see 1.2). Double-tap = expand | — | — |

Scroll: the list scrolls; the **title block stays pinned** above the index with a 0.5 px Graphite rule when content is under it [P]. 12 pt bottom inset so the last row can clear it.

### 1.2 Drag ruler (active row; "was" marker)

The critique notes the ruler band is only ≈ 27 pt. **The whole active row plus band (≈ 56 + 48 pt) is the drag surface** [P]; band height raised to 48 pt by moving the end labels inside it.

| Input | Behaviour | Haptic / motion |
|---|---|---|
| Horizontal drag anywhere on active row + band | **Relative** drag (no jump to the finger). Begins after 8 pt horizontal slop and when |dx| > |dy|, so vertical list scroll still works | Tick per **unit**. At fast velocity (> 40 units/s) only major ticks (every 5) tick, so haptics don't buzz |
| Gain | 1 unit ≈ 3 pt of finger travel (full 0–100 ≈ 300 pt, roughly the ruler width) | Readout updates every frame; plate re-renders live if the engine can (see ST-14 for slow preview) |
| Fine-tune | While dragging, move finger ≥ 40 pt **down**, away from the ruler: gain becomes 1 unit / 12 pt (×¼). Sub-line changes to `FINE ×¼` | Detent on mode change |
| Tap left / right of the current marker | −1 / +1 | Tick; readout steps |
| Hold left / right of the marker | Auto-repeat ±1 at 8/s after 400 ms, accelerating to ±5 at 1.5 s | Tick per step |
| Snap | Magnetic detents at **was** value, scene default, 0 and 100: when released within ±2 units at low velocity, snaps | Detent haptic at snap. Was marker briefly fills bone (120 ms) |
| Double-tap readout (60 pt number) | Return to **was** | Detent |
| Tap readout | Opens S-07 numeric entry: keypad, mono field, valid range `0–100`, `Set` action. Out-of-range is clamped, with message `RANGE 0–100` | Sheet |
| End of range | Hard stop at 0/100. Over-drag gives 6 pt rubber band | Reject haptic once |
| Release | One **undo step** is created per release, not per tick (section 3) | — |

"Was" definition [P]: the value at the last **Applied** revision. If no revision exists yet, "was" = the engine/scene default and the sub-line reads `DEFAULT 52`. This resolves D10's open "52 → 64 only if the pre-edit value is stored": it is stored, as a parameter record.

Accessibility: VoiceOver/TalkBack role **adjustable / slider**. Label "Shadow softness". Value "64 percent, was 52". Hint "Swipe up or down to adjust by 1. Double-tap and hold, then drag, for fine control." Custom actions: Reset to was, Type value, Step by 5. Announce snap events ("At was value").

### 1.3 Photo plate (Editor and Library preview)

| Input | Behaviour | Feedback |
|---|---|---|
| **Press-and-hold** (no movement > 6 pt for 150 ms) | Shows **before** (see section 2 for what "before" means). Caption changes `PLATE 07 · STUDIO 04` → `ORIGINAL · AS SHOT`. Release returns to after | 120 ms crossfade (instant with reduced motion). Detent haptic on enter only |
| Pinch | Zoom 1×–4× (cap 6× in S-05 Inspect), anchored at focal point. Corner ticks stay at the plate frame; car scales inside | Zoom readout appears in the rail: `ZOOM 2.5×` (replaces CAM value while zoomed) |
| Double-tap | Toggle 1× ↔ 2.5× at the tap point | 220 ms |
| One-finger drag when zoomed | Pan. Hold-to-compare still works if the finger stays still for 150 ms | — |
| One-finger drag at 1× | Nothing (the plate isn't a ruler). Vertical drag passes through to list scroll | — |
| Tap rail `EDGES 98%` [P] | Opens S-05 Inspect (split compare + refine brush) | Push |
| Accessibility | Plate label: "Entry 0042, sedan on Studio 04, shadow 64, light 34 degrees." Custom actions: **Show original** (toggle, stays until toggled back), Zoom in, Zoom out, Inspect edges. Hold isn't required for any task | — |

### 1.4 Title block (two cells: change cell + action cell) [C D10–D12]

One component on all three screens. Action text varies: `APPLY →` (Editor), `USE SCENE →` (Library), `NEW ENTRY +` (Studio, never pending).

| State | Change cell (left, mono) | Action cell (right) | Orange | Interaction |
|---|---|---|---|---|
| **No change** | `NO CHANGES` Alloy | Carbon fill, 0.5 px Graphite outline, Alloy `APPLY →` (= disabled style) | No | Tap: Reject haptic + change cell pulses `DRAG A RULER TO EDIT` once (not a dead button) |
| **Pending (1)** | `Δ SOFTNESS 52 → 64` bone/Alloy | Bone fill, black Barlow 700 text + arrow | **Yes**, datum square at top-left | Tap action = apply |
| **Pending (n > 1)** [P] | `Δ SOFTNESS 52 → 64 · +2` (last change + count) | Same | Yes, still one datum | Tap the **change cell** opens a pending list (S-06 filtered to pending), where each change can be reverted on its own |
| **Pressed** | Unchanged | Alloy fill, black text, no movement | Yes | Within 1 frame |
| **Processing** (only if Apply/Use Scene triggers a render that isn't instant [?]) | `RENDERING · 00:04` (elapsed, mono) | Bone fill, text `WORKING`; a 1 px black progress rule along the cell base **only if** the engine reports real progress | Datum stays until done | Cell is inert. Back gesture is allowed; work continues (ST-09) |
| **Applied** | `✓ R08 · SOFTNESS 64` | Outline only, bone text `APPLIED` | **No** (datum removed: nothing is pending) | 1 200 ms, then returns to No change. Commit haptic. VoiceOver announcement "Applied. Revision 8." |
| **Disabled** (other reasons, e.g. cutout still processing) | Reason in mono: `CUTOUT IN PROGRESS` | Disabled style as No change | No | Tap gives the reason, no action |
| **Error** | `ERR · RENDER FAILED` bone | Bone fill, `RETRY ↻` | Datum stays (change still pending) | Retry. Long-press change cell opens details. Changes are never lost |
| Focus (keyboard / switch access) | — | 2 px bone outline offset 2 pt | — | Space/Enter activates |

```mermaid
stateDiagram-v2
  [*] --> NoChange
  NoChange --> Pending: ruler/scene change
  Pending --> NoChange: all changes reverted to was
  Pending --> Pressed: touch down
  Pressed --> Processing: release (render not instant)
  Pressed --> Applied: release (instant)
  Processing --> Applied
  Processing --> Error
  Error --> Processing: Retry
  Applied --> NoChange: after 1.2 s
```

Leaving with pending changes [P]: never a blocking "discard?" dialog. The draft is kept (autosaved). The Studio row shows `DRAFT · 2 PENDING` in its sub-line, and reopening restores the pending state.

### 1.5 Index nav (01 Studio / 02 Edit / 03 Scenes)

| Input | Behaviour |
|---|---|
| Tap inactive item | Switch section. Each section keeps its own stack (iOS tab pattern; Android bottom-nav with saved state) |
| Tap active item | Pop to root, then scroll to top on a second tap |
| 02 Edit with no entry open | Opens the most recent entry. If Studio is empty: disabled (Alloy outline numeral), with accessibility hint "Import a photo first" |
| 03 Scenes with no entry | Browse-only. Title block reads `PICK AN ENTRY FIRST` (disabled) |
| Targets | 130 × 80 pt each (passes) |
| Accessibility | Tab role, "02, Edit, tab 2 of 3, selected". Outline numerals for inactive items are low-contrast identifiers. The **words** (Studio/Edit/Scenes) carry the meaning, so keep them ≥ Alloy on Void (6.3:1, passes). iOS: support the Large Content Viewer on long-press at accessibility sizes |

### 1.6 Scene rows (S-03)

| Input | Behaviour | Feedback |
|---|---|---|
| Tap row | **Preview**: selects the row (Carbon fill + 2 pt bone left bar + bone swatch outline, as rendered), the plate re-renders, the rail shows `SC 5600→3200K · PENDING`, the title block becomes Pending | Tick. Plate crossfade 120 ms. If the render is slow, show the plate as stale with the caption `PREVIEW · LOADING` |
| Tap selected row again | Nothing. Deselect is via `USE SCENE` or back (back = keep the current scene, discard the preview) |  |
| `USE SCENE →` | Commits the scene as one revision and returns to 02 Edit with row 01 updated | Commit haptic |
| Long-press row [P] | Scene detail: full-size swatch, Kelvin, reflection, light direction | — |
| `06 · KELVIN ↑` header | Must become a real 44 pt sort control (critique) with a pressed state. Tap cycles Kelvin ↑ / Kelvin ↓ / Name | — |
| Accessibility | "Dusk forecourt, 3200 Kelvin, reflection 18 percent, selected, previewing" |  |

### 1.7 Swipe actions on Studio rows [P]

| Gesture | Actions | Rules |
|---|---|---|
| Swipe left (row moves left) | Reveals three 72 pt cells, square, mono labels: `DUPLICATE` · `EXPORT` · `DELETE` (DELETE bone text on Graphite, never orange) | Starts only from x > 32 pt, so it stays clear of the Android back edge. Full swipe = nothing (no destructive full-swipe) |
| Delete | Second tap confirms → the row collapses and a bottom bar (above the title block) reads `0041 DELETED · UNDO` for 6 s | Commit haptic. Real deletion after 6 s or on next launch |
| Swipe right | None (avoids the iOS back-swipe and keeps the gesture grammar to one direction) |  |
| Accessibility | The same actions are exposed as custom actions on the row; long-press also opens them as a menu |  |

### 1.8 Back gesture conflicts

| Conflict | Resolution |
|---|---|
| iOS edge-swipe back vs ruler drag | The ruler starts at x = 68 (text column). Edge swipe owns x 0–20. No conflict |
| iOS edge-swipe vs zoomed plate pan | While zoom > 1×, the plate claims the edge; back via the `‹` button only. Reset zoom on leave |
| Android gesture nav (both edges) vs ruler | Register a **system gesture exclusion rect** for the active ruler band only (≤ 200 dp tall, which is within Android's limit). Keep the band inside x 48–374 |
| Android predictive back | Supported. The preview animation shows the previous screen. Pending changes are kept (no dialog) |
| Back during processing | Allowed. Processing continues if possible [?]; the Studio row shows progress (ST-09) |
| Back from S-03 with a previewed scene | Discards the preview only. The draft in S-02 is untouched |

---

## 2 · Before / after comparison

**Primary: press-and-hold to compare** on the plate (1.3).
- Zero chrome: it adds nothing to a locked layout where every element is gridded and orange is reserved.
- No new gesture conflicts: the ruler owns horizontal drag on rows. A split-slider handle on a 342 pt plate would compete with pinch, pan and edge-back.
- Fastest for the core question ("is the edit better?"). It's a whole-image A/B toggle, which matches how photo apps (Photos, Lightroom, Snapseed) train users.
- What "before" is [P]: **the previous revision ("was")** by default. That fits the ruler's was marker. A rail toggle `VS WAS / VS ORIGINAL` in S-05 switches to the original photo. On a fresh import with no revisions, before = original.
- Accessibility: hold isn't required. "Show original" is a toggle custom action, and an on-screen toggle exists in S-05.

**Secondary: split slider in S-05 Inspect** [P] (opened from the rail `EDGES` value or the plate menu).
- Vertical bone hairline + 44 pt square handle. Drag to wipe original | result. Pinch to zoom up to 6×.
- Its job is **edge checking** (hair, mirrors, glass, wheel arches), where a side-by-side boundary beats a toggle. The refine brush (section 5) lives on the same screen.

---

## 3 · Undo / redo / history

| Aspect | Spec [P] |
|---|---|
| Model | Two levels. (1) **Steps**: each ruler release, tap ±1 burst (grouped within 1 s), numeric entry or scene preview = one step on the pending draft. (2) **Revisions**: each Apply / Use Scene commits all pending steps as one ledger revision `R01, R02…` |
| Data | Store **parameters, not pixels**: `{param, from, to, time}`. The original photo and the cutout mask are immutable files. Every render is a function of original + mask + parameters, which keeps it non-destructive |
| Original | `R00 · ORIGINAL · AS SHOT` is always the first history row and can never be deleted. "Revert to original" creates a **new** revision (`R09 · RESTORED R00`); it never truncates history |
| Where | **Undo / redo**: two 44 pt glyph buttons `↶ ↷` in the S-02 header, left of `Export` (proposed placement; header width allows it at 390 pt). **History**: tap the entry number `0042` in the data rail → S-06 History sheet |
| History sheet look | It's a ledger: list header `NO · CHANGE · TIME`, rows `R08 · Shadow softness · 52 → 64 · 14:02`, mono sub-line `APPLIED` or `PENDING`. Current revision numeral in bone, others Alloy. Tap a row = preview it on the plate; `RESTORE R05 →` in the title block (orange datum, because it's a pending change) |
| Gestures | iOS: system shake-to-undo and the three-finger swipe left/right (free with the standard UndoManager). Android: buttons only (no platform gesture). Undo is never gesture-only |
| Limits | 100 steps in memory per editing session. Revisions unlimited (they are tiny records). Rendered thumbnails kept for the last 20 revisions; older ones re-render on demand |
| Undo across Apply | Undo after Apply first reverts the revision as a new pending change (`Δ SOFTNESS 64 → 52`). It doesn't silently rewrite committed history |
| Feedback | Undo/redo shows the affected row (it auto-expands), the readout animates 120 ms, and an announcement reads "Undo shadow softness, 52" |

---

## 4 · Required interface states and edge cases

| ID | State | Screen | Behaviour / content (ledger voice, mono) | Recovery |
|---|---|---|---|---|
| ST-01 | First launch, empty Studio | S-01 | Masthead `STUDIO LEDGER` with `00 entries`. Empty plate with corner ticks and the caption `NO ENTRIES · PLATE 00`. One list row in Alloy: `0001 · Your first entry` / `ADD A CAR PHOTO`. Title block `NEXT · 0001 | NEW ENTRY +`. No sample-car tour | NEW ENTRY → source chooser (Library / Camera [P]) |
| ST-02 | Photos permission denied / limited | S-04 | iOS limited access: show the picked subset with a `MANAGE ACCESS` row. Denied: plate caption `NO PHOTO ACCESS`; row explains in one line; title block `OPEN SETTINGS →` | Deep link to Settings. Camera stays available |
| ST-03 | Camera permission denied [camera itself is P] | S-04 | Same pattern, `NO CAMERA ACCESS` | Settings or use Photos |
| ST-04 | Unsupported format (RAW, GIF, video, PDF) | S-04 | `ERR 101 · FORMAT NOT SUPPORTED · JPG HEIC PNG` | Pick another. Nothing is imported |
| ST-05 | HEIC / HEIF, Display P3, Live Photo | S-04 | Accept silently. Convert on import (keep the colour profile; use the still frame of a Live Photo). Android without HEIC decode: ERR 101 | — |
| ST-06 | Huge file (e.g. > 48 MP or > 50 MB) | S-04 | Downscale the working copy to the engine limit [?]; keep the original for export. Rail `SRC 8064×6048 · WORKING 4032` | — |
| ST-07 | Low resolution (< 1 600 px long edge [P threshold]) | S-04 | Warn, don't block: `LOW RES · 1024 PX · EXPORT MAX 1024`. Continue | Continue or pick another |
| ST-08 | No car / no subject detected [?] | S-04 | `ERR 201 · NO CAR FOUND`. Plate shows the original | Retry · pick another · manual brush (S-05, [P]) |
| ST-09 | Background removal processing | S-04 → S-02 | See section 5. Ledger steps `01 IMPORT ✓ · 02 CUTOUT · 03 SHADOW · 04 LIGHT`, elapsed time, cancel | Cancel keeps the entry as `ORIGINAL ONLY` |
| ST-10 | Removal failed | S-04 | `ERR 202 · CUTOUT FAILED`, plain cause if known (`TOO DARK`, `TIMEOUT`) | Retry · try another photo · keep original |
| ST-11 | Low confidence [?: only if the engine reports a score] | S-02 | Rail `EDGES 71%` in bone (normally Alloy). Row note `CHECK EDGES` | Opens S-05 (split + refine) |
| ST-12 | Multiple cars | S-04 | Plate shows numbered outlines `A`, `B` (bone hairline). Row: `2 CARS FOUND · TAP ONE` | Tap to choose. Option `KEEP BOTH` [P] |
| ST-13 | Partial car (cropped by the frame) | S-02 | Note `CAR TOUCHES FRAME · LEFT`. The scene floor and shadow are clipped at the frame edge rather than invented | Accept, or recrop/re-shoot. No generative fill (not a confirmed capability) |
| ST-14 | Glass and reflections (old scene visible through windows, chrome reflecting the old background) | S-05 | Known failure mode. Proposed toggle `WINDOWS · SEE-THROUGH / TINTED` [P]. Reflections of the original scene remain in the paint and are disclosed in help, not hidden | Refine brush. Tint option |
| ST-15 | Original-scene shadows baked into the cutout | S-05 | The old shadow under the car is part of the photo | Refine brush `REMOVE` along the sills |
| ST-16 | Offline | All | If processing is on-device [?]: fully works, nothing shown. If server: rail `OFFLINE`; imports queue as `WAITING FOR NETWORK`; scenes already cached work; others show ST-18 | Auto-resume on reconnect |
| ST-17 | Slow server / slow preview | S-02, S-03 | After 2 s, caption `PREVIEW · RENDERING`. The ruler stays responsive (readout updates immediately, plate catches up). After 15 s: `SLOWER THAN USUAL · YOU CAN LEAVE` | Leave and get notified [P] |
| ST-18 | Scene load failure | S-03 | The swatch becomes a Graphite cell with a hatched pattern and mono `ERR`. The row is still tappable → retry. Cached scenes are unaffected | Retry per row; pull to refresh |
| ST-19 | Export in progress | S-08 | Title block `EXPORTING · 1/1 · 00:03`. Cancel available | — |
| ST-20 | Export success | S-08 | `✓ SAVED TO PHOTOS · 4032×3024 JPG`. Studio sub-line becomes `EXPORTED` (already in the design). Share sheet offered (social post is optional [C memory]) | — |
| ST-21 | Export failed | S-08 | `ERR 401 · NOT SAVED` + cause (`NO PHOTOS WRITE ACCESS`, `STORAGE FULL`) | Retry · Settings |
| ST-22 | Storage full | S-04, S-08 | Detect before writing: `NEED 42 MB · 12 MB FREE`. Never half-write a file | Free space; lower export size [P] |
| ST-23 | App killed mid-edit | S-02 | Autosave the draft journal on every step (section 3). On relaunch, reopen the entry: `RESTORED DRAFT · 2 PENDING`. Interrupted processing restarts from its last completed step | — |
| ST-24 | Long names | S-01, S-02 | Row titles: one line, middle truncation (`Coupe · fr…nt ¾`), full name in the accessibility label. Header `0042 · SEDAN` truncates the name, never the number. Names are editable on tap of the header title [P], max 40 chars | — |
| ST-25 | Many projects (hundreds to thousands) | S-01 | Lazy list with recycled thumbnails (72×40 decoded at display size). Monthly section headers in the list-header style `DEC 2026 · 42`. Numbers stay 4 digits to 9999, then widen the number column. Search / filter [P] | — |
| ST-26 | Dynamic Type large (up to AX5) | All | Rows grow from the 56 pt minimum. Sub-lines wrap to 2 lines. At accessibility sizes, the Amount column stacks below the title. The title block grows to 72 pt, and at AX3+ its cells stack (change cell above action). The plate shrinks to a 200 pt minimum so the list stays visible. Barlow hero numerals (`0042`, `64%`) cap at their current size. Index words scale to 1.3×, with Large Content Viewer above that | — |
| ST-27 | Interruptions (call, backgrounding during processing) | S-04 | Continue in background if the platform allows [?]: iOS gives a short window (BGProcessingTask isn't guaranteed), Android uses a foreground service with a notification. Otherwise pause and resume on return: `PAUSED · RESUMES ON OPEN` | — |
| ST-28 | Editor opened while processing | S-02 | Plate shows the original. Rows 02–04 disabled (Alloy), sub-line `AFTER CUTOUT`. Title block disabled `CUTOUT IN PROGRESS`. Row 01 Scene can already be chosen | — |

---

## 5 · Processing UX

| Topic | Spec |
|---|---|
| Unknowns [?] | On-device vs server, latency, whether progress is reported, whether a confidence score exists. Every rule below holds in both cases |
| Honest progress | Use **step progress** (`STEP 2/4 · CUTOUT`) and **elapsed time** (`00:12`, mono). Show a percentage or a determinate bar **only** if the engine reports real progress. No fake easing bars and no fake ETA. Reduced motion: text only |
| Presentation | The plate shows the original photo at 100% (not dimmed, not blurred). A single 0.5 px bone hairline scans top to bottom on a 2 s loop (off with reduced motion). The list area becomes the step ledger: `01 IMPORT ✓`, `02 CUTOUT ●`, `03 SHADOW`, `04 LIGHT`, current step in bone, pending steps in Alloy |
| Thresholds [P] | 0–2 s: no indicator beyond the step ledger. > 8 s: `TAKING LONGER · YOU CAN KEEP WORKING`. > 30 s: offer `NOTIFY ME` [P] and return to Studio, where the row shows `CUTOUT · 00:41` |
| Cancel | Always visible as a 44 pt `CANCEL` text control in the header. Cancel keeps the entry (`ORIGINAL ONLY`) rather than deleting the user's import; delete is a separate action |
| What the user can do meanwhile | Name the entry; pick a scene (it applies when the cutout lands); browse S-03; start another import (queue, [P]); go back to Studio. They can't adjust Shadow / Light / Reflection rows (ST-28) |
| On completion | Commit haptic. The plate crossfades original → cutout on the scene (220 ms). Rail shows `EDGES 98%` if a confidence exists. If the user has left, the Studio row updates and an optional local notification is sent [P] |
| Fixing a bad cutout | Ladder, cheapest first: (1) **Retry** with a hint: `WHOLE CAR / PARTIAL CAR`, `SELECT CAR A/B`. (2) **Refine-edge brush (PROPOSED, not a confirmed capability)** in S-05: two modes `KEEP` / `REMOVE`, brush size set with the same drag ruler (`SIZE 24 PT`), optional edge-aware snapping [?], zoom to 6×, a loupe offset above the finger, each stroke = one undo step, split compare stays live. (3) **Windows** tint toggle for glass (ST-14, [P]). (4) **Use as is**. The mask is stored separately, so every fix is non-destructive and can be reset to `ENGINE MASK` |
| Mask quality signals | Hair is rare on cars; mirrors, antennas, glass, wheel-arch gaps, dark paint in low light, and original-scene shadows are the expected failure points. S-05 opens zoomed at the lowest-confidence region if the engine reports one [?] |

---

## 6 · Contrast and type notes

Ratios computed from the palette in `CREATIVE-DIRECTION.md` (WCAG 2.x).

| Pair | Ratio | Verdict |
|---|---|---|
| Bone `#E6E7E9` on Void `#050506` | ≈ 16:1 | Passes |
| Black on bone action cell | ≈ 16:1 | Passes |
| Alloy `#8B8F96` on Void | ≈ 6.3:1 | Passes AA text. At 9 pt mono, size and weight make it fragile in daylight |
| Alloy on Carbon `#0E0F11` (selected row) | ≈ 5.9:1 | Passes |
| Alloy on Graphite `#2A2C30` (plate floor, swatches) | ≈ 4.3:1 | **Fails AA** for small text. Don't place Alloy labels over plate floors; use bone for plate captions (Editor already does) |
| Graphite rules / ticks on Void | ≈ 1.5:1 | Fine for decorative rules. **Ruler ticks are functional**, so they must be ≥ 3:1: minor ticks Alloy, major ticks and the was marker bone |
| Orange datum on Void | ≈ 6.2:1 | Passes non-text 3:1. Never the only carrier of "pending": the `Δ` text says it too (colour-blind safe) |
| Outline numerals (inactive index, Alloy outline) | Thin strokes; effective contrast below the solid figure | Words carry the meaning. Outline numerals count as decorative identifiers |

**Recommendation:** raise all 9 pt mono sub-lines and rail labels to **11 pt** (Martian Mono 400, 11/14, .10em). For prose-like sub-lines ("drag the ruler"), use Inter Tight 13. The 56 pt row height holds at 11 pt; the rail stays 24 pt. All mono labels scale with Dynamic Type (ST-26).
