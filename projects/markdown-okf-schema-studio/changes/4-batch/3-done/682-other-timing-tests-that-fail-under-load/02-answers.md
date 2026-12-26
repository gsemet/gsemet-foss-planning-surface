# Answers

Short name: `timing-tests`

The owner (2026-12-25, Chief of Staff session): do this item in this batch.

Routine points (Chief of Staff): same approach as CR-678 (`tests-that-fail-once-under-load`): a test
waits for the result it checks instead of a time budget. Tests only; a product defect found on the way
is fixed if small, else reported. A failure that cannot be reproduced is listed as such. The load used
for the proof stays moderate: the owner complained that 128 busy processes slowed their PC.

Destination: running batch batch-16.

## Spec question (2026-12-25)

May the tests of linear work keep their limits, measured in processor time instead of elapsed time (GFM-013 and REVIEW-021 then say so)? Owner: **"Oui, temps CPU"**.
