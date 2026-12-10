# CR-611 Verifier, second pass (the move 0a5c390..8aab445)

Head: 8aab445b25174454bc9459087df92beaf264a971

Base judged: `9f4b26115f314f12b63e25e30d7ac29fdcc90bd0`, the head of
`chantier/batch-35/cr-610-a-griller-with-no-writer-files-and-grill` (local and origin). PR
https://github.com/gsemet/chantier/pull/628: `headRefOid` is the head above, `baseRefName` that
branch. `git status --short` in the worktree is empty. `<wt>` is the CR's worktree, `<base>` a
detached worktree of the base (removed at the end; `git worktree list` no longer names it).
Previous judgment: VERIFIED at `0a5c390` on `ad127fd`.

## 0. What the move changed (at 8aab445)

- `git range-diff ad127fd..0a5c390 9f4b261..8aab445`: the CR's patch differs only in context lines
  of `test_help_topics.py` and `test_brief_bytes.py` (the griller figure 6_300 is the base's now).
- `git diff --name-only ad127fd 9f4b261` (CR-607, CR-609, CR-610): files shared with the CR are
  `docs/use-cases.md`, `topics.json`, `test_brief_bytes.py`, `test_help_topics.py`.
- `git diff 9f4b261 8aab445` of those four: only the CR's own additions. The base's own are still
  there (`griller-offline` in `topics.json`, its sentence in `use-cases.md`, griller 6_300,
  `griller-offline=1510 writer=1669 board=1852`).
- `git diff --stat 9f4b261 8aab445`: 21 files; the only `.py` are three tests.

## 1. SKILL.md argument-hint line

At 8aab445, `git show HEAD:skills/chief-of-staff/SKILL.md | grep -n argument-hint`:
`11:argument-hint: "[foreman|direct|factory] [parallel|series|stack|continuous-stack|final-stack]"`.
Frontmatter parse: carried from 0a5c390: the base did not touch the file. PASS.

## 2. The help topic

At 8aab445, `<wt>`'s build: `help factory --host claude` prints the topic (points 1 to 12, 5137
bytes); `help --for chief-of-staff` names it at line 98; `help --for griller` names no `factory`
(count 0). `<base>`: `help factory` gives `error: no topic factory; nothing printed; help lists them
all`, exit 2. PASS.

## 3. Tests of part 8, and the size figures

At 8aab445 in `<wt>`:
`pytest test_plugin_files.py test_help_topics.py test_brief_bytes.py test_brief.py test_open_empty_batch.py -q`:
`159 passed in 135.89s`.

The head's `test_plugin_files.py`, `test_help_topics.py`, `test_brief_bytes.py` on `<base>`:
`3 failed, 92 passed` (`test_five_skills_the_router_and_four_thin_ones_listed_by_copilot`,
`test_factory_is_the_chief_of_staffs_topic_only`, `test_every_topic_stays_within_its_figure`).

Brief sizes (`pytest test_brief_bytes.py -s`) against the figures, each the measure rounded up to
the next 100: chief-of-staff 10463 / 10_500, griller 6251 / 6_300, foreman 7446 / 7_500.

Topic sizes (`help <topic> --host claude | tr -d '\r' | wc -c`) equal their figures: factory 5137,
grill-options 1625, where-cr-goes 1837, batch-plan-mode 4444, batch-pause 1637. PASS.

## 4. Decisions of 02-answers.md in the shipped files

Carried from 0a5c390: the CR's lines outside the tests are the same (claim 0), and the base touched
none of the files that table quotes except `use-cases.md` and `topics.json`, whose CR lines are
unchanged. At 8aab445:

- Against CR-610: `topics/griller-offline.md` gives an isolated Griller no specification and no
  `triage --ready`; the CR's "a Griller keeps today's ask" in `where-cr-goes.md` and
  `grill-options.md` adds nothing to that, and `help --for griller` shows no factory topic.
- The commands the factory topic names still exist (`--help`): `open --mode --delivery`,
  `retro draft --since --epoch --write`, `triage --priority | --ready`, `order add --note`.

PASS.

## 5. The PR body as posted

