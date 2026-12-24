# Telemetry v2 · Shadow editor

[Public comparison](https://car-studio-telemetry-ui.vercel.app/) · [Local gallery](gallery/index.html) · [Shared brief](../handoff/05-shared-comparison-screen.md) · [Round 2](../round-2/index.html)

Three static concept PNGs. The gallery switches between whole screens and aligned controls. Open a screen to cycle through the studies with arrows or save a PNG. No editing gesture is implemented. Await the user's selection.

| Screen | Telemetry /25 | Type & composition /25 | Originality /20 | Usability /20 | Craft /10 | Total |
|---|---:|---:|---:|---:|---:|---:|
| [A · Bench](gallery/A.png) |24|23|16|19|9|91|
| [B · Sector](gallery/B.png) |23|23|19|17|9|91|
| [C · Roll](gallery/C.png) |24|23|19|17|9|92|

Independent visual review, target 90. Usability is estimated from stills. A one-point difference does not establish a preference.

- **Bench.** Tap to jump or drag along the engraved 0–100 ruler. The 63 and 65 outlines give context without a second axis. The mapping is immediate but the most conventional of the three.
- **Sector.** Trace the machined semicircle. The marker sits 25.2° clockwise from vertical, 64% of 180°. The metal catches light like the car. A finger may cover the marker. Keep the readout clear and allow horizontal dragging as an alternative.
- **Roll.** Swipe the number upward to advance one step, downward to decrease. Use the lower rail to cover distance. The orange square indicates the fixed reading position. The white index tracks absolute position. Strongest connection to the original reference, greater gesture discovery risk.

If selected for prototyping, test 44 pt minimum hit zones, one adjustable accessibility value for Softness and non-announced ghost values. Keep shadow feedback visible during edits.

## Process and reproducibility

1. GPT Image Generation produced three complete screen images using [these prompts](originals/prompts.md). The immutable 887 × 1774 [A](originals/A.png), [B](originals/B.png) and [C](originals/C.png) differ in bodywork and proportions. Use the aligned exports for review.
2. Shared A's header photograph and status area across all three studies. Reworked A into a horizontal sequence, moved C's title beside the reading and added its absolute index. First aligned review scored 89 / 87 / 92. Crowded digits and B's inaccurate marker needed correction.
3. Regenerated B's [blank metal surface](originals/rim.png) from its UI reference, then typeset its value and indexed its sweep mathematically. Spaced A's digits, restored both neighbours and rebuilt the shared navigation, readouts and tool icons. C retains its generated rolling number and scale. Independent scores above reflect this pass.
4. Export verification. The shared brief's 390 × 844 pt and 1179 × 2556 px specifications conflict. Prioritized its explicit pixel dimensions using 393 × 852 CSS px at 3×. Render [plates.html](plates.html) in Chromium after fonts load, showing one main element at a time at the same origin. Capture each at device scale 3. This avoids subpixel differences across adjacent columns. All PNGs use the same 34° graphite sedan, 64% softness, 1.4 m length and 0.71 opacity.

Only gallery/ is hosted in the separate car-studio-telemetry-ui Vercel project. Original generation files and documentation stay local. The Round 2 gallery is unchanged.

## D10 · Title block

Bench and Roll now use the shared title-block.js and title-block.css in ../type-test/. The original 1179 × 2556 plates are preserved under before-d10/. For aligned exports load plates.html?export at 3×, one visible study at a time. Only A and C are updated. The [interactive preview](https://telemetry-type-study.vercel.app/#action) commits the current value in memory until reset or reload. Publish both title-block files with the type test.
