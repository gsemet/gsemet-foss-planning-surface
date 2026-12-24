# CR-666 verify, delta pass: VERIFIED
Head: 64ca6863d28868edefae37401681c9cdd01bf0c6
The one failed claim of the pass at cbaea57 is fixed. Pass: evidence 1 to 4, size caps. No long gate run.
open:
- UNVERIFIED: "CI and long gate (evidence 5)": the 8 CI jobs of PR 705 were still running at this head; the Driver reads them. No long gate run.

Placeholders: `<wt>` the CR's worktree, `<base>` 19ec4d0d4c14f5e401eebcbe253d15a7e3a8ef41 (CR-661's branch, also the merge-base), `<copy>` a `git archive` of cbaea57, `<probe>` a scratch git project under `scratch:` (both removed). `uv run` = `uv run --no-sync --project <wt>`.

Interdiff, `git diff cbaea573b83e216375ffabd0a61cae6013c094db 64ca6863d28868edefae37401681c9cdd01bf0c6`: one line of `skills/chantier/roles.yaml`, `file` added to the chief-of-staff's `commands`.

## The failed point, the role's command list: PASS
Judged at 64ca686, on Windows, where CI failed. Run here because the CR changes what this test covers, and the Driver asked.

`uv run pytest <wt>/skills/chantier/scripts/cli/tests/test_roles_data.py -p no:cacheprovider -n0 -q`:

    22 passed in 12.00s

`uv run chantier --project <probe> help --for chief-of-staff`, first line:

    commands: init, playbook, brief, open, order, status, asks, note, file, triage, close, cancel, foreman, next, msg, host, help

`file` is an existing command (`uv run chantier --project <probe> file --help`: `usage: chantier file [-h] [--title TITLE] [--slug SLUG] [--unpublished] item`).

## CI and long gate (evidence 5): UNVERIFIED
Judged at 64ca686.

`gh pr view 705 --repo gsemet/chantier --json headRefOid,statusCheckRollup` (head 64ca686), last read: the five `just check` jobs, `just scenario (ubuntu-latest)` and both `just eval-dry-run` jobs are all IN_PROGRESS. `handoff CR-666` shows the long gate unchecked at this head; no `before first push` note.

## Evidence 2, briefs and `help retro`: PASS
Chief of Staff's brief, judged at 64ca686: `uv run chantier --project <probe> brief chief-of-staff`, file `none-chief-of-staff.md`, line 24:

> A correction by the user that would hold next time (never a typo, a wrong name or a single value): ask once, in their words, whether to keep it as a project rule; a no is not asked again. On a yes, or with no question when they asked outright to keep it (say where in one line), it is one line of `AGENTS.md` on a branch and its PR or, with a batch open, an inbox CR (`$CHANTIER file`), the main checkout unedited; a correction about chantier itself is not asked and goes to the retro instead (`$CHANTIER note <cr> "correction: <their words>"`).

The rest is carried from cbaea57: the interdiff touches neither the Griller's brief nor the retro topic.

`brief griller`, file `none-griller.md`, line 7 (above `## Start` at line 9, so outside `## How you grill` at line 16):

> A correction by the user that would hold next time (never a typo, a wrong name or a single value): ask once, in their words, whether to keep it as a project rule; a no is not asked again. On a yes, or with no question when they asked outright to keep it (say where in one line), it is one line of `AGENTS.md` on a branch and its PR or, with a batch open, an inbox CR (`$CHANTIER file`), the main checkout unedited (in a worktree, send the line to the Chief of Staff instead, as your other files: `help griller-worktree`); a correction about chantier itself is not asked and goes to the Chief of Staff in one line (`$CHANTIER host message-chief`).

`help retro`:

> - A problem is an ask, a block, a refusal, a correction by the user (except one they declined to keep), a restarted Driver, a red gate or CI, a round past the first, cache expiries or a cost far over the others, an infrastructure failure, or a command the host refused (read `status --notes`, `events.jsonl`, the CRs' `work/` notes and `cost --explain`).

## Evidence 3, no command, no CLI source: PASS
Judged at 64ca686.

`git diff --name-status <base> 64ca686`:

    M docs/use-cases.md
    M skills/chantier/references/chief-of-staff.md
    M skills/chantier/references/griller-skill.md
    M skills/chantier/references/topics/retro.md
    M skills/chantier/roles.yaml
    M skills/chantier/scripts/cli/tests/test_brief_bytes.py
    A skills/chantier/scripts/cli/tests/test_cards_correction_rule.py
    M skills/chantier/scripts/cli/tests/test_help_topics.py

No path under `skills/chantier/scripts/cli/src/`. `roles.yaml` only lists an existing command for a role; it adds none.

## Evidence 1, the new test: PASS
carried from cbaea57: the interdiff touches neither the test nor the cards it reads.

`uv run pytest <wt>/skills/chantier/scripts/cli/tests/test_cards_correction_rule.py -p no:cacheprovider -n0 -q`:

    15 passed in 1.74s

Same test in `<copy>`, with only `chief-of-staff.md`, `griller-skill.md` and `topics/retro.md` put back to `<base>`:

    14 failed, 1 passed in 1.04s

The 14 failures are all the phrase cases. The one pass is the check that the rule is absent from `## How you grill`.

## Evidence 4, the case table: PASS
carried from cbaea57: no card changed. Read on the lines quoted above.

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
Chief of Staff's brief, judged at 64ca686 (run because the CR changes its figure), `uv run pytest <wt>/skills/chantier/scripts/cli/tests/test_brief_bytes.py -p no:cacheprovider -n0 -q -s -k chief-of-staff`:

    brief-bytes role=chief-of-staff bytes=12585
    1 passed, 24 deselected

The other figures are carried from cbaea57: `roles.yaml` is not under `references/`, and the Griller's brief is untouched.

| Figure | Base size | Head size | Cap set | Room |
| --- | --- | --- | --- | --- |
| `REFERENCES_TOTAL` (`references/`, CRLF as LF) | 722,529 | 723,785 | 723,800 | 15 |
| `BRIEF_BYTES["chief-of-staff"]` | 12,038 | 12,585 | 12,600 | 15 |
| `BRIEF_BYTES["griller"]` | 8,404 | 9,052 | 9,100 | 48 |
| `TOPICS_TOTAL` (unchanged) | 382,639 | 382,700 | 382,900 | 200 |

Each raised cap is its measured size rounded up to the next 100.
