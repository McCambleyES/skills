Minimal is a flat, square, greyscale interface system drawn from a set of e-commerce checkout wireframes: white paper, black ink, a short ramp of greys, 1px lines and no shadows. Colour appears only where it carries meaning: the brick-red brand rule, form errors, signals and tints for status, and the pastel categories of research diagrams. The same system draws product screens and the flows, journey maps and boards that explain them. Examples use a fictional city bike rental shop, Larkspur Bike Hire.

## Principles

- **Greyscale UI, colour for meaning.** Surfaces, text, buttons and borders are `ink`, `paper` and greys. Never put colour on a button, a surface or a heading. Colour may mark a state (`danger`, `signal-*`, `tint-*`), a category (`cat-*`), an annotation (`note`, `marker`) or the brand (`brand`).
- **Square and flat.** Every UI surface uses `radius-0` and no shadow. Depth comes from 1px lines, the `panel` grey and the `scrim`. Radii exist only in diagrams and on round controls (`radius-full`).
- **Rules organise the page.** A 1px `ink` rule (`mn-grouprule`) opens each group; `line` hairlines separate rows inside it. Nothing else draws boxes around content except cards and controls.
- **Large, light titles; bold groups.** The page title is `title-1` at weight 400. The groups under it are `title-2` at 600. That contrast, not colour or size jumps, sets the hierarchy.
- **One brand mark.** Every page, board and slide starts with the `brand` rule (`mn-brandrule`). Brand tags (`mn-tag`) label columns on research boards. The brand appears nowhere else.
- **Light and dark, the reader's pick.** Light is the primary theme and dark is derived from it. Every artifact page carries the theme toggle (`mn-theme`) at the top right of its first band, so a reader can switch themes whatever their system setting.

## Content and tone

- Sentence case for everything a person reads: "Create an account", "Order summary", "Review agreement", "Shipping method". Product names keep their capitals: "Explorer Plan", "Commuter Plan".
- Uppercase only in `label` and `micro` styles, for figure labels and badges: SUBTOTAL, TAXES & FEES, 15 ITEMS, BEST VALUE, JUST ADDED. Set them with `text-transform`, not typed capitals.
- Buttons are short verbs: "Continue", "Assign riders", "Add to cart", "Try again". Name the amount on a payment button: "Pay $2,097 now".
- Helper text says what to do and why, in one sentence: "Find the customer code on the back of the member card. It should look something like ABCD1234."
- Say what happened and what is still true after a failure: "Your card was declined. No charge was made." then "Your reservation is still held for 1h 44m".
- No exclamation marks in the UI, no emoji. Mark required fields with `*`.

## Colour

