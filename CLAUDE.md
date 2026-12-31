# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Clickable mockup of the new COCO Auto-école website (driving school, Étampes and Pithiviers). Site content and replies to the user are in French.

## Commands

```bash
cd src && npm ci          # fonts, read from node_modules at build time
cd src && python3 site.py # writes ../v2/index.html
```

There are no tests or linter. After a build, open every route (`#/<key>` of each `.page[data-p]`) with Playwright at 1440 px and 390 px and check: no JS errors, no horizontal overflow, no broken images, no `#/` link to a missing page (`#/call` is not a page: it opens the call dialog).

## Publishing

- GitHub Pages serves `main`: https://prestacomm.github.io/coco-auto-ecole-maquette/v2/ . The client sees every push to `main`.
- Show a screenshot and get the user's approval before pushing a visible change to `main`. Keep the unapproved work on a `claude/<topic>` branch.
- `v2/index.html` is generated but committed. Never edit it by hand; rebuild and commit it with the source.

## Architecture

`src/site.py` generates the whole site as one self-contained HTML file. There is no framework and no template file.

- Page bodies are Python strings built from small helpers (`head`, `sec`, `btn`, `cards`, `form`, `table`, `formula`). The `pages` dict maps a route key to its HTML; `nav` is the menu. The footer is inline in the final `html` f-string.
- Long texts taken from the client's current site live in `src/contenu/<key>.html`. To add one, also add `<key>` to `DETAIL` (title and "back" route). `txt()` drops the file's first `<h2>` and some leftover call-to-action lines.
- Images are embedded once as base64 in a JS `IMG` map. `img()` only emits `data-i`, so a new image must also be added to the `used` tuple.
- `src/v2.js` does hash routing, tabs, the NEPH field toggle and the mock form submit. `src/v2.css` holds the palette in `:root`.
- PDFs in `v2/brochures/` are linked by relative path. They are not generated.

## Content rules

- Do not invent facts (prices, success rates, certificates, reviews, people). Missing items are marked with `TODO("...")`, shown as a yellow "À compléter" tag.
- Current prices (`formula` calls, `unit` tables), valid from 05/01/2027, apply to both Étampes and Pithiviers (confirmed by the user). The downloadable price PDFs are common to both agencies (confirmed by the user), although their visible text names Étampes only.
- Forms send nothing (`data-mock`). The registration form asks for ID card scans, so a real version needs secure storage.
- The page is `noindex`.
- Every `a[download]` link is gated by the `#contact` dialog (`src/v2.js`). It is a mock: nothing is stored, and the PDF URLs stay public. Real lead capture has to be built on WordPress.
