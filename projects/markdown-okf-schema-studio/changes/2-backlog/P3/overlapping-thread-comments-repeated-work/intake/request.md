# Overlapping comment threads in a malformed file: repeated work

Overlapping thread comments in a malformed Markdown file still cost repeated work.

Follow-up of `cyber-medium-3-redos-and-quadratic-scans` (finding `4769e3b7`): the second half of the report's fix, dropping overlapping thread comments, was left out because it could change which orphaned threads the user sees. Decide what such a malformed document shows, then remove the repeated work.

The owner, 2026-12-22: a P3 backlog item.
