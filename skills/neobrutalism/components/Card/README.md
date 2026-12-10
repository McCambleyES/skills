A bordered panel with a hard shadow. Use it for every card, form panel and pricing tier.

## Usage
- `class="nb-card"` on any block. It fills with `background`, so it shows best on a white (`nb-white` or `nb-grid`) section; on a `background` page the border and shadow alone set it apart. `nb-card--white` fills it with `secondary-background` instead.
- Parts, all optional, each padded `space-6` at the sides and `space-6` apart: `nb-card__header` holding `nb-card__title` and `nb-card__desc`; `nb-card__content`; `nb-card__footer` for buttons (`nb-card__footer--stack` stacks full-width buttons).
- `nb-card--sm` tightens all spacing to `space-4`.
- Never nest a shadowed card in a card. Inside a card, use a plain bordered box.
- The consumer provides the width (the source uses `max-width: 384px` for forms) and the grid; leave `space-8` between cards so shadows don't touch.
