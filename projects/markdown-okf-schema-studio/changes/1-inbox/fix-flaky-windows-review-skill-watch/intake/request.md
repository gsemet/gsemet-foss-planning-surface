# Fix the flaky Windows test of the review skill watch

From the batch-14 retro (2026-12-13): the Windows test `test/build/test_review_skill.py::test_watch_prints_only_the_changed_file` is flaky.

Proposed change: find why it fails on some Windows runs (timing of the file watcher, or a path or line-ending difference), make it deterministic, and keep it in the Windows job.
