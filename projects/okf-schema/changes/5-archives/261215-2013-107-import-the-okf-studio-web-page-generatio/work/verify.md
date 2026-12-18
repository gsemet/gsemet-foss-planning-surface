Head: 25fb9127fcaa0b85c4ada4754422ea17f73401f2

# CR-107 verification: okfreq generate-report, one-page and multi-page HTML reports

Judged: PR 80 (draft, base = the CR-106 branch at 69ac145), pushed head 25fb9127fcaa0b85c4ada4754422ea17f73401f2.
Previous pass: NOT VERIFIED at bdf7de3. The move bdf7de3..25fb912 is two commits (`git diff --stat bdf7de3..25fb912`):
`CHANGELOG.md` (+21), `src/okf_schema/okfreq/html_model.py` (+4 -2), `tests/test_okfreq_html_report.py` (+25).
Host: Windows 11; Python 3.12 in the worktree `.venv`. No WSL, no docker. The forge lists no check at this head
(`gh pr view 80 --json statusCheckRollup` -> `[]`).
The worktree was clean before and after my runs (`git status --short` empty). My throw-away files are in a
temp folder outside `writes:` (see the verdict note); no file of mine is in the worktree.

## Verdict: VERIFIED (second pass at 25fb912, after the description was re-posted; see the last section)

First pass at this head was NOT VERIFIED for the PR text only (wheel size, CHANGELOG.md not named, a "None" section, "the Studio" undefined).
The Driver applied those four lines and re-posted; the re-read is in "Re-verification of the description" below. No code fault was ever found at this head.
The previous code fault (check 10, the file lists) is fixed and proven below.

## Declared gaps (by the user's decision; UNVERIFIED, not failures; the PR says so)

- **Check 11, browser pictures** (navigation, Search with `/`, History, Play, maps, the Mermaid diagram drawn, a diagram
  Mermaid refuses, reading without JavaScript, wide ~1280 and narrow ~390), and the check-12 pictures of the single page and
  the look of `docs/source/_static/okfreq-authored-generated.svg`: no `preview_*` tool, left to the user on the PR.
  The PR body "Known gaps" first bullet says "Left to the user on this PR" with the list, and the second says no screenshot
  was captured and why. I claim none of it. No image of mine exists, so the look for the user name has nothing to open.
- **Check 9, `tests/test_acceptance_okfreq.py`**: skips on Windows (`tests/conftest.py`). Left to the Linux/macOS CI; the PR
  third bullet says so. I claim none of it. Note for the Driver: the forge lists no check on PR 80 (base is the CR-106 branch,
  not main), so the CI that the PR names may not run on this PR; say where it will run if that matters.

## Claims at 25fb912, run by me

### Gate (cited, not rerun)
- `work/gates/20261215-181453.log`: first line `gate CR-107 branch chantier/batch-02/cr-107-okfreq-generate-report-one-page-and-mult head 25fb9127fcaa0b85c4ada4754422ea17f73401f2`;
  last line `result: pass at 25fb9127fcaa0b85c4ada4754422ea17f73401f2`; inside: `1686 passed, 12 skipped in 161.29s`,
  `Required test coverage of 95% reached. Total coverage: 96.09%`. `$CHANTIER handoff CR-107` repeats it (`[x] long gate passed`, `last gate log 20261215-181453.log`).
  The PR body's "1686 passed, 12 skipped (coverage gate 95% met)" matches this log.

### Check 10 (re-proved): the "Implemented in" / "Tested by" lists
- Code: `html_model.py` now has `sorted(record["implementation"]["files"])` and `sorted(record["tests"]["files"])`
  (`git diff bdf7de3..25fb912 -- src`). `update-coverage` writes the Studio's lists with `sorted(scan["implemented"].get(...))`
  (`core.py:3164`), the same plain `sorted` of strings.
- New test `test_file_lists_are_sorted_whatever_order_the_scan_gives`: `pytest tests/test_okfreq_html_report.py -k file_lists_are_sorted --no-cov -q`
  -> `1 passed`. Against the bdf7de3 source (`git archive bdf7de3 src`, `PYTHONPATH` on it, same test file) -> `1 failed`:
  `At index 0 diff: 'src/z_last.py' != 'src/a_first.py'`. So the test catches the fault and the fix cures it.
- This repository, `okfreq generate-report requirements --html-site ... --html-single ... --output-json ...` with the worktree at head:
  222 `<ul class="files">` lists in the 41 pages, **0 unsorted** (the previous pass found 3). `SwRS-OKFSCHEMA-OKFKB-006` "Implemented in"
  is now `src/okf_schema/formatter.py`, `src/okf_schema/okfkb/derivations.py`, `src/okf_schema/validator.py`.
