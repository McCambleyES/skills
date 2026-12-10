A bordered track of tab triggers. The selected tab is a `main` block with its own border.

## Usage
- `nb-tabs__list` (`role="tablist"`) holding `<button class="nb-tabs__tab" role="tab">`. Mark the current tab with `aria-selected="true"`. Each panel is `nb-tabs__panel`, 8px below the list.
- `nb-tabs__list--fill` stretches the list to full width with equal tabs.
- `nb-tabs__list--line` drops the track: tabs sit on a 2px baseline and the selected one gets a 4px `main` underline. Use it for page-level sections.
- Two to five tabs, one word each.
- The consumer provides the script that moves `aria-selected` and shows the matching panel.
