# Open a block and toggle edit mode under 100 ms

Opening a block and toggling edit mode take 230 and 176 ms at 500 kB, 1.3 and 0.7 s at 2 MB.

Priority from the study: P2. From the performance study CR-592 (accepted 2026-12-11), finding 7 of its 04-study-report.md (measured on c0d08b2f, CR-591 not measured). Owner: scheduled after the web embedding change requests.

Proposed change: same causes as the viewport measuring, plus the restyle of the backlog item edit-mode-restyle-after-a-live-update: grill and fold them together.
