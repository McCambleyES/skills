Neobrutalism is a loud, flat interface system for product and marketing pages: 2px black borders, hard offset shadows with no blur, one bright main colour on a tint of itself, and bold type. Its tokens, components and star shapes come from [neobrutalism-components](https://github.com/ekmas/neobrutalism-components) by Samuel Breznjak (MIT licence, read 2026-12-10 at commit `d9bc689`), rewritten from Tailwind and React into plain CSS classes. The source ships a light theme only. The dark values here are the source's own, from its last version that had a dark mode.

![A page in Neobrutalism: a side menu on the tinted ground, a main-colour banner with a star, neutral buttons and a bordered list with segmented toggles, on the white grid](examples/page-controls.png)

![The same page showing a comparison table: main-colour header and summary rows, rating dots in palette colours and neutral badges](examples/page-table.png)

Both pictures show one page built with this system, in the light theme and the default blue palette.

## Principles

- **Everything has a border.** Every surface and control is outlined in 2px `border` (black). Nothing is separated by a soft shadow, a blur or a tone step alone.
- **Shadows are hard.** One shadow exists: `shadow`, 4px right and 4px down, no blur, the border colour. An element either has it or has none.
- **One loud colour.** `main` fills everything you can act on or that is selected. `background` is a pale tint of the same hue. White (`secondary-background`) is the second ground. Text is black.
- **Bold and plain.** Body text is weight 500 and headings 700, in one family. No thin type, no gradients, no glass.
- **Play at the edges.** Stars, tilted stickers and a marquee decorate sections. Controls stay simple and square.

## Content and tone

- Sentence case everywhere: "Login to your account", "Read the docs", "No projects yet".
- Headlines are short and direct, often with a wink: "Your backlog won't triage itself." "Everything your team needs. Nothing it doesn't." Subcopy is one plain sentence: "Start free. Upgrade when your team does."
- Buttons are verbs: "Get started", "Continue", "Create project". Alert titles are two words at most: "Heads up!", "Error".
- Eyebrows above section headings are one uppercase word: "PRICING", "FEATURES".
- No emoji. Decoration comes from stars and stickers.

## Colour

- **Grounds.** `background` is the page and the fill of cards, alerts, badges, menus, dialogs and table rows. `secondary-background` is white: use it for alternating page sections, inputs, neutral buttons and accordion panels. A card (`background`) shows best on a white section.
- **Text.** `foreground` on both grounds. `main-foreground` (black in both themes) on `main` and on every chart colour.
- **Main.** `main` fills buttons, selected tabs, checked controls, hovered menu rows, accordion headers, selects and progress bars. Many things may be `main` at once; that is the look.
- **No status colours.** There is no success green or warning amber. An error alert is solid `black` with `white` text. `danger` (red) marks an invalid field and its error text, nothing else. Words and icons carry status.
- **Chart colours.** `chart-1` to `chart-5` are blue, red, yellow, green and violet. Beyond charts, `chart-2` to `chart-5` fill category tags, stickers and stars (`nb-fill-2` … `nb-fill-5`), always with a `border` outline and `main-foreground` text. `chart-3` (yellow) is the default decoration colour. Keep `chart-1` for data: as decoration it reads as interactive.
- **Palettes.** Blue is the default. Set `data-nb-color` on `<html>`, `<body>` or any section to swap `main` and `background` together: `red`, `orange`, `amber`, `yellow`, `lime`, `green`, `emerald`, `teal`, `cyan`, `sky`, `blue`, `indigo`, `violet`, `purple`, `fuchsia`, `pink` or `rose`. Use one palette per page.
- **Duotone.** Add `data-nb-mode="duotone"` to give the page a saturated background in a second hue (for example orange buttons on sky blue). It exists for every palette except blue, indigo, purple and pink, and in the light theme only.
- **Contrast.** Black text holds 5.8:1 or better on every `main` and chart colour (fuchsia in dark: 4.6:1). Three source pairs fall short and are kept exact: `placeholder` (3.9:1), `danger` as text (3.8:1 on white), and `border` on the dark grounds (1.5:1). So never put information only in a placeholder, always word an error, and in dark rely on a control's fill as well as its border.

## Borders, shadows and shape

The signature detail is the pressed button. It carries the hard shadow, and on hover it moves into the shadow's place:

```css
.nb-btn {
  border: var(--border-width) solid var(--border);   /* 2px black */
  border-radius: var(--radius-base);                 /* 5px */
  box-shadow: var(--shadow);                         /* 4px 4px 0 0 black */
}
.nb-btn:hover { transform: translate(var(--box-shadow-x), var(--box-shadow-y)); box-shadow: none; }
```

- **With the shadow:** buttons, cards, image cards, alerts, accordion items, dialogs, stickers.
- **Border only:** inputs, selects, badges, tabs, tables, progress and slider tracks, and every floating layer (menus, popovers, tooltips).
- **Dividers** inside a surface are 2px `border` lines, never 1px and never grey.
- **Radius.** `radius-base` (5px) on everything rectangular. `radius-full` on switches, radios, avatars and thumbs. Checkboxes are square.
- **Dashed borders** are for empty states and drop targets only.
- Leave room for shadows: `space-8` between cards, and 4px free to the right of and below any shadowed element.
- To restyle the whole system, change `radius-base` (the source offers 0, 5, 10 and 15px) or the shadow offsets, and nothing else.

## Type

- **DM Sans** for everything, loaded from Google Fonts. There is no second family.
- Two weights: 500 for body and UI text, 700 for headings, labels and anything that names a thing. Never 400.
- Styles: `display` 60px, `title-1` 48px, `title-2` 36px, `title-3` 18px, `eyebrow` 18px uppercase, `heading` 16px bold, `body-lg` 18px, `body` 16px, `ui` 14px, `ui-heading` 14px bold, `small` 12px.
- Only `display` and `title-3` are tracked tight (−0.025em). `eyebrow` is tracked wide (0.12em).
- The eyebrow is `chart-3` letters with a 2.5px `border` stroke painted under the fill (`nb-eyebrow`).

## Layout and spacing

- A 4px grid: `space-1` … `space-14`. Cards and dialogs pad `space-6`; small cards, alerts and table cells `space-4`; inputs `space-3`.
- Controls: buttons and inputs 40px tall (buttons also 32, 36 and 44); tab lists 48px; checkboxes and radios 16px; switches 48×24px.
- Alternate page sections between `background` and white. `nb-grid` draws a faint 56px grid (`grid-line`) on a white section.
- Centre a section heading over its content: eyebrow, heading, one line of subcopy, then `space-14` before the content.

## Decoration

- **Stars.** `stars/` holds 40 star and burst shapes (`s1.svg` … `s40.svg`). Inline one as `<svg class="nb-star">`: it fills with `chart-3` and takes a 2px `border` outline at any size. Put one or two large stars behind a section, partly off its edge, and small ones beside a headline. `nb-star--spin` turns one slowly.
- **Stickers.** `nb-sticker` is a small `chart-3` label tilted 3° with a hard shadow, pinned to the corner of a card or mock-up.
- **Marquee.** `nb-marquee` is a white band of large scrolling words between two sections. One per page.
- At most three stars and one sticker on a screen. Decoration never carries meaning.

## Iconography

- [Lucide](https://lucide.dev) icons, as the source uses: 24px grid, 2px rounded strokes, no fill, `currentColor`. `icons/` holds 18 of them; take any other from Lucide.
- Inline icons as `<svg class="nb-icon" viewBox="0 0 24 24">` so they take the text colour. Show them at 16px (14px in extra-small buttons, 12px in badges, 20px in accordion triggers and empty states).

## Motion

- Hover on a button: it moves by `box-shadow-x` and `box-shadow-y` and drops its shadow, over `dur-base` (150ms) with `ease-base`. The reverse button does the opposite.
- Colour changes and the switch thumb use the same `dur-base`. The accordion chevron turns over `dur-accordion` (200ms).
- The marquee loops every `dur-marquee` (5s), linear. A spinning star turns once every `dur-star-spin` (40s).
- Under `prefers-reduced-motion`, the marquee and spinning stars stop. The button press stays.
- Disabled controls fade to `disabled-opacity` (0.5).

## Do / Don't

| Do | Don't |
|---|---|
| Outline everything in 2px `border` | Use 1px or grey borders |
| Use the one hard `shadow` | Blur, soften or colour a shadow |
| Let buttons move into their shadow on hover | Scale, fade or glow on hover |
| Fill actions and selections with `main` | Add a second accent colour for actions |
| Fill tags and stickers with `chart-2` … `chart-5` | Use chart colours to mean success or failure |
| Put `background` cards on white sections | Stack shadowed cards inside shadowed cards |
| Set text in black at weight 500 or 700 | Use grey text or weight 400 |
| Decorate with stars and stickers | Decorate with emoji, gradients or photos of people |
