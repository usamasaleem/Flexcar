# 01 · UX architecture: Car Studio

Status: **proposal**. Nothing here is approved until the user says so (AGENTS.md). Visual identity is locked (D14, Ledger Refined Final). This document only decides structure, flow and behaviour within that identity.
Sources: `ux/BRIEF.md`, `CONTEXT.md`, `DECISIONS.md` (D8–D14), `CREATIVE-DIRECTION.md`, `ui-hifi/ledger-evo/final/{SPEC,CRITIQUE}.md` and `{home,editor,library}.png`.
IDs: screens `S-xx`, flows `F-xx`, states `ST-xx`. **[C]** = confirmed requirement, **[P]** = proposed.

---

## 1 · Product framing

**Primary user [P].** One person who photographs one car at a time on a phone and needs it to look professionally shot: a small dealer, a private seller or an enthusiast posting to social media. Not a retoucher. Not a buyer (Garnet memory: "not a buyer/listing app").

**Job to be done.** *"When I've taken an ordinary photo of a car, I want it to look like a studio shot in under a minute, so I can post or send it without hiring a photographer."*

**The single core loop.**

```
Photo → Cutout (auto) → Scene → Tune (shadow · light · reflection) → Export / Post
```

Everything else (project list, library, compare, undo) supports that loop. If a screen does not move a photo along the loop or recover from a loop failure, it is not MVP.

### Confirmed vs proposed

| Requirement | Status | Source |
|---|---|---|
| Take an ordinary car photo as input | **C** | CONTEXT.md |
| Remove background | **C** | CONTEXT.md, Garnet memory |
| Replace environment (scene) | **C** | CONTEXT.md, Garnet memory |
| Add realistic shadows | **C** | CONTEXT.md |
| Adjust lighting | **C** | CONTEXT.md |
| Optionally make a social post | **C** (scope undefined) | Garnet memory, 2026-12-04 |
| Studio = project list | **C** | D14 |
| Editor with Scene / Shadow / Light / Reflection rows and Apply | **C** | D10–D12, D14 |
| Scene library with Use Scene | **C** | D14 |
| iOS + Android (Flutter); no code now | **C** | CONTEXT.md, D4 |
| Reflection as a parameter | **C** by approved screen only (not in CONTEXT.md) | D14 editor |
| Auto scene + shadow after cutout | **P** | this doc §4 |
| Cutout review/fix step | **P** | this doc §2 |
| Compare (hold for original) | **P** | this doc §4 |
| Undo / revision history | **P** (minimal) | this doc §4 |
| Export formats incl. social crops | **P** | this doc §3 F-04 |
| Accounts, cloud sync, batch, templates, plate/licence blur, AI relight, video, captions/overlays | **P · later** | BRIEF.md |

### Image-processing honesty

No capability is assumed. Every processing step is designed as slow and fallible.

| Step | Where | Latency | Known failure modes | Design response |
|---|---|---|---|---|
| Cutout (segmentation) | unknown (on-device vs server) | unknown | hair-thin edges (antennas, mirrors), glass seeing the old background, partial car in frame, multiple cars, low light, car same tone as background | ST-04 progress, ST-05 confidence flag (rail `EDGES 98%` already exists), S-05 review/fix, retry |
| Remove original shadow/reflections | unknown | unknown | old shadow left under the car, old scene reflected in paint and glass | flag in S-05; cannot be fixed by the user in MVP. Label honestly |
| Scene composite | unknown | unknown | perspective mismatch (camera height vs scene horizon), scale | default scene chosen to be forgiving (neutral cyc) |
| Shadow synthesis | unknown | unknown | wrong ground line, floating car, shadow not matching light angle | value-driven shadow; ground-line nudge later |
| Relight | unknown | unknown | may be a 2D approximation only | call it "Light", never promise "AI relight" |
| Export render | unknown | unknown | full-res slower than preview | export progress state ST-09 |

Rule: the preview may be a low-resolution proxy. **Never block the UI on processing**; show progress in the data rail and let the user go back to Studio while it runs.

---

