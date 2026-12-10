A full-width bordered message with a hard shadow, an optional icon, a title and a description.

## Usage
- `<div class="nb-alert" role="alert">` holding an optional `nb-icon`, then `nb-alert__title` and `nb-alert__desc`. Either text part may be left out.
- The default fills with `background`. `nb-alert--destructive` is solid `black` with `white` text: use it for errors and irreversible warnings. There is no red, green or amber alert; the icon and the words carry the meaning.
- Titles are short and plain: "Heads up!", "Error". The description says what happened and what to do, in one or two sentences.
- The consumer provides the icon and copy. A button may follow the description inside `nb-alert__desc`.
