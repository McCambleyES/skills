The system's decoration: 40 star and burst shapes, the tilted sticker, the outlined eyebrow and the grid ground.

## Usage
- **Star.** Inline one of `stars/s1.svg` … `s40.svg` as `<svg class="nb-star" viewBox="0 0 200 200" width="…" height="…">` with the file's paths. It fills with `chart-3` and takes a 2px `border` outline at any size. Change the fill with `style="color:var(--chart-2)"` (or `chart-4`, `chart-5`); avoid `chart-1`, which reads as interactive.
- Place one or two big stars (150–300px) behind a section, partly off its edge, and small ones (24–48px) beside a headline. `nb-star--spin` turns a star once every 40 seconds. Stars are `aria-hidden` and never carry meaning.
- **Sticker.** `nb-sticker`: a small `chart-3` label, tilted 3°, with a hard shadow. Pin one to the corner of a card or mock-up ("New", "Drag me").
- **Eyebrow.** `nb-eyebrow` above a section heading: uppercase `chart-3` letters with a `border` stroke.
- **Grid.** `nb-grid` on a section draws a faint 56px grid on `secondary-background`.
- At most three stars and one sticker per screen.
