# CR-617: verification

Head: db66052060a8b1210865633da99023e4e60fb2ba

PR https://github.com/gsemet/chantier/pull/639, base `a80a694e` (`git ls-remote origin`: CR-613's branch is
`a80a694e640a...`, CR-617's branch and `headRefOid` are `db66052060a8...`; `git status --short` is empty).

Unless a line says otherwise, the output is from
`<worktree>/.venv/Scripts/python.exe -B -u work/verifier/check.py <worktree> work/scratch work/verifier/evidence`,
run at `db66052`. The copies are `git archive` extracts under `work/scratch`, removed at the end
(`scratch copies removed: True`); `help` was checked to import `chantier` from each copy.

## 1. The new test passes at the head, and fails one byte past TOPICS_TOTAL (db66052)

Section 5 (copy of the head's tree, `topics/lease.md` grown) and section 8 (the worktree itself):

```
-- copy as it is: topics 361,930, references 679,842, exit 0
1 passed in 0.38s
-- topics one byte past TOPICS_TOTAL: topics 362,001, references 679,913, exit 1
E   AssertionError: references/topics: 362,001 bytes, past its figure 362,000: raise the figure in this PR, or remove as much text elsewhere
E     references: 679,913 bytes, past its figure 679,900: raise the figure in this PR, or remove as much text elsewhere
```

The line quoted in `pr-body.md` and on the PR is confirmed character for character. A grown page also passes the
`references` figure, so a second line follows it. Full output: `verifier/evidence/totals-test-one-byte-past.txt`.

Other bounds, same run:

```
-- one byte added (inside the margin): topics 361,931, references 679,843, exit 0
-- topics at its figure (references then past its own): topics 362,000, references 679,912, exit 1
-- 58 bytes added: topics 361,988, references 679,900, exit 0
-- 59 bytes added outside topics/: topics 361,930, references 679,901, exit 1
E   AssertionError: references: 679,901 bytes, past its figure 679,900: ...
-- every file of references/ rewritten with CRLF: topics 361,930, references 679,842, exit 0
```

## 2. The measures and the "larger by" figures (db66052 and 511b6e37)

Section 1, LF bytes from git blobs (the worktree on disk gives the same at the head):

```
v0.16.0: topics 339,296 (208 files); references 639,039 (244 files); outside topics 299,743
511b6e37: topics 353,206 (211 files); references 651,601 (247 files); outside topics 298,395
a80a694e: topics 361,930 (207 files); references 680,509 (247 files); outside topics 318,579
db66052: topics 361,930 (207 files); references 679,842 (247 files); outside topics 317,912
worktree disk: topics 361,930 (207 files); references 679,842 (247 files)
larger than at 511b6e37: topics +8,724; references +28,241
margins to 362,000 / 679,900: 70 / 58
```

The table (353,206 / 361,930 / 362,000 and 651,601 / 679,842 / 679,900), +8,724, +28,241, 70 and 58 all match.
Each figure is its measure rounded up to the next 100.

"features merged since added more card text than the cleanups cut" (section 2, delta per commit): the cleanup
commits (`91fe024a`, `c6b62cc9`, `886e8b12`, `1ee02132`) are net -6,547 topics, -4,241 references, this change -667
references; the nine other commits are +15,271 topics, +33,149 references. Net +8,724 and +28,241.

"The help pages and role cards grew back after being cut" (`work/verifier/history.py`, `peak.py`):

```
4d12a5b: topics 353,279; role cards (top-level .md) 122,820
v0.16.0: topics 339,296; role cards (top-level .md) 140,908
511b6e37: topics 353,206; role cards (top-level .md) 137,964
db66052: topics 361,930; role cards (top-level .md) 152,494
largest up to 2026-11-27: 027e7d6d 2026-11-25 693,864 bytes (blob sizes)    [role cards, before their cut]
figures raised 511b6e37..a80a694e: 23 ; lowered: 3
```

## 3. `review_by` is gone and `help` prints the same text (a80a694e, db66052)

Grep tool (ripgrep) for `review_by` in `<worktree>/skills` at `db66052`: `No files found`.
`git grep -n review_by HEAD` over the whole repository: no match.

Section 3:

```
a80a694e: 194 topics, 23 with review_by {'0.16.0': 22, '0.17.0': 1}
db66052: 194 topics, 0 with review_by {}
base minus review_by == head: True
```

(`511b6e37` had 25 marked topics, the specification's count; two of those topics were removed below this change.)

Section 4, every topic and the list, on the three hosts, base against head:

```
calls: 585 585 ; same set: True
calls with a non-zero exit: []
calls whose exit or text differ: []
help session-shell --host claude: exit 0, 2956 bytes, identical: True
help session-shell --host copilot: exit 0, 2956 bytes, identical: True
help session-shell --host t3code: exit 0, 2956 bytes, identical: True
```

The pair: `verifier/evidence/help-session-shell-a80a694e.txt` and `...-db66052.txt`. Its start, at both:
`# Driver and steering shells` / `The shell calls of a Driver, a steering session and a Griller. Write $CHANTIER
out in full in each call, never in a shell variable.`

The mark does not come back (section 6, the key put back on `session-shell` in a copy):
`E   AssertionError: assert ['session-shell'] == []`, `1 failed`.

## 4. `help cr-path` stays under 11,000 bytes (db66052)

```
help cr-path --host claude: 10,974 bytes (under 11,000)
help cr-path --host copilot: 10,974 bytes (under 11,000)
help cr-path --host t3code: 10,974 bytes (under 11,000)
```

`test_cr_path.py::test_the_driver_path_is_one_page_under_its_ceiling` passes (section 8) and now measures the printed page.
A `grep` of the tests for size ceilings on topics finds `PATH_CEILING` only: no other single topic is bounded.

## 5. The changed tests (db66052)

Section 8, in the worktree: the two new tests, `test_the_audit_and_description_pages_are_in_their_cards`,
`test_every_topic_resolves_on_every_host`, `test_prepared_topics_are_refused`,
`test_prepared_host_map_reading_is_resolved_per_host` and the `cr-path` ceiling: `10 passed in 0.49s`
(the totals test takes 0.05 s).

Section 7, the head's two new tests on the previous code (`a80a694e` with the head's test file): `2 failed`
(`references: 680,509 bytes, past its figure 679,900`; 23 topics with an extra key).

## 6. Gate and CI at db66052

- Long gate, local, Windows: `work/gates/20261210-214034.log`, first line
  `gate CR-617 branch ... head db66052060a8b1210865633da99023e4e60fb2ba`, last `result: pass at db66052...`;
  every unit passed its checks, `parallel` 325/325 `over budget` (429.7 s > 380 s). `handoff CR-617` shows
  `[x] long gate passed`.
- `gh pr checks 639 --repo gsemet/chantier`: `just check` ubuntu, windows 1/2 and 2/2, macos 1/2 and 2/2: pass;
  `just eval-dry-run` ubuntu and windows: pass; `just scenario (ubuntu-latest)`: pass (9m35s).

## 7. The PR's description, as posted

- Renders (`gh api repos/gsemet/chantier/pulls/639`, `body_html`): headings, table, code block, lists, `<details>`
  fold, check boxes. No image, no `STALE` mark.
- Matches `git diff a80a694e db66052` (5 files): the totals test, the key check, the moved `verifier-review-box`
  assertion, 23 keys removed with nothing else changed, the field, check and `VERSION` pattern removed from
  `help.py`, the two other tests adjusted. No delivered change is left out.
- Human decisions match `02-answers.md` (cards-guard-Q1, card-cleanup-Q8). No `issue:` line.
- Review box checked: `log CR-617` has the Driver's note `move 160f5d1..db66052 (conflict) inspector approved at db66052...`.
- Stated facts: proved in 1 to 6. Two bullets are looser than the facts, both worded below: 58 added bytes pass
  (section 1), and the long gate has since also passed on Linux in CI (section 6).

Wording: Summary: "because the only guard held one figure per topic and each change that grew a page raised it" -> "because no test held a total: the guards held one figure per topic and one per role brief, and a change that grew a text raised its figure"
Wording: Deliverables: "measured by this change" -> "at `db66052`"
Wording: Known gaps: "any later change that adds card text raises a figure" -> "a later change that adds more than 58 bytes of card text, net of what it removes, raises a figure"
Wording: Known gaps: "The long gate ran on Windows only; Linux and macOS are covered by CI alone." -> "The long gate ran on Windows locally and on Linux in CI (`just scenario (ubuntu-latest)`, at `db66052`); macOS has no scenario run, only CI's `just check`."
Wording: Test plan: "[ ] New or changed tests (they fail on the previous code): on a scratch copy with one page grown past the topics figure, the new test fails with the line above" -> "[x] New or changed tests at `db66052` (they fail on the previous code, `a80a694e`): on a scratch copy with one page grown past the topics figure, the new test fails with the line above, followed by the same line for `references`"
Wording: Test plan: "[ ] Evidence: `help session-shell` prints the same text before and after; `rg review_by skills/` finds nothing" -> "[x] Evidence: `help session-shell` prints the same text at `a80a694e` and `db66052`; `rg review_by skills/` finds nothing at `db66052`"
Wording: Test plan: "[ ] Verified at `<sha7>`" -> "[x] Verified at `db66052`"
Wording: Test plan: "[ ] CI green at `<sha7>`" -> "[x] CI green at `db66052`"

## 8. Description pass on the posted body (db66052)

No test run again. The eight `Wording:` lines of section 7 are applied: they quote the earlier text, none is open.

- `gh pr view 639 --json headRefOid,body`: head `db66052060a8b1210865633da99023e4e60fb2ba`; the posted body equals
  `work/pr-body.md` (`diff` with CR and trailing blank lines dropped: `same`).
- `gh api repos/gsemet/chantier/pulls/639` (`body_html`): headings, table, code block, lists, `<details>` fold and six
  checked boxes render. No image, no `STALE` mark.
- `git diff --stat a80a694e db66052`: the same 5 files as section 7; `git ls-remote origin`: base `a80a694e`, head
  `db66052`, neither moved.
- Checked boxes: sections 1 and 5 (tests), 6 (local gate, CI), 3 (evidence). Review: `log CR-617` note
  `move 160f5d1..db66052 (conflict) inspector approved at db66052...`. Verified: `log CR-617`
  `verdict result=VERIFIED head=db66052...`. CI: `gh pr checks 639`: all 8 checks `pass`, macOS included.
- Human decisions match `02-answers.md`; the gaps match sections 2, 4 and 6.

VERIFIED
