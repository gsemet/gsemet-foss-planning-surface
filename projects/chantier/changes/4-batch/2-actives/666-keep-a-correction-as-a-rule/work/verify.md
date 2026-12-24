# CR-666 verify, full pass: NOT VERIFIED
Head: cbaea573b83e216375ffabd0a61cae6013c094db
Failed:
- "Gates (evidence 5)": `just check (windows-latest, 2/2)` is red at the head on this CR's card line: the Chief of Staff card runs `$CHANTIER file`, which its `commands` in `roles.yaml` lack.
Pass: evidence 1 to 4, size caps. No long gate run.

Placeholders: `<wt>` the CR's worktree, `<base>` 19ec4d0d4c14f5e401eebcbe253d15a7e3a8ef41 (CR-661's branch, also the merge-base), `<copy>` a `git archive` of the head under `scratch:`, `<probe>` a scratch git project under `scratch:` (both removed). `uv run` = `uv run --no-sync --project <wt>`.

## Gates (evidence 5): FAIL
Judged at cbaea573.

`gh pr view 705 --json headRefOid,statusCheckRollup` (head cbaea573), last read:
- SUCCESS: `just scenario (ubuntu-latest)`, `just eval-dry-run (ubuntu-latest)`, `just eval-dry-run (windows-latest)`.
- FAILURE: `just check (windows-latest, 2/2)` (run 51473552638, job 159068500676).
- IN_PROGRESS: the four other `just check` jobs.

`gh api --allow-escape-sequences repos/gsemet/chantier/actions/jobs/159068500676/logs`:

    FAILED skills/chantier/scripts/cli/tests/test_roles_data.py::test_each_command_a_role_card_runs_is_in_its_list - AssertionError: ('chief-of-staff', 'file')
    1 failed, 2443 passed, 22 skipped in 1032.57s (0:17:12)

It is the CR's, not a red of the base:
- `git show <base>:skills/chantier/references/chief-of-staff.md | grep -c '$CHANTIER file'` gives 0; at the head, 1 (the new paragraph).
- `skills/chantier/roles.yaml`, chief-of-staff: `commands: [init, playbook, brief, open, order, status, asks, note, triage, close, cancel, foreman, next, msg, host, help]`: no `file`. The CR does not touch that file.
- The card's other `$CHANTIER` names (`asks`, `brief`, `host`, `init`, `note`, `status`) are in the list, so `file` is the only one missing.

Likely fix (not made, not tried): add `file` to that list, then check the Chief of Staff's brief figure (15 bytes of room) and `help --for chief-of-staff`.

## Evidence 1, the new test: PASS
Judged at cbaea573. Run here because the CR adds this check.

`uv run pytest <wt>/skills/chantier/scripts/cli/tests/test_cards_correction_rule.py -p no:cacheprovider -n0 -q`:

    15 passed in 1.74s

Same test in `<copy>`, with only `chief-of-staff.md`, `griller-skill.md` and `topics/retro.md` put back to `<base>`:

    14 failed, 1 passed in 1.04s

The 14 failures are all the phrase cases. The one pass is the check that the rule is absent from `## How you grill`.

## Evidence 2, briefs and `help retro`: PASS
Judged at cbaea573, worktree code (`chantier.__file__` is under `<wt>`).

`uv run chantier --project <probe> brief chief-of-staff`, file `none-chief-of-staff.md`, line 24:

> A correction by the user that would hold next time (never a typo, a wrong name or a single value): ask once, in their words, whether to keep it as a project rule; a no is not asked again. On a yes, or with no question when they asked outright to keep it (say where in one line), it is one line of `AGENTS.md` on a branch and its PR or, with a batch open, an inbox CR (`$CHANTIER file`), the main checkout unedited; a correction about chantier itself is not asked and goes to the retro instead (`$CHANTIER note <cr> "correction: <their words>"`).

