# Garnet Brand v1

Draft brand system for Garnet, the proposed new name for FlexRate Cars (4625 Wynn Rd, Las Vegas).
Covers the buyer app, the Garnet Studio photo app and, later, the website.

- Guideline page: `garnet-brand-guidelines.html` (published privately at https://claude.ai/artifact/5P6WZNqM2z9De9oy6La32B)
- Tokens: `tokens/garnet.tokens.json`, `tokens/garnet.css`
- Flutter theme: `../../lib/brand/garnet_theme.dart` (not yet applied in `main.dart`)
- Logos `logo/`, app icons `app-icons/`, UI icons `icons/`, placeholders `illustration/`
- Social templates `templates/social/*.html`, renders in `templates/social/png/`
- Font: Manrope variable (SIL OFL) in `fonts/`
- AI brief: `garnet-brand-ai.md` (paste into any AI tool before it makes Garnet work)

## Rebuild

```sh
python3 -m pip install fonttools
python3 docs/brand/build_assets.py              # logos, icons, tokens, Flutter theme
python3 docs/brand/build_guidelines.py --render # guideline page + social PNGs (needs Google Chrome)
```

Edit colours, type and spacing in `build_assets.py`; never hand-edit generated files.

## Open items

- The name is not cleared. No USPTO or Nevada search has been done, and a Pennsylvania
  dealer group trades as Garnet (Garnet Volkswagen, Garnet Audi/VW Reading). Get an attorney
  clearance search before spending on signs or store listings.
- Spanish copy needs review by a native speaker.
- Any monthly payment, down payment or APR wording needs legal review before use.
- Mockups use drawings and sample prices; replace with real photos of real stock.
