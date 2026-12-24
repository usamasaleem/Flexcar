# 06 Comparative evaluation

No direction is final. This file records the evidence so far and how to decide.

## Rubric

| Criterion | Weight |
|---|---|
| Alignment with the reference's visual language | 25 |
| Typography and composition | 25 |
| Originality and creative direction | 20 |
| Premium automotive aesthetics | 20 |
| Potential for product usability | 10 |
| **Target** | **90 / 100** |

## Scores so far

The independent critic reviewed every section of each board once, before a round of fixes. Nobody re-scored the boards after the fixes.

| Criterion | A · Telemetry | B · Darkroom | C · Atelier |
|---|---|---|---|
| Reference alignment /25 | 22 | 18 | 14 |
| Typography and composition /25 | 21 | 20 | 21 |
| Originality /20 | 14 | 17 | 16 |
| Premium automotive /20 | 16 | 15 | 17 |
| Usability potential /10 | 8 | 7 | 8 |
| **Total** | **81** | **77** | **75** |
| Designer self-score (for contrast) | 84 | 84 | 84 |

None reached 90.

### Evidence behind each score

**A · Telemetry**
- **What works:** the cover's grid, tick squares, 34° protractor and huge italic "64%" match the reference's language most closely. Its environment list, specified by Kelvin and gloss, plus the compare screen with a change log, make it the most buildable.
- **What doesn't:** a HUD with dimension lines is the expected move. The ghost numerals were nearly invisible, and phone text was about 8 px.
- **Fixed since the critique:** ghost numerals raised to 0.7 opacity, a clipped phone, text inside the phones raised to at least 10 px.

**B · Darkroom**
- **What works:** the "DEV / ELOP, not edit." hero and the test-strip cover. It is the only direction whose idea changes how editing works: choosing from real results instead of dragging a slider, and a contact sheet for comparing environments.
- **What doesn't:** the warm sepia and brush handwriting move away from the reference and risk a craft look. The contact-sheet labels were covered by marks.
- **Fixed since the critique:** clipped numerals, handwriting limited to one per section, label collisions, the empty safelight card, the clipped Lift screen.

**C · Atelier**
- **What works:** confident Bodoni and script typesetting, the colour ledger and the "car breaks the masthead" cover.
- **What doesn't:** inverting the canvas to light loses the most alignment points. The hero car covered about 60% of the masthead, and the glass showed the old background.
- **Fixed since the critique:** masthead legibility, smoked glass, faint construction lines added to the cover.

## Distinctness check

- **Surface:** clearly distinct. A is cool black and technical, B is warm black and analogue, and C is light and editorial. None is a colour swap.
- **Structure:** the three share the same board template, the same source photos and similar hero values. A and B are the closest siblings; C is the only truly separate visual language.
- **Controls:** genuinely different. A uses a ruler, B a test strip and C a tape. The shared comparison screen (file 05) is designed to test this difference.

## Trade-offs

| Question | A | B | C |
|---|---|---|---|
| Closest to the reference | ● | ◐ | ○ |
| Most original product idea | ○ | ● | ◐ |
| Most premium at first sight | ◐ | ◐ | ● |
| Easiest to build and learn | ● | ◐ | ● |
| Works outdoors and in a dark car park | ● | ● | ◐ (light-only) |
| Shows true paint colour | ◐ (proof mode on boards) | ○ (monochrome by default) | ◐ (silver grade by default) |
| Main risk | Generic "car HUD" | Kitsch or vintage; compute cost of 7 renders | Fashion cliché; loses the reference's black |

## Hybrids worth testing (not decisions)

- **B's interaction with A's finish:** test strips and a contact sheet on a cool black-and-metal surface, with no handwriting. The critic recommended this.
- **C's export layer on A or B:** editorial "cover" templates only at export, with the editor staying dark.

## How to decide

1. Render the six shared-screen images from `07-gpt-astra-prompts.md`.
2. Score each with the rubric above, plus four screen checks:
   - Is `64` readable in one second?
   - Is the active tool obvious?
   - Does the car sit on the floor?
   - Would a dealer trust it for a listing?
3. Show the screens to two or three target users without labels, and ask which feels most premium and which they would actually use.
4. Only then choose a direction or a hybrid, and record the decision.
