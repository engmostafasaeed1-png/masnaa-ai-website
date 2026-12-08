# Masnaa AI | مصنع AI — marketing website

Static, bilingual (English `/`, Arabic `/ar/`, right to left) one-page site with light and dark mode.
No framework, no tracking, no external requests (fonts and logos are bundled). Whole site is about 320 KB.

## Build and preview

```
python build.py
python -m http.server 8765 --bind 127.0.0.1 --directory dist
```
Then open http://127.0.0.1:8765/ (English) and http://127.0.0.1:8765/ar/ (Arabic).
Needs Python 3.10+, Pillow, fontTools and brotli (`pip install --user pillow fonttools brotli`).

## Where things are

- `src/content.py`: ALL text, English and Arabic, plus `CONTACT_EMAIL` and `SITE_URL`.
- `build.py`: page structure, icons, font subsetting (WOFF2) and logo conversion (WebP) into `dist/`.
- `assets/site.css`, `assets/site.js`: styles (logical properties, so one sheet for both directions) and the small script
  (theme switch, phone menu, reveal on scroll).
- `assets/brand/`, `assets/fonts/`: logo PNGs from the agent repo; IBM Plex Sans Arabic and Readex Pro (SIL OFL licences included).

## Images and motion (2026-11-30)

- `assets/photos/stock/` 8 free Unsplash / Pexels photos, `assets/photos/ai/` 4 AI-generated images (8 Higgsfield credits),
  `assets/shots/` real screenshots of the agent on DEMO data (EN + AR). Sources and licences: `assets/photos/CREDITS.md`.
  `build.py` turns them into WebP (800 and 1600 px) in `dist/assets/img/`.
- `assets/motion.css` + `assets/site.js`: photo hero with parallax, the hero chat replays the example (question typed,
  check, answer, approval), question strip, product tour with auto-advancing tabs, photo cards, reading-progress bar.
  Everything stays readable at rest and respects "reduce motion".
- Private test link: `python build.py && python build_test_page.py` -> `dist-test/` (one page + `img/`), published to
  https://claude.ai/artifact/Q7f4ihFUM9smSy4BbcQQKJ (`#ar` = Arabic).

## Before publishing (owner decisions, none taken yet)

1. Public contact e-mail -> set `CONTACT_EMAIL` (the pilot button is disabled until then).
2. Hosting and domain (trademark / domain check still open) -> set `SITE_URL`.
3. Search engines are allowed since 2026-12-08 (INDEXABLE = True in src/content.py; sitemap.xml + robots.txt are generated).
4. Privacy / legal page if the host or a contact form needs one; have a lawyer review the footer "Important notes" (src/content.py, `notes`).
5. Re-read the honest status table against the product the day you publish.

Honesty rules: pilot stage, no claims of results, customers, "first" or certifications; unbuilt features are "Coming soon".
Nothing has been published or pushed.
