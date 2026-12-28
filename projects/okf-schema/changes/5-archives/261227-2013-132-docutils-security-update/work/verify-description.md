# CR-132 description pass

Result: VERIFIED. The posted description of PR 116 passes every check of the card.
Head: b4d4682c15c6b96b2e1276d31b1a1b7592b4367b
open: none in the description (C8 stays UNVERIFIED until the merge; the description states it)
Wording: none.

## The posted text, judged at b4d4682

`gh pr view 116 --repo gsemet/okf-schema --json body,headRefOid,title`: head
`b4d4682c15c6b96b2e1276d31b1a1b7592b4367b`, title equal to the specification's. The body equals
`work/pr-body.md` (a `diff` of the two, line endings and final blank lines apart, is empty).

- Renders: `gh api repos/gsemet/okf-schema/pulls/116` as `full+json`, `.body_html`: nine headings,
  lists and task boxes as written, no fold, no image. The template's empty `Related Issues` is left out.
- Ticket: no `issue:` line (no "issue" or "ticket" in `STATUS.md`, none in the specification).
- No `STALE` mark. The head is the one every proof names.

## Against the diff

`git diff --stat 6d01bc2 b4d4682`: `pyproject.toml`, `uv.lock`, `uv.toml` (deleted), nothing else. The
override and the index move are both described; the five lock moves are C2 of `verify.md`. No
documentation, skill, scaffold, requirement or example file changed.

## Stated facts

| Statement | Proof, at b4d4682 |
|---|---|
| Two alerts on `uv.lock`, fixed in 0.23.1 | `gh api .../dependabot/alerts?state=open`: 11 high "TeX injection in the LaTeX writer", 12 medium "HTML writers allow XSS", both `uv.lock`, docutils, `0.23.1` |
| Installed users never exposed | `verify.md` C3; `git grep` for docutils and Sphinx imports: only `docs/source/_ext/` and `tests/`, none in `src/` |
| Sphinx 9.1 is the last for 3.12, asks below 0.23 | PyPI JSON: 9.1.1 `>=3.12`, `docutils<0.23`; the only later release, 9.2.0, `>=3.13` |
| Upper bound below 0.24 lifted by the override | PyPI JSON: Sphinx 9.2.0 and myst-parser 5.2.1 `docutils<0.24`; the lock takes 0.23.2 with Sphinx 9.1.1 (`<0.23`), so the override replaces the bounds |
| Lock versions | `verify.md` C1, C2 |
| 88 links on 11 pages, same headings, old anchors work, one `<hr>` | `verify.md` C5, items 4 and 5 |
| The report test builds a Sphinx site with the extension | `tests/test_docs_okfreq_report.py`; its tests PASSED in `work/gates/20261227-194803.log` |
| Pages look the same, 3.12 and 3.13 | `verify.md` C5; `before-after.md` lists no pair as not captured |

## Checked boxes

- `just preflight` (Python 3.12): gate log `result: pass at b4d4682...`, `3011 passed, 19 skipped`.
- No new warnings (documentation build): `verify.md` C4.
- Test plan: `verify.md` C1, C4, C5; CI again with `gh pr checks 116`: preflight 3.12 and 3.13 and
  `cross-platform (windows-latest)` pass; `macos` fails, which C7 allows.
- Review: `$CHANTIER log CR-132` has "r1 inspector approved at 6d01bc2..." and "r1 approved at 6d01bc2,
  committed as b4d4682".
- The two unchecked boxes (tests added, documentation updated) match the diff.

## Decisions and gaps

- `02-answers.md`: the user's decision is the update, now. The three autonomous ones are the Chief of
  Staff's (technical settlements and Q1). None invented; the merge grant is not a decision on the change.
- Gaps: the one `UNVERIFIED` claim (C8) is listed. No failed claim was accepted.
