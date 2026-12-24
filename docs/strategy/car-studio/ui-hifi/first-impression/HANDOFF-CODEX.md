# Handoff · First impression, round 3 (for Codex)

Written 2026-12-16 by Claude Code. Owner from now on: Codex. Paths are relative to `docs/strategy/car-studio/` (ROOT) in this worktree (`glaucus`, branch `usamasaleem/flutter-project-setup`). `docs/` is untracked: work in this checkout, not a new worktree.

## Where it stands

- The user asked for a hi-fi first-launch experience: launch screen, splash, welcome, walkthrough, Get Started, transition into the Studio, returning launch. **Hi-fi visual design and an interactive prototype only. No Flutter code.**
- Three treatments explored (A-unveiling, B-one-take, C-calibration), then merged into **`ui-hifi/first-impression/D-final/`** (10 screens). This is the current design: "one plate, one take".
- Independent critic scores (`CRITIQUE.md`): before 63 · A 75 · B 80 · C 77 · **D 87**. Target was 95. Not approved yet: logged as **O14** in `DECISIONS.md`.
- Review artifact: `ui-hifi/first-impression/index.html`, built by `build_artifact.py` from `eval.json` and the PNGs.

## Read first (10 min)

1. `ROOT/AGENTS.md` (rules for every agent; obey them).
2. `ROOT/DECISIONS.md` D14–D17, O13, O14. Key rules: D16 orange = only what is changing or live, max 3 marks per screen; D17 no serif or serif italic anywhere.
3. `ui-hifi/first-impression/BRIEF.md` (hard rules for these screens).
4. `ui-hifi/first-impression/D-final/NOTES.md` (screens, gestures, motion, TEMP images).
5. `ui-hifi/first-impression/CRITIQUE.md`, section "Round 2 · D-final" (the fix list).

## Your task: round 3 fixes in D-final

Edit `D-final/_build.py` (it writes every `NN-*.html`), then run `./_render.sh` there. Fix these, all from the critic's round 2:

1. **05/06 protractor:** it starts in mid-air (y≈288). Anchor its origin on the floor line (y≈442) and keep the ray ending 12 pt clear of the car.
2. **05/06 ghost numerals:** the ±1 neighbours (19/17, 35/33) sit in a side column. Stack them directly above and below the main readout as outline numerals, or remove them. They must not overlap the ruler (band y 636–684).
3. **04 "key off":** stop dimming the whole cutout; show the cutout at normal exposure. The key light adds on top in 05/06.
4. **04 rail:** fill `SC 5600K · SH 64` already at 04, so only `LT` changes during the drag (05) and lands on 06.
5. **08 settle:** "YOUR CAR / IS NEXT." must be fully gone before `0001` appears; no double layer in the keyframe.
6. **10 returning:** the launch mark must not draw over the car or `0042`. Show the mark fading out over Void, with the home at low opacity, or the home alone.

Do **not** replace `AUTO` on 04 with an edge-quality percentage: whether the cutout engine reports confidence is unknown (E-04 in `ux/04-UX-ARCHITECTURE.md`), so that number would be invented.

Don't change 09 (it must stay identical to `ui-hifi/onboarding/t02-landing.html`). Don't change any other folder.

## Optional step 2: only if the user says yes in your chat

The light beat is faked in CSS, which is the main reason the score is capped. Ask the user before generating anything. If they agree, use Codex image generation (moodboard/TEMP use only, internal):

- **Key-light set:** same unbranded red mid-size sedan, front three-quarter, on a dark graphite studio cyclorama. Three frames with **identical camera, pose and framing**: key light off (ambient only), key at 18° elevation from the upper left, key at 34°. Aspect about 2.3:1. No text, logos, badges or licence plates.
- **Pixel-matched pair:** one ordinary daylight phone photo of the same car (plain wall, 1:1), plus the same frame cut out on pure black.

Save to `ui-hifi/first-impression/gen/` with the prompt next to each file. Never overwrite `ROOT/img/` or `ROOT/references/`. Mark them "TEMP · internal only" in NOTES.md. Swap them into D-final only if they keep framing identical across the set.

## Check your work

- Render: `cd ui-hifi/first-impression/D-final && python3 _build.py && ./_render.sh`.
- Look at every changed PNG yourself; compare with the previous version. Make a before/after contact sheet `_r3-compare.png`, with old and new side by side.
- Count orange per screen: 0 at rest, ≤ 3 on 05 only, all about the key light.
- Rebuild the artifact: `cd .. && python3 build_artifact.py "$PWD" index.html`. Update `eval.json` → `remaining` (remove what you fixed). Don't raise scores yourself; write your own honest note under a new "Round 3" heading in `CRITIQUE.md`, and say that it is self-assessed.

## Finish

- Add a dated entry to `ROOT/PROGRESS.md`: what changed, what's still open.
- Do not mark O14 approved, do not commit, push or open a PR.
- Stop and report to the user: changed screens, contact sheet path, remaining issues. **Await creative approval.**
