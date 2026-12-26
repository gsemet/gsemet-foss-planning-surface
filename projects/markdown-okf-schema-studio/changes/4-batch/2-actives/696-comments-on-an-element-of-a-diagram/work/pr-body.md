## Summary

A review comment could only be about a whole diagram: a thread could not say "this box" or "this arrow". A thread of a document can now name one box, arrow or subgraph of a Mermaid flowchart. The preview highlights that element in the drawing, and a click on the highlight opens the thread. The Collaborative Flavored Markdown (CFM) specification gains version 0.2, which gives the form and the search rule to other tools.

This is the reading side. The preview does not write such a thread yet: it comes from a file written by hand or by another tool.

## Deliverables

The thread stands around the whole diagram block, which is not altered; its hidden block names the element:

```markdown
<target kind="diagram" diagram="1" element="box" id="B" start="2:19" end="2:26">
[Review]
</target>
```

The element is found again in the diagram source on every read, and a read never rewrites the stored target:

```mermaid
flowchart TD
  A{stored id or ends<br>match one element?} -->|yes| F[found]
  A -->|no| B{same text<br>among elements of the kind?}
  B -->|one or more| C[nearest to the stored position] --> F
  B -->|none| N[Target not found]
```

For an arrow, the search by text applies only when its text carries a label.

## Changes

- Core: a `diagram` thread target, its finder, and a lister of the elements of a flowchart source. No new dependency; Mermaid is not loaded in the extension host.
- Page: an overlay that reads the drawn SVG of a targeted diagram only, with the highlight, the badge and the "Target not found" popover line.
- A thread with a diagram target takes no code passage and no picture frame.
- Review skill: `comment.py` lists and keeps diagram targets.
- CFM 0.2 (`docs/cfm/0.2/`); version 0.1 is unchanged and stays published.

## Impacts

A flowchart element named by a thread is highlighted in the preview, in reading and in edit mode. A deleted element leaves the thread on the diagram with "Target not found". Older versions of the Studio list such a thread as orphaned and never rewrite it.

Compared with the design mock: a box or a subgraph gets a border only, without a tinted fill; the colour is the translucent one of search matches, not an opaque orange; an arrow gets a wide stroke along its line and a filled label.

The same document with four threads (a box, an arrow, a subgraph and a deleted element), before at ede76b7 and after at 9160101. Before, the four threads are listed as orphaned.

| | Before (ede76b7) | After (9160101) |
| --- | --- | --- |
| Light | ![Before, light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/7a9bc16593974a360ba0bbf0f8853acf15b4713b/before-light.png) | ![After, light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/7a9bc16593974a360ba0bbf0f8853acf15b4713b/after-light.png) |
| Dark | ![Before, dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/7a9bc16593974a360ba0bbf0f8853acf15b4713b/before-dark.png) | ![After, dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/7a9bc16593974a360ba0bbf0f8853acf15b4713b/after-dark.png) |

A click on the highlight opens the thread, and a deleted element says so (both at 9160101):

| Highlighted box | Deleted element |
| --- | --- |
| ![Thread opened on a box](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/7a9bc16593974a360ba0bbf0f8853acf15b4713b/after-open-box-click-light.png) | ![Target not found](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/7a9bc16593974a360ba0bbf0f8853acf15b4713b/after-open-not-found-light.png) |

Example 26 of CFM 0.2, as the specification site shows it (at 9160101):

![CFM 0.2 example 26](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/7a9bc16593974a360ba0bbf0f8853acf15b4713b/after-cfm-example-26.png)

## Blast radius

The thread file format gains a target kind and shared comment code changes; a `git revert` restores the previous behaviour, and documents already written with a diagram target then list those threads as orphaned.

Grade: 2

## Human decisions

- Only Mermaid flowcharts take element targets; other diagrams keep the comment on the whole diagram.
- Boxes, arrows and subgraphs; one element per thread.
- The search order is id, then exact text, then stored position; an arrow with a renamed end is found by its link text only when it carries a label.
- CFM 0.2 is written in this change and states the search as a rule for every tool.
- Picking an element in the preview is a separate, later change.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at 9160101 (carried from c4d3476)
- [x] Review: approved, recorded at 9160101 (the rebased commit)
- [x] CI green at 9160101

## Known gaps

- Not run in a real VS Code window: the highlight is tested in Chromium on the preview page.

## Internal references

CR-696 (batch-16).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
