---
name: neobrutalism
description: Neobrutalism, a loud flat design system after neobrutalism.dev (ekmas/neobrutalism-components), with 2px black borders, hard offset shadows, one bright main colour on a tint of itself, bold DM Sans, 17 colour palettes and decorative stars. Use when styling a page, artifact, deck, video or board in Neobrutalism or a neobrutalist look, or when another skill names Neobrutalism.
---

# Neobrutalism

Neobrutalism is a design system: every surface outlined in 2px black, one hard 4px shadow with no blur, buttons that move into their shadow on hover, a bright `main` colour on a pale tint of itself, and star shapes for decoration. This folder is its source of truth.

`SKILL_DIR` means the folder this file is in.

## Files

| Path | What it is |
|---|---|
| `README.md` | The brand book: principles, tone, colour and palettes, borders and shadows, type, spacing, decoration, icons, motion, do and don't. **Read it in full before styling anything.** |
| `tokens.json` | Every token with its value per theme and a usage note. Light is the primary theme. |
| `tokens.css` | The tokens as CSS custom properties, light and dark. Generated: run `python3 SKILL_DIR/scripts/tokens_css.py` after changing `tokens.json`. |
| `components/bundle.css` | The `nb-*` component classes, the type and page helpers, and the palette switches. Its first line loads DM Sans from Google Fonts. |
| `components/<Name>/README.md` | When and how to use each component. |
| `components/<Name>/preview.html` | A working example of each component. Open it in a browser. `Cover/preview.html` is the system's cover art. |
| `stars/s1.svg` … `s40.svg`, `stars/README.md` | The 40 decorative star shapes, single-path, `fill="currentColor"`. |
| `icons/*.svg`, `icons/README.md` | 18 Lucide stroke icons that inherit `currentColor`. |
| `examples/*.png` | Two screenshots of a finished page, shown at the top of `README.md`. |
| `LICENSES.md` | The MIT and ISC notices for the source and for Lucide. Keep it with any copy of this folder. |

Components: Button, Card, ImageCard, Badge, Alert, Input (with select and textarea), Checkbox, RadioGroup, Switch, Slider, Tabs, Accordion, Table, Progress, DropdownMenu (with popover, tooltip and kbd), Dialog, Avatar, Marquee, Empty, Star (with sticker, eyebrow and grid).

## Use it in a page

1. Read `README.md` and the README of each component you will use.
2. Put the contents of `components/bundle.css` and then `tokens.css` in the page's `<style>`, in that order: the bundle's `@import` for DM Sans only works as the first rule. Inline them rather than linking, because an artifact page can't load files from this folder.
3. Add `class="nb"` to `<body>` and build with the `nb-*` classes. Use tokens for every colour, size, radius and timing.
4. Pick a palette if blue doesn't suit: `data-nb-color="orange"` (any of the 17 names in `README.md`) on `<html>` or `<body>`, and optionally `data-nb-mode="duotone"`.
5. Inline icons as `<svg class="nb-icon" viewBox="0 0 24 24">` and stars as `<svg class="nb-star" viewBox="0 0 200 200" width="…" height="…">`, each with the file's inner paths.
6. Check both themes. The page follows the system theme unless `<html>` has `data-theme="light"` or `data-theme="dark"`. The source is light only, so set `data-theme="light"` when the look must match neobrutalism.dev exactly.

At a different scale (slides at 1920×1080, video), keep the colour tokens and scale type, spacing, border width, radius and shadow offsets up together, in proportion. A 2px border and 4px shadow on a page become 4px and 8px on a slide.

## Change Neobrutalism

Edit `tokens.json`, `README.md`, `components/`, `stars/` or `icons/` here, then:

1. Run `python3 SKILL_DIR/scripts/tokens_css.py`.
2. Recheck contrast for any text colour you changed against every surface it sits on, in both themes, and update the ratio in its usage note.
3. Open the component previews and check both themes.

The system is also published as a Design System artifact on claude.ai, titled "Neobrutalism". Its files under `project/` mirror this folder (previews there start with a `@dsCard` marker and link no stylesheets; stars and icons are uploads). After a change here, update the same files there.
