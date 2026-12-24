# AGENTS.md: Car Studio · Telemetry

Shared instructions for any agent (GPT Astra, Codex, Claude or others) working in `docs/strategy/car-studio/`.

## Read first, in this order

1. `CONTEXT.md`: what the project is and where it stands.
2. `DECISIONS.md`: what is decided, rejected or still open. Don't relitigate decided items.
3. `CREATIVE-DIRECTION.md`: the Telemetry rules to follow.
4. `VISUAL-REFERENCES.md`: what each reference image is for.
5. `HANDOFF.md`: what to do next.
6. `PROGRESS.md`: what is done and what remains. Update it when you finish work.

## Phase and scope

- **Creative exploration and moodboarding only.** Don't write Flutter or app code. Don't build the functional app or backend. Don't produce final production assets.
- **Use image generators only for moodboarding and visual discovery.** This covers Midjourney, GPT Astra or Codex image generation.
- Don't generate application-interface images unless a task explicitly asks for UI exploration. The last user brief for Midjourney excluded interfaces.
- **Don't finalize or change the creative direction on your own.** Propose; the user approves. A candidate rule becomes a rule only after the user approves it. Record it in `DECISIONS.md` when they do.

## Working rules

- **Keep the Telemetry DNA** from `CREATIVE-DIRECTION.md` in every output.
- **Avoid in every output:**
  - generic racing aesthetics or gaming interfaces;
  - excessive HUD elements or meaningless technical annotation;
  - cyberpunk or synthwave, or unnecessary neon;
  - visual clutter or conventional SaaS design;
  - excessive cards, rounded containers or pills;
  - unmotivated gradients or glassmorphism;
  - generic typography;
  - generic "AI-generated" aesthetics.
- **No real car brands, logos, crests, model scripts or readable licence plates** in anything meant to be shared. Internal moodboard images that show them must be labelled "internal only".
- **Set text outside the image.** Image generators garble text, so generate without text and set type afterwards, or keep to at most two short quoted strings.
- **Score honestly.** Use the rubric in `CREATIVE-DIRECTION.md` and cite specific visual observations. Don't inflate scores.
- **Keep reference images unchanged.** Never overwrite or recompress the files in `references/`. Put new images in a new round folder.
- **Record what happened.** Add a dated entry to `PROGRESS.md` for every round of work. New decisions go in `DECISIONS.md`, with the user's approval noted.
- **Git:** don't commit, push or open pull requests unless the user asks. The repo's current branch is `usamasaleem/flutter-project-setup`; this folder isn't committed yet.

## Folder map

```
docs/strategy/car-studio/
  AGENTS.md  CONTEXT.md  CREATIVE-DIRECTION.md  VISUAL-REFERENCES.md
  DECISIONS.md  HANDOFF.md  PROGRESS.md        ← this handoff (start here)
  references/                                   ← curated images, original quality
    original/                                   ← the user's reference poster
    midjourney-round-1/{keep,reroll,reference-only}/
  handoff/                                      ← earlier detailed docs 01–09 (source material)
  telemetry/ darkroom/ atelier/                 ← rendered concept boards (HTML + PNG)
  gallery/  build_gallery.py                    ← side-by-side comparison page
  img/                                          ← stand-in photos used by the boards
  midjourney/round-1/                           ← working copy of round 1 images
```
