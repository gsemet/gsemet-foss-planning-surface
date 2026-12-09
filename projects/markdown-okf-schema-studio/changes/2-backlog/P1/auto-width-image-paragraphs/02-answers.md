# Interview answers

Short name: `auto-width-images`

1. auto-width-images-Q1: **Layout of a paragraph of several images in Auto.** A, the paragraph widens to the widest image (the maximum of all its images is measured), within the limits LAYOUT-023 already sets for a single image; each image keeps its own ratio. A linked image alone widens like an unlinked one (no question needed).
Destination: running batch batch-13.
Spec critic: no (a layout fix covered by tests; the user may flip it).
