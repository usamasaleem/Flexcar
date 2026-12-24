# Apply button: three concepts (Concept 1, Title block, approved; see D10)

**Scope:** only the Apply button on the Shadow editor screen. Nothing else on the screen changes, and its function stays the same: it commits the current Shadow edit. The base screens are `originals/A.png` (Bench) and `originals/C.png` (Roll), both 1179 × 2556. Study B is excluded, per the joint review.

The values in these concepts (52 → 64, Pass 02 / 03) are review fixtures, not measured data.

## Why the current button feels disconnected

| Aspect | Current button | Problem |
|---|---|---|
| Mass | Full-width bone-filled bar, about 361 × 52 pt | It's the largest solid area on the screen, so it competes with "64%". That breaks P.04 ("numbers are the hero"). |
| Grid | Spans the full width, centred | It ignores the 6-column datum grid. Nothing else on the screen is a full-width slab. |
| Meaning | The word "Apply" alone | Every other element carries a value. The button says nothing about what will be committed, which breaks P.01 ("measure, don't decorate"). |
| Signal | No relation to the orange datum | The orange marks the active value on the ruler, then disappears just when the value is committed. |
| Type | Centred condensed 700 | Correct style, but set like a generic app button rather than an engineering label. |

## Concept 1 · Title block

**Rationale:** an engineering drawing closes with a title block, where the drawing is checked and signed. The button becomes that block. It states the change, then commits it.

- **Dimensions:** spans columns 2–6, right-aligned, about 300 × 56 pt. Column 1 stays empty, keeping some empty space while giving a large touch target. Inside are two cells divided by a 1 px hairline: a data cell about 60% of the width and an action cell about 40%.
- **Typography:**
  - data cell: Martian Mono 10–11 pt, uppercase, +14% tracking, reading `Δ SOFTNESS 52 → 64`;
  - action cell: Barlow Condensed 700, upright, 22 pt, reading `APPLY` with a small `→`.
- **Treatment:** a 1 px bone outline, transparent fill, square corners, and small tick squares at the two outer corners, matching the canvas crop marks.

**States:**

| State | Appearance |
|---|---|
| No change | Outline graphite, text alloy, reads `NO CHANGE`; not interactive |
| Pending | Outline bone; a 6 px orange datum sits in the top-left of the data cell (the only orange while the ruler is idle) |
| Pressed | The action cell fills bone with void text; the data cell stays as it is |
| Applied (about 1.2 s) | The datum disappears; the data cell reads `SOFTNESS 64 · SET`; then the button returns to the no-change state |
| Focus | A 2 px bone outline, offset 3 pt |

## Concept 2 · Datum rule

**Rationale:** editorial typography with no box at all. A ruled line, like a signature line on a drawing sheet, carries the commit. This is the most radical of the three, and the least box-like.

- **Dimensions:** a full-row touch target 56 pt tall. Visually, a 1 px bone rule runs from column 1 to column 6, with tick squares at its ends and at the column-4 crossing.
- **Typography:** `Apply` in Barlow Condensed 700, 28 pt, left-aligned and sitting on the rule. On the right, Martian Mono 10 pt reads `PASS 02 / 03`.
- **Treatment:** no fill and no outline, only the rule and the type.

**States:**

| State | Appearance |
|---|---|
| No change | Rule graphite, text alloy |
| Pending | Rule bone; the orange datum sits at the rule's right end |
| Pressed | The rule thickens from 1 to 3 pt, and the datum travels left to the tick at the label |
| Applied | The rule rests at 1 pt; the label reads `Applied`; the datum is gone |

**Risk:** this has the weakest button affordance of the three. It needs a usability test before approval.

## Concept 3 · Calibration seal

**Rationale:** a precision instrument's calibration seal. A compact, asymmetric commit block sits beside the readout of what is committed. It's also the one legitimate place for the serif "engineer's hand" annotation: the sign-off after commit.

- **Dimensions:** a solid bone block on columns 5–6, right-aligned, about 120 × 56 pt. On columns 1–4, left-aligned, sits a mono readout plus a small italic value.
- **Typography:**
  - block: Barlow Condensed 700 at 20 pt, reading `APPLY`, in void on bone;
  - readout: Martian Mono 10 pt, reading `SOFTNESS`, followed by `64%` in Barlow Condensed 800 italic at 22 pt;
  - after commit: Instrument Serif italic at 18 pt, reading *approved*.
- **Treatment:** the bone block keeps one clear primary affordance but is only a third of its current area. Square corners. A 6 pt notch cut at its top-left corner echoes the reference's cut-corner tag card.

**States:**

| State | Appearance |
|---|---|
| No change | Block graphite with alloy text |
| Pending | Block bone, plus the orange datum beside the readout value |
| Pressed | Block inverts to a void fill with a bone outline |
| Applied | The readout is replaced by *approved* in the serif hand for 1.2 s, the datum disappears, then the button returns to no change |

**Risk:** the target is narrower. At about 120 pt wide it's still well above the 44 pt minimum, but it's less thumb-central.

## Comparison

