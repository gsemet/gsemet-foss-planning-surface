# The retro critic's brief carries the retro's points, numbered

## Goal

When the Foreman or the Chief of Staff starts the retro critic, the critic gets the points, numbered,
and judges them. Today it gets none, answers `kept 0, dropped 0`, and the retro is written as
`retro not checked`. With no point to judge, the CLI says so and no critic is started.

This fixes finding 5 of eval run 7 (`evals/results/real-foreman-2026-12-03-run7.md`, PR #552) and
nothing else.

## The cause, proved

Read on `main` at `0abd6260`.

- `brief retro-critic` has no way to receive a point and reads none. In
  `skills/chantier/roles.yaml` the role has `unit: none`. In `commands/brief.py`, `_facts` ends in its
  generic branch for it: the CLI line, `Repository:` and `batch:`. No code reads `retro.md` or any
  other list; `declare/brief.py` has no option for one, and a unit is refused
  (`retro-critic has no unit`).
- The cards ask for what the CLI cannot do. `references/retro-critic.md` says "Your brief numbers each
  point as its author wrote it". `references/topics/retro-critic.md` says "Its brief numbers the
  points as drafted" and "its prompt the output of `$CHANTIER brief retro-critic`, passed unchanged".
  The starter therefore has no allowed way to give the points.
- Since `b1961880` (2026-12-02, every agent gets its brief unchanged) the starter may no longer add
  them to the prompt. Before it, the topic had the starter write the prompt itself.
- Run 7, what the Foreman had written, from its transcript (all times Z, 2026-12-03):
  - 01:29:59 `retro draft --write`;
  - 01:30:04 the Foreman replaced `4-batch/retro.md` with a dated heading and two `- [chantier] …`
    items, each citing its evidence;
  - 01:30:07 `brief retro-critic --batch batch-01`: the brief held no point;
  - 01:30:12 first critic, with the printed prompt unchanged: `kept 0, dropped 0`;
  - 01:30:33 the Foreman put the two items between the draft markers and ran `brief` again: still no
    point;
  - 01:30:40 second critic: `kept 0, dropped 0`;
  - 01:30:52 `retro.md` became `retro not checked`; `retro-dropped.md` holds three points (the third
    is this defect).
  Neither the form nor the place of the points mattered: `brief` reads none.
- Current code does the same: batch-33's brief `none-retro-critic.md`, written on 2026-12-03 by the
  checkout's own CLI, holds the card, the floor, the facts and the host rows, and no point.
- Every host: yes. `brief.py` has no host branch for this role's facts; the host changes only the host
  rows and the prompt's first line. The `start-retro-critic` row of `hosts/claude-code.json`,
  `hosts/copilot.json` and `hosts/t3code.json` each takes the prompt from this same command. The
  failure was observed on T3 Code; for Claude Code and Copilot it follows from the code.

## What changes

### CLI: `brief retro-critic --points <file>`

`skills/chantier/scripts/cli/src/chantier/declare/brief.py` and `commands/brief.py`.

- A new option, `--points <file>`, for `retro-critic` only. One file. A relative path is looked for in
  the planning folder first, then in the working folder.
- The file's form, the one the retro already uses:
  - a point starts at a line beginning `- ` in the first column;
  - the indented lines after it belong to it (`evidence:`, `home:`, `count:` and the like);
  - blank lines, `#` headings and one-line `<!-- … -->` comments are skipped;
  - any other line, an indented line before the first point or right after a heading included, is
    refused, so that nothing is dropped in silence;
  - CRLF and a leading byte-order mark are accepted; the file is UTF-8.
- The brief gets a `=== points` section between `=== facts` and `=== host rows: <host>`. Points are
  numbered `1.`, `2.`, … in the file's order: the leading `- ` becomes the number, and every other
  character of the point, its further lines included, is kept as written.
- The facts of a retro critic's brief gain one line, `planning folder: <absolute path>`, so that a
  cited path (`4-batch/events.jsonl`, `5-archives/batches/…`) can be read, with an external planning
  surface too.
- The brief file's name and place, and the short prompt `brief` prints, do not change. The command
  still records nothing and renews no lease.
- Refusals, each with the precondition exit code, no brief file written and no prompt printed:
  - `brief: retro-critic: no point to judge (no --points <file>); start no critic: help retro-critic`
  - `brief: retro-critic: <path> holds no point to judge; start no critic: help retro-critic`
  - `brief: retro-critic: <path> line <n> is not a point: a point is a "- " item, its further lines
    indented` (one line when printed)
  - `brief: --points is for retro-critic only, not <role>`
  - a file that cannot be read, or is not UTF-8: `brief: cannot read <path>: <why>`
- The module's docstring and the option's help text say that the points file is read.

### Cards and host rows

- `references/topics/retro-critic.md`:
  - the starter writes the drafted points in `4-batch/retro-points.md`, not in `retro.md`, in the form
    above, each point as drafted with the evidence it cites by path, and "never your argument, ranking
    or preference" (kept word for word);
  - the prompt is the output of `$CHANTIER brief retro-critic --points <that file> --batch <batch>`,
    passed unchanged;
  - the points of a release CR's `work/retro.md` not yet through a critic are copied, as written, into
    the same file after the starter's; `work/retro.md` stays as the release Driver wrote it;
  - with no point: the retro's one untagged line, and no critic (as today).
- `references/topics/retro.md`: the section of `4-batch/retro.md` is written after the critic, with the
  kept points; the draft points go to the points file first (`help retro-critic`).
- `references/topics/retro-route.md`, the list proposed outside the retro: the points and their evidence
  go in a file of the same form, one of its own (not `4-batch/retro-points.md`, so the batch's draft is
  not overwritten); the prompt is `brief retro-critic --points <file>` (with `--batch <batch>` when one
  is open), passed unchanged. The brief holds a copy of the points, so the file need not outlive the
  call.
- `references/hosts/claude-code.json`, `copilot.json`, `t3code.json`, row `start-retro-critic`: the
  command gains `--points <file>`. The means of starting the agent and each row's mark do not change.
- `tests/test_card_homes.py` requires `brief … unchanged` with no period between the two words in the
  two starter topics: write the command with `<file>` or `<that file>` there, not a file name with a
  dot.
- `references/retro-critic.md` is not edited: its sentence about a numbered brief becomes true.

`close` already deletes every file of `4-batch/` but the state folders, so `retro-points.md` needs no
code there.

### Project rules

`AGENTS.md`, the `brief` paragraph: it also reads the points file `--points` names, for the Retro
critic.

### Tests and eval kit

- `tests/test_brief.py` (and `test_brief_bytes.py`, which uses its helpers): every call of
  `brief retro-critic` passes a points file.
- One parametrized test of the new behaviour: points numbered in order with their further lines, on
  each host; each refusal above, with no brief written.
- `test_brief_bytes.py`: the retro critic's figure (2,800) may rise only by the bytes the new lines
  add.
- `evals/kit/dry_run.py`, case `audit-cos-prompt`: its `brief retro-critic` call passes a points file.

## Decisions of the grill

- Q1, scope is finding 5; the cause is proved first, with what the Foreman had written and whether it
  is the same on every host: "The cause, proved".
- Q2, the brief carries the batch's retro points, numbered; with no point the CLI or the card says so
  and no critic is started: `--points`, the `=== points` section and the refusals (the CLI), and the
  topic's "no point, no critic" (the card).
- Q3, the critic's criteria and its verdict form do not change: `references/retro-critic.md` is
  untouched.
- Fact of 2026-12-03: run 7's CLI was a stale cached build, so the cause is proved in the current code
  (third and fifth items of "The cause, proved").

## Out of scope

- The critic's criteria, its reply form, its model and how it is started.
- Having the CLI pick the points out of `retro.md` or `events.jsonl` itself.
- `retro draft`, its `--write` and its output; `retro.md`'s and `retro-dropped.md`'s form.
- Run 7's other findings, and a new real eval.
- A points file on another machine than the one that runs the command (a profile): it is read where the
  command runs, as `--cards` is.
- Version and release notes.

## Evidence

- The new and updated tests pass; `just check` passes on Linux, macOS and Windows.
- `just eval-dry-run` passes in the worktree (the change is under the CLI's `src/` and the eval kit).
- The pipeline's `just scenario (ubuntu-latest)` job is green at the head; before the PR is called
  ready to merge, the local long gate as the project rules ask for the batch's mode.
- In the PR, from the head: `brief retro-critic --points <a two-point file>`, with the brief's
  `=== points` section as written, and the refusal printed with no `--points`.
- No `hooks/` or `types/` change, so no `just mod`.

## Questions for the Chief of Staff

Neither blocks; each is written above with the cautious default, and the answers do not settle it.

1. The points reach the brief through a file the starter names (`--points`, `4-batch/retro-points.md`
   for the batch's retro), not by the CLI reading `retro.md`, which holds earlier pauses' kept points
   too. Default taken: the named file.
2. `brief retro-critic` with no `--points` printed a role-only brief; it is now refused. Default taken:
   refused, so a critic cannot be started with nothing to judge.
