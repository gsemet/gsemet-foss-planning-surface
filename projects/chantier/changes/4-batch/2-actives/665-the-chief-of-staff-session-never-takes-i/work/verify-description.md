# CR-665 description pass: VERIFIED

Head: fce40a70e667cf301df60846f184ba007ebe940d

PR 706, the body and title as posted (last edited 2026-12-24T02:05:20Z), the same text as `work/pr-body.md`. Two wording points, no failed claim.

open: none

All claims below are judged at `fce40a70e667cf301df60846f184ba007ebe940d` (`gh pr view 706` `headRefOid`, worktree clean).

## Renders

`gh api graphql` `pullRequest(number:706){ bodyHTML }`: the headings, lists, the text block, the `Details` fold and the six task boxes render; accents and emoji are intact. The body holds no image and no link, so there is no look to do. No screenshot line is owed: the change is plain text output, with no colour, page or diagram.

## Matches the diff

`git diff 19ec4d0..HEAD` (15 files): every Deliverables and Changes bullet is in it (`commands/session_title.py`, `seat.py`, `brief.py`, `brief_issue.py`; `chief-of-staff.md`, `first-turn.md`, `foreman-start.md`, `titles.md`, the three host rows; the byte figures; the tests). No delivered change is left unmentioned. `--title ""` and `&quot;` are under Autonomous decisions.

## Stated facts

| Statement | Proof |
| --- | --- |
| Summary, what the CLI now prints; Deliverables; Impacts | `verify.md` claims 1, 3, 4 |
| Run by hand block | `work/byhand.md`; the same lines at this head in `verify.md` claims 1, 2, 4 |
| `seat take` again with no `--title` erases the recorded title | `description-1.txt` section 2 (captured in this pass) |
| `seat take --env Remote` gives `Remote`; `--title ""` records none | `verify.md` claim 1; the diff (`title=args.title or None`) |
| PowerShell 5.1 drops a literal quote; the link renders the same | `description-1.txt` section 3 (captured in this pass) |
| Decisions: guide, do not refuse; defaults | `02-answers.md` (D1, Q1, Q2) |
| `scenario (ubuntu-latest)` green; only the top PR owes the Windows run | `verify.md` claim 6; `gh pr checks 706` |

## Checked boxes

- New or changed tests fail on the previous code: no earlier proof recorded it. Captured in this pass (`description-1.txt` section 1): the head's `test_session_titles.py` and `test_brief.py` on the base's code give 20 failed, 47 passed, and each new or changed test function of the two files fails. The one new case that passes on the base asserts that nothing is printed. The other two changed test files only raise byte ceilings, which cannot fail on the previous code.
- Local gates None: the project's rule (the PR's CI is the pre-push gate).
- Evidence before and after: `verifier/evidence/run-1.txt` (the `BASE 19ec4d0` run), `verify.md` claim 1.
- Review: `log CR-665`, "r3 approved at 1586fdc, committed as fce40a70...".
- Verified: `log CR-665`, `verdict result=VERIFIED head=fce40a70...`.
- CI green: `gh pr checks 706` read in this pass, 8 of 8 pass, macOS included.

## Gaps, decisions, issue

No `UNVERIFIED` claim in `verify.md`, no `before-after.md` pair left uncaptured, no failed claim accepted. No decision invented or dropped. `intake/request.md` has no `issue:` line. No `STALE` mark.

## Wording

Wording: Summary: "A Chief of Staff or Foreman session often kept a wrong or generic title: the naming rule sat in a topic the start cards only listed among rare cases, and the Foreman's title was composed by hand and could lose the machine code." -> "A Chief of Staff or Foreman session more than once kept a wrong or generic title: the naming rule sat in a topic that the Chief of Staff's start card only listed among rare cases, and the Foreman's title was composed by hand and could lose the machine code."

(`foreman.md` does not list `titles`; it has its own step to set the title. `intake/request.md` says "observed more than once".)

Wording: Deliverables: "Run by hand in a throwaway repository:" -> "Run by hand in a throwaway repository (excerpt: the watcher line and the rest of the brief's output are left out):"