## 2 · Information and navigation architecture

### IA tree

```
Studio (S-01)                          root · list of entries (projects)
├── New entry → Import (S-03)          camera / photo picker
│   └── Processing (S-04) → Entry
├── Entry 00nn  (open existing)
│   ├── 01 Cutout   (S-05)             review / fix the cutout
│   ├── 02 Edit     (S-06)             rows: 01 Scene · 02 Shadow · 03 Light · 04 Reflection
│   │   └── Scene library (S-07)       pushed from row 01 Scene
│   └── 03 Export   (S-09)             format, save, share, optional social post
└── Entry actions (S-11)               duplicate · delete
```

### What the numbers mean at each level

The Ledger identity numbers everything. Give each number one meaning per level so it is never ambiguous:

| Level | Numbers | Means |
|---|---|---|
| Studio | `0042`, `0041` … | entry number (a project, immutable, ascending) |
| Entry, bottom index | `01 · 02 · 03` | **step of this entry**: Cutout · Edit · Export |
| Editor rows | `01 … 04` | parameter |
| Scene library rows | `01 … 06` | specimen, sorted by Kelvin |

### Challenge: does "03 Scenes" belong in global nav?

**No. Recommend moving it inside the editor.**

The approved index `01 Studio / 02 Edit / 03 Scenes` behaves like tabs, but only Studio is a true top-level place:
- **02 Edit and 03 Scenes need an open entry.** From an empty Studio both are dead ends. From a full Studio "02 Edit" is a second path to the same thing as tapping 0042 (redundant).
- **Scene is a parameter, not a destination.** Editor row 01 is already "Scene 5600K". Two routes to one choice (row 01 and tab 03) is a redundant path, and browsing scenes with no car loaded has no outcome.
- **Export has no stable home.** It is a header text link today, which hides the end of the loop.

**Recommendation [P, needs user approval]:** keep the bottom index component exactly as designed (same position, type, outline/solid numerals) but change its meaning and labels:

- **Studio:** no bottom index. Studio is the root. Its title block `NEXT · 0043 | NEW ENTRY +` is its only action. The 80 pt returns to the list.
- **Inside an entry:** index = **01 Cutout · 02 Edit · 03 Export**. Lateral steps, not a stack. The index now mirrors the core loop.
- **Scene library:** pushed full-screen from Editor row 01. Index hidden there (it is a modal choice with its own title block, `USE SCENE →`).
- **Editor header right:** `Export` moves to index 03. The header slot becomes `Undo` (§4).

**Fallback (if the user wants to keep the approved labels):** keep `01 Studio / 02 Edit / 03 Scenes`, but 02 and 03 are disabled (Alloy outline, not tappable) without an open entry, 03 opens the library for the current entry only, and Export stays in the header. This works, but keeps one redundant path and keeps the end of the loop hidden.

### Back behaviour (iOS chevron, iOS edge swipe and Android system back are identical)

| From | Back goes to | Pending changes |
|---|---|---|
| S-01 Studio | exits app (Android) / nothing (iOS) | — |
| S-03 Import | S-01 | — |
| S-04 Processing | S-01; processing continues, entry shows `PROCESSING` sub-line | kept |
| Any entry step (S-05, S-06, S-09) | S-01 (not step-by-step; steps are lateral) | **kept as draft**, never discarded, no dialog |
| S-07 Scene library | S-06 | previewed scene discarded unless `USE SCENE` was pressed |
| S-09 sheets (format, share) | S-09 | — |

### No dead ends, no redundant paths

- Every error state offers a next action (retry, choose another photo, continue anyway).
- Empty Studio shows the title block; nothing else to tap.
- One route per destination: entry from its row; Scene library from row 01; Export from index 03.

---

## 3 · Core user journeys

### F-01 · First use

No tour, no account, no carousel. The first result is the tutorial. Justification: the loop is one action long (`NEW ENTRY +`) and everything after it is automatic.

