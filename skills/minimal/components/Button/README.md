Four button styles: a black primary, an outlined secondary, a grey tertiary and an underlined link. All are square, 42px tall, with a 16px regular-weight label.

## Usage
- `mn-btn mn-btn--primary`: the one main action per view ("Continue", "Assign riders", "Pay $2,097 now"). `ink` fill, `on-ink` label.
- `mn-btn mn-btn--secondary`: every other bordered action ("View cart", "Create an account"). `paper` fill, `line-strong` edge that turns `ink` on hover.
- `mn-btn mn-btn--tertiary`: an action repeated down a list ("Review agreement"). `fill` background.
- `mn-btn mn-btn--link`: inline actions ("Edit details", "Forgot password?", "Contact support"). Underlined `ink` text, no box.
- Add `mn-btn--block` to fill the column, as on phones and in drawers. Stack buttons in `mn-stack` (`space-3` apart) and divide alternatives with `mn-or`.
- A disabled primary turns `disabled` grey. Say why near it ("Scroll to the end to continue") and keep it readable by screen readers with `aria-disabled="true"` rather than removing it.
- The consumer provides the label and, for a link-style action, the `href`. Labels are short verbs in sentence case.
