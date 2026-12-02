# Loopday website (coded prototype)

Static site: `index.html`, `styles.css`, `main.js`, `assets/`. No build step.

- Live at https://loopdayapp.com, served by GitHub Pages from the `main` branch root of `loopdayHQ/website` (custom domain in `CNAME`).
- onloopday.com is served by `loopdayHQ/onloopday-redirect`, which forwards every old URL to the same path here and keeps the Apple/Android app-link files the shipped app needs. Don't delete it.

- Run `./bump.sh` before each commit so browsers pick up CSS and JS changes.
- Hero photo: Unsplash, by @rizlas (https://unsplash.com/photos/O1iH3EmWvbM), free under the Unsplash License. `hero-wide.webp` is the desktop crop, `hero-portrait.webp` the phone crop.
- Legal and support pages live at `support/`, `privacy-policy/`, `terms-of-service/` and `refund-policy/` (the same paths the App Store listing and the app's paywall use). Edit the text in `content/legal/*.md` (the Apple-approved text live on Framer since Nov 2025, converted verbatim), or the Support page in `tools/build_legal.py`, then run `python3 tools/build_legal.py` and `./bump.sh`.
- SEO one-pagers live at `features/`, `pricing/`, `faq/`, `about/` and `press/`. Their copy is in `tools/build_pages.py`. The nav and footer shared by every generated page are in `tools/site_parts.py`; keep the home page's nav and footer in step with them. Run `python3 tools/build_pages.py`, then `./bump.sh`. Add any new page to `sitemap.xml`.
- Press kit files are in `assets/press/`. If you change one, rebuild `loopday-press-kit.zip`.
