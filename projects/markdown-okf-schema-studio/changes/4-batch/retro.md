
## 2026-12-13: CR-585 to CR-612 (batch-14)

- [project] Security scan failures on test canaries and `eval(` / `new Function(` strings cost a round and an owner ask each time (CR-597 A-28, CR-605 A-39, CR-589 baseline digest A-11): no project text says how to write scan-safe canaries; build them at run time and document it in the test guideline.
- [project] `test/build/test_review_skill.py::test_watch_prints_only_the_changed_file` failed three times in the batch (CR-593 event 1151, CR-605 event 2303, CR-611 event 2532) and is unfixed: make the test wait for the watcher to be ready before touching the file, and file it as a fix item.
- [chantier] A Driver thread ended its turn while a worker ran, with no wake-up (CR-586 event 403, CR-610 event 1462, CR-600, events 1471 and 1606): the CR idles until the Foreman notices; the `end-turn-background` row did not prevent it: wake a Driver when its worker ends.
- [chantier] `order merged` on a release CR already published still starts a new Release driver (`check_merged` in `orders_merged.py`; second occurrence after CR-538, events 2556-2559): refuse it, or accept it as the release's end.
(critic: kept 4, dropped 6)
