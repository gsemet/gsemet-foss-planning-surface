# CR-666, round 1: the cards' rule

Taken in the CR's worktree, on the uncommitted round 1 edits.

## The new test fails without the card changes

`test_cards_correction_rule.py`'s phrase cases, run on the three cards as they are on the base branch: `14 of 14 phrase cases fail`. On the edited cards they pass.

## Brief files (`brief chief-of-staff`, `brief griller`, in the byte test's temporary project)

`none-chief-of-staff.md`:

> A correction by the user that would hold next time (never a typo, a wrong name or a single value): ask once, in their words, whether to keep it as a project rule; a no is not asked again. On a yes, or with no question when they asked outright to keep it (say where in one line), it is one line of `AGENTS.md` on a branch and its PR or, with a batch open, an inbox CR (`$CHANTIER file`), the main checkout unedited; a correction about chantier itself is not asked and goes to the retro instead (`$CHANTIER note <cr> "correction: <their words>"`).

`none-griller.md`:

> A correction by the user that would hold next time (never a typo, a wrong name or a single value): ask once, in their words, whether to keep it as a project rule; a no is not asked again. On a yes, or with no question when they asked outright to keep it (say where in one line), it is one line of `AGENTS.md` on a branch and its PR or, with a batch open, an inbox CR (`$CHANTIER file`), the main checkout unedited (in a worktree, send the line to the Chief of Staff instead, as your other files: `help griller-worktree`); a correction about chantier itself is not asked and goes to the Chief of Staff in one line (`$CHANTIER host message-chief`).

## `help retro` (worktree CLI)

> - A problem is an ask, a block, a refusal, a correction by the user (except one they declined to keep), a restarted Driver, a red gate or CI, a round past the first, cache expiries or a cost far over the others, an infrastructure failure, or a command the host refused (read `status --notes`, `events.jsonl`, the CRs' `work/` notes and `cost --explain`).

## No command added

The diff touches nothing under `skills/chantier/scripts/cli/src/`: `docs/use-cases.md`, `chief-of-staff.md`, `griller-skill.md`, `topics/retro.md`, `test_help_topics.py`, `test_brief_bytes.py` and the new `test_cards_correction_rule.py`.

## The cases, read against the cards

| Case | What the card says |
| --- | --- |
| Lasting correction, no batch open, yes | one line of `AGENTS.md` on a branch and its PR |
| Lasting correction, batch open, yes | an inbox CR, the main checkout unedited |
| Lasting correction, no | not asked again; the retro's list excepts it |
| Typo, wrong name or single value | "never", no question |
| "Keep this as a rule" | no question; say where in one line |
| Correction about chantier itself | not asked; `note` for the retro (Griller: a line to the Chief of Staff) |

The test proves that the cards say the rule, not that a live session asks at the right moment.

## Sizes, measured at this head

- `references/`: 723,785 bytes, past 722,800: `REFERENCES_TOTAL` set to 723_800. `references/topics/`: 382,700, within 382_900.
- Chief of Staff's brief: 12,585 bytes, figure set to 12_600. Griller's brief: 9,052 bytes, figure set to 9_100.
