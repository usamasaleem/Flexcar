# Car Studio: creative handoff package

Exploration phase, no product code. Telemetry (Direction A) is the selected direction; Darkroom and Atelier stay on file.

Car Studio is an automotive photo-editing app. It removes the background from an ordinary car photo, places the car in a new environment, adds a realistic contact shadow, adjusts the lighting and exports professional automotive imagery.

## Files

| File | What it holds |
|---|---|
| [01-reference-analysis.md](01-reference-analysis.md) | Breakdown of the reference poster and the principles taken from it |
| [02-concept-a-telemetry.md](02-concept-a-telemetry.md) | Direction A: Telemetry. Dark, technical, calibrated |
| [03-concept-b-darkroom.md](03-concept-b-darkroom.md) | Direction B: Darkroom. Analogue, silver gelatin, test strips |
| [04-concept-c-atelier.md](04-concept-c-atelier.md) | Direction C: Atelier. Light, editorial, couture |
| [05-shared-comparison-screen.md](05-shared-comparison-screen.md) | The one editor screen all three concepts must render, with fixed content |
| [06-comparative-evaluation.md](06-comparative-evaluation.md) | Scores, strengths, risks and open decision criteria |
| [07-gpt-astra-prompts.md](07-gpt-astra-prompts.md) | Self-contained image-generation prompts for GPT Astra |
| [08-telemetry-midjourney-v9.md](08-telemetry-midjourney-v9.md) | Telemetry (selected): 12 Midjourney V9 discovery prompts across three levels |

## Visual evidence already made

Each direction has a rendered concept board (HTML, then PNG) next to this folder:

- `../telemetry/board.png`, `../darkroom/board.png`, `../atelier/board.png`. These are 1600 px wide, with the full board.
- `../*/board-cover.png`. These are 1600 × 1000, the hero only.
- `../gallery/index.html`. The three directions side by side. Rebuild it with `python3 ../build_gallery.py`.
- `../img/reference.png`. The reference poster.

The car photos in `../img/` are AI-generated stand-ins of unbadged generic cars. They are not real stock, so don't use them in a live listing.

## How to use this with GPT Astra

1. Run the six **comparison screen** prompts in `07` first: two variants for each of A, B and C. They render the same screen with the same car, values and copy, so only the visual language differs.
2. Then run the hero, moodboard and imagery prompts for each concept.
3. Score the outputs with the rubric in `06`. Don't pick a direction from a single image.

Each prompt is self-contained: paste it as is, with no other context needed.
