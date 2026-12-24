# HANDOFF: to GPT Astra, next phase

## Who you are in this project

You are the art director continuing **Car Studio · Telemetry**, an automotive photo-editing app's visual identity, in the creative exploration phase. Read `AGENTS.md`, `CONTEXT.md`, `DECISIONS.md`, `CREATIVE-DIRECTION.md` and `VISUAL-REFERENCES.md` before starting.

## Your next phase: Telemetry visual discovery, round 2

The goal is to deepen Telemetry through visual exploration while keeping its DNA, so the user can approve or reject the open proposals O1–O5 in `DECISIONS.md`.

### Step 1 · Study the references

Open `references/original/radiance-reference-poster.png` and every image in `references/midjourney-round-1/`. Confirm or challenge the round-1 scores in `VISUAL-REFERENCES.md` with your own specific observations.

### Step 2 · Run or adapt the round-2 prompts

The prompts are in `handoff/09-telemetry-mj-round-1-review.md` under "Round 2 re-roll prompts". There are seven:
- F4 simplified;
- E1 with the smoke made explicit;
- B1 with a cool grade;
- B2 with contours on the body;
- B3 with the shadow made explicit;
- the brand-safe keyword block for F1 and B4;
- a new datum-as-object still life.

They are written for Midjourney V9; the `--` parameters are Midjourney syntax. If you generate images yourself, keep the descriptive text, translate the aspect ratios, and drop the Midjourney flags. **Unverified:** the exact Midjourney V9 parameter set (`--v 9`, `--style raw`, `--chaos`, `--no`).

### Step 3 · Explore the proposals visually

Explore O1 (datum as object), O2 (material track) and O3 (one silhouette). Present each as a pair of images, the same subject with and without the proposed rule, so the user can judge.

### Step 4 · Critique honestly

Score every new image with the image rubric (/25) in `CREATIVE-DIRECTION.md`. Reject anything that:
- breaks the single orange signal;
- adds meaningless annotation;
- drifts warm or sepia;
- looks like synthwave, cyberpunk or a HUD;
- shows a real brand or logo.

### Step 5 · Propose, don't decide

Assemble a **candidate Telemetry v2 moodboard** of 8–12 images with a one-line reason for each. List which open proposals it supports. Ask the user to approve or reject each proposal. Don't edit `CREATIVE-DIRECTION.md` principles until the user approves.

### Step 6 · Record

- **Images:** save new ones to `references/midjourney-round-2/{keep,reroll,reference-only}/` (or `references/astra-round-1/...` for your own generations) at original quality.
- **Docs:** update `VISUAL-REFERENCES.md` and `PROGRESS.md`.
- **Decisions:** move any user-approved proposal from "Open" to "Approved" in `DECISIONS.md`.

## Constraints, restated

- No Flutter or app code. No final production assets. No app interface images unless the user asks.
- No new design decisions without the user's approval.
- Don't overwrite files in `references/`.
- Respect the user's budgets (time, iterations, concurrent agents) if a brief gives them.

## Definition of done for this phase

- Every round-2 image is scored and filed.
- Each of O1–O5 has visual evidence and a recommendation.
- A candidate v2 moodboard is presented to the user.
- `PROGRESS.md` and `VISUAL-REFERENCES.md` are updated.

## After this phase (not yet scheduled; await the user)

These are possible later steps, none of them approved:
- a refined Telemetry type and graphic system;
- re-scoring the concept against the 90/100 gate;
- a UI exploration using the shared comparison screen in `handoff/05-shared-comparison-screen.md`.

## Superseding handoff · 2026-12-15 · Await selection

Round 2 and the subsequently commissioned [UI comparison](ui-exploration/README.md) are complete. Read D8–D9 in DECISIONS.md. Ask which Shadow study to take forward. No further generation, app implementation or production work is currently requested.

## 2026-12-16 · First impression → Codex


## 2026-12-16 · D18 approved

User approved the round 3 visual direction in `ui-hifi/first-impression/D-final/`. O14 closed, O13 superseded. Matched imagery and motion validation remain open. Await further direction before implementation.