- Studio at abe058dd (a clone outside the Studio's repository, nothing written to it), converted as before (606 superseded: `superseded_by` one path,
  14 with `replaced_by` ids; the two properties in the clone's `_schema/base.schema.yaml`): `okfreq validate` -> `1336 requirements, 0 errors, 52 warnings`;
  `generate-report` with the head -> 681 pages, **3588 file lists, 0 unsorted**. Compared with the Studio's own generated frontmatter lists
  (`implemented_in_files`, `tested_in_files`, which its site reads): 1122 lists compared, 1120 identical in content and order, the other 2
  are my regex reading an empty "Implemented in <small>0</small>" section (SwRS-MDOKFSTUDIO-TRUST-070 and -075 show 0 and a one-file "Tested by"
  that equals the Studio's list). No list differs in order. The order no longer depends on the host.
- The other difference the previous pass listed as minor (the map sentence "...a step that has a pill is a behaviour (SwRS) with its own tests; a plain line has none yet."
  on every use case page) is unchanged; the spec leaves it, nothing to judge again.

### Tests, mine, at the head
- `uv run --no-sync -- pytest tests/test_okfreq_html_report.py tests/test_okfreq_html_metro.py tests/test_okfreq_html_cli.py tests/test_okfreq.py tests/test_okfreq_boundary.py -n 4 --no-cov -q`
  -> `282 passed in 34.54s` (281 at bdf7de3 + the new test).
- `okfreq validate requirements` -> `37 requirements, 0 errors, 0 warnings`, exit 0.
  `okfreq lint --check --check-links requirements` -> `0 indexes would change`, `0 requirement OKF projections would change`, exit 0.
  `okfreq update-coverage --check requirements` -> `0 files would change`, exit 0.

### Check 3 re-run on the new site (this repository, head)
- 41 pages, 362 internal references (a, link, script, img), 0 broken, 0 missing fragments, 0 pages with a duplicate id; external host: `github.com` only.
- `single.html` (14,388 characters): no `<script`, no `<link`, no `url(`, no `@import`.

### Wheel size (FAILED as a stated fact)
- `uv build --wheel` in the worktree at 25fb912 -> **1,992,466 bytes** (twice, the same). PR text says 1,992,458 (the figure at bdf7de3, which
  my previous pass also measured with this method); the move changed `html_model.py` and the size moved by 8 bytes.
- The same commit built from a clean clone (`git clone` + checkout, and `git archive`) gives 2,018,808 bytes (bdf7de3: 2,018,798); same 77 entries, same sizes and CRCs,
  only the compressed size differs. So the exact figure depends on the build place; base 69ac145 is 278,317 in both. The PR's exact digits are not reproducible
  from the pushed head.

## Carried from bdf7de3 (judged there; the move touches no file they depend on)

Reason for each: the only source change is the two `sorted(...)` calls on two lists of file names that the pages print; the options, the
failures, the output of the site and single page, the maps, the counts and the docs do not read those lists for any decision. `git diff --stat bdf7de3..25fb912`
shows nothing else outside `CHANGELOG.md` and one test.

- carried from bdf7de3: check 4, options (no option -> the same three files and no HTML; `--html-single` alone; `--html-site` alone, 44 files; both, 45; all four;
  `--output-json` alone; overwrite keeps foreign and stale files, nothing deleted). Evidence: previous run (my own runs, head wheel at bdf7de3).
- carried from bdf7de3: check 6, failures (unreadable bundle leaves the HTML tree sha256-identical, exit 1; `--html-single` on a folder, `--html-site` on a file, exit 1).
- carried from bdf7de3: check 3 beyond what is re-run above (search index entries all resolve; no network load; no owner e-mail, absolute path or user name; no `fetch` in `viewer.js`).
- carried from bdf7de3: check 2, uncited paths (StRS-OKFSCHEMA-OKFREQ-001: 3 paths, 7 circles, 4 plain lines).
- carried from bdf7de3: checks 1, 5, 7, 8, 13, 14, from tests only (they pass again in the 282 above); prepared bundles for hostile text, matrices, other tiers and retired lifecycles were not rebuilt by me, as before.
- carried from bdf7de3: check 12 counts (5 use cases, 32 behaviours, 31 code files, 39 test files, markers 31/31/31, 5 StRS with a test marker).
- carried from bdf7de3: the faithfulness comparison to the Studio on six pages (home, area `block-editing`, `lifecycle-sync/StRS-MDOKFSTUDIO-LIFE-025`,
  `block-editing/SwRS-MDOKFSTUDIO-BLOCK-014`, `-BLOCK-260`, `StRS-MDOKFSTUDIO-BLOCK-001`): every difference except the file-list order is one the spec names
  (`verifier/evidence/studio-compare/`). The file-list order is now re-proved above.
- carried from bdf7de3: surfaces review (docs, examples, requirements SwRS-OKFSCHEMA-OKFREQ-016 and log entry, skills, shipped guideline, `showcase.py`, `justfile`, `.gitignore`), by reading the diff.
- New in the move, read: `CHANGELOG.md` is a regeneration (`cz changelog`, the project's `just changelog`): it adds BREAKING CHANGE, Feat (two entries: this feature and the OKF 0.3 target) and Fix
  (the sort) under "Unreleased" and a `## v0.19.0 (2026-11-26)` header over the earlier entries. `git diff --stat 69ac145..25fb912 -- CHANGELOG.md` -> 21 insertions, none removed.

## The PR description as a claim (PR 80, read from the forge at 25fb912)

- Renders: plain Markdown, `##` sections, bullets, no table, no image. Nothing to resolve. `headRefOid` = 25fb9127fcaa0b85c4ada4754422ea17f73401f2 = my head.
- Matches the diff on options, in-memory build, overwrite rule, retired-behaviour difference, SwRS-016, docs, skills, shipped guideline, `showcase.py`, `just requirements-report`, `.gitignore`, feature map.
- **FAILED, delivered change unmentioned:** `CHANGELOG.md` (+21 lines, regenerated at 25fb912) is in the diff and not in the description.
- **FAILED, stated fact without proof at this head:** "The wheel grows from 278,317 to 1,992,458 bytes". My build at 25fb912 is 1,992,466 (above), and the exact figure moves with the build.
- Known gaps: truthful and complete as for the two declared gaps (browser and the SVG label, left to the user; acceptance test, left to the Linux/macOS CI), "No screenshot: ..." line present with its reason,
  the Studio comparison and the now-fixed list order described correctly. No other `UNVERIFIED` claim is left out: the one remaining unrun item of mine is the Mermaid drawing, inside the browser gap.
- Checkboxes: the checked ones have proof (preflight: gate log above; tests: the new tests and the 282; docs: in the diff). "My changes generate no new warnings" unchecked, consistent with the gate showing no warning count.
- No Review box in the description; no `STALE` mark; no decision invented or dropped that I found. The head did not move past this proof.
- No `issue:` line in the CR (STATUS and spec have none); "Related Issues: None." is a "None" section.

Wording: Description: "The wheel grows from 278,317 to 1,992,458 bytes, mostly `mermaid.min.js`." (Known gaps) -> "The wheel grows from 278,317 bytes to about 2 MB (1,992,466 bytes in the Verifier's build at 25fb912; the exact size moves with the build), mostly `mermaid.min.js`."
Wording: Description: "Also in this change: new requirement SwRS-OKFSCHEMA-OKFREQ-016 with real markers and tests, docs, both agent skills, ..." -> "Also in this change: ..., the regenerated unreleased section of `CHANGELOG.md`, ..." (add it to the list)
Wording: Related Issues: "None." -> remove the section (a "None" section)
Wording: Known gaps: "The comparison with the Studio's own site was done on six pages ..." -> "The comparison with the site of the OKF Studio web application (the project this report was ported from) ..." ("the Studio" is not defined for a reader of this repository)

## Re-verification of the description (PR 80, read again from the forge at 25fb912)

Commands: `git rev-parse HEAD` -> 25fb9127fcaa0b85c4ada4754422ea17f73401f2; `git status --short` -> empty;
`gh pr view 80 --json state,isDraft,statusCheckRollup,commits` -> OPEN, draft, 0 checks, last commit 25fb9127... (head did not move);
`gh pr view 80 --json body`. Nothing else rerun; every proof above is kept at its SHA (25fb912) or carried as written.
- Wheel size: now "278,317 bytes to about 2 MB (1,992,466 bytes in the Verifier's build at 25fb912; the exact size moves with the build)". 1,992,466 is my build at 25fb912 (twice, above);
  278,317 is the base 69ac145 (above). The caveat that the figure moves with the build matches my clean-clone build (2,018,808). Proved.
- CHANGELOG.md: named ("the regenerated unreleased section of `CHANGELOG.md`"); the diff is `CHANGELOG.md | 21 insertions(+)` (`git diff --stat 69ac145..25fb912 -- CHANGELOG.md`). Matches.
- Related Issues section: gone (`grep -n Related` on the body -> nothing). The CR has no `issue:` line, so no ticket is missing.
- "the Studio": the only use now reads "the site of the OKF Studio web application (the project this report was ported from)"; defined. No other internal reference (CR, batch, round) in the body (grep -> none).
- Known gaps: both declared gaps present (browser and the SVG label left to the user; acceptance test left to the Linux/macOS CI), with the no-screenshot line; the fixed list order and the wheel growth are stated.
- Checkboxes, test numbers (1686 passed, 12 skipped, 95% gate) match the gate log cited above; no Review box, no `STALE` mark; renders (plain Markdown).
- Description vs diff: every delivered item is named (options, in-memory build, overwrite, retired-behaviour difference, SwRS-016, docs, skills, shipped guideline, CHANGELOG.md, showcase.py, justfile, .gitignore, feature map). No claim lacks proof.

Wording: Description: "(1,992,466 bytes in the Verifier's build at 25fb912; the exact size moves with the build)" -> "(1,992,466 bytes when built from the pushed head on Windows; the exact size moves with the build)" (a chantier role named as the doer; wording of my own earlier suggestion, not a fault that fails the PR)

## Evidence files
- `verifier/evidence/before-after.md` (from the previous pass: pairs, base SHA, how to reproduce, what was not captured).
- `verifier/evidence/studio-compare/` (unified diffs and stripped texts, six pages, from the previous pass at bdf7de3).
- No images.

VERIFIED
