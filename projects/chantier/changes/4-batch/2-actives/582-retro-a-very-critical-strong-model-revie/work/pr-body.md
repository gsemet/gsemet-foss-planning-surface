## Summary

After a retro, or any list of changes chantier proposes on its own, a read-only agent called the retro critic judges each point. Its bar was low: in one batch it kept 14 points of 21, and a closer reading of the events and the code later supported none of the 8 recommended ones. The backlog kept growing, and so did the rule text agents must read.

## Deliverables

| | Before | After |
| --- | --- | --- |
| Default verdict | none stated | drop; keeping nothing is a good result |
| A point is kept when | the problem is real and measured and the fix changes an outcome | it is a real defect whose fix is worth more than an agent losing a round now and then |
| What the critic reads | only what a question needs | the sources: cited evidence, `events.jsonl`, work notes, code and cards at the head, `git log`, open and earlier items |
| Cost of the fix | not weighed | its size is checked; added card text or CLI surface counts against it |
| What the user is offered | the kept points | the kept points, with no recommendation, ranking or preference from the session that offers them |

The retro critic's instruction card states the bar once, as a goal with limits rather than a step list, and neither changed file grows:

| File (LF bytes) | `132e222b` | head |
| --- | ---: | ---: |
| `skills/chantier/references/retro-critic.md` | 1597 | 1590 |
| `skills/chantier/references/topics/retro-route.md` | 2354 | 2350 |

## Blast radius

Grade: 1. Two Markdown instruction files; no code, configuration or model changes. A plain `git revert` restores the previous behaviour.

## Autonomous decisions

- Room for the new text was made by removing words said elsewhere or not needed to judge (when the critic is started, what its brief holds, that it takes no work slot) and by shortening sentences, so that no file grows.
- A point already covered by another point is still checked for, and the open issues searched for a point about chantier are those of the repository the plugin's manifest names.
- An issue search by the critic is read-only and its words carry no project name, private path or code.

## Known gaps

- In the card's list of places where a point may already be reported, the commas let "for a point about chantier" be read as also covering earlier batch records, when it is meant for the open issues only.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/references/retro-critic.md`: the three per-point questions and the "read only what a question needs" limit are replaced by one bar: default drop, the keep rule, four checks against the sources, the cost of the fix, and no support from evidence the critic cannot read. The reply format and the list of things it never does keep their meaning.
- `skills/chantier/references/topics/retro-route.md`: one sentence covers both a retro and any other list: offer only kept points, with no recommendation, ranking or preference.

## Human decisions

- The review defaults to dropping a point, and checks each point against the sources rather than its wording.
- Only the points the review kept are offered.
- No instruction file grows.
- No model default or configuration changes here.

## Impacts

Users are offered fewer points after a retro, often none, and no recommendation over the ones kept. The critic reads more before it answers. No visual change.

## Test plan

- [x] New or changed tests: No behaviour change in code
- [x] Local gates, before the restack: `just check` passed (3829 passed, 39 skipped); the local long gate passed and is carried to `4d16ebe` (clean rebase, same patch)
- [x] Evidence: before at `132e222`, after at `4d16ebe`: byte counts above; the printed brief and help topic were checked before the restack
- [x] Review: approved before the restack, carried to `4d16ebe`
- [x] Verified before the restack, carried to `4d16ebe`
- [x] CI green at `4d16ebe`: `just check` (Linux, macOS, Windows), `just scenario` and `just eval-dry-run` (Linux)

## Internal references

CR-582 retro-bar

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>