Read with `gh pr view 628 --json body,headRefOid,baseRefName`. Only the Test plan changed since
0a5c390; the rest and its rendering are carried from 0a5c390 (the CR's patch is the same).

- "Blast radius: instructions read by the agents, docs and tests only": holds against the new base
  (claim 0).
- "New or changed tests (they fail on the previous code)": claim 3, on `<base>`.
- "Local gates at `8aab445`: `just check-changed` against the branch below: pass": run here, claim 6.
- "Review: approved at `8aab445` (carried from 259f7f6: clean rebase, the patch unchanged)":
  `chantier log CR-611` has `move 0a5c390..259f7f6 (conflict) inspector approved at
  259f7f6422f...`; `git patch-id --stable` of `a235fc78..259f7f64` and of `9f4b261..8aab445` are
  both `44e978f4cfb21f9ab70de3b86c6738f2a966049c`.
- "Evidence", "Verified", "CI green" unchecked: right at the time of reading.
- The earlier wording note (review carried from 232d91e) is no longer relevant.

PASS.

## 6. Fast gate at 8aab445

`just check-changed chantier/batch-35/cr-610-a-griller-with-no-writer-files-and-grill`: exit 0;
`23 of 225 test files selected`, `327 passed in 23.45s`, `release-notes: ... ok`. Worktree still
clean after it. PASS.

## Forge checks at the head (`gh pr checks 628`, last read)

- `just eval-dry-run (ubuntu-latest)`: pass.
- `just check (windows-latest, 2/2)`: FAIL in 12s, at `astral-sh/setup-uv`: "no healthy upstream",
  "Github API request failed while getting latest release". No test ran.
- `just eval-dry-run (windows-latest)`: FAIL in 58s, at `extractions/setup-just`: "Unexpected HTTP
  response: 504". No dry run ran.
- Pending: `just check` (ubuntu, macOS 1/2 and 2/2, Windows 1/2), `just scenario (ubuntu-latest)`.

Both failures are the forge's infrastructure, not the CR's; both jobs need a rerun. CI is not
judged here.

## Not run

- The whole suite and the scenario (the Driver's note for this pass). The long gate has no pass at
  this head; in a stack batch the Windows run is owed by the top of the stack (`AGENTS.md`).
- No real-session trial (UNVERIFIED in the PR's Known gaps).

## Third pass: the posted description of PR 628 alone, at 8aab445

The sections above are the second pass; their "Forge checks" and the unchecked boxes of claim 5 are
superseded here. Nothing else was rerun (`help verifier-description`: check only the description).

`gh pr view 628 --json headRefOid,baseRefName,isDraft,body`: head
`8aab445b25174454bc9459087df92beaf264a971`, base
`chantier/batch-35/cr-610-a-griller-with-no-writer-files-and-grill`, draft. `git rev-parse HEAD` is the
same and `git status --short` is empty. The posted body differs from `work/pr-body.md` only by a
trailing blank line. Rendered HTML (`gh api repos/gsemet/chantier/pulls/628` as `html+json`): 10
`h2`, the table, the `details` fold with its summary, 6 checkboxes all checked; no image.

Text against the diff (`git diff --stat HEAD~1 HEAD`: 21 files): carried from 0a5c390: the CR's
patch is the same (claim 0) and only the Test plan changed in the body since (claim 5).

Checked boxes at 8aab445:

- New or changed tests fail on the previous code: claim 3.
- Local gates, `just check-changed`: pass: claim 6.
- `just scenario` on Windows: pass: `work/gates/20261210-173229.log`; `handoff CR-611`: `result: pass
  at 8aab445b25174454bc9459087df92beaf264a971`, long gate checked. `log CR-611`: run
  20261210-165644 failed at this head, run 20261210-173229 passed (`work/debugger/diagnosis.md`:
  timing race in the scenario's E2 check, not this CR).
- Evidence (topic absent at `9f4b261`, printed and listed for the Chief of Staff only at `8aab445`):
  claim 2.
- Review approved at `8aab445`, carried from 259f7f6: `log CR-611` move note; same patch-id (claim 5).
- Verified at `8aab445`: `log CR-611`: `verdict result=VERIFIED head=8aab445b...`.
- CI green at `8aab445`: `gh pr checks 628`: 8 of 8 `pass` (check ubuntu, macOS 1/2 and 2/2,
  Windows 1/2 and 2/2; eval-dry-run ubuntu and windows; scenario ubuntu).

Known gaps: the real-session trial and the `argument-hint` completion are still marked
**UNVERIFIED**; no `before-after.md` pair is claimed. PASS.

VERIFIED
