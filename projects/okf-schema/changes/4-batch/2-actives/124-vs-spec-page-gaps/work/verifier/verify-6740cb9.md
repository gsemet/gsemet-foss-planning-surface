# CR-124 verification

Result: VERIFIED
Head: 6740cb91d7db0cc407d3cb3888cbf564d11c561a
open: none
To read (no claim failed, details under "Notes"):
- the findings table of `docs/spec/okf-schema.md` changed (row `W4`), though part 5 of the specification says it does not;
- "a `W` code fails the run only with `--strict`" holds for `validate`, not for `lint --check` or `kb validate`.

## Setup

PR 100 head (`gh pr view 100`) = worktree `HEAD` = the SHA above; base `origin/main` = 5bfe42a1139e2614884ab79c1f08ed1ea72773e1. `git status --short` empty before and after. Every claim below is judged at 6740cb9. Scripts and their full output are in `verifier/`. `<WT>` is the worktree, `<V>` is `verifier/`, `<S>` is a scratch git repository `scratch/v`, removed. `<PY>` is `<WT>/.venv/Scripts/python.exe` (3.12.10).

## Specification claims

C1 PASS. `<PY> -B <V>/static_checks.py <WT>` (`static.log`): 3 quotations (page lines 56-57, 61-65, 173-175), one section named for each (§4.1, §4.1, §6.1), "in section: True", "ellipsis: False". "SHOULD NOT reject", "registered centrally. Producers", "conveyed by the surrounding prose": False.

C2 PASS. Same run: 60 `§` marks and "Appendix B.1"; no number resolves to MISSING. I read `okf-v0.3.md` and compared each attribution (list under "C2 verdicts"). Cross-linking is §6.1.

C3 PASS. Same run: 33 codes in force; stricter 13 (E4 E8 W1 W2 W3 W4 W5 W6 W7 W8 W10 W12 W13), follow 12, own 8; "union equals in force: True | duplicates: 0"; E2/E5/E6/E7/E9 in groups: []. "docs/spec list: 13 ... equal: True"; exit 2 rule True, `--strict` rule True.

C4 PASS. `<PY> -B <V>/tool_checks.py <WT>/.venv/Scripts <S>` (`tool.log`), control bundle exit 0 both ways. `[^1]` W12; `## Notes` W5; unknown type beside `_schema/` W6, none without `_schema/`; missing `resource` W13; actor `tool x/1` W10 (each plain 0, strict 1); `tags: one` against an array schema E4, exit 1. The other stricter rows also reproduced: E4 unknown key, E8, W1, W2, W3, W4, W7, W13 (scope with `.` or `/`, missing computation), junction exit 2 with the outside file unchanged. W8: `tool_checks_2.py` (`tool2.log`), `timestamp` alone: plain 0, strict 1.

C5 PASS. `tool.log`: `[july]` (`## July 6`) exit 0 with W5, `--strict` exit 1. `[root-unreadable]` exit 0 and 0, no finding. The other listed cases (agreed deviation: the page lists known cases, not one exception) all exit 0 under `--strict` with no finding: root index YAML list and duplicate key; `index.md` empty, frontmatter only, prose, entries without heading, empty sub-folder index; `log.md` prose, `# July 6`, `### July 6`, setext, indented heading; `----` line followed by a YAML error (without the line: E1).

C6 PASS. `static.log`: headings follow part 4, "See also" last, "numbered headings: []"; fenced blocks old 10, new 10, none missing or new; "old inline commands missing: set()". The old lines absent from the new page are the corrected sentences, renumbered headings and rules moved to the new section.

C7 PASS. `<PY> -B <V>/c7.py <WT> <S> <PY>` (`c7.log`), on a `git archive HEAD` copy in `<S>`, removed. Unchanged: "212 passed". One changed quotation word, `§99`, removed code W24: each "1 failed, 211 passed", on the quotation, section-number and code-group test respectively. Extra: a removed stricter row and a wrong section label also turn one test red. I ran this test file under the card's one case: the CR adds checks to it.

C8 PASS. `uv run --python 3.12 --no-sync sphinx-build -W --keep-going -b html -d <S>/doctrees docs/source <S>/html` (`c8.log`): "build succeeded", exit 0. `render.py`: 3 tables (3, 14 and 9 rows), 3 blockquotes, every internal link resolves, clicking both internal anchors lands on the named heading.

C9 PASS. `git diff --stat origin/main...HEAD -- src skills examples requirements`: empty (0 lines). The whole diff is 6 files: the page, the coverage map, the three files of `docs/spec/`, `tests/test_public_specs.py`.

