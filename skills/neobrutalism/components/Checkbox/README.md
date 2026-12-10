A 16px square box, outlined in `border`, that fills with `main` and shows a check when ticked.

## Usage
- `<input type="checkbox" class="nb-checkbox">` inside a `<label class="nb-check">`, which sets the 8px gap and a bold label. Add `nb-check--plain` for a medium-weight label.
- The box has square corners on purpose: it is the one control without `radius-base`.
- Invalid: `aria-invalid="true"` turns the outline `danger`. Disabled fades to `disabled-opacity`.
- The consumer provides the label text and the checked state.