```mermaid
flowchart TD
  A[Launch] --> B[S-01 Studio · empty state ST-01<br/>one line: Photograph a car. We do the studio.<br/>Title block NEXT · 0001 · NEW ENTRY +]
  B -->|tap NEW ENTRY| C[S-03 Import sheet<br/>Photos · Camera]
  C -->|Photos| D[System photo picker<br/>no permission prompt needed]
  C -->|Camera| E{Camera permission?}
  E -->|granted| F[System camera / capture]
  E -->|denied| G[ST-03 inline: Camera off · Open Settings · Use Photos instead]
  G --> D
  D --> H[F-02]
  F --> H
```

Contextual hints only, at most once each, in the data rail (not overlays): `DRAG THE RULER` (already designed) and `HOLD PLATE · ORIGINAL`.

### F-02 · Import → background removal → first result

```mermaid
flowchart TD
  A[Photo chosen] --> B[Entry 00nn created immediately<br/>S-04 Processing · plate shows original photo<br/>rail: CUTOUT · progress]
  B --> C{Cutout result}
  C -->|ok, confidence high| D[Auto-apply defaults<br/>Scene Studio 04 · Shadow 52 · Light 34° · Refl 12]
  D --> E[S-06 Editor · 02 Edit<br/>first result visible]
  C -->|low confidence or old shadow/reflection detected| F[S-05 · 01 Cutout<br/>flag shown on plate: EDGES 81% · GLASS]
  F -->|Continue| D
  F -->|Retry| B
  F -->|Choose another photo| G[S-03 Import]
  C -->|no car / multiple cars / partial car| H[ST-05 error on S-05<br/>what happened + Choose another photo · Continue anyway]
  H --> G
  C -->|timeout / offline| I[ST-06 · Retry · Back to Studio, entry kept]
  B -->|Back| J[S-01 Studio · row shows PROCESSING]
```

### F-03 · Core edit loop

```mermaid
flowchart TD
  A[S-06 Editor] --> B{Tap row}
  B -->|01 Scene| C[S-07 Scene library<br/>tap row = live preview<br/>rail shows pending SC 5600→3200K]
  C -->|USE SCENE| D[Scene committed · back to S-06]
  C -->|Back| A
  B -->|02 Shadow / 03 Light / 04 Reflection| E[Row becomes active<br/>ruler appears · was marker = last applied value]
  E --> F[Drag ruler · preview updates live]
  F --> G[Title block pending: Δ SOFTNESS 52 → 64 · orange datum]
  G -->|edit other rows| E
  G -->|tap was marker| H[Parameter reset to was value]
  G -->|APPLY| I[All pending changes committed as one revision<br/>title block returns to no-change state]
  I -->|Undo in header| J[Revert last revision]
  A -->|press and hold plate| K[Compare: original photo shown while held]
  D --> A
  I --> A
  J --> A
```

### F-04 · Export / share

```mermaid
flowchart TD
  A[Index 03 Export · S-09] --> B{Pending changes?}
  B -->|yes| C[Included automatically<br/>rail: INCLUDES 2 PENDING]
  B -->|no| D
  C --> D[Format rows<br/>01 Original ratio · 02 Square 1:1 · 03 Portrait 4:5 · 04 Story 9:16]
  D --> E[Title block: 4:5 · 2160 × 2700 | SAVE →]
  E --> F[ST-09 rendering full resolution]
  F -->|ok| G[Saved to Photos · ST-10 confirmation in title block<br/>secondary action: Share]
  F -->|fail| H[ST-11 Retry · Save smaller size]
  G -->|Share| I[System share sheet<br/>Instagram, WhatsApp, Mail …]
  G -->|Back| J[S-01 Studio · row sub-line EXPORTED]
```

"Social post" in MVP = a social aspect-ratio preset plus the system share sheet. Captions, text overlays, templates and direct posting are **[P · later]** until the user defines what a "social post" contains.

### F-05 · Return to a project / manage projects

