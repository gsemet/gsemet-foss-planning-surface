Head: d7b28725d50f2ce2d39d4e9506c533c7c3818913

All claims judged at d7b2872 (worktree clean, PR head equal).

1. Files exist; tests pass. `ls docs/spec docs/source/specifications` lists the three specs and index + three pages.
   `uv run --python 3.12 -- python -m pytest tests/test_public_specs.py --no-cov -q` -> `212 passed`.
2. Sphinx: `uv run --python 3.12 --all-groups -- sphinx-build -W -b html docs/source <scratch>/html` -> `build succeeded`, no warning.
   Home page `docs/source/index.md` has `:link: specifications/index` and toctree entry; built index.html links `specifications/okf-rec`; html has specifications/{index,okf-kb,okf-rec,okf-schema}.html.
3. Self-containment (okf-kb): from docs/spec/okf-kb.md alone wrote a Hypothesis (kb_status proposed) in a fresh `okfkb init` bundle: `okfkb validate` -> `Bundle is conformant (0 errors, 0 warnings)`, exit 0; with `kb_status: maybe` -> `E4 ... not one of ['proposed','under_test','confirmed','falsified']`, exit 1, as the spec says. (Note: `okfkb update` rewrote the file's frontmatter, fine.) okf-rec spec documents markers, fragments, W004, coverage modes (lines 32-41, 408-438); the CLI behaviour is exercised in claim 4.
4. Tracing walk-through, built from the page's own blocks in a scratch project (`okfreq init`, config mode set to linked-swrs-and-acceptance-paths):
   - `okfreq update-coverage requirements` -> `2 files updated`; `okfreq validate requirements` -> `2 requirements, 0 errors, 0 warnings`.
   - `okfreq trace requirements --json` scenario_markers: the same three entries as the page (accepts StRS#S1, tests SwRS#S1, tests StRS#S1).
   - `okfreq generate-report` -> `StRS paths: tested 1/1, accepted 1/1`; json `"status": "not_collected"`.
   - Delete tests/test_acceptance.py -> `W004 ... has no acceptance test`, exit 0, report `tested 1/1, accepted 0/1`.
   - Fragment dropped -> `Error: tests/test_csv.py:1: @tests_req SwRS-default-001 has no scenario fragment; SwRS-default-001 declares scenarios S1 ...`, exit 1. All as the page shows.
5. OKF link: `grep` of 40-hex strings in docs/spec and docs/source/specifications -> 5 hits, all `527e81aff55992be21507e97004286789126f88c` (3 specs, specifications/index.md, specifications/okf-schema.md). The human okf-kb and okf-rec pages cite no OKF text at all, so no link is wrong there.
6. No runtime change: `git diff --stat <base>..HEAD` lists only README, docs, requirements/tiers (3 SwRS + log), tests/test_public_specs.py; `-- src skills examples pyproject.toml` is empty.
7. Requirements: diff adds the docs/spec and docs/source/specifications files to documentation_files of CORE-009, OKFKB-003, OKFREQ-008; `okfreq validate requirements` -> `37 requirements, 0 errors, 0 warnings`.
8. Gate: `$CHANTIER log CR-108`: `gate result=pass head=d7b28725d50f2ce2d39d4e9506c533c7c3818913 command=just preflight`; `note=before first push at d7b2872: just preflight (long gate): pass`. No CI check listed on the forge (Driver's note); not mine.
9. PR description as posted: renders; matches the diff; no Review box; no STALE, UNVERIFIED; stated facts proven above (version 0.19.0 is pyproject's; sphinx -W clean; preflight at d7b2872).

Wording: Known gaps: "the skill itself could not be invoked from the worker" -> "the skill itself could not be invoked in this environment"
Wording: Related Issues: "None." -> ""

VERIFIED

## PR description pass (judged at d7b28725d50f2ce2d39d4e9506c533c7c3818913)

Command: `gh pr view 82 --repo gsemet/okf-schema --json body -q .body`; `git diff <base>..HEAD --stat` (16 files); `grep -n "<!-- gap" docs/spec/*.md`.
- Files, README, home card, okf-schema-vs-spec, feature-coverage row, three requirement files + log entry, tests: all match the diff. PR head = d7b2872. 404-until-merge gap true (links to blob/main). version 0.19.0 true.
- No Review box, no issue line, no image, no STALE. Internal references folded and last.
- The Known gaps parenthetical lists the six okf-schema gaps only; docs/spec/okf-kb.md also marks three (finding-immutability-unchecked, superseded-status-unchecked, replaced-by-undeclared).

Wording: Known gaps: "(W7 on block lists of mappings, ... `index` rewriting authored sections)" -> add "; and, in OKF-KB, finding immutability, the status of a superseded finding and `replaced_by` targets, which no command checks"
Wording: Surfaces reviewed: "SwRS-OKFSCHEMA-CORE-009, OKFKB-003 and OKFREQ-008" -> "SwRS-OKFSCHEMA-CORE-009, SwRS-OKFSCHEMA-OKFKB-003 and SwRS-OKFSCHEMA-OKFREQ-008"
Description verdict: VERIFIED (wording only).
