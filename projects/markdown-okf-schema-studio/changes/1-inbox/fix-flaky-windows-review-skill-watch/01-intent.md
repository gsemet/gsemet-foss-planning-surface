# Fix the flaky Windows test of the review skill watch

Intent: `test/build/test_review_skill.py::test_watch_prints_only_the_changed_file` fails on some Windows runs. Find why (file watcher timing, a path or a line-ending difference), make it deterministic, keep it in the Windows job. From the batch-14 retro.
