# CR-564 investigation (worktree at 0abd6260, read only)

Verdict: the specification can be built as written. Where it differs from the code is listed under "Specification against the code"; nothing there needs the user.

Paths below are relative to the worktree. `src/` is `skills/chantier/scripts/cli/src/chantier/`.

## Files and entry points

- `src/commands/driver.py`, `_handback_locked` (line 263): holds the text as `note`. The only production caller of `handback_refusals` is line 306. The release that publishes returns before it; a `blocked` CR with its Driver recorded reaches it; a `blocked` hand-back does not. A refusal there saves nothing (no event, no lease change).
- `src/commands/driver_checks.py`, `handback_refusals` (line 277): head mismatch raises alone, the other causes are appended to `missing`.
- `src/status/ready_line.py:26`: `GAPS = r"\bgaps: (.*)$"` (DOTALL). Its group can be empty or blank: strip it before testing.
- `src/commands/crs.py:41` `work(repo, c)`; `src/commands/delivery.py` `_stale_body_shas` already reads `work/pr-body.md` with `core.files.read_text` (reads through a BOM).
- Writers of `pr_draft` / `pr_base`: `ship` (`delivery.py:264-273`, both set to None on a failed forge read), `stack --draft/--out-of-draft` (`delivery.py` `_record_drafts`, `pr_draft` only), `commands/came_back.py` (restores or unsets), `release_merged` (unsets). `forge-stack` writes neither.
- Default branch: `repo.config["default_branch"]`, the batch's recorded setting (`open` refuses without one); the same value `stack_words.py` compares `pr_base` to.
- Cards: `references/topics/cr-handback.md` (first bullet), `references/topics/handback-refused.md` (new bullet; the release Driver reads this one and not `cr-handback`). Both are help topics, not inlined in any brief, so `test_brief_bytes.py` figures do not move.
- `evals/SCORECARD.md` row C7 (line 43). `evals/kit/audit.py` C7 reads events only: no change. `docs/protective-rules.md` has its own unrelated "C7".

## Smallest change

