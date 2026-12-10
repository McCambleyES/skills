A 12px bordered track, filled with `main` up to a white round thumb.

## Usage
- `<input type="range" class="nb-slider" style="--value:33%">`. Set `--value` to the filled share of the track and keep it in step with the input's value (one line of script on `input`).
- Give it a visible label or an `aria-label`.
- The consumer provides `min`, `max`, `step` and the handler that updates `--value`.