`brief griller`, file `none-griller.md`, line 7 (above `## Start` at line 9, so outside `## How you grill` at line 16):

> A correction by the user that would hold next time (never a typo, a wrong name or a single value): ask once, in their words, whether to keep it as a project rule; a no is not asked again. On a yes, or with no question when they asked outright to keep it (say where in one line), it is one line of `AGENTS.md` on a branch and its PR or, with a batch open, an inbox CR (`$CHANTIER file`), the main checkout unedited (in a worktree, send the line to the Chief of Staff instead, as your other files: `help griller-worktree`); a correction about chantier itself is not asked and goes to the Chief of Staff in one line (`$CHANTIER host message-chief`).

`help retro`:

> - A problem is an ask, a block, a refusal, a correction by the user (except one they declined to keep), a restarted Driver, a red gate or CI, a round past the first, cache expiries or a cost far over the others, an infrastructure failure, or a command the host refused (read `status --notes`, `events.jsonl`, the CRs' `work/` notes and `cost --explain`).

## Evidence 3, no command, no CLI source: PASS
Judged at cbaea573.

`git diff --name-status <base>...cbaea573`:

    M docs/use-cases.md
    M skills/chantier/references/chief-of-staff.md
    M skills/chantier/references/griller-skill.md
    M skills/chantier/references/topics/retro.md
    M skills/chantier/scripts/cli/tests/test_brief_bytes.py
    A skills/chantier/scripts/cli/tests/test_cards_correction_rule.py
    M skills/chantier/scripts/cli/tests/test_help_topics.py

The same diff limited to `skills/chantier/scripts/cli/src`, `roles.yaml`, `references/topics.json`, `agents`, `com.github.copilot`, `hooks` and `types` lists 0 files.

## Evidence 4, the case table: PASS
Judged at cbaea573, read on the lines quoted above.

| Case | Card words that decide it |
| --- | --- |
| Lasting, no batch, yes | "one line of `AGENTS.md` on a branch and its PR" (Griller in a worktree: the line goes to the Chief of Staff) |
| Lasting, batch open, yes | "with a batch open, an inbox CR (`$CHANTIER file`), the main checkout unedited" |
| Lasting, no | the yes branch alone writes; "a no is not asked again"; the retro list excepts "one they declined to keep" |
| Typo, wrong name, single value | "never a typo, a wrong name or a single value" |
| "Keep this as a rule" | "with no question when they asked outright to keep it (say where in one line)" |
| About chantier, on a batch's CR | "not asked", `note <cr> "correction: ..."` (Griller: a line to the Chief of Staff); `AGENTS.md` not named as a destination; `help retro` has the author read `status --notes` |

The test and this reading show that the cards say the rule, not that a live session asks at the right moment.

Not a failed claim: an isolated Griller (not in the table) reads "every other write stays refused" (`help griller-offline`), and the new sentence does not say what it does with a yes when no batch is open. The specification keeps that limit.

## Size caps: PASS (no looser than needed)
Judged at cbaea573; base figures from `<copy>` with the three base cards.

| Figure | Base size | Head size | Cap set | Room |
| --- | --- | --- | --- | --- |
| `REFERENCES_TOTAL` (`references/`, CRLF as LF) | 722,529 | 723,785 | 723,800 | 15 |
| `BRIEF_BYTES["chief-of-staff"]` | 12,038 | 12,585 | 12,600 | 15 |
| `BRIEF_BYTES["griller"]` | 8,404 | 9,052 | 9,100 | 48 |
| `TOPICS_TOTAL` (unchanged) | 382,639 | 382,700 | 382,900 | 200 |

Each raised cap is its measured size rounded up to the next 100. `references/` sizes: a byte count of every file. Brief sizes: `uv run pytest .../test_brief_bytes.py -s -k` on those two roles (run because the CR changes their figures):

    brief-bytes role=chief-of-staff bytes=12585
    brief-bytes role=griller bytes=9052
    2 passed, 23 deselected
