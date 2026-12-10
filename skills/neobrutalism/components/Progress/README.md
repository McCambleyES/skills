A 16px bordered track with a `main` bar that ends in a 2px border.

## Usage
- `nb-progress` holding an optional `nb-progress__label` and `nb-progress__value`, then `nb-progress__track` with a `nb-progress__bar` inside. Set the bar's width with `style="--value:66%"`.
- Give the track `role="progressbar"` with `aria-valuenow`, `aria-valuemin` and `aria-valuemax`.
- Use it for a known share of a whole. For an unknown wait, use a spinning `nb-icon`.
