# Before and after, CR-107

Base: `69ac145` (the CR-106 branch, the real base of PR 80).
After: `bdf7de3f90d2704535158a92b8719d8cc0393330`.

No image was captured. The `preview_*` browser tools are not in the Verifier's tool list, and the
card allows no look-alike tool; so there is no wide or narrow picture of any page.

## Pairs

| Pair | Before (69ac145) | After (bdf7de3) | Where |
|---|---|---|---|
| `okfreq generate-report` with no HTML option, same project copy | writes `requirements-report.json`, `.schema.json`, `.md`; no HTML | the same three files, no HTML; schema file byte-identical; json and md differ only by `generated_at` / `Generated:`; json has `format_version` 3 | text in `../../verify.md`, claim 4 |
| Wheel size | 278,317 bytes | 1,992,458 bytes (PR text says 1,991,488) | `../../verify.md`, claim 15 |
| Studio page against new page (6 pages) | Studio site built at abe058dd with okf-schema 0.19.0 | site written by the head wheel from a converted clone | `studio-compare/*.diff`, `*.studio.txt`, `*.new.txt` |

## How to reproduce

- Base source: `git archive 69ac145 src skills pyproject.toml README.md LICENSE uv.toml`, built into a
  wheel with a Python 3.12 venv (`uv build --wheel`), then installed into its own venv. Head: the same
  from the worktree at bdf7de3. `git worktree add --detach` of the base failed ("Filename too long"),
  so the base is an archive and not a detached worktree.
- Studio comparison: clone of the Studio at abe058dd (outside the Studio's own repository, nothing
  written to it), site built by its own build with Chromium and okf-schema 0.19.0 from PyPI. A second
  clone had the 606 superseded requirements rewritten to the new `superseded_by` / `replaced_by`
  form (592 with one replacement, 14 with several), `okfreq validate` clean (1336 requirements, 0
  errors), then `okfreq generate-report --html-single --html-site --output-json` with the head wheel.
  The page text was compared after stripping tags (`.diff` files are unified diffs, Studio first).

## What could not be captured

- Any screenshot, wide (~1280) or narrow (~390): no browser tool.
- The acceptance test `tests/test_acceptance_okfreq.py` (skipped on Windows by `tests/conftest.py`;
  no WSL, no docker).
- The Studio's own diagram pages as drawn: only their text was compared.
