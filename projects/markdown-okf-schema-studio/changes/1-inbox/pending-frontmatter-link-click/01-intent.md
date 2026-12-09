# Follow a frontmatter link while its resolution is pending

## Problem

In the properties table, frontmatter links can remain in the loading state: their text and spinner
stay visible, but clicking does nothing. The reader observed this after changing pages; a full
preview refresh restored the links. The reason the deferred resolution did not complete is not yet
known.

Pending links are rendered as non-interactive spans. The existing deferred enrichment can be
discarded when the document, revision or render changes, or fail before the table is updated.

## Desired outcome

- Clicking a pending frontmatter link resolves that item on demand, without a full preview refresh.
- When the target is valid, the same click follows it; otherwise the reader receives the relevant
  resolution error or warning.
- Preserve existing navigation safety checks, keyboard access and edit/save behavior. Do not follow
  a result belonging to a page or revision that has since changed.
- Investigate why links can remain pending and prevent a permanently misleading loading state;
  cover the observed page-switch scenario and unsuccessful resolution in tests.

The existing link navigation resolves frontmatter links on demand, but currently analyzes the
whole frontmatter. Assess whether the requested item can be resolved independently rather than
assuming that the existing path is already item-scoped.
