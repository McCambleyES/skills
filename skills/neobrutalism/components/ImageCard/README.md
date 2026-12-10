A 250px figure: a 4:3 image above a caption, split by a border, with a hard shadow.

## Usage
- `<figure class="nb-imagecard">` holding an `<img>` and a `<figcaption>`. The image is cropped to 4:3.
- When there is no photo, use a `<div class="nb-imagecard__media">` filled with `nb-fill-1` … `nb-fill-5` and a star in it.
- The caption is one short line in `body`.
- The consumer provides the image and its `alt` text. Override the width for a grid of cards.
