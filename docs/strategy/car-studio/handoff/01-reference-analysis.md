# 01 Reference analysis

**Reference:** `../img/reference.png`, a 1000 × 1500 portrait poster. It presents a concept app UI for a supercar brand, with a phone mockup centred on a black field. It's used for its visual language only. Don't reproduce its layout, its brand names or its car.

## What is on the poster

| Layer | Observation |
|---|---|
| Canvas | Near-pure black (#000–#050505) fills about 75% of the frame. A huge darkened side view of the car sits behind everything at about 10–15% visibility, so it reads as atmosphere rather than as an image. |
| Construction | Thin dashed white lines at about 30% opacity form a loose grid: two verticals, three horizontals and two long diagonals. Small solid white squares (about 6 px) sit at some intersections like registration ticks. Two hatched protractor arcs mark angles, one labelled "34°". |
| Focal object | A phone mockup sits on the vertical centre axis. Its screen is a soft silver-to-white studio gradient. A black car, shot top-down and nose-first, sits in diffused overhead light and fades into a long soft shadow. |
| Data | The value "32" with a "%" is set huge in condensed bold italic. Above and below it, the next numbers sit as grey ghosts cropped by the card edge, so it reads like a rolling odometer. Small grey labels such as "Remaining range" and "120 KM" sit beneath it. |
| Type pairing | A condensed bold sans word ("Fuel") sits over a flowing script italic subline ("before delivery"). The car's model name is set entirely in script. Tiny tracked uppercase labels ("HIDE", "ADD", "MENU") carry small line icons. |
| Accent | The only colour is a tiny orange triple arrow (▸▸▸), well under 0.5% of the area. |
| Badge | A small white card with one cut corner breaks out below the phone, like a hang tag. It holds "NEW STYLE" in condensed italic and a script tagline. |
| Frame | A wordmark is centred at the top with "®", and a centred "2026©" sits at the foot. There's generous empty space above and below the phone. |
| Motion cues | Cards on the phone's carousel are cropped at the screen edges, which implies horizontal swiping. |

## Principles extracted

1. **Monochrome with one signal.** Black, greys and bone white carry everything. One warm accent is used at near-zero area and always means something.
2. **Extreme scale contrast.** Values are huge and labels are tiny, with nothing at medium size competing between them.
3. **Condensed plus script pairing.** A mechanical voice (condensed, italic, numeric) sits against a human voice (script). The script is used sparingly and always next to a roman word.
4. **Construction is decoration.** Dashed lines, tick squares and angle arcs give a technical, measured feel without using boxes.
5. **The car is lit, not illustrated.** Soft studio light, a long shadow and a near-monochrome grade. The car is the only rendered object.
6. **Negative space is a luxury signal.** At least 60–70% of the frame is empty.
7. **Data as hero.** A number, not a button or a card, is the largest element on the screen.
8. **Editorial framing.** A wordmark, a year mark and a tag card frame the poster like a magazine plate or a product launch.

## Anti-patterns the reference avoids, and Car Studio must avoid too

- Dashboards made of many equal cards, pill buttons and rounded containers.
- Rainbow gradients and glassmorphism. The phone screen's gradient is studio light, not decoration.
- Generic geometric sans type with no contrast.
- Several accent colours.

## How each direction translates it

| Principle | A · Telemetry | B · Darkroom | C · Atelier |
|---|---|---|---|
| Canvas | Black, kept | Warm developer black | Inverted to a lit bone cyclorama |
| Construction lines | Main system (drawing sheet) | Reduced to film-edge rails and crop marks | Faint ink lines on the cover only |
| Rolling numerals | Odometer readout, kept literally | A single numeral above a test strip of steps | A Bodoni black-italic value beside a tape |
| Script | One serif-italic sign-off | Grease-pencil hand marks | Script model-name signature |
| Signal colour | Orange datum square | Safelight red, only while processing | Rouge pin on the tape |
| Tag card | Engineering title block | Frame and edge code | "The Cover Issue" label |
