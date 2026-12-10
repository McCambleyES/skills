A full-width white band, ruled top and bottom, with large text that scrolls left forever.

## Usage
- `nb-marquee` holding two identical `nb-marquee__track` blocks; mark the second `aria-hidden="true"`. Each track holds the same `<span>` items, repeated until one track is wider than the page.
- Items are short words or product names in 36px medium type.
- Use at most one marquee per page, between sections. It stops under `prefers-reduced-motion`.
- The consumer provides the items.
