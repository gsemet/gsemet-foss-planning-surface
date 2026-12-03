## Summary

A hand-back is the command (`handback <cr> ready`) by which the CR Driver, the agent that delivers one change request, declares its pull request ready. The Driver's instructions require two texts in it in some cases, but the CLI never looked: an incomplete hand-back was accepted, and the corrected one was then refused as already handed back. The CLI now refuses the incomplete one at the first try, names what is missing, and records nothing.

This branch sits on top of #556, which sits on #554, which sits on #553. Until they are merged, the diff against `main` also shows their commits; only the last commit is this change.

## Deliverables

What `handback ready` does with a pull request left a draft on another branch, whose description lists one known gap, when the text is only the link:

| | Before | After |
| --- | --- | --- |
| Exit | 0, accepted | 2, one `refused:` line per missing part |
| Record | a `handback` event, status `ready` | nothing written, status `working`, lease live |
| Corrected hand-back | refused (already handed back) | accepted with the same lease |

```mermaid
flowchart LR
  H["handback ready (driver.py)"] --> R["handback_refusals (driver_checks.py)"]
  R --> T["text_missing (handback_text.py, new)"]
  T --> D["draft on another base: needs 'draft on #lt;base#gt;: waits for #lt;what#gt;'"]
  T --> G["Known gaps lists one: needs 'gaps: ...'"]
```

Choices: the check is presence only; it reads the local record and `work/pr-body.md`, with no new call to the forge; both causes are listed together with the other reasons a hand-back is already refused for.

## Blast radius

It changes the one check every ready hand-back goes through: a hand-back accepted before can now be refused, until the named text is added. A revert is a plain `git revert` of code, instructions and test scenario together.

Grade: 2

## Autonomous decisions

- Refuse before anything is recorded, and add no way to redo an accepted hand-back: the smallest change that fixes the defect.
- Check only what the instructions already require of a hand-back: no new requirement.
- Presence only, no comparison of the texts with the description or the record: the cautious default.
- No draft check when the base or the draft state of the pull request is not recorded: nothing to judge from.
- Only list items under Known gaps count: the template asks for one bullet per gap.
- An empty list item is not a gap: it names nothing.
- A separator line (`* * *`, `- - -`) under Known gaps is not a gap: it is not a list item.
- The refusal lines follow the specification's examples, with the recorded pull request link filled in: the reader can copy the part to add.
- A release is not asked for a `gaps:` text: no instruction asks one of it.
- A description that is not valid UTF-8 is still read, with replacement characters: a hand-back never ends in a traceback for it.
- The Known gaps section also ends at a line that starts with `<details` or `</details>`: a one-line fold would otherwise count its bullets as gaps.

## Known gaps

- The next-step line still prints the hand-back command without these texts. A CR Driver that follows it is refused once; the refusal then names what to add. The last step of the closing instructions names the known gaps but not the draft text, with the same effect.
- Presence only. A text cut at `;` by an unquoted shell call is accepted when what is left is not empty.
- A gap written as prose under Known gaps is not seen. The template asks for one bullet per gap.
- No run with real agents has yet shown one reading the new refusals. An evaluation run would close this.
- The long test scenario was not run in full on Windows for this change. The pipeline runs it on Linux.

<details>
<summary>Details</summary>

## Changes

- `commands/handback_text.py` (new): reads the Known gaps section of `work/pr-body.md` and builds the zero to two refusal lines.
- `commands/driver_checks.py` and `commands/driver.py`: `handback_refusals` receives the hand-back text and adds these causes to the others.
- The hand-back instructions (`topics/cr-handback.md`, `topics/handback-refused.md`): the two causes and their remedy, and to quote the text in the shell.
- `evals/SCORECARD.md`: the two causes added to the rail that covers this refusal.
- `scenario/run_scenario.py`: four hand-backs of drafts on another branch now carry the draft text; no check is loosened.
- Tests: new `tests/test_handback_text.py`; two older test files follow the new signature.

## Human decisions

- The defect found by an evaluation run is to be fixed, with no further questions: the open points were decided with the cautious default, listed under Autonomous decisions.

## Impacts

A ready hand-back that lacks a required text is refused with the part to add. A complete hand-back, its printed lines and its events are unchanged. No visual change.

## Test plan

- [x] New or changed tests: the refused inputs are accepted by the previous code and refused here, at `28c98f5` (carried from `3964965`)
- [x] Local gates at `28c98f5` (carried from `3964965`): `just check` (3631 passed, 39 skipped) and `just eval-dry-run` (34 of 34 cases) pass
- [x] Evidence: before at `0abd626`, after at `28c98f5` (carried from `3964965`): the real command on a draft with one known gap, accepted before, refused with both lines after, then accepted with the complete text
- [x] Review: approved at `28c98f5` (carried from `3964965`)
- [x] Verified at `28c98f5`
- [x] CI green at `28c98f5`

🤖 Generated with [Claude Code](https://claude.com/claude-code)

## Internal references

CR-564 incomplete-draft-handback

</details>