- **Paper and panels.** `paper` is the page, cards, inputs and drawers. `panel` holds quiet bands: the order summary, the selected option, the just-added row. `chip` fills micro badges. `fill` is for image placeholders, thumbnails, the tertiary button and completed steps.
- **Ink in three weights.** `ink` for headings, body, icons and the primary button. `ink-2` for supporting copy, placeholders and meta. `ink-3` only for the subtitle under a page title, on `paper` or `panel`. `ink-disabled` marks locked and disabled states and is below 4.5:1, so it always sits beside an icon or a word.
- **Lines.** `line-strong` edges inputs, selects, secondary buttons, unselected options and product cards. `line` is the hairline between rows. `ink` edges the selected option, the quantity box, checkboxes, the current step and the configured product card.
- **Bars.** `ink` behind the promo bar and diagram section bars, `bar` behind the cart timer, `footer` behind the site footer, `urgent` only when the cart is about to expire. Text on them is `on-ink` or `on-bar`.
- **Errors.** `danger` colours an error field's border, label, icon and message. `danger-tint` fills an error or ineligibility panel, with `ink` text and a `danger` icon.
- **Signals and tints.** The research boards' emotion scale gives the status colours. Green is done or good, yellow is waiting or neutral, orange needs attention, red is blocked or failed. `signal-*` paints only dots, faces and guide lines, always beside a word. `tint-*` fills chips and thought bubbles, with `ink` text. `signal-lime` exists only as the second guide line of the emotion scale.
- **Categories.** `cat-green`, `cat-grey`, `cat-blue` and `cat-pink`, each with its `-edge`, mean Navigation, Content, Selection and Input in flows. Elsewhere they may tag up to four kinds of thing, each kind keeping its colour.
- **Annotations.** `note` is the sticky-note yellow. `marker` is the red change-note dot. `insight` and `insight-tint` fill the insights and opportunities row of a journey map.
- **Brand.** `brand` (#b9504d) is the top rule and the tag fill, with `on-brand` text. To reuse Minimal for another brand, change this one token.

## Type

- **Inter** for everything, from Google Fonts, at 400, 500, 600 and 700. Codes and order numbers may use the system mono (`code`); no mono web font loads.
- Styles: `hero` 36px/500, `display` 30px/700, `title-1` 24px/400, `title-2` 20px/600, `title-3` 18px/500, `body` 16px/400, `small` 14px/400, `label` 14px/500 uppercase, `micro` 12px/500 uppercase, `price` 24px/700.
- Inputs and button labels are `body` at 400, never bold. A price sits right-aligned beside its label, in `price` with tabular numbers; a "from" or "per plan" qualifier is `small`.
- Body text stays at 16px. Nothing is smaller than 12px.

## Layout and spacing

- A 4px grid: `space-1` to `space-16`. Phones use a `space-4` gutter; desktop pages at 1440 use `space-12` and up.
- Fields stack with `space-4` between them. Buttons stack with `space-3`. Groups are `space-8` apart. Cards pad `space-6`; the configured product card pads `space-4`.
- Fixed sizes: inputs and selects `size-field` (56px), buttons `size-button` (42px), bars `size-bar` (40px), the quantity box `size-qty` (48px), step circles `size-step` (36px).
- Desktop checkout puts the form on the left and the `panel` order summary on the right. On phones the summary collapses into a `panel` bar ("Order summary ⌄ $2,186.93") under the stepper.
- Drawers (cart, sign in) slide over a `scrim` from the right and stay full height, so the page underneath stays visible.

## Iconography

- **Material Symbols Outlined**, weight 300, from Google (Apache 2.0). The wireframes' own icon files carry Material Symbols names. `icons/` holds the starter set as SVG paths with no colour, so an inline copy takes the text colour.
- Size 24px in UI, 20px in info and status lines, 32px for quantity buttons, 16px inside badges. Use the filled variants the source uses: `person`, `shopping_cart`, `check_circle`, `error`, `hourglass_top`, `confirmation_number`.
- Icons are `ink`, `ink-2` or `ink-disabled`. The only coloured icons are the `danger` error and warning glyphs.

## Diagrams

- Flows read left to right. Draw them in SVG with the `mn-flow` classes: a Screen is a square box with a 2px `ink` edge and `shadow-node`; a Document has a wavy foot; a Modal has `radius-lg` corners; an Action is a 1px box with `radius-md`; Start and End are circles; a decision is a dashed `decision` diamond. Connectors are 1px `connector` lines.
- Answers on connectors are YES and NO pills (`mn-pill`). Group a stage under a black section bar (`mn-flowbar`) in uppercase.
- List a screen's parts as category chips inside its node: Navigation green, Content grey, Selection blue, Input pink. Every diagram that uses shapes or chips carries a legend.
- Mark a proposed change with a `marker` dot and a one-line note in `ink-2` beside the element it changes.
- Journey maps are grids: `fill` row labels, black stage headers with an arrow, `panel` cells, thought bubbles in the `tint-*` of their emotion, an emotion row drawn with `signal-*` guide lines, and an `insight` row at the foot.
- Boards sit on `canvas`, with frames on `paper` and `note` stickies beside the frames they explain.

## Motion

- 120ms `ease-out` on hover and press, colour and border only. Drawers slide in over 240ms. Nothing bounces or scales.
- The processing spinner is the only loop; it slows under `prefers-reduced-motion`.

## Do / Don't

| Do | Don't |
|---|---|
| Keep UI surfaces square and flat | Round corners or add drop shadows to cards, buttons or inputs |
| Use one black primary button per view | Colour a button, or put two primaries side by side |
| Open each group with a 1px ink rule | Box every group in a bordered card |
| Put colour only on states, categories, annotations and the brand rule | Tint a heading, a background band or an icon for decoration |
| Pair every signal colour with a word | Let a green or red dot carry meaning alone |
| Start each page and board with the brand rule | Use the brand red for links, buttons or text |
