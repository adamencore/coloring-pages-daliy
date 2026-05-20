# Daily Coloring

A mobile coloring app where each day brings a new piece. Tap regions to recolor them — the artwork starts in a pale grayscale state and comes to life as you color it.

## Live site

[Deploy URL pending]

## Local development

This is a static site — no build step required to *run*. Just open `index.html` from a local server:

```bash
# Python 3
python3 -m http.server 8000
# Then visit http://localhost:8000
```

You can't just double-click `index.html` because the app uses `fetch()` to load piece data, which requires the `http://` protocol (browsers block `file://` fetches for security).

## Project structure

```
index.html                — Pre-built deploy file (this is what Netlify serves)
daily-coloring-app.jsx    — App source (the React component)
pieces/                   — One JSON per coloring page (fetched on demand)
  cheetah.json
  cockatoo.json
  wolf.json
  moose.json
  camping.json
  umbrella.json
  stars.json
  horse.json
  florals.json
  elf.json
netlify.toml              — Netlify config (no build step, just serves files)
_build/
  build_html.py           — Rebuilds index.html from the JSX after edits
```

## Editing the app

When you change the JSX, rebuild `index.html`:

```bash
cd _build
python3 build_html.py
```

This bakes the latest JSX into the HTML wrapper. Commit both files and push.

## Adding a new piece

1. Drop a new `<slug>.json` into `pieces/`
2. Add a manifest entry near the top of `daily-coloring-app.jsx` (in the `PIECE_MANIFEST` array — include id, title, artist, and a small inline thumbnail data URL)
3. Run `cd _build && python3 build_html.py`
4. Commit + push — Netlify auto-deploys

## How it works

- **Home tab** shows today's piece (rotates by day-of-year through the catalog)
- **Creation tab** is a grid of all pieces for testing
- Tapping a piece fetches that piece's JSON, decodes the region PNGs (base64), and renders them stacked into a single tappable canvas
- Each tap on the canvas does a per-pixel HSL swap on the tapped region — preserving lightness while replacing hue and saturation. This is what makes the texture and dark details survive the recolor.
- The app shell is 626 KB. Each piece's region data (550 KB - 1 MB) is fetched only when that piece is opened, then cached in memory for the session.

## Tech

- React 18 (loaded from CDN)
- Babel standalone (compiles JSX in-browser at load — adds ~1 sec to first paint)
- HTML5 Canvas for the tint engine
- LocalStorage for progress tracking
