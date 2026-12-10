Text inputs, textareas and selects with their label, description and error message.

## Usage
- Wrap each control in `nb-field` (a column, `space-2` gap): a `<label class="nb-label">`, the control, then an optional `nb-field__desc` or `nb-field__error`.
- `nb-input` on `<input>` or `<textarea>`: 40px tall, `secondary-background` fill, 2px `border`. No shadow.
- `nb-select` on a native `<select>`: filled with `main`, with a chevron. The select is the one form control that takes the main colour.
- Invalid: set `aria-invalid="true"` on the control (its border turns `danger`) and follow it with a worded `nb-field__error`.
- Placeholders are examples ("m@example.com"), never instructions: `placeholder` is below 4.5:1 contrast.
- Focus shows a 2px `ring` outline, 2px away. Disabled fades to `disabled-opacity`.
- The consumer provides `id`/`for` pairs and validation.
