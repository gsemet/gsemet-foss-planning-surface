# CR-120 description check

Result: VERIFIED
Head: 03d8cabc123ffdbcf8bf1305389d28f6205b75d6
open: none
Wording: 1, below

Judged at `03d8cab`, on PR https://github.com/gsemet/okf-schema/pull/95 as read from the forge (`gh pr view 95`: `headRefOid` is `03d8cabc123ffdbcf8bf1305389d28f6205b75d6`). The posted body equals `work/pr-body.md` apart from one trailing newline. Tests were not run; the gate log is cited.

- Renders: sections Description, Type of Change, Checklist, Blast radius, Autonomous decisions, Known gaps; lists and checkboxes well formed. No image.
- Against the diff `62e4757..03d8cab` (28 files): manifest figures and per-requirement keys (`html_manifest.py`, `html_model.py`, `tests/test_okfreq_manifest_contract.py`); retired file note (`html_pages.py`); `paths-hint`, `scope-id`, `--okfreq-count`, `data-okfreq-hint`, `data-okfreq-nothing`, focus ring (`html_pages.py`, `viewer.css`, `viewer.js`); `:where(... .opt .pill){stroke-dasharray:4 3}` and `text-decoration:none` on `.tr`; `half_up` in `html_metro.py` (`half_up(200.5)` doctest 201; `_num` writes whole numbers without `.0`); `--folder-links` in `cli.py` with the refusal without `--html-chunks`, `links: "folder"|"index"` in the manifest; docs (reference, how-to, CLI reference, skill guide `skills/okfreq/references/embedding.md`), SwRS-016/-018/-019, `project-feature-coverage.md`, example manifest and schema under `examples/okfreq-examples/dist/`; tests `test_okfreq_manifest_contract.py`, `test_okfreq_page_to_copy.py`, metro and stylesheet additions. No claimed change is missing and no delivered change is unmentioned.
- Autonomous decision 1 matches `tests/test_okfreq_manifest_contract.py` (`links`, `scopes[].figures`, the new requirement keys in `required`).
- Facts and proofs: gate at 03d8cab is `verify.md` section 1; browser claims are `verify.md` section 7 (the body says "by hand only", which stays true for the tests); blast radius grade 2 matches additions plus rounding and two decimals (`verify.md` sections 2 and 6).
- Review box: checked, and `$CHANTIER log CR-120` has `r2 inspector approved at 62e4757`, `r2 approved at 62e4757, committed as 2f2cd07` and the note that the delta since review is the CHANGELOG line only.
- No `**UNVERIFIED:**` line, no `STALE` mark, no failed claim accepted, no invented or dropped decision, no image, no `issue:` line needed.
- Known gaps names the missing CI honestly (base is not `main`; log note at 03d8cab).

Wording: Autonomous decisions: "The Feat commit subject is shorter than the one the first draft used, to fit the 71-character limit of the commit guideline." -> "The commit subject is kept within the 71-character limit of the commit guideline."
