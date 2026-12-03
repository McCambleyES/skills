Square bordered surfaces: the product card for browsing, and the configured product card with an `ink` edge.

## Usage
- `mn-card` has a 1px `line-strong` edge on `paper`. Put an `mn-card__media` first (a `fill` placeholder or image, 16:7) with an optional `mn-badge--paper` in its corner, then `mn-card__body`.
- In the body: a `title-2` name, an `ink-2` `small` qualifier ("Ages 18+"), a `body` description, then `mn-card__foot` with the price ("from" in `small`, the figure in `price`) and one primary button ("View details").
- `mn-card mn-card--ink` is the card a person is configuring: an `ink` edge, `space-4` padding, a badge, perks as `check` rows, a 1px `ink` rule, price and quantity, a SUBTOTAL row and a full-width primary button.
- Lay cards out in a grid with a `space-6` gap: one column on phones, four at 1440.
- `mn-panel` is a `panel` band with `space-4` padding for summaries and upsells. `mn-thumb` is a 48px `fill` thumbnail.
