The checkout stepper: numbered 36px circles joined by a 1px line, with a label under each.

## Usage
- `<ol class="mn-steps">` with one `<li>` per step, each holding an `mn-steps__dot` and the label. Three steps at most, for example: Assign riders, Agreements, Shipping and payment.
- Mark the current step `aria-current="step"`: a 2px `ink` circle and a 600-weight `ink` label. Upcoming steps have a `line-strong` circle, an `ink-disabled` number and an `ink-2` label.
- Mark finished steps `is-done` and put a `check` icon in the dot: a `fill` circle, and the line after it turns `ink`.
- Place it under the header, centred, with the timer bar above it. Labels wrap on phones; keep them to three words.
