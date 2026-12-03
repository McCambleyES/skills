Small labels: uppercase micro badges, brick-red brand tags, tinted status chips, and icon status lines.

## Usage
- `mn-badge`: a 24px uppercase `micro` label on `chip` (BEST VALUE, POPULAR CHOICE). `mn-badge--paper` sits on an image or a `panel` row (LIMITED AVAILABILITY, JUST ADDED); a 16px icon may lead it.
- `mn-tag`: a 32px `brand` tag with tracked uppercase `on-brand` text. Only for column heads on research boards and slides (SITUATION, TASK, OUTCOME).
- `mn-chip mn-chip--<signal>`: a status chip, a `signal-*` dot on its `tint-*` with `ink` text. Green done, yellow waiting, orange needs attention, red blocked. No class gives a grey dot for not started. The word always names the state.
- `mn-status`: an icon and a line of text for a row's state. `check_circle` with `ink` (Agreed), `mn-status--pending` with `schedule` (Not yet reviewed), `mail` (Agreement sent to an address), `mn-status--locked` with `lock` (Locked).
- The consumer provides the words; keep badges to one or two words.
