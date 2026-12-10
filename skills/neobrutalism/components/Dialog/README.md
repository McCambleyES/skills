A centred bordered panel with a hard shadow over a dark scrim.

## Usage
- `<dialog class="nb-dialog">` opened with `showModal()` gets the `overlay` scrim from `::backdrop`. Without `<dialog>`, wrap `nb-dialog` in a fixed `nb-dialog-overlay`.
- Parts: `nb-dialog__header` holding `nb-dialog__title` and `nb-dialog__desc`; any content; `nb-dialog__footer` with the buttons right-aligned, the neutral "Cancel" first and the default action last.
- `nb-dialog__close` is an optional icon button in the top right corner; give it an `aria-label`.
- The title is a plain question or statement: "Are you absolutely sure?". The description states the consequence.
- The consumer provides open and close and returns focus to the trigger.
