# Answers

Short name: `symlink-skip`

1. symlink-skip-Q1: **When to skip.** A: only when creating a symlink is refused (a probe at test-session start); the Linux, macOS and Windows CI jobs keep running them.
2. symlink-skip-Q2: **Skip message.** A: the cause and both remedies (on Windows: enable Developer Mode or use an elevated session).
3. symlink-skip-Q3: **Where the rule lives.** A: one shared helper used by every test file that creates symlinks.
Destination: running batch batch-02.
4. symlink-skip-Q4: **Skip message in `just test` and `just preflight`.** A: add `-rs` to pytest `addopts` in `pyproject.toml`, so the skip reasons are printed (those of the other skips too).
5. symlink-skip-Q5: **Directory-link tests on Windows without the symlink privilege.** A: the tests in `test_okf03_boundary.py` that use a junction keep running through the junction.
6. symlink-skip-Q6: **A separate CR.** A: file a CR for the defect seen on the way (a junction under `tiers/` pointing outside the bundle gives exit 1 and a frontmatter error in `okfreq validate` and `okfreq lint`, not exit 2 and the refusal); this CR does not depend on it.
7. symlink-skip-Q7: **Pytest option.** A: `-rfEs` instead of `-rs`: prints the skip reasons and keeps the FAILED and ERROR lines in the summary.
