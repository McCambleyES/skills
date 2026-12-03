Selection controls: stacked option cards with radios, square checkboxes, and the quantity stepper.

## Usage
- `mn-options` stacks `mn-option` labels so their edges overlap. Each holds a hidden radio (`mn-sr`), the visible `mn-radio`, a `title-3`-weight title, a right-aligned price and an `mn-option__detail` line. The checked option gets an `ink` edge and a `panel` fill.
- Put a form that belongs to one option in its `mn-option__body`; it shows only while that option is chosen (Pay now opens the card form).
- `mn-check` is a label with a hidden checkbox and an `mn-box` holding a `check` icon: a 28px square that fills `ink` when checked.
- `mn-qty` is minus, value, plus: `do_not_disturb_on` and `add_circle` icons at 32px either side of a 48px `ink`-edged box. Disable minus at the lowest allowed quantity.
- The consumer provides names, values, prices and the change handlers.
