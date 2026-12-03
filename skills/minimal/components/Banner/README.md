Full-width bars across the top of the page, the tinted alert panel, and the info line.

## Usage
- `mn-bar mn-bar--promo`: the `ink` promo bar, centred text with an underlined link and a `close` button (`mn-bar__close`).
- `mn-bar mn-bar--timer`: the `bar` grey cart timer, right-aligned, with `hourglass_top`. It replaces the promo bar while the cart holds items. Show hours and minutes; under an hour, minutes and seconds ("44m 12s").
- `mn-bar mn-bar--urgent`: the `urgent` red bar, only when the hold is about to expire ("Your reserved items expire in 47s. Check out now").
- `mn-alert`: a `danger-tint` panel with a `warning` icon in `danger`, an `ink` title line and the explanation, often with a fix as a link ("Switch to Junior Plan instead?").
- `mn-info`: an `info` icon and an `ink-2` sentence for guidance, not errors.
- The consumer provides the text, the link targets and the close handler.
