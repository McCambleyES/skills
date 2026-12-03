Full-screen results after an action that takes time or can fail: processing and declined.

## Usage
- `mn-outcome` centres a mark, a `title-2` heading, a `body` line, an optional `ink-2` `small` line and the actions.
- Processing: an `mn-spinner` (a `fill` ring with an `ink` arc), "Processing your payment", what is being charged, and a `lock` line at the foot of the screen ("Payment is being processed securely"). No buttons.
- Declined: an `mn-outcome__mark` (an `ink-disabled` disc with a `close` icon), "Payment couldn't be processed", what happened and that no charge was made, what is still held, a primary "Try again" and a help link.
- Never colour the mark red or green: the words carry the outcome.
- The consumer provides the amounts, the card ending and the retry handler.
