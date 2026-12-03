The flowchart kit: SVG classes for screens, documents, modals, actions, decisions, start and end, connectors, YES / NO pills, section bars, category chips and change notes, plus HTML versions of the bar, chips and pills.

## Usage
- Put `class="mn-flow"` on the `<svg>`. Text is Inter 13px `ink`.
- Nodes: `mn-screen` (2px `ink` edge) on a `mn-shadow` copy offset 5px left and down; `mn-doc` (a path with a wavy foot) and `mn-modal` (`rx` 12) with the same shadow; `mn-action` (1px, `rx` 6, no shadow); `mn-end` (a circle for start and end); `mn-decision` (a dashed diamond in `decision`).
- Connectors are `mn-link` paths with an arrowhead marker filled `mn-head`; `mn-link--dashed` for a sent or async step ("Code sent"). Route them orthogonally, left to right.
- Answers: a `mn-pillbox` rect (`rx` 6) with `mn-pilltext` (YES, NO, VERIFY) on the connector.
- Stages: a `mn-barbox` rect with `mn-bartext` in uppercase above the nodes it groups. In HTML, `mn-flowbar`.
- Inside a screen node, list its parts as chips: `mn-chip-navigation`, `mn-chip-content`, `mn-chip-selection`, `mn-chip-input` rects (`rx` 4) with `mn-chiptext`. In HTML, `mn-cat mn-cat--<kind>`.
- A proposed change: a 4px `mn-marker` circle and a `mn-notetext` line beside the element.
- Always add a legend for the shapes and chips you use. The consumer provides the coordinates; keep 40px between nodes.
