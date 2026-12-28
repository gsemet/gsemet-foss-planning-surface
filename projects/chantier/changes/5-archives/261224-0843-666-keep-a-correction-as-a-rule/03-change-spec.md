# Offer to keep a user's correction as a project rule

## Goal

When the user corrects an agent and the correction would hold next time, they should not have to
make it again. The session they talk to asks once whether to keep it. On a yes, it becomes one line
of the project's `AGENTS.md`, which every role reads.

Today nothing asks, and the retro's list of problems (`topics/retro.md`) does not name corrections,
so a remark made in a session can be lost.

This is a change to the cards: one or two sentences per card, no new command, no CLI change.

## Decisions

The CR was not grilled. The user asked the Chief of Staff to take the defaults, so D1 is the Chief
of Staff's decision, reviewed at the PR.

D1, from `02-answers.md`:

- Only the Chief of Staff and a Griller ask. No other role does.
- On a yes, the line goes to `AGENTS.md` on a branch and a PR or, during a batch, is filed as an
  inbox CR.
- The main checkout is never edited during a batch.
- A correction about chantier itself goes to the retro, not to the project's rules.
- The retro's list of problems names corrections.

From `intake/request.md`:

- The question follows only a real correction that would hold next time, never a typo, a wrong name
  or a single value.
- One question per correction, in the user's words. A yes writes one line; a no is not asked again.
- When the user asks outright to keep something, the agent keeps it without asking and says where
  in one line.

## What changes

Card paths are under `skills/chantier/references/`. The texts below fix the meaning; the Coder may
tighten the wording, within two sentences per card.

### 1. `chief-of-staff.md`

A new paragraph after the one that starts "A wait between CRs", before "Never:":

> A correction by the user that would hold next time (never a typo, a wrong name or a single
> value): ask once, in their words, whether to keep it as a project rule; a no is not asked again.
> On a yes, or with no question when they asked outright to keep it (say where in one line), it is
> one line of `AGENTS.md` on a branch and its PR or, with a batch open, an inbox CR
> (`$CHANTIER file`), the main checkout unedited; one about chantier itself goes to the retro
> instead (`$CHANTIER note <cr> "correction: <their words>"`).

### 2. `griller-skill.md`

The same rule, in the text above `## Start`, after the paragraph that starts "You file". Two
differences:

- A correction about chantier itself goes to the Chief of Staff in one line
  (`$CHANTIER host message-chief`), because a Griller records nothing on a batch's CR.
- A Griller in a worktree commits nothing and opens no PR (its "Never" list, unchanged), so it
  sends the line to the Chief of Staff as it sends its other files (`help griller-worktree`).

The rule must not go under `## How you grill`: the board's Griller (`griller.md`) reads that section
by its path, and it can neither run `file` nor use git.

### 3. `topics/retro.md`

The bullet that starts "A problem is an ask, a block, a refusal" also names a correction by the
user, except one they declined to keep. The tags do not change: `project` or `chantier`, by where
the cause or the fix is. The retro critic still judges the point, and drops one that an open inbox
item already covers.

### 4. `docs/use-cases.md`

One or two sentences for the user, after the paragraph that says the Chief of Staff offers to write
an answer in `AGENTS.md`: a correction that would serve again is offered once as a project rule, and
on a yes it arrives as a PR or, during a batch, as an inbox item.

### 5. Tests, under `skills/chantier/scripts/cli/tests/`

- One parametrized test, in the form of `test_cards_free_slots.py`, reads the shipped cards and
  checks the key phrases in the three files of parts 1 to 3. It also checks that the rule is absent
  from `griller-skill.md`'s `## How you grill`.
- `test_help_topics.py` caps the cards' size with `TOPICS_TOTAL` and `REFERENCES_TOTAL`. Either
  remove as much text elsewhere, or raise the figure that is exceeded, measured at this CR's own
  head, with a comment line naming the CR as the earlier ones do.

## Limits that stay

- The user's yes covers writing the line and opening its PR, not merging it.
- The project's own rules still rank above the cards, including any on branches, commits and gates.
- Everything a Griller may not do today stays forbidden, an isolated Griller's limits included
  (`help griller-offline`).

## Out of scope

- A new command, option, file or event, and any change to `retro draft`: it drafts from
  `events.jsonl` and will not detect a correction.
- The question in any other role: the Foreman, Drivers, workers, the board's Griller and the issue
  Griller.
- Grouping several corrections for the pause.
- Going back over past sessions for corrections.
- A quiz case or an eval run for this rule.

## Evidence

1. The new test passes on the shipped cards at the head, and fails with the card changes removed.
2. `$CHANTIER brief chief-of-staff` and `$CHANTIER brief griller` produce brief files that hold the
   rule, and `$CHANTIER help retro` prints the new problem list. Quote the lines.
3. The diff adds no command and touches nothing under `skills/chantier/scripts/cli/src/`.
4. Read against the cards, each case has one clear outcome:

   | Case | Outcome |
   | --- | --- |
   | Lasting correction, no batch open, yes | One line of `AGENTS.md`, on a branch and its PR |
   | Lasting correction, batch open, yes | Inbox CR; main checkout unedited |
   | Lasting correction, no | Nothing written, not asked again, not in the retro |
   | Typo, wrong name or single value | No question |
   | "Keep this as a rule" | Kept with no question; one line says where |
   | Correction about chantier itself, on a batch's CR | Noted for the retro; `AGENTS.md` unchanged |

5. The project's gates pass. The cards change, so the long gate applies: `just scenario`, by the
   PR's ubuntu job, and the local Windows run as `AGENTS.md` assigns it in a stack.

The tests prove that the cards say the rule. They do not prove that a live session asks at the right
moment; the PR says so.

## Questions for the Chief of Staff

Each has the reading this specification uses, so work can start on it.

1. **How does a correction about chantier reach the retro?** D1 names the destination, not the
   means. Used here: a `note` on the CR it came up on, because the retro's author already reads the
   CRs' notes. The Chief of Staff writes it; a Griller sends the line to the Chief of Staff.
2. **What if no CR carries that correction, or no batch is open?** There is then no note to write,
   and perhaps no retro to come. D1 does not cover it and the card text above does not either.
   Recommended: the existing chantier route at once (`help retro-route-chantier`: a draft issue,
   posted only on the user's yes), or an inbox item when the project is chantier itself.
3. **Is the user asked before a chantier correction is noted?** Used here: no, because the retro
   offers each kept point to the user anyway.
4. **Does "during a batch" include a paused one?** Used here: yes, any open batch, running or
   paused, as `help where-cr-goes` uses the word.
