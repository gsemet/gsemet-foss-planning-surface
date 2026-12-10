# Interview answers

Short name: `auto-width-images`

1. auto-width-images-Q1: **Layout of a paragraph of several images in Auto.** A, the paragraph widens to the widest image (the maximum of all its images is measured), within the limits LAYOUT-023 already sets for a single image; each image keeps its own ratio. A linked image alone widens like an unlinked one (no question needed).
Destination: running batch batch-13.
Spec critic: no (a layout fix covered by tests; the user may flip it).
2. auto-width-images-Q2: **Images in other wrappers** (Chief of Staff's decision, routine gap): only bare or linked images count; `picture` and `span` wrappers are out of this CR, as the spec proposes.
3. auto-width-images-Q3: **Centring a linked image** (Chief of Staff's decision): out of scope (it would change LAYOUT-022); the spec leaves it out.
4. auto-width-images-Q4: **Relative-sized and hidden images** (Chief of Staff's decision): an image sized relative to the column or hidden with `display: none` adds no width; the paragraph stays in the column only if all its images are sized that way.
