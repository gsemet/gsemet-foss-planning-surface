# Use case walks: switch the coverage mode and keep both columns filled

The last change of the split of this item (grill of 2026-12-25), after the 13 `strs-walks-<scope>` changes. It switches `strs_test_coverage_mode` to `linked-swrs-and-acceptance-paths` and adds a check of the project that refuses a declared path of a live StRS with no "Tested by" (strs-acceptance-Q5). A waived StRS passes both.

Design: the specification of CR-505 and `intake/request.md`.
