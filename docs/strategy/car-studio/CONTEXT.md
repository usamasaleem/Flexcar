# CONTEXT: Car Studio

## The product

**Car Studio** is an automotive photo-editing mobile app. It takes an ordinary car photo and:
- removes the background;
- replaces the environment;
- adds realistic shadows;
- adjusts lighting;

so the result looks like professional automotive imagery.

The repository is a Flutter starter app for iOS and Android, but **no product code is being written in this phase**.

## Repository context

- **Repo:** the Flexcar project, a Flutter app. The working worktree is `glaucus`, on branch `usamasaleem/flutter-project-setup`.
- **Related brand work:** the repo also holds a separate draft brand, "Garnet", in `docs/brand/` (Manrope, garnet palette). It covers a buyer app and a "Garnet Studio" photo app for FlexRate Cars. A previous project note records that the app being built is a photo tool (attach a photo, remove the background, add a new background, optionally make a social post), not a buyer app.
- **Open question:** how Car Studio relates to Garnet or Garnet Studio. Nobody has stated it, so don't assume the two brands merge.
- **Stand-in imagery:** the photos in `img/` and `docs/brand/photos/` are AI-generated, unbadged generic cars, not real stock.

## History of this exploration

All of this happened in December 2026.

1. **Reference.** The user supplied one reference poster (`references/original/radiance-reference-poster.png`): a concept phone UI for a supercar brand. The goal was to translate its visual language into an original identity for Car Studio. The analysis is in `VISUAL-REFERENCES.md` and `handoff/01-reference-analysis.md`.
2. **Three directions explored in parallel and rendered as HTML concept boards:**
   - **A · Telemetry:** dark, technical, calibrated.
   - **B · Darkroom:** analogue, silver gelatin, test strips.
   - **C · Atelier:** light, editorial, couture.

   An independent critic scored them out of 100:

   | Direction | Score | Critic's note |
   |---|---|---|
   | A · Telemetry | 81 | Most coherent and buildable, but safest |
   | B · Darkroom | 77 | Strongest product idea |
   | C · Atelier | 75 | Most premium-feeling, furthest from the reference |

   None reached the 90 target. One fix round followed, which nobody has re-scored. Details are in `handoff/02`–`06`.
3. **GPT Astra handoff v1.** Markdown files plus 15 self-contained image prompts (`handoff/07-gpt-astra-prompts.md`). This includes a shared comparison screen spec (`handoff/05`) so the three directions could be compared fairly. No results from those prompts have been returned to this project.
4. **Telemetry selected.** The user named Telemetry "the selected creative direction" and asked to expand it through Midjourney V9.
5. **Midjourney V9, round 1.** Twelve prompts across three levels: foundational, experimental and boundary-pushing (`handoff/08`). The user ran them and returned 12 images. Each was scored out of 25: 6 keep, 5 re-roll, 1 reference only (`handoff/09`). Round-2 re-roll prompts are written but haven't been run.
6. **This handoff:** a consolidation so GPT Astra can continue.

## Current state

- **Direction:** Telemetry is selected. Darkroom and Atelier are on file and not active.
- **Visual discovery:** round 1 is complete and reviewed. Round 2 prompts are ready and haven't been run.
- **Candidate refinements:** these come from round 1 and aren't approved. See `DECISIONS.md`.
- **Not started:** an approved refined moodboard, a refined Telemetry type and graphic system, and any interface design phase.

## User preferences observed

- Wants **real visual explorations**, not written descriptions only.
- Values **originality, sophisticated art direction, technical precision, editorial composition and premium automotive aesthetics**.
- Uses **budgets** for time, iterations and concurrent agents, plus a **quality gate** (target 90/100) with honest, evidence-based scoring.
- Prefers a **loop**: Analyze → Explore → Diversify → Challenge → Critique → Refine → Compare → Verify.
- Asks for **multi-agent work** (photography, typography, graphic language, critique) where the tool supports it.
- Wants **self-contained prompts**, ready to paste.
- Keeps phases separate: **no Flutter code** until asked, and **no premature final direction**.
- Delivers work across tools: Claude, GPT Astra, Midjourney, and also Figma, Codex image generation and Neue Maestro.

## Latest state · 2026-12-15 · UI review

The user approved Telemetry v2 as the baseline and commissioned three UI concepts. The earlier "Current state" above is historical. [Review the screen studies](ui-exploration/README.md) and await selection before continuing. The drawing board and material cues describe editing controls, while the shared sedan remains unobstructed.
