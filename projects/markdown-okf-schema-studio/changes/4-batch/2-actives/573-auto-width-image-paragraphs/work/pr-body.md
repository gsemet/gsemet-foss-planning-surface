## Summary

In the **Auto** width mode, an image wider than the text column breaks out of it, up to the available area. Two kinds of image paragraphs missed that:

- a **linked image** alone in a paragraph (`[![Diagram](wide.png)](https://example.org)`) stayed capped at the column, while the same image without the link widened;
- a paragraph of **several images and no text** was measured from its first image only: a wide image after a narrow one stayed capped, and a paragraph whose images were all linked was never measured.

Both now widen like a lone image. A paragraph of several images widens to its widest image, within the limits a single image already has (relative sizes, the author's pixel width, a 1 px tolerance, the cap at the available area, centring); each image keeps its own aspect ratio.

## Deliverables

What the reader gets, in Auto with a 700 px column and a 1000 px pane:

| Paragraph | Before | After |
| --- | --- | --- |
| A linked image of 900 px | stays in the column | breaks out by 200 px |
| A 400 px image then a 900 px image | stays in the column | breaks out by 200 px (the widest image) |
| Two linked images, 400 px and 900 px | not measured | breaks out by 200 px |
| An image sized `50%` and a 900 px image | stays in the column | breaks out by 200 px (the relative image adds nothing) |
| A 400 px image and a 3000 px image | stays in the column | capped at the available area: 268 px |

```mermaid
flowchart LR
  P["top-level paragraph, no text"] --> I["imagesOf: bare img, or img alone in a direct-child link"]
  I --> S["one sizing function, applied to each shown image"]
  S --> W["widest image = the paragraph's need"]
  W --> M["measureWide: breakout, cap, centring (unchanged)"]
```

## Changes

- `src/page/modules/widthMode.ts`: `imagesOf` finds the images of a paragraph (a direct `img`, or the only shown child of a direct-child link); `wrapperOf` uses it; one single-image sizing function is applied to every shown image, a relative-sized image adds nothing, a hidden theme variant adds nothing, and a paragraph is skipped only when every image is relative-sized. Tables, figures, code blocks, diagrams and the figure mark are unchanged.
- Requirements: the width requirement for wide elements (LAYOUT-023) gets its new wording, a scenario for image paragraphs, a row for a linked image nested in a container, and its Known issue for this case is removed.
- Tests: a unit test per scenario row, a nested-container row, a real-browser test on the shipped stylesheet (Auto and Margin, aspect ratio kept, no image wider than its paragraph), and a verdict-cache case where the second image of a paragraph changes.

## Impacts

Before and after screenshots in Auto of a page with a linked wide image and a paragraph of a narrow then a wide image: to be added once verified.

Margin and Full width modes, tables, code blocks and diagrams do not change.

## Blast radius

Grade: **1**. The change is local to the width measurement of top-level image paragraphs; a plain `git revert` restores the previous behaviour.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check` (15 steps), the unit and real-browser breakout tests
- [ ] Review
- [ ] CI green

## Internal references

CR-573 auto-width-images
