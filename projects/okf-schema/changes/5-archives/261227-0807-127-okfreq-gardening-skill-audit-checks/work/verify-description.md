# CR-127 description pass: VERIFIED

Head: f062ed398dce8412637c97465fc09799093bf5e9
open: none (posted body of PR 107; 6 wording remarks below, no verdict effect)
Base of the comparisons: fde135f. No image in the body.

## Checks on the posted text

- Posted: `gh pr view 107 --json body,headRefOid` -> head f062ed398dce8412637c97465fc09799093bf5e9, body equal to work/pr-body.md (line ends apart), sha256 70cb42eb9ea4f9513b92c6b5c3ffcf76014db034fd1fd2fc1ac01f4ccdbfc6cd. No login or home folder name in it.
- Renders: `gh api repos/gsemet/okf-schema/pulls/107` (html) -> headings, bullets, eight task boxes and the #103 link. No empty section, no STALE mark, no Review box, no `issue:` line in the CR.
- Diff: `git diff --stat fde135f f062ed3` (33 files) and the code diff of src/okf_schema/okfreq/ against the bullets: no claimed change missing, none unmentioned. SwRS-OKFSCHEMA-OKFREQ-005 gains S7, -008 gains S5.
- Facts proven in verify.md: W006 and the setting (C1 to C8), report and trace unchanged without the setting (C9), this repository at `error` (C10), the audit reference and its following (C11, C12), examples (C13), docs (C14), gate (C15), no check listed, the absent outside folder and the JSON report.
- Gate log gates/20261226-230723.log: line 34 `platform win32 -- Python 3.12.10`; result pass at f062ed3; tests of the empty derives_from, both flagged patterns, the unusable pattern and the outside folder PASSED (lines 3488-3513).
- Review line: `log CR-127` -> `move daf5f8f..bac9373 ... inspector approved at bac9373`, `r3 inspector approved at bac9373`, `move bac9373..f062ed3 ... approved at bac9373`.
- Human decisions: 02-answers.md, the one user choice (warning for all, setting for error, okf-schema turns it on). Nothing invented or dropped.
- `.github/workflows/ci.yml`: `pull_request: branches: [main]`; the PR's base is the CR-126 branch.

## Facts proven by this pass (not in verify.md), at f062ed3 against fde135f

verifier/p7_description.py, real `okfreq` on disposable projects (base from `git archive fde135f src`):

- Outside folder holding a marked file: base `trace` and `update-coverage` -> exit 1, `ValueError ... is not in the subpath of`; head -> exit 0 both. Folder with no marker: base exit 0 both (so the crash needs a marked file).
- Base `trace`: empty derives_from -> TypeError; `(?i)` id_pattern -> `re.error: global flags not at the start`; unusable pattern -> re.error; `scopes` as a list -> AttributeError. Head: exit 0, except the unusable pattern, `Error: invalid markers.id_pattern`, exit 1, no traceback. Head `validate` with that pattern at the default level: `0 errors, 0 warnings` on a SwRS with no marker.
- `generate-report --output-json` with one proposed, one draft, one deprecated SwRS, none marked: `missing_implementation` and `missing_tests` list all three; `validate` gives W006 for the proposed one only.

verifier/p8_html_single.py: StRS with a main path and `(?i)` id_pattern, `generate-report --html-single` -> exit 1 `re.error` on base and on head; plain pattern -> exit 0 on both.

`git status --porcelain` after -> empty.

## Wording

Wording: Description: "It crashed `okfreq trace` and `okfreq update-coverage` before." -> "Before, such a folder holding a marked file crashed `okfreq trace` and `okfreq update-coverage`."
Wording: Description: "`okfreq trace`, `okfreq update-coverage` and the keys of the reports are unchanged." -> "Apart from the fixes above, `okfreq trace`, `okfreq update-coverage` and the keys of the reports are unchanged."
Wording: Description: "two requirement scenarios and the `okfreq` showcase example follow." -> "two requirement scenarios (`SwRS-OKFSCHEMA-OKFREQ-005` S7, `SwRS-OKFSCHEMA-OKFREQ-008` S5) and the `okfreq` showcase example (`just refresh-okfreq-examples`) follow."
Wording: Verification: "(carried from `daf5f8f`)" -> "(carried from `daf5f8f`: changelog commit and clean rebase)"
Wording: Known gaps: "" -> "With a `markers.id_pattern` that cannot be used in a marker pattern and the default level, no `W006` is given and `okfreq validate` does not say the check was skipped."
Wording: Known gaps: "No CI run at this head, because the workflow only runs for pull requests against `main`." -> "No CI run at this head, because the workflow only runs for pull requests against `main`; the 16 POSIX acceptance tests, skipped by the Windows run, have not run."
