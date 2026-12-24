# PROTRACTOR

**Rationale.** The 34° hatched protractor stops being decoration and becomes the app's control grammar: values and choices are angles. The car stands on a measured ground line; light angle and shadow spread are drawn, not described.

**Interaction**
- **Home:** latest project as a large plate with its light angle. Below, an angular index: rows step inward along a 34° rake from the protractor at the left edge (full-width 64 px rows, tap to open). Full-width Title block "NEW FROM PHOTO →" (no orange: home has no pending change).
- **Editor:** four 52 px parameter rows on the left (Scene, Shadow, Light, Reflect) select the target. A quarter-arc dial anchored to the lower-right corner sets the value: drag the 44 px square thumb along the arc with the right thumb; ±1 ghost ticks and the 63·64·65 readout give fine control; tap the big numeral for numeric entry. Ground line, 34° light wedge and the measured shadow spread update live. Title block shows the pending change (only orange on screen) and APPLY →.
- **Library:** one large preview with sun elevation. Rotary selector below: scenes sit on an arc, coded by light angle; swipe horizontally to rotate, the item under the vertical datum is previewed. Edge thumbs peek to show the carousel continues. Title block "CYC → DUSK / USE SCENE →".

**DNA mapping.** Palette only; orange once per screen (pending dot; none on home). Barlow 800 italic numerals, 700 upright words; Inter Tight 600 secondary; Martian Mono for measured labels. Dashed construction lines, tick squares, 34° hatch, ±1 ghost readout. Square corners, no cards/glow.

**Known weaknesses.** Home's angular index is weakly angular (stepped indent only) and the protractor wedge there reads as an orphan. Dial dominates editor's lower half; parameter rows lose space and Scene row should probably route to the library rather than the dial. Library shows only 3 full scenes; rotary discoverability relies on peeking thumbs. Editor stage has unused space above the car. Shadow blob is a CSS gradient (should be the real render).

**Self-score (honest):** Telemetry fidelity 20/25 · Typography & composition 15/20 · Originality 16/20 · Mobile usability 14/20 · Craft 10/15 → **75/100**.

## v2 changes (after CRITIQUE.md, critic score 71)
1. **True angles.** Library: the 12° wedge now sits on the preview's horizon line and is drawn at exactly 12° (arc end at 78.25, −16.63 on r=80), labelled "HORIZON · SUN 12°", matching the readout. Home: the orphan 34° wedge is removed; the stepped rake is replaced by one aligned column (names share one x).
2. **Editor.** Stage moved up ~90 pt, dead space gone; controls start at y=356. Parameter values are Barlow 800 italic 24 pt (CYC / 64 / 34° / 20). Dial centre moved from x=374 to x=352, so the thumb and "100" stay ≥22 pt from the right edge; "100" unclipped. Dial remains right-thumb biased (see weaknesses).
3. **Contact shadow.** Graphite floor band below the ground line with three blurred layers (core under tyres, mid, soft spread). SHADOW SPREAD dimension now spans the visible soft layer (x 25–345). LIGHT 34° label moved to the dimension row.
4. **Library.** The user's car (cutout) is composited on the selected scene, cropped to the empty road so the stock car is out of frame, with a contact shadow. Non-selected scenes are CSS-built plates (carbon, dashed horizon, mono name: CYC, MIST, WET, SALT) so they read as environments. Rotary moved up 40 pt; peeking plates no longer touch the title block.
5. **Export** icon enlarged inside its 44 pt box. Home lead plate darkened to near-mono (grayscale .9, brightness .38).

**Remaining weaknesses (v2):** home no longer expresses the protractor idea at all (it is now a clean list); the composited car's lighting does not match dusk; plate horizons are identical, not angle-true per scene; dial still right-handed (a mirrored left-hand setting is the proposed fix); dead band remains between the rotary and the title block.

**Self-score v2:** Telemetry 21/25 · Type & comp 16/20 · Originality 16/20 · Mobile 15/20 · Craft 11/15 → **79/100** (expect the critic to land 3–4 lower).

## v3 changes (after critic v2 re-score, 77)
v2 PNGs snapshotted to `../_v2/protractor/`.
1. **Home.** The protractor idea is back as measurement: each project row has a small hatched wedge drawn at that project's true light angle (22°, 48°, 8°), and the lead plate has a ground line with a true 34° wedge matching its LIGHT 34° readout. The lead plate is now the cutout car on a Carbon plate with a contact shadow, so the paint keeps its true colour and only the background is graded. Thumbnails are no longer muted. Rows are 84 pt, which removes the dead band above the title block.
2. **Library.** Two-layer contact shadow (soft and tight) under the composited car. Edge plates are now fully on screen (48 pt, top corners). Every scene plate draws its own dashed horizon and a wedge at its true sun angle (WET 62°, CYC 48°, MIST 5°, SALT 2°).
3. **Editor.** "DIAL HAND" left/right toggle (44 pt cells) under the parameter rows; LEFT mirrors the dial to the lower-left corner. The mirrored state is specified, not drawn.

**Still weak:** the mirrored left-hand dial is not rendered; car lighting in the library composite does not match dusk; the home thumbnails are full colour beside a near-mono plate, so values compete a little; the 2° and 5° wedges are barely visible at that size (true, but faint).

**Self-score v3:** Telemetry 22 · Type & comp 16 · Originality 17 · Mobile 16 · Craft 11 → **82/100** (expect the critic about 3 lower).
