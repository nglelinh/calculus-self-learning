# Minh hoạ pages

Sources for the interactive pages in `interactives/chapterCC/`. Each output page is self-contained
(shared CSS and JS are inlined; only MathJax and, for 3D pages, Plotly load from a CDN; no polyfill.io).

```bash
python3 tools/minhhoa/build.py                       # pages/chapterCC/*.html -> interactives/chapterCC/*.html
python3 tools/minhhoa/embed.py [CC ...]              # replace "TODO Minh hoạ" comments in vi + en lessons with includes
tools/minhhoa/shot.sh interactives/chapter04/riemann-sum.html   # headless Chrome screenshot + JS errors
python3 tools/minhhoa/adapt_reused.py <path in interactive_math> <dest>  # copy a reused page and strip site-nav/kit scripts
```

- A page source starts with `<!--title:...-->`; add `<!--plotly-->` for 3D pages.
- Helpers in `common.js`: `Plot` (canvas axes, `fn`, `param`, `rect`, `arrow`, ...), `draggable`, `ui`, `levels`, `heat`,
  `contourSegs`, `surfaceData`, `arrows3d`, `simpson`, `fmt` (decimal comma on vi pages, point on en pages).
- Edit the source, rebuild, never edit `interactives/` by hand.
- Embed entries live in `embed.py` (ch 0–3) and `embeds_more.py` (ch 4–15).
- English UI: `build.py` also writes `name-en.html` (`<html lang="en">`) for every page, translated with `i18n.py`.
  Translations are dicts `EN = {vi: en}` in `i18n/common.py` (short shared strings) and `i18n/chapterCC/name.py`.
  After adding or changing Vietnamese text in a page, run `python3 i18n.py missing` and fill in the printed keys;
  the build stops if a string has no translation or Vietnamese is left. English notes write decimals with a point.
  The en lessons embed the `-en.html` copies.
