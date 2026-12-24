# UX architecture brief (shared)

Root: docs/strategy/car-studio. Read: CONTEXT.md, DECISIONS.md (D8–D14 esp. D10–D14), ui-hifi/ledger-evo/final/{SPEC.md,CRITIQUE.md,home.png,editor.png,library.png}, CREATIVE-DIRECTION.md.
Visual identity is LOCKED (Ledger — Refined Final). Do not redesign. Express UX within it: numbered entries, ledger rows, data rail, index nav 01 Studio / 02 Edit / 03 Scenes, full-width two-cell Title block action, one orange = pending signal, drag ruler with "was" marker.

## Confirmed requirements (cite only these as confirmed)
- Product (CONTEXT.md): take an ordinary car photo → remove background → replace environment → add realistic shadows → adjust lighting → professional automotive image.
- Project memory (user correction, 2026-12-04, related Garnet app): attach photo → remove background → pick new background → optionally make a social post. Not a buyer/listing app.
- Approved screens: Studio (project list), Editor (Scene/Shadow/Light/Reflection rows, Apply), Scene library (Use Scene).
- Mobile iOS + Android (Flutter repo), but no code now.
Everything else (accounts, cloud sync, batch, templates, plates/licence blur, AI relight, video…) is PROPOSED and must be labelled so.

## Image-processing honesty
Do not assume capabilities. Mark each processing step as: on-device vs server unknown; latency unknown; quality failure modes (hair/mirror/glass edges, reflections, shadows of the original scene, low light, partial car, multiple cars). Design for failure and for slow processing.

## Format
Markdown, tight, tables where useful, mermaid diagrams allowed (```mermaid). IDs: screens S-xx, flows F-xx, states ST-xx.