```mermaid
flowchart TD
  A[Launch] --> B[S-01 Studio<br/>hero = most recent entry · rows = older entries]
  B -->|tap hero or row| C{Entry state}
  C -->|processing| D[S-04 resumes progress]
  C -->|draft with pending| E[S-06 Editor, pending restored, orange datum on]
  C -->|applied / exported| F[S-06 Editor at last revision]
  B -->|long-press row| G[S-11 Entry actions<br/>Duplicate · Delete]
  G -->|Delete| H[Row removed · Undo in title block for 5 s]
  G -->|Duplicate| I[New entry 00nn+1, same photo and settings]
```

---

## 4 · Core editing workflow

### Default path and tap count (photo already on the phone)

| # | Tap | Screen |
|---|---|---|
| 1 | `NEW ENTRY +` | S-01 |
| 2 | Photos | S-03 |
| 3 | pick the photo | system picker |
| — | *auto cutout + auto defaults; first result appears* | S-04 → S-06 |
| 4 | `03 Export` | index |
| 5 | `SAVE →` (default format = last used, first time 4:5) | S-09 |

**5 taps, 0 decisions required** from photo to saved studio image. Every tuning step is optional. Changing the scene adds 3 taps (row 01, a scene, `USE SCENE`). Fine-tuning a slider adds drag + `APPLY` (or none, see below).

### Smart defaults (recommend: yes)

After a successful cutout, auto-apply Scene `Studio 04 · 5600K`, a contact shadow, light at 34° and floor reflection 12%. A cutout floating on black is not a result; the default must already look finished. The approved screens' default values become the defaults. Later [P]: pick the default scene from the photo's camera angle or the user's last scene.

### What Apply means

The approved Title block (D10–D12) shows one pending change and `APPLY →`. The open question (also in the critique) is whether Apply commits one parameter or everything.

| Model | Taps | Risk |
|---|---|---|
| A · per parameter (must Apply before switching rows) | +1 per parameter | blocks exploration, forces modal choice when switching rows |
| B · no Apply (auto-commit) | 0 | contradicts the approved Title block (D10–D12); undo becomes noisy |
| **C · global checkpoint (recommended)** | +1 per editing session, optional | none significant |

**Recommendation: Model C.**
- Preview is always live. Switching rows never asks anything.
- Any parameter differing from the last revision is *pending*. The title block shows the single change (`Δ SOFTNESS 52 → 64`) or a count when several (`Δ 2 CHANGES · SH · LT`). One orange datum regardless of count, which answers the critique's "two pending" question.
- `APPLY` commits all pending changes as **one revision** (one undo step). It also is the moment to render a full-quality preview if the live preview is a proxy (processing unknown, §1).
- Pending is never lost: it persists with the entry, and Export includes it automatically. So Apply is a checkpoint, never a gate. This keeps the approved component honest and adds zero required taps to the default path.
- `USE SCENE` in S-07 is that screen's Apply: it commits the scene directly (no second Apply in the editor). Rule: **every Title block commits what its screen shows.**
- Undo [MVP]: `was` marker resets one parameter before Apply; header `Undo` reverts the last revision. A visible revision history is later.
- Compare [MVP]: press-and-hold the plate shows the original photo. No button, no extra screen.

---

## 5 · Screen inventory

| ID | Screen / sheet | Purpose | Entry points | Priority | In Ledger Final |
|---|---|---|---|---|---|
| S-01 | Studio | list entries, start a new one | launch, back from any entry | MVP | **yes** (index removed: variant) |
| S-01a | Studio · empty (ST-01) | first use | first launch, all deleted | MVP | no (variant of S-01) |
| S-03 | Import sheet | Photos or Camera | S-01 `NEW ENTRY` | MVP | no |
| S-04 | Processing | cutout progress on the original photo | after import; reopening a processing entry | MVP | no (variant of S-06 plate) |
| S-05 | 01 Cutout review | confidence flags, retry, continue; fix brush later | auto on low confidence; index 01 | MVP (review only) | no |
| S-06 | 02 Edit | tune scene/shadow/light/reflection, Apply, compare, undo | entry open; index 02 | MVP | **yes** (header `Export` → `Undo`: variant) |
| S-07 | Scene library | preview and choose a scene | S-06 row 01 | MVP | **yes** (pushed; index hidden: variant) |
| S-09 | 03 Export | format, save, share | index 03 | MVP | no |
| S-10 | System share sheet | send / post | S-09 after save | MVP (system UI) | n/a |
| S-11 | Entry actions sheet | duplicate, delete | long-press row in S-01 | MVP | no |
| S-12 | Scene filter sheet | filter scenes | S-07 header `Filter` | **later** (6 scenes do not need a filter; drop `Filter` from MVP header) | header link only |
| S-13 | Cutout fix (erase/restore brush) | manual edge repair | S-05 | later | no |
| S-14 | Revision history | step back through revisions | S-06 | later | no |
| S-15 | About / privacy / licences | store requirements, font licences | S-01 masthead | MVP (minimal, text-only) | no |

