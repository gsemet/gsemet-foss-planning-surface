## Summary

chantier ends a batch of changes with a retrospective, and a read-only "retro critic" agent judges its points before they are written. The critic's start brief, written by `chantier brief retro-critic`, never held any point: the command had no way to receive one, and the session starting the critic may not edit the brief or its prompt. In a real evaluation run the critic got nothing to judge and the retrospective was written as "retro not checked". The command now takes the points from a file and numbers them in the brief, and with no point it refuses, so no critic is started.

## Deliverables

The new interface:

```text
chantier brief retro-critic --points <file> [--batch <batch>]
```

```mermaid
flowchart LR
  S[session writes the points file] --> C["brief retro-critic --points"]
  C --> P["brief_points.py: read, check, number"]
  P --> B["brief: facts, === points, host rows"]
  P -->|no file or no point| R[refusal: start no critic]
  B --> A[retro critic judges the points]
```

| | Before | After |
|---|---|---|
| Points in the critic's brief | none | a `=== points` section, numbered `1.`, `2.`, … in the file's order |
| Where the session drafts them | no file: the instructions said to draft them without writing them | a points file (`4-batch/retro-points.md` for a batch's retrospective, written anew at each pause); `retro.md` gets the kept points afterwards |
| Called with nothing to judge | a brief with no point | refused, no brief written, no prompt printed |
| Reading a path a point cites | no planning folder named | the facts name the `planning folder:` |

From a two-point file, run with this code on a scratch project (`df020da`), the brief holds:

```text
=== points
1. [chantier] the retro critic was given no point: pass the points file to brief
  evidence: `4-batch/events.jsonl`
  home: skills/chantier/scripts/cli
  count: 2
2. [project] two colour tests fail with NO_COLOR set: unset it in the test
  evidence: `4-batch/STATUS.md`
  count: 1
```

With no `--points` (exit code 2, nothing printed on standard output, no brief written):

```text
error: brief: retro-critic: no point to judge (no --points <file>); start no critic: help retro-critic
```

The file's form is the one the retrospective already uses: a point is a `- ` line plus the indented lines after it; blank lines, `#` headings and one-line comments are skipped; any other line is refused, so nothing is dropped in silence. A bare `- ` line with no text is no point. CRLF and a byte-order mark are accepted.

## Blast radius

One command's behaviour for one role, and the texts that tell sessions how to call it; a plain `git revert` restores the previous behaviour. One edge: a running session that still calls `brief retro-critic` with no `--points` is refused once this code is live.

Grade: 1

## Autonomous decisions

- The scope is this one defect: the cause is proved first, and whether it is the same on every host (it is, by the code: no host branch gave the brief any point).
- The critic's brief carries the retrospective's points, numbered, and with no point to judge no critic is started; its criteria and the form of its verdict do not change.
- A bare `- ` line with no text is no point, so a file of such lines cannot start a critic with nothing to judge.
- The batch's points file is written anew at each pause, so an earlier pause's points are not judged again.
- The points reach the brief through a file the session names, rather than the command reading `retro.md`, which also holds the kept points of earlier pauses.
- `brief retro-critic` with no `--points` is refused rather than writing a brief with no point, so a critic cannot be started with nothing to judge.
- Parsing choices the specification left open: a heading is 1 to 6 `#` followed by a space or the end of the line; a heading ends the current point, a blank line or a comment does not; lines are split on line feeds only, so other characters stay as written.
- The reader is its own module (`brief_points.py`), and its tests their own file: the two existing files were at the project's 400-line limit.
- The planning-folder documentation gains the `retro-points.md` line.
- One T3 Code host row's wording is shortened to stay within its length limit; how the agent is started does not change.
- The evaluation kit's role quiz also boots the retro critic, so it now passes a staged points file.

## Known gaps

- No real retro critic has judged the numbered points yet. The brief it would read is proven; a real run was left to the next evaluation.
- `chantier retro draft` is unchanged: its output still offers to append the draft to `retro.md`, although the instructions now send drafted points to the points file first. Its output is outside this change.

<details>
<summary>Details</summary>

## Changes

- `brief` gains `--points <file>`, for the retro critic only. A relative path is looked for in the planning folder, then in the working folder.
- `commands/brief_points.py` (new): the refusals, the file's form, the numbering. `commands/brief.py` adds the `=== points` section between the facts and the host rows, and the `planning folder:` fact for this role.
- The retrospective's instruction pages and the three hosts' `start-retro-critic` rows say to write the points file and pass `--points`.
- `AGENTS.md` says `brief` also reads that file; the planning-folder documentation lists it.
- Tests and the evaluation kit pass a points file wherever they call `brief retro-critic`; one new parametrized test covers the behaviour and each refusal on each host.

## Human decisions

- The owner asked for this defect to be fixed after the failed evaluation run, with every open point decided by the cautious default and no further questions.

## Impacts

No visual change. A session starting the retro critic now writes its points to a file first and passes it; without one the command prints why and what to do. The brief file's name and place and the printed short prompt are unchanged. Through a remote profile, the file is read on the machine that runs the command.

## Test plan

- [x] New or changed tests (9 of them fail on the previous code, `0abd626`; all pass at `df020da`)
- [x] Local gates at `df020da` (Windows): `just check` (3593 passed, 39 skipped), `just eval-dry-run` (34 of 34 cases), `just scenario` (pass)
- [x] Evidence: before at `0abd626` (no `=== points` section and no option to give one), after at `df020da` (shown in Deliverables)
- [x] Review: approved at `df020da`
- [x] Verified at `df020da` (a real critic judging the points was not run)
- [x] CI green at `df020da` (`just check` on Linux, macOS and Windows; `just eval-dry-run` and `just scenario` on Linux)

## Internal references

CR-567 retro-critic-gets-numbered-points; finding 5 of `evals/results/real-foreman-2026-12-03-run7.md` (PR #552).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>
