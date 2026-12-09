# Keep frontmatter display choices when navigating between Markdown documents

## Problem

When navigating from one Markdown document to another, the reader wants the Description column and
frontmatter properties to keep the visibility they chose on the previous document. Today the
Description choice is stored per document, while the frontmatter collapsed state is kept only in
the current page's memory. A new document can therefore appear with a different state.

## Desired outcome

- During navigation between Markdown documents, carry forward the reader's latest choice for the
  Description column and, independently, for the frontmatter properties.
- Changes in either direction apply: hiding or showing Description and collapsing or expanding
  frontmatter. Returning to a previously visited document keeps the latest navigation choice,
  rather than restoring a conflicting older per-document choice.
- Preserve the existing controls and their accessibility, and handle documents without a schema
  or frontmatter without losing the choices.
- Test navigation A to B and back to A, both controls independently, and both directions of each
  toggle. Retain the existing behavior for navigation to a specific frontmatter row.

This request concerns continuity during navigation; persistence across VS Code restarts or sharing
the choices between separate preview panels is not specified here.
