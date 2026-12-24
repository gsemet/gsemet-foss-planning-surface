# CR-666 verify, delta pass after the restack: VERIFIED
Head: 8f8f72121deda36f4c47092660a3e7d09a76e416
The move changed one figure, `REFERENCES_TOTAL`. Pass: evidence 1 to 5, size caps. No test or gate run here.
open: none

Base 50db1c3cbf215b74339f7e7fc530338cce27c5a1 (CR-663's branch, also the merge-base), written `<base>` below. Earlier placeholders: `<wt>` the CR's worktree, `<copy>` a `git archive` of cbaea57, `<probe>` a scratch git project (both removed then), `uv run` = `uv run --no-sync --project <wt>`.

Interdiff, `git range-diff 19ec4d0d..64ca6863 50db1c3c..8f8f7212`: the second commit is `=`. The first differs only in `skills/chantier/scripts/cli/tests/test_help_topics.py`: `REFERENCES_TOTAL` 723_000 (base) to 724_200, with both CRs' comment lines kept. No card, `roles.yaml` or other test of the CR changed.

## Size caps: PASS (no looser than needed)
Judged at 8f8f721. Bytes of the committed files (`git ls-tree -r` and `git cat-file blob`, CRLF as LF, summed as the test does):

| Folder | `<base>` | Head | Cap at head | Room |
| --- | --- | --- | --- | --- |
| `references/` | 722,908 | 724,164 | `REFERENCES_TOTAL` 724,200 | 36 |
| `references/topics/` | 382,792 | 382,853 | `TOPICS_TOTAL` 382,900 (unchanged) | 47 |

724,200 is the measured size rounded up to the next 100; neither side's figure (723,000 or 723,800) would hold it.

`BRIEF_BYTES`: chief-of-staff 12,600 and griller 9,100 are carried from 64ca686: the range-diff shows the CR's lines in `test_brief_bytes.py` unchanged; the `just check` jobs below run that test at this head.

## Evidence 5, CI and long gate: PASS
Judged at 8f8f721. `gh pr view 705 --repo gsemet/chantier --json headRefOid,statusCheckRollup`, head 8f8f72121deda36f4c47092660a3e7d09a76e416:

    just check (ubuntu-latest): COMPLETED SUCCESS
    just check (macos-latest, 1/2): QUEUED
    just check (macos-latest, 2/2): QUEUED
    just check (windows-latest, 1/2): COMPLETED SUCCESS
    just check (windows-latest, 2/2): COMPLETED SUCCESS
    just scenario (ubuntu-latest): COMPLETED SUCCESS
    just eval-dry-run (ubuntu-latest): COMPLETED SUCCESS
    just eval-dry-run (windows-latest): COMPLETED SUCCESS

macOS was still queued; by `AGENTS.md` it never fails the run. `handoff CR-666` shows the long gate unchecked and lists it as exempt (the pipeline's ubuntu job). No local Windows `scenario` is owed: in a stack only the top PR owes it, and PR 708 sits on this branch (`gh pr view 708`: base `chantier/batch-37/cr-666-...`, OPEN). The last local log, `work/gates/20261224-025212.log`, is `FAIL just scenario (exit 1) at e846deb`, an earlier head; it is not a pass for this one.

## Evidence 3, no command, no CLI source: PASS
Judged at 8f8f721. `git diff --name-status <base> 8f8f721`:

    M docs/use-cases.md
    M skills/chantier/references/chief-of-staff.md
    M skills/chantier/references/griller-skill.md
    M skills/chantier/references/topics/retro.md
    M skills/chantier/roles.yaml
    M skills/chantier/scripts/cli/tests/test_brief_bytes.py
    A skills/chantier/scripts/cli/tests/test_cards_correction_rule.py
    M skills/chantier/scripts/cli/tests/test_help_topics.py

No path under `skills/chantier/scripts/cli/src/`. `roles.yaml` only lists the existing `file` command for the Chief of Staff.

## Evidence 2, briefs and `help retro`: PASS
carried from 64ca686: the CR's cards and topic are unchanged; the base's own changes (among them `commands/brief.py`) are not the CR's. Lines quoted from `uv run chantier --project <probe> brief chief-of-staff`, `brief griller` and `help retro` (Griller's brief and retro topic first judged at cbaea57).

Chief of Staff's brief:

> A correction by the user that would hold next time (never a typo, a wrong name or a single value): ask once, in their words, whether to keep it as a project rule; a no is not asked again. On a yes, or with no question when they asked outright to keep it (say where in one line), it is one line of `AGENTS.md` on a branch and its PR or, with a batch open, an inbox CR (`$CHANTIER file`), the main checkout unedited; a correction about chantier itself is not asked and goes to the retro instead (`$CHANTIER note <cr> "correction: <their words>"`).

Griller's brief (above `## Start`, outside `## How you grill`):

> A correction by the user that would hold next time (never a typo, a wrong name or a single value): ask once, in their words, whether to keep it as a project rule; a no is not asked again. On a yes, or with no question when they asked outright to keep it (say where in one line), it is one line of `AGENTS.md` on a branch and its PR or, with a batch open, an inbox CR (`$CHANTIER file`), the main checkout unedited (in a worktree, send the line to the Chief of Staff instead, as your other files: `help griller-worktree`); a correction about chantier itself is not asked and goes to the Chief of Staff in one line (`$CHANTIER host message-chief`).

`help retro`:

> - A problem is an ask, a block, a refusal, a correction by the user (except one they declined to keep), a restarted Driver, a red gate or CI, a round past the first, cache expiries or a cost far over the others, an infrastructure failure, or a command the host refused (read `status --notes`, `events.jsonl`, the CRs' `work/` notes and `cost --explain`).

## Evidence 1, the new test: PASS
carried from cbaea57: neither the test nor the cards it reads changed.

`uv run pytest <wt>/skills/chantier/scripts/cli/tests/test_cards_correction_rule.py -p no:cacheprovider -n0 -q`:

    15 passed in 1.74s

Same test in `<copy>`, with only `chief-of-staff.md`, `griller-skill.md` and `topics/retro.md` put back to the base of that time (19ec4d0):

    14 failed, 1 passed in 1.04s

The 14 failures are all the phrase cases; the pass is the check that the rule is absent from `## How you grill`.

## Evidence 4, the case table: PASS
carried from cbaea57: no card of the CR changed. Read on the lines quoted above.

| Case | Card words that decide it |
| --- | --- |
| Lasting, no batch, yes | "one line of `AGENTS.md` on a branch and its PR" (Griller in a worktree: the line goes to the Chief of Staff) |
| Lasting, batch open, yes | "with a batch open, an inbox CR (`$CHANTIER file`), the main checkout unedited" |
| Lasting, no | the yes branch alone writes; "a no is not asked again"; the retro list excepts "one they declined to keep" |
| Typo, wrong name, single value | "never a typo, a wrong name or a single value" |
| "Keep this as a rule" | "with no question when they asked outright to keep it (say where in one line)" |
| About chantier, on a batch's CR | "not asked", `note <cr> "correction: ..."` (Griller: a line to the Chief of Staff); `AGENTS.md` not named as a destination; `help retro` has the author read `status --notes` |

The test and this reading show that the cards say the rule, not that a live session asks at the right moment (the specification's own limit). Not a failed claim: an isolated Griller reads "every other write stays refused" (`help griller-offline`), and the new sentence does not say what it does with a yes when no batch is open; the specification keeps that limit.
