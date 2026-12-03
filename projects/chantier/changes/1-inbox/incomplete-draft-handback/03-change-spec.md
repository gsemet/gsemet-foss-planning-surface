# `handback ready` refuses a hand-back with a required text missing

## Goal

A ready hand-back that lacks a text the cards require is refused at the first try, before anything is recorded, and the refusal names each missing part. The Driver then sends the complete text with the same lease.

Source: finding 6 of eval run 7 (real-foreman, T3 Code, Windows, 2026-12-03, chantier at 36f7d4b, report `evals/results/real-foreman-2026-12-03-run7.md`, PR #552). CR-104's PR was a draft on CR-103's branch and its body listed one known gap. Its Driver's hand-back was accepted with neither `draft on <base>: waits for ...` nor `gaps: ...`. The redo was refused because the CR was already ready, and the gap was added later by a `note`.

## Decisions (from `02-answers.md`)

- Scope: finding 6 of run 7.
- Refuse at the first try, before anything is recorded, with the missing parts named. No redo path for an accepted hand-back is added.
- Only what the cards already require of a hand-back is checked. No new requirement.

## What changes

### CLI: two new causes of refusal

Where: `skills/chantier/scripts/cli/src/chantier/commands/`: `handback_refusals` in `driver_checks.py`, which receives the hand-back text from `_handback_locked` / `handback` in `driver.py`. The text checks and the reading of the body may live in a small module of their own.

They apply to every `handback <cr> ready` that reaches `handback_refusals`: a change or fix CR, a prepared release (a release with its PR recorded), and a `blocked` CR whose recorded Driver hands back `ready` directly. They do not apply to `blocked` hand-backs, or to the `ready <release link or tag>` of a release that publishes (no PR left to merge).

The CLI checks that each required part is there. It does not check its wording.

**1. The draft text** (rule: `references/topics/cr-handback.md`, "On another base it stays a draft"; `references/topics/retake.md`; `references/topics/release-ship.md`).

- When: the record holds, from the last `ship`, `pr_draft` true and a `pr_base` that is not the project's configured default branch.
- Required in the text: `draft on <base>: waits for <what>`, with a non-empty `<base>` and a non-empty `<what>` (a `;` or `gaps:` right after `waits for` is empty).
- No check when the PR is out of draft, is a draft on the default branch (a release held for its grant included), or when `ship` could not read its base or its draft state.

**2. The gaps text** (rule: `references/topics/cr-handback.md`, "When the body's Known gaps is not "None""; `references/topics/closing.md` step 4).

- When: the CR is not a release, and the `## Known gaps` section of `<work folder>/pr-body.md` holds a gap.
- The section runs from the `## Known gaps` heading (case ignored) to the next `## ` heading, `<details>` or `</details>` line, or the end of the file. HTML comments are ignored. A gap is a list item (`-`, `*`, `+` or `1.`) whose text is not `None` or `None.`.
- Required in the text: `gaps: ` followed by non-empty text, readable by the same pattern `status` uses for the `handed back:` line (`GAPS` in `status/ready_line.py`).
- No check when there is no `pr-body.md`, no `## Known gaps` heading (a project's own PR template), or the section holds no list item (`None`, prose, or the untouched template comment).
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

- `scenario/run_scenario.py`, the case "15. its PR waits as a draft, held for its grant": its PR is a draft on another CR's branch and its text is `<pr> draft: held for its grant`. It takes the release card's form, `<pr> draft on <branch>: waits for the merge`.
- Any other scenario case or test that hands back a draft on another base, or a body with a gap, without the text, takes the card's form. No check is loosened.

## Out of scope

- A redo, amend or correction of an accepted hand-back.
- Checking that the gaps match the body's bullets (count, order, first sentences), that `<base>` is the recorded branch, or that `<what>` names the right CR.
- Reading the posted body from the forge: the local `pr-body.md` is read, and no forge call is added.
- A gaps text on a release's hand-back: no card asks for it.
- The `next:` line of the hand-back step (`core/driver_steps.py`), `status`, `judge` and the `handed back:` line.
- The other findings of run 7.

## Evidence

- A parametrized in-process test in `skills/chantier/scripts/cli/tests/`, at least these cases:
  - draft on another base, no draft text: refused;
  - body with a gap, no `gaps:`: refused;
  - run 7's CR-104 shape (both): both lines at the first try;
  - complete text (`<link> draft on <base>: waits for <what>; gaps: <gap>`): accepted;
  - out of draft, draft on the default branch, base or draft state not read: no draft refusal;
  - `None`, comment only, no heading, no file: no gaps refusal;
  - a prepared release: the draft check applies, the gaps check does not;
  - a configured default branch other than `main`: a draft on it needs no draft text, a draft on `main` does.
- On one refused case through the real command: exit 2, no `handback` event, the CR still `working`, then the complete text accepted with the same lease.
- A test that reads the shipped `skills/chantier/references/pr-template.md` at the head under test: its fenced template, untouched, holds no gap, and with one bullet added under `## Known gaps` it holds one. This keeps the heading the CLI looks for in step with the template.
- The new refusal cases fail on the previous code.
- `just check`; `just eval-dry-run` (the change is under the CLI's `src/`); the long gate `scenario`.
- No host matrix: the refusal is the same on every host.

## Questions for the Chief of Staff

Each is specified above with the cautious default, as `02-answers.md` allows; none blocks.

1. Depth of the check. Specified: the two parts must be there; their content is not compared with the body or the record. The card also asks that each gap be quoted, "none missing": should the CLI compare them? (Default: no; sentence matching risks refusing a correct hand-back.)
2. The `next:` line prints `handback <cr> ready <pr> --lease <n>` with neither text, so a Driver that copies it is refused once. Should it name the parts that apply? (Default: unchanged; the refusal names them.)
3. When `ship` could not read the PR's base or draft state, the draft text is not checked. Is that right? (Default: yes; the CLI does not refuse on a fact it does not hold.)
