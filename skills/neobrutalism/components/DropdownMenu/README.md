A bordered floating list of actions. The same layer style serves popovers and tooltips.

## Usage
- `nb-menu` (`role="menu"`) holding `<button class="nb-menu__item" role="menuitem">` rows, `nb-menu__label` headings and `nb-menu__sep` rules. A hovered or focused row fills with `main` and gains a border.
- A row may lead with a 16px `nb-icon` and end with a `nb-menu__shortcut`.
- Floating layers have a 2px border and **no** shadow: `nb-menu`, `nb-popover` (288px, `space-4` padding, for a small form or details) and `nb-tooltip` (`secondary-background`, one short line).
- `nb-kbd` shows a key in running text.
- The consumer provides positioning, open and close, and keyboard handling.
