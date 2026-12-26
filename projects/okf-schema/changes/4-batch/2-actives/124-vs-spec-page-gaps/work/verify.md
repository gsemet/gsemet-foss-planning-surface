# CR-124 verification

Result: VERIFIED (delta pass after the restack onto CR-123)
Head: d9831ec9fe14455d98fd0980f8fa3b0f4c8015f8
open: none
To read (no claim failed, details under "Notes"):
- the verdict is not recorded: the CLI refuses it while the preflight rewrite of `CHANGELOG.md` stands (note 1);
- a link whose name starts with a dot is not refused, and the page does not say so (known limit, from the base).

## Setup

PR 100 head (`gh pr view 100`) = worktree `HEAD` = the SHA above. CR base: c3f2234d94c20c545a8cb41a676c1ed05e808a7a (CR-123). Previous pass: 6740cb9 on 5bfe42a (`verifier/verify-6740cb9.md`). `<WT>` is the worktree, `<V>` is `verifier/`. Python is `<WT>/.venv/Scripts/python.exe` (3.12.10), which imports `<WT>/src`.

Interdiff (`git range-diff` of the brief): one commit; the CR's own lines change in one place, the sentence "The `okfreq` commands that load the requirements do the same for a link that leaves `tiers/`." in the bullet "A link to the outside stops the command". It is the sentence CR-123 added to the old bullet. The rest is context from the base. The base changes `src/` under `okfreq/` and one packaged guideline only.

## The restacked sentence (judged at d9831ec)

PASS. `<V>/okfreq_link.py <WT>/.venv/Scripts scratch/r` (`okfreq_link.log`), scratch project made by `okfreq init requirements`, control `validate` and `index` exit 0. With a junction `tiers/out` to a folder outside: `validate`, `validate --json`, `lint`, `index`, `search`, `trace`, `status`, `graph`, `update-coverage`, `generate-report`, `new strs`, `new swrs`, `archive`, `retire`, `supersede` each "exit 2 | refusal True | outside read False"; "project and outside bytes unchanged: True". Scratch removed.

## Specification claims

C1 PASS, judged at d9831ec. `static_checks.py` with its base ref set to c3f2234 (`static-d9831ec.log`, exit 0): 3 quotations, each "named ['4.1']", "['4.1']", "['6.1']", "in section: True", "ellipsis: False". The three old wordings: False.

C2 PASS, judged at d9831ec. Same run: 60 `§` marks and "Appendix B.1", no number MISSING. The set of attributions is unchanged; the bullet with the new sentence keeps §3.2 and §6. carried from 6740cb9: the reading of each section against the page (the interdiff adds no `§`).

C3 PASS, judged at d9831ec. Same run: 33 codes in force; stricter 13, follow 12, own 8; "union equals in force: True | duplicates: 0"; E2/E5/E6/E7/E9 in groups: []; "docs/spec list: 13 ... equal: True".

C4 PASS. carried from 6740cb9: the base changes no code of `okf-schema` or `okfkb`, and no stricter row changed. The sentence added to the exit 2 rule is judged above.

C5 PASS. carried from 6740cb9: the introduction is not touched, and neither is the code of `validate`.

C6 PASS, judged at d9831ec. `static-d9831ec.log`, against the page at c3f2234: headings in the order of part 4, "See also" last, "numbered headings: []", fenced blocks 10 and 10, none missing or new, "old inline commands missing: set()". The two lines of the base's new sentence are not among the old lines absent from the new page.

C7 PASS. carried from 6740cb9: the CR's three tests are unchanged, so the "turns red" runs hold. Green at d9831ec: the gate log has 212 PASSED lines of `tests/test_public_specs.py`, 0 FAILED.

C8 PASS, judged at d9831ec by the gate log `gates/20261226-203647.log`: line 5303 `uv run --no-sync -- sphinx-build -W -b html docs/source docs/_build/html`, then "build succeeded". carried from 6740cb9: rendered tables and internal links (the page's tables, headings and anchors are unchanged).

C9 PASS, judged at d9831ec. `git diff --stat c3f2234...d9831ec -- src skills examples requirements`: empty. The specification says `origin/main...HEAD`; in the stack that also shows CR-123's files, so the CR's base is used.

C10 PASS, judged at d9831ec, by the Driver's long gate, not rerun. `gates/20261226-203647.log`, first line "gate CR-124 branch chantier/batch-03/cr-124-docs-correct-the-okf-schema-vs-spec-page head d9831ec9fe14455d98fd0980f8fa3b0f4c8015f8"; "2471 passed, 16 skipped"; last line "result: pass at d9831ec9...". `handoff CR-124`: "[x] long gate passed". Generated diff reviewed: see note 1.

C11 PASS, judged at d9831ec. `static-d9831ec.log`: one `SPEC.md` link, at 527e81aff55992be21507e97004286789126f88c, the same as in `docs/spec/okf-schema.md`; "main link on page: False".

C12 PASS, judged at d9831ec. `git grep -n "0\.19\.0" d9831ec -- docs/spec`: no match (exit 1); `docs/spec/okf-rec.md:568` "None known at the tool version of the header." carried from 6740cb9: the "Scan" step of the page and the two other sentences (not touched; the known-gap tests are among the 212 passed).

## Forge checks at d9831ec (`gh pr checks 100`, last read before this file)

preflight (3.12) pass; cross-platform (windows-latest) pass; preflight (3.13) pending, its "Run preflight" step in progress; macos fail: annotation "The job was not acquired by Runner of type hosted even after multiple attempts" (no code ran; macOS does not block). 3.13 is not counted as proof here.

## Images

No new or changed image; none opened. carried from 6740cb9: `verifier/evidence/c8-stricter-rules.png`, `c8-summary-table.png`.

## Notes

1. `git status --short` at the start and end of this pass: ` M CHANGELOG.md`. The diff adds a `## v0.21.0 (2026-12-23)` heading and leaves CR-123's "refuse a junction" entry under "Unreleased". It is the same kind of preflight rewrite as at 6740cb9 (kept then as `gates/preflight-changelog-relabel.patch` and restored). It is not in the pushed head. I did not restore it. `verdict CR-124 VERIFIED` is refused while it stands (exit 2): "error: CR-124: the worktree has uncommitted work: a verdict binds to a head, commit first". No verdict is recorded.
2. Dot-named links. `dot_link.log`: `okf-schema validate` exits 2 on a junction `out` and 0, no refusal, on a junction `.out`. `okfreq_link.log`: with `tiers/.out`, `okfreq index` exits 0 and reads the file outside. So the page's "is refused" and "do the same" have this exception. `docs/source/reference/okfreq-cli.md` and `docs/spec/okf-rec.md` state it for okfreq (from CR-123); the page claimed the refusal before this CR too. No claim of this specification covers it.
3. Notes of the pass at 6740cb9 still hold: the `W4` row of the findings table changed though part 5 of the specification says the table does not; "a `W` code fails the run only with `--strict`" is true of `validate`, not of `lint --check` or `kb validate`; W8 is not given when `generated.at` is also present.
