Parts for a journey map grid: row labels, stage headers, cells, thought bubbles in emotion tints, an emotion row and an insights row.

## Usage
- `mn-journey` is a grid: a 120px label column and one column per stage. Set `--stages` to the stage count.
- Rows, top to bottom: stage headers (`mn-stage`, `ink` with an arrow), then Goals, Actions, Emotion, Thoughts, Touchpoints, and Insights last. Each row starts with an `mn-rowlabel` (`fill`, uppercase); the insights label adds `mn-rowlabel--insight`.
- Cells are `mn-cell` on `panel`; insight cells add `mn-cell--insight`.
- Thoughts are quotes in `mn-thought mn-thought--<tint>` bubbles, coloured by the emotion at that stage: green delighted, yellow neutral, orange unhappy, red frustrated.
- The emotion row is an SVG across the stage columns: five dashed guide lines from `signal-green` at the top to `signal-red` at the bottom, a `connector` line joining one `mn-mood` point per stage. Name the low points in the insights row.
- The consumer provides the stages, quotes and insights from research; never invent them.
