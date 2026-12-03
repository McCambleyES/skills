---
name: minimal
description: Minimal, a flat square greyscale design system drawn from a set of e-commerce checkout wireframes, with black ink on white paper, 1px rules, a brick-red brand rule, and colour only for meaning (errors, status signals, diagram categories, annotations). Includes a diagram kit for flows, journey maps and boards. Use when styling a page, artifact, deck, video, board, wireframe or diagram in Minimal, or when another skill names Minimal.
---

# Minimal

Minimal is a design system: white paper, black ink, a short grey ramp, square corners, no shadows, and a 1px black rule over each group. Colour is reserved for meaning: the brick-red brand rule, form errors, status signals and the pastel categories of research diagrams. This folder is its source of truth. Its claude.ai copy is the "Minimal" Design System artifact (https://claude.ai/artifact/Lp3KX4W21oRSnGmYsHwVFR); keep the two in step.

`SKILL_DIR` means the folder this file is in.

## Files

| Path | What it is |
|---|---|
| `README.md` | The brand book: principles, tone, colour, type, spacing, icons, diagrams, motion, do and don't. **Read it in full before styling anything.** |
| `tokens.json` | Every token with its value per theme and a usage note. Light is the primary theme; dark is derived. |
| `tokens.css` | The tokens as CSS custom properties, light and dark. Generated: run `python3 SKILL_DIR/scripts/tokens_css.py` after changing `tokens.json`. |
| `scripts/tokens_css.py` | Writes `tokens.css`. With `--check`, prints the contrast of every promised text pair in both themes. |
| `components/bundle.css` | The `mn-*` classes: type, rules, button, field, choice, badge, card, steps, banner, summary, outcome, theme toggle, and the diagram kit (flow, journey, note). Loads Inter from Google Fonts. |
| `components/<Name>/README.md` | When and how to use each component. |
| `components/<Name>/preview.html` | A working example of each component. Open it in a browser. `Cover/preview.html` is the system's cover art. |
| `icons/*.svg`, `icons/README.md` | Material Symbols Outlined (weight 300) starter set of UI icons, single path, no colour. |

## Use it in a page

1. Read `README.md` and the README of each component you will use.
2. Put the contents of `tokens.css` and `components/bundle.css` in the page's `<style>`. Inline them rather than linking, because an artifact page can't load files from this folder.
3. Add `class="mn"` to `<body>` and build with the `mn-*` classes. Use tokens for every colour, size and radius.
4. Start the page with `<div class="mn-brandrule"></div>`.
5. Put the theme toggle at the top right of the first band, with its script at the top of the page (`components/ThemeToggle/README.md`). Every artifact page carries one.
6. Inline icons as `<svg class="mn-icon" viewBox="0 -960 960 960" aria-hidden="true">` with the icon's `<path>`, so they take the text colour.
7. Draw diagrams as inline SVG with `class="mn-flow"` on the `<svg>` and the classes in `components/Flow/README.md`.
8. Check both themes with the toggle. Run `python3 SKILL_DIR/scripts/tokens_css.py --check` after changing any colour.

At a different scale (slides at 1920×1080, video), keep the colour tokens and scale type and spacing up in proportion. On a 1920px board the brand rule is 10px and a brand tag is 32px tall.

## Change Minimal

Edit `tokens.json`, `README.md`, `components/` or `icons/` here, then:

1. Run `python3 SKILL_DIR/scripts/tokens_css.py`, then the same with `--check`. If you changed a light colour, change it too in `../explain-with-slides/assets/deck-minimal.css`, which copies the light values for slide decks.
2. Open the component previews and check both themes.
3. Publish the same change to the "Minimal" Design System artifact: read it first, then send only the changed `project/` files. They mirror this folder, except that icons are uploads in its Icons asset group and its `README.md` says "the Icons asset group" where this one says `icons/`. Artifact previews start with the `@dsCard` marker and drop the two `<link>` tags, because the artifact preloads the tokens and stylesheet.
