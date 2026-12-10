Stacked items with a `main` header and a white panel, each with a hard shadow.

## Usage
- `nb-accordion` (a column, `space-4` gap) holding `<details class="nb-accordion__item">`. Inside each: `<summary class="nb-accordion__trigger">` with the question and a `chevron-down` `nb-icon`, then `<div class="nb-accordion__panel">`.
- Native `<details>` gives open and close without script. Add the same `name` to every item to allow only one open at a time.
- The chevron turns 180° over `dur-accordion` when the item is open.
- Use it for FAQs and settings groups. Triggers are full questions or plain nouns; panels are one short paragraph.