C10 PASS, by the Driver's long gate, not rerun. `gates/20261226-192400.log`, first line: "gate CR-124 branch chantier/batch-03/cr-124-docs-correct-the-okf-schema-vs-spec-page head 6740cb91d7db0cc407d3cb3888cbf564d11c561a"; `$ just preflight`; "2322 passed, 16 skipped"; last line "result: pass at 6740cb91...". `handoff CR-124`: "[x] long gate passed". Generated diff: `gates/preflight-changelog-relabel.patch` only adds a `## v0.21.0` heading to `CHANGELOG.md`; it is not in the diff of the CR. Forge (`gh pr checks 100`, head 6740cb9): preflight (3.12), preflight (3.13), cross-platform (windows-latest), macos: pass; publish-requirements-site, tag-release: skipped.

C11 PASS. `static.log`: the only `SPEC.md` link of the page is at commit 527e81aff55992be21507e97004286789126f88c, the same as in `docs/spec/okf-schema.md`; "main link on page: False".

C12 PASS. `tool.log`: an annex, a file without `type`, `index.md`, `log.md`, `.hidden.md`, `.dir/c.md` all link `note.md`; after `lint`, `note.md` has `backlinks: []`, and the file without `type` is unchanged. Positive control: a concept that links it gives `backlinks: [linker.md]`. `grep -c "0\.19\.0" docs/spec/*.md`: 0, 0, 0; the three sentences say "the tool version of the header" (header 0.21.0). The known-gap tests are part of the 212 passed of C7 (unchanged copy).

## C2 verdicts

All hold: §3 (files at root or nested), §3.2 (assets; do not follow an outside link), §4 (frontmatter is a YAML mapping), §4.1 (only `type` required; unknown types and keys accepted; `title`, `description` optional), §4.2 (body, footnotes), §5 (family optional), §5.1 (`sources`, `id`, footnotes), §5.2 (`generated.by` required), §5.4 (`status`, `superseded_by`), §5.5 (`stale_after`), §6 (links and paths; not outside the root), §6.1 (links, "not malformed", cross-linking), §6.2 (path fields, scope descriptor), §6.4 (bundle graph), §7 (two actor forms), §8 (index entries under headings), §9 (date headings of the log), §10.3 (computation), §11.1 (conformance), §11.2 (consumer rules), §12 (versioning), §12.1 (fallbacks), Appendix B.1 (`timestamp` replaced by `generated.at`).

## Claims of the PR body

- Description, the six bullets: C1, C2, C5, C3, C6, C12, C7. "No longer says that every bundle passing validation is valid OKF": the old sentence is among the lines absent from the new page (`static.log`).
- Surfaces unchanged: C9; a search of `src`, `skills`, `examples`, `requirements` found no OKF 0.3 quotation outside the `okf-v0.*` references and no list of the stricter rules.
- Checklist "preflight passes", "no new warnings": C10, C8. "Tests added": C7.
- Known gaps, each true at 6740cb9: the listed cases are not reported (C5); `okf-kb.md` still names the `init` schema and index body gaps that `okf-schema.md` does not list; `docs/source/index.md` line 23 says "OKF-Schema bundles are OKF-compliant."; `[w4-assets]` gives no W4; "Known gaps" of `okf-schema.md` names none of the listed cases.

## Images

`verifier/evidence/c8-stricter-rules.png`, `c8-summary-table.png`: opened; tables render; no username, no home folder.

## Notes

1. Part 5 of the specification: "The findings table, the examples, their markers and the tool version of the header do not change." The diff changes the `W4` row of the findings table ("A folder of concepts has no `index.md`" to "A folder below the root has no `index.md`"), and bundle rule 6 of the same file. It came from the round 2 fixes (`coder/r2.md`, item 2); I found no Chief of Staff agreement to it in the log. The new row is still wider than the tool (assets only or subfolders only: no W4), which the PR's Known gaps states. Judged not failing: no evidence id covers it, the examples and markers are unchanged, and the launching prompt calls the Known gaps deliberate.
2. Page, "Rules stricter than OKF 0.3": "A code that starts with `W` is a warning, which fails the run only with `--strict`." True of `validate`. In `tool2.log`, on linted bundles without `--strict`, `lint --check` exits 1 on W5 (0 on W1, W19) and `kb validate` exits 1 on W5 and W1 (0 on W19).
3. W8 row "The legacy `timestamp` key": with `generated.at` also present, no W8 (`tool.log` `[w8]`). `validation-codes.md` says "instead of the `generated.at` field".