1. New `src/commands/handback_text.py`: the Known-gaps reader and a function returning the 0 to 2 refusal lines. Importing `GAPS` from `status/ready_line.py` makes no import cycle (checked with `test_code_targets`' own graph).
2. `handback_refusals`: ruff has `max-args = 5` and it already takes 5, so pass `said = (note, no_gate, prepared)` as `_record_ready` does: `handback_refusals(repo, b, c, said)`; then `missing += ...` before the raise. It is 46 lines of the 50 allowed, complexity near the limit: keep the branches in the new module.
3. `driver.py`: build `said` before the call (file 383 of 400 lines, function 46 of 50).
4. The two cards and SCORECARD C7.
5. Scenario: four texts (below).
6. Tests: the new parametrized test; `test_gate_waiver_handback.py` (6 calls) and `test_next_advice.py` (1 call).

Parsing points:
- Check `c.pr_draft and c.pr_base` before reading `repo.config["default_branch"]`.
- Draft text: `\bdraft on \S+: waits for\s+(?!;|gaps:)\S` covers the spec's empty cases.
- End the section on a stripped line that starts with `<details` or `</details>`, not one equal to `<details>`: a one-line `<details><summary>` would otherwise let the audit's bullets count as gaps. (All 29 past bodies of the running batch have it on its own line.)

## Specification against the code

1. "Existing checks the refusal now catches" names two releases. Four hand-backs of `scenario/run_scenario.py` are newly refused; the two others are change CRs handed back through `w.ready` with a bare link. The spec's "any other scenario case" sentence covers them.

| Line | Case | CR | New text |
| --- | --- | --- | --- |
| 11207 | `ready_words` "3. a PR in draft..." | change `b` | `f"{w.cr(b)['pr']} draft on {w.cr(a)['branch']}: waits for {a}"` |
| 11351 | `ready_words` "11. a stack's PR the forge puts on a, not b" | change `c`, base `a` | `f"{w.cr(c)['pr']} draft on {w.cr(a)['branch']}: waits for {a}"` |
| 11390 | `ready_words` "9. a prepared release..." | release | `f"{pr} draft on {w.cr(top)['branch']}: waits for the merge"` |
| 10535 | `stack_two_releases` "15." | release | `f"{pr} draft on {w.cr(a)['branch']}: waits for the merge"` |

Their assertions still hold: case 15's "held for its grant" is also printed from the record (`it is held for its grant`), and the others read the state word and the draft clause, not the note.
No scenario hand-back is caught by the gaps check (every body's Known gaps is `None.`).

2. "In-process calls follow its new signature" is not enough alone: their `CrEntry` fixtures have no `path`, so reading the body through `work()` raises "has no recorded CR folder". Stub the body read in both files (or the new function). `test_next_advice.py`'s fake `repo` also has no `default_branch`.
3. "The project's configured default branch" is the batch's recorded setting, not a project file key. No change in behaviour.
4. The spec's `pr_draft` writers omit `came_back.py`. Harmless.

All other behaviour the specification relies on matches: the callers and release paths, the head-mismatch refusal alone, the refusal saving nothing, the card forms (`cr-handback`, `retake`, `release-ship`, `closing` step 4), `pr-template.md` (Known gaps holds only an HTML comment, then `<details>`), and `evals/kit/dry_run.py` (static read: PRs on main, not draft, body with no Known gaps heading).

## How the catches were found

- Scenario: all nine units run at 0abd6260 through `work/scratch/probe.py`, which logs the record's facts and the body at each `handback ... ready` (120 logged; rows in `work/scratch/probe/*.jsonl`). All units passed. `launcher_modes` was left out (it runs uv against the checkout and hands nothing back), so this is not the long gate.
- Tests: the test files that name `handback`, 578 passed, 1 skipped, with `work/scratch/pytest_probe.py`. Only `test_carry_restack.py` reaches `handback_refusals` through the command (2 cases, not draft, no body: not caught). The two direct callers are those of point 2.

## Risks

- `next:` line (`core/driver_steps.py:58`, out of scope) still prints `handback <cr> ready <pr>`: for a draft on another base or a body with gaps, that command is now refused once. `test_next_advice.py`'s "the handback step is one the handbacks checks accept" stays green only because its fixture has neither. In batch-33's record, 28 of 42 ready hand-backs are of a CR whose body (as it stands now) holds a gap; 2 of those 28 had no `gaps:` (CR-532, CR-560) and would have been refused.
- The text holds `;`. Unquoted in a shell it splits the command; with presence-only checks a text cut after the first gap is accepted (already so today). Printing the refusal's example text quoted would cost nothing.
- A forge retarget with no new `ship` leaves `pr_base` stale: the draft text then names the old base (as the specification decides).
- A bullet such as "None for the scenario: ..." is a gap by the rule (text is not exactly `None`/`None.`): intended, and it occurs (CR-562).
- Read the body with `errors="replace"`, or a body that is not UTF-8 turns a hand-back into a traceback.

## Questions for the user

None.

## Evidence plan

Kind: a CLI refusal and card text. Nothing visual; no host matrix.

- Before and after, one real command on a fixture of run 7's CR-104 shape (draft on another CR's branch, one known gap, text = link only): at 0abd6260 exit 0 and a `handback` event; at the head exit 2 with both `refused:` lines, no event, CR `working`; then the complete text accepted with the same lease. Keep the transcript in `evidence/`, with no home folder or user name in it.
- The parametrized test with the specification's cases, and the template test. To show "new refusal cases fail on the previous code", drive them through the command: a test calling the new signature or module would fail on old code with a TypeError or ImportError, which proves nothing. Run them against 0abd6260's `src` extracted into `work/scratch` and keep the failing summary.
- `just check`, `just eval-dry-run`, the long gate `scenario` at the pushed head (with the four texts above).
- Cannot be shown: a real host's Driver reading the refusal and resending (no eval run); Linux and macOS only through the pipeline.
