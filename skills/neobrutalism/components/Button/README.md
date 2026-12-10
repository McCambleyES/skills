A bordered block with a hard shadow. On hover it moves down and right by the shadow's offset and the shadow disappears, so it looks pressed in.

## Usage
- `nb-btn` alone is the default: `main` fill, `main-foreground` text, `shadow`. Use it for the main action. Unlike most systems, several default buttons may share a view.
- `nb-btn--neutral`: `secondary-background` fill, `foreground` text. Use it for the second action beside a default button ("Cancel", "Login with Google").
- `nb-btn--reverse`: starts flat and on hover lifts up and left and gains the shadow. Use it sparingly, for playful calls to action.
- `nb-btn--noshadow`: no shadow and no movement. Use it inside tight toolbars, button groups and table rows.
- Sizes: default 40px, `--xs` 32px, `--sm` 36px, `--lg` 44px. `--icon` makes a square for an icon-only button; give it an `aria-label`. `--block` fills the width.
- A 16px `nb-icon` may lead or follow the label. Labels are short verbs in sentence case.
- Leave 4px of free space right of and below a button for its shadow. Focus shows a 2px `ring` outline; disabled fades to `disabled-opacity`.
- The consumer provides the label, an optional icon and the click handler. Use `<a class="nb-btn">` for navigation.
