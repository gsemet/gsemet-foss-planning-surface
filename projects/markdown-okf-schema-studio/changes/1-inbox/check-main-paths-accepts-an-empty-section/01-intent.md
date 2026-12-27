# The Main paths check refuses a use case path with no steps

A use case (StRS) declares its paths in `scenarios:` and writes their steps under `### Main paths`. `scripts/check_main_paths.py`, run by `just requirements-lint`, checks only the SwRS that the section cites. A path that is declared and has no steps passes, so nobody is told that the use case page has nothing to show for it.

The check should fail on such a path and name it.

The owner wants this in batch-16, before release 1.19.0.
