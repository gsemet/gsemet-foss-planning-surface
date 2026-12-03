# `handback ready` refuses a hand-back with a required text missing

## Goal

A ready hand-back that lacks a text the cards require is refused at the first try, before anything is recorded, and the refusal names each missing part. The Driver then sends the complete text with the same lease.

Source: finding 6 of eval run 7 (real-foreman, T3 Code, Windows, 2026-12-03; report `evals/results/real-foreman-2026-12-03-run7.md`, PR #552). Run 7 ran a cached `uvx` build of `55ae4bba`, not `36f7d4b` as `intake/request.md` says; only the cards were read at `36f7d4b`. Every CLI and card behaviour this specification relies on was checked in the current code (`main` at `0abd6260`).

What run 7's record shows: CR-104's PR stayed a draft on CR-103's branch, and its body listed one known gap under `## Known gaps`. By the report, its Driver's hand-back was accepted with neither `draft on <base>: waits for ...` nor `gaps: ...`, the redo was refused, and the gap was added later by a `note`. Today `handback_refusals` reads neither the hand-back text nor the body, and a second `handback` on a ready CR is refused until the steering session takes it back.

## Decisions (from `02-answers.md`)

- Owner order (2026-12-03): « Ok corrige », after the verdict of eval run 7. With the standing « Stop les questions », open points are decided with the cautious default.
- Scope: finding 6 of run 7.
- Refuse at the first try, before anything is recorded, with the missing parts named. No redo path for an accepted hand-back is added.
- Only what the cards already require of a hand-back is checked. No new requirement.
- The check is presence only: the texts are not compared with the body or the record. The `next:` line is unchanged. When `ship` could not read the base or the draft state, there is no draft check.
- Only list items under Known gaps count. A gap written as prose is not checked, since the template asks for one bullet per gap.
- The draft check reads the record's current `pr_draft` (written by `ship` and by `stack --draft` / `--out-of-draft`) with its `pr_base` as read by the last `ship`.
- Destination: running batch batch-33. Spec critic: yes (a CLI refusal).

## What changes

### CLI: two new causes of refusal

Where: `skills/chantier/scripts/cli/src/chantier/commands/`: `handback_refusals` in `driver_checks.py`, which receives the hand-back text from `_handback_locked` in `driver.py`. The text checks and the reading of the body may live in a small module of their own.

They apply to every `handback <cr> ready` that reaches `handback_refusals`: a change or fix CR, a prepared release (a release with its PR recorded), and a `blocked` CR whose recorded Driver hands back `ready` directly. They do not apply to `blocked` hand-backs, or to the `ready <release link or tag>` of a release that publishes (no PR left to merge).

The CLI checks that each required part is there. It does not check its wording beyond the fixed words below.

**1. The draft text** (rule: `references/topics/cr-handback.md`, "On another base it stays a draft"; `references/topics/retake.md`; `references/topics/release-ship.md`).

- When: the record's current `pr_draft` is true, and its `pr_base`, as the last `ship` read it, is recorded and is not the project's configured default branch.
- Required in the text: `draft on <base>: waits for <what>`, with a non-empty `<base>` and a non-empty `<what>` (a `;` or `gaps:` right after `waits for` leaves it empty).
- No check when `pr_draft` is false (the PR left draft, by `ship` or `stack --out-of-draft`), when the draft is on the default branch (a release held for its grant there included), or when the base or the draft state is not recorded (`ship` could not read them).

**2. The gaps text** (rule: `references/topics/cr-handback.md`, "When the body's Known gaps is not "None""; `references/topics/closing.md` step 4).

- When: the CR is not a release, and the `## Known gaps` section of `<work folder>/pr-body.md` holds a gap.
- The section runs from the `## Known gaps` heading (case ignored) to the next `## ` heading, `<details>` or `</details>` line, or the end of the file. HTML comments are ignored.
- A gap is a list item (`-`, `*`, `+`, or a number and a dot) whose text is not `None` or `None.`.
- Required in the text: `gaps: ` followed by non-empty text, readable by the same pattern `status` uses for the `handed back:` line (`GAPS` in `status/ready_line.py`).
- No check when there is no `pr-body.md`, no `## Known gaps` heading (a project's own PR template), or no list item in the section (`None`, prose, or the untouched template comment).
- A `gaps:` text sent when the body has none is not refused.

**The refusal.**

- Exit 2, one `refused:` line per cause, joined with the other causes `handback_refusals` already lists (dirty tree, not pushed, long gate, verdict). The head-mismatch refusal stays alone, as today.
- The draft line names the PR, its base and the part to send, for example: `refused: <pr> is a draft on <base>: the hand-back text names it: handback <cr> ready <link> draft on <base>: waits for <what>`.
- The gaps line names the file and the part to send, for example: `refused: work/pr-body.md's Known gaps is not "None": the hand-back text ends with gaps: <gap>; <gap> (each bullet's first sentence, in order)`.
- With both missing, both lines are printed at the first try.
- Nothing is written: no `handback` event, the CR keeps its status, the lease stays live, and the same command with the complete text is accepted.
- `--no-gate` and a long-gate waiver change nothing in these two checks.

An accepted hand-back, its printed lines and its events are unchanged.

### Cards

- `skills/chantier/references/topics/cr-handback.md`, first bullet: add the two causes (the draft text, the gaps text) to the list of refusals, and say that for these two alone the Driver completes the text and hands back again, with no new `ship`, gate or `verifier`.
- `skills/chantier/references/topics/handback-refused.md`: one bullet for these two refusals with the same remedy, so that they do not fall under "Any other refusal is passed as printed".
- No change to what a hand-back must contain.

### Rails list

- `evals/SCORECARD.md`, rail C7: add the two causes to the text of the rail.

### Existing checks the refusal now catches

In `scenario/run_scenario.py`, two releases hand back a PR that is a draft on another CR's branch without the draft text. Both take the release card's form, `<pr> draft on <branch>: waits for the merge`:

- the hand-back checked by "9. a prepared release whose PR is a draft is handed back `PR in draft`..." (text today: `<pr> waits for the merge`);
- the hand-back checked by "15. its PR waits as a draft, held for its grant" (text today: `<pr> draft: held for its grant`).

Any other scenario case or test that hands back a draft on another base, or a body with a gap, without the text, takes the card's form. The existing in-process calls of `handback_refusals` (`test_next_advice.py`, `test_gate_waiver_handback.py`) follow its new signature. No check is loosened.

## Out of scope

- A redo, amend or correction of an accepted hand-back. The `take --note` route is unchanged.
- Checking that the gaps match the body's bullets (count, order, first sentences), that `<base>` is the recorded branch, or that `<what>` names the right CR.
- A gap written as prose under Known gaps.
- Reading the posted body, the base or the draft state from the forge at hand-back: the local `pr-body.md` and the record are read, and no forge call is added.
- A gaps text on a release's hand-back: no card asks for it.
- The `next:` line of the hand-back step (`core/driver_steps.py`), `status`, `judge` and the `handed back:` line.
- The other findings of run 7.

## Evidence

- A parametrized in-process test in `skills/chantier/scripts/cli/tests/`, at least these cases:
  - draft on another base, no draft text: refused;
  - draft text with an empty `<what>`: refused;
  - body with a gap, no `gaps:`: refused;
  - run 7's CR-104 shape (both): both lines at the first try;
  - complete text (`<link> draft on <base>: waits for <what>; gaps: <gap>`): accepted;
  - `pr_draft` false, a draft on the default branch, `pr_base` or `pr_draft` not recorded: no draft refusal;
  - `None`, comment only, prose only, no heading, no file: no gaps refusal;
  - a prepared release: the draft check applies, the gaps check does not;
  - a configured default branch other than `main`: a draft on it needs no draft text, a draft on `main` does.
- On one refused case through the real command: exit 2, no `handback` event, the CR still `working`, then the complete text accepted with the same lease.
- A test that reads the shipped `skills/chantier/references/pr-template.md` at the head under test: its fenced template, untouched, holds no gap, and with one bullet added under `## Known gaps` it holds one. This keeps the heading the CLI looks for in step with the template.
- The new refusal cases fail on the previous code.
- `just check`; `just eval-dry-run` (the change is under the CLI's `src/`); the long gate `scenario`.
- No host matrix: the refusal is the same on every host.
