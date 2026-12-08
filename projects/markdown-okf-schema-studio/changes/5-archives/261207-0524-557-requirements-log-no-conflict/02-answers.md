# Answers (Chief of Staff, 2026-12-06, routine gaps, owner's batch plan approved)

1. Option A: `merge=union` plus a normaliser. Local rebases honouring it are enough.
2. Yes, the normaliser (repeated dates merged, dates newest first, blank lines restored): it runs inside `just requirements-update`, with a `--check` mode in `just requirements-lint`.
3. The collision check compares with `origin/main` and every `origin/chantier/*` branch (local refs, as fresh as the last fetch).
4. It runs in `just ci-static` next to `check-no-merge-commits`, not in `just check` (keep the local check fast).
5. Confirmed: no SwRS; these checks guard the development process.
6. Lines edited on both branches are named as a limit in the guideline, not detected.

## Second round (Chief of Staff, 2026-12-06)

Q1: accept the false report for a branch stacked on an older version of this CR; the fix is to restack the upper branch. No content comparison; name it as a limit in the guideline.