Scored 1–5 on each criterion; the maximum is 25.

| Criterion | Current | 1 · Title block | 2 · Datum rule | 3 · Calibration seal |
|---|---|---|---|---|
| Telemetry consistency | 2 | 5 | 5 | 4 |
| Originality | 1 | 4 | 5 | 4 |
| Visual hierarchy (64% stays the hero) | 2 | 4 | 5 | 4 |
| Usability | 5 | 5 | 3 | 4 |
| Craftsmanship potential | 3 | 5 | 4 | 4 |
| **Total** | **13** | **23** | **22** | **20** |

**Recommendation: Concept 1, Title block.**
- It keeps a large, obvious primary target.
- It cuts the bone mass to an outline, so 64% stays the hero.
- It ties the orange datum to the commit.
- It turns the button into data, matching P.01.

Concept 2 is the bolder editorial option and is worth a usability check. Concept 3's serif *approved* sign-off could be borrowed later only if you ask; I haven't merged it.

**Open caution, from the joint review:** `52 → 64` shows a previous value. Show it only if the app really stores the pre-edit value. Otherwise the data cell reads `SOFTNESS 64`.

---

## Astra prompts: one per concept, standalone

Attach `docs/strategy/car-studio/ui-exploration/originals/A.png` (Bench) as the base image for each. For C (Roll), swap the attachment and keep the prompt the same.

### Prompt 1 · Title block

```
Edit the attached mobile app screenshot (1179x2556, a dark automotive photo-editing app called Car Studio, "Telemetry" visual style: near-black #050506 background, bone white #E6E7E9 text, alloy grey #8B8F96 labels, graphite #2A2C30 hairlines, one tiny signal-orange #FF4F12 accent, condensed bold sans numerals, small uppercase monospace labels). Change ONLY the full-width bone-white "Apply" bar at the bottom of the screen; keep every other pixel identical: status bar, top bar, car photo, "SHADOW" title, large "64%" readout, ruler slider, Length and Opacity line, tool row and home indicator.

Replace the Apply bar with an engineering-drawing title block: a transparent rectangle with a 1px bone-white outline and square corners, about 300x56 points, right-aligned to the screen's right margin so the leftmost sixth of the width stays empty. Tiny solid bone tick squares sit on its two outer corners, like the crop marks around the photo. A vertical 1px hairline divides it into two cells: the left cell (about 60%) holds small uppercase monospace text "Δ SOFTNESS 52 → 64" in bone with a tiny 6px signal-orange square in its top-left corner; the right cell (about 40%) holds "APPLY →" in condensed bold upright sans, bone white. Same vertical position as the old bar. No fill, no gradient, no glow, no rounding, no new colours. Precise, editorial, premium.
```

### Prompt 2 · Datum rule

```
Edit the attached mobile app screenshot (1179x2556, a dark automotive photo-editing app called Car Studio, "Telemetry" visual style: near-black #050506 background, bone white #E6E7E9 text, alloy grey #8B8F96 labels, one tiny signal-orange #FF4F12 accent, condensed bold sans numerals, small uppercase monospace labels). Change ONLY the full-width bone-white "Apply" bar at the bottom; keep every other pixel identical: status bar, top bar, car photo, "SHADOW" title, large "64%" readout, ruler slider, Length and Opacity line, tool row and home indicator.

Replace the Apply bar with a typographic signature line, with no box and no fill: a single thin 1px bone-white horizontal rule across the content width, with tiny solid tick squares at both ends and one at two-thirds of the way across. The word "Apply" in large condensed bold upright sans (about twice the tool-row label size), bone white, left-aligned and sitting directly on the rule. At the rule's right end, small uppercase monospace text "PASS 02 / 03" in alloy grey, and a tiny 6px signal-orange square at the rule's right tip. Same vertical position as the old bar. No rounding, gradients, glow or new colours. Quiet, editorial, precise.
```

### Prompt 3 · Calibration seal

```
Edit the attached mobile app screenshot (1179x2556, a dark automotive photo-editing app called Car Studio, "Telemetry" visual style: near-black #050506 background, bone white #E6E7E9 text, alloy grey #8B8F96 labels, one tiny signal-orange #FF4F12 accent, condensed bold sans numerals, small uppercase monospace labels). Change ONLY the full-width bone-white "Apply" bar at the bottom; keep every other pixel identical: status bar, top bar, car photo, "SHADOW" title, large "64%" readout, ruler slider, Length and Opacity line, tool row and home indicator.

Replace the Apply bar with an asymmetric calibration seal. On the right, a compact solid bone-white block about 120x56 points with square corners and a small 45-degree notch cut from its top-left corner, like a hang-tag, containing "APPLY" in condensed bold upright sans in near-black. On the left, aligned to the left margin on the same baseline, small uppercase monospace "SOFTNESS" in alloy grey followed by "64%" in condensed extra-bold italic bone white, with a tiny 6px signal-orange square just after it. Empty space between them. Same vertical position as the old bar. No rounding, gradients, glow or new colours. Crafted, precise, premium automotive.
```
