The order summary: line items over uppercase figure labels and a ruled total.

## Usage
- Put `mn-summary` in an `mn-panel`. Start with `mn-summary__head`: a `title-2` heading and an "Edit cart" link.
- `mn-summary__items` holds one `mn-summary__item` per line: optional `mn-thumb`, then the name, an `ink-2` `small` qualifier and an `mn-summary__line` with unit price × quantity and the line total. Items are divided by `line` hairlines.
- `mn-summary__rows` is a `<dl>`: `label`-style uppercase terms (SUBTOTAL, TAXES & FEES, SHIPPING) with an optional 20px `info` icon, and values at weight 600. A value that is text, not a figure, takes `mn-small` and stays regular ("Calculated at checkout").
- `mn-summary__total` sits under a 1px `ink` rule: "TOTAL" in bold, a qualifier in regular ("before shipping"), the figure in bold.
- On desktop it is the right-hand column of cart and checkout. On phones it collapses into a `panel` bar under the stepper.
