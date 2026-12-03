A square 56px text input or select with a 1px `line-strong` edge, a label, and optional help, info or error lines.

## Usage
- `mn-field` wraps a label (`mn-field__label`), the control and any help line. Put `*` after required labels: "Expiry date*".
- `mn-input` on `<input>` and `<select>`. Placeholders are `ink-2`. Focus thickens the edge to 2px `ink`.
- Wrap a control in `mn-control` to add a trailing icon (`keyboard_arrow_down` for selects, `search`, `help`), or `mn-control mn-control--lead` with `mn-control__lead` for a leading one.
- `mn-float` puts the label on the top edge once the field has a value ("Choose a rider" over "Jane Smith").
- Errors: add `mn-field--error`. The edge, floating label and trailing `error` icon turn `danger`, and `mn-field__error` says what went wrong under the field ("Incorrect email or password"). For a sign-in failure, don't say which field was wrong.
- `mn-info` is an `info` icon plus an `ink-2` sentence that explains where to find something.
- `mn-inline` sets an input and a button side by side; the button grows to 56px ("Search").
- `mn-grid` lays fields out in columns that collapse on phones; fields are `space-4` apart.