### Key states

| ID | State | Where |
|---|---|---|
| ST-01 | Empty Studio | S-01 |
| ST-02 | Entry row processing / draft / exported sub-lines | S-01 |
| ST-03 | Camera permission denied | S-03 |
| ST-04 | Cutout in progress (slow, cancellable, can leave) | S-04 |
| ST-05 | Cutout failed or flagged (no car, multiple, partial, low confidence, old shadow) | S-05 |
| ST-06 | Offline / timeout (if server processing) | S-04, S-09 |
| ST-07 | Title block: no change · pending (1 / many) · pressed · applied | S-06, S-07 |
| ST-08 | Ruler active / dragging / at `was` | S-06 |
| ST-09 | Export rendering | S-09 |
| ST-10 | Export saved | S-09 |
| ST-11 | Export failed / storage full | S-09 |

---

## 6 · MVP vs future

| Feature | Class | Reason |
|---|---|---|
| Import (picker + camera) | MVP | loop entry |
| Auto cutout + review/retry | MVP | confirmed core; failure must be survivable |
| Auto defaults after cutout | MVP | makes the first result finished; removes decisions |
| Scene library (6 scenes) | MVP | confirmed |
| Shadow, Light, Reflection rows | MVP | confirmed (shadow, light) / approved screen (reflection) |
| Global Apply checkpoint + Undo last + `was` reset | MVP | needed for trust; minimal |
| Compare (hold) | MVP | zero UI cost, high trust value |
| Export with social aspect presets + share sheet | MVP | confirmed "optional social post" at minimum scope |
| Entry list, duplicate, delete, local persistence | MVP | confirmed Studio |
| Manual cutout brush | later | complex; validate need via flagged-cutout rate |
| Revision history | later | Undo-last covers MVP |
| Scene filter / sort control | later | 6 items |
| Captions, overlays, templates, direct posting | later | "social post" undefined |
| Accounts, cloud sync | later | no requirement; adds sign-in friction |
| Batch editing, presets/templates | later | multi-car dealers only; unconfirmed audience |
| Licence-plate blur | later (strong candidate) | privacy value for sharing; unconfirmed |
| AI relight, ground-line/camera match, custom scenes, video | later | capability unknown |

---

## 7 · Recommended sequence for the remaining hi-fi screens

Decide first (blocking): the index meaning (§2) and the Apply model (§4). Then design in loop order, failures alongside each happy path:

1. **S-06 Editor states** (ST-07, ST-08): no change, pending 1 / many, applied, Undo in header, hold-to-compare. It is the core loop and the most reused grammar.
2. **S-04 Processing + S-05 Cutout review** (ST-04, ST-05, ST-06): the riskiest moment and where trust is won or lost.
3. **S-09 Export** (ST-09–ST-11): completes the loop; defines the formats ledger.
4. **S-01 Studio without index + empty state + row states** (ST-01, ST-02), **S-11** entry actions.
5. **S-03 Import sheet** and camera-denied state.
6. **S-07 Scene library as pushed screen** (index hidden, Filter removed) — small variant of an approved screen.
7. S-15 About (text only). Later items after MVP validation.

Each step: one screen, its states, checked against SPEC.md tokens (title block y 692–748, rows 56 pt, x 68 / 286 / 374, one orange max).
