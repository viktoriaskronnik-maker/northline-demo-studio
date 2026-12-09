# Northline Demo Studio

A small fictional B2B studio website, built as a demo for a **Tiny Ant Visitors**
tutorial video. Nothing here is a real offer and every page is marked `noindex`.

Live: https://viktoriaskronnik-maker.github.io/northline-demo-studio/

## Pages

| Page | File |
|---|---|
| Home | `index.html` |
| Services | `services.html` |
| Pricing | `pricing.html` |
| Privacy | `privacy.html` |

Plain HTML and CSS. Every link is a full page load, so each page shows up as a
separate page view in Visitors.

## The Tiny Ant line

Each page has this marker in `<head>`:

```html
  <!-- Tiny Ant: paste the one line from Settings here -->
```

The line itself (also kept in `TINY-ANT-LINE.txt`) goes directly under it:

```html
  <script src="https://app.tinyant.io/v.js" data-ws="yrtbrmmdta5ks5v6" defer></script>
```

That is the public website code with the workspace id, not an API key. Copy it
from **Settings -> Identify companies visiting your site -> 3. Add one line to
your website -> Copy** of the workspace you are demonstrating.

- **before** state: the marker comment only, no script. The recording starts here.
- **after** state: the script present exactly once in the head of all four pages.

## Rebuilding from the template

`build.py` holds one shared `HEAD` template for all four pages and shows exactly
where the Tiny Ant line is inserted. It regenerates both states:

```bash
python3 build.py out      # -> out/before/ and out/after/
```
