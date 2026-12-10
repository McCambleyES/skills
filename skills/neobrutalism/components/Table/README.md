A bordered table with 2px rules between rows and bold headers.

## Usage
- `<table class="nb-table">` inside `nb-table-wrap`, which scrolls sideways on narrow screens. Use `<thead>`, `<tbody>` and optionally `<tfoot>` and `<caption>` (shown below the table).
- Rows fill with `background`. Mark a selected row with `aria-selected="true"`: it fills with `main`.
- Right-align numbers with `nb-num` on the `<th>` and `<td>`.
- No zebra stripes, no hover wash, no shadow. Put a `nb-badge` in a cell for status.
- The consumer provides the data and any sorting.
