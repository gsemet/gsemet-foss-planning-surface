# Make every edit cost follow the changed block, not the whole document

Priority: P1 (owner, 2026-12-12). The full request, with the figures and the seven steps, is `intake/request.md`: read it whole.

Intent: after batch-14's three partial fixes (CR-600, CR-601, CR-602) the edit journeys on large documents are still over their limits because every edit still renders, parses and compares the whole page. This item replaces that with a per-block render cache, a block-level patch plan, a per-block morph and highlight placement, comment writes that post only thread data, viewport-limited measuring, lazy diagrams and the edit-mode restyle, each step with a measured before and after.
