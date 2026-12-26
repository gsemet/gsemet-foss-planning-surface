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

## Blast radius

The thread file format gains a target kind and shared comment code changes; a `git revert` restores the previous behaviour, and documents already written with a diagram target then list those threads as orphaned.

Grade: 2

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check`
- [ ] Review
- [ ] CI green

## Internal references

CR-696 (batch-16).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
