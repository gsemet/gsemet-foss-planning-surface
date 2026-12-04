# CR-576 verification

Head: 302a67621c64127c0e8907a08921bbe561ec8d59

Base of the PR: 1e2d4754a48c7ada6cb367a097e2d589ed9dfd43. PR https://github.com/gsemet/chantier/pull/573.
Move judged: 71600ca..302a676, one added commit, no rebase (`git log --oneline`; `git status --short` empty).
The earlier judgment is kept whole in `verifier/verify-71600ca.md`.

## 1. The `Team:`/`team:` lines print each worker's effort, per host cell (302a676): PASS

Command: `python work/verifier/team_probe.py <worktree> <71600ca copy> <scratch> work/verifier/evidence/team-lines-302a676.txt`.
It opens one batch per cell in a throwaway git repository by the real CLI (`file`, `open`, `foreman set`,
`take`, `brief cr-driver CR-101 --lease 1`, `handoff`). "Team:" is read from the brief file.

| cell | `take` and `handoff` `team:` | brief `Team:` |
| --- | --- | --- |
| claude, no team | none | `the plugin's agents, effort=medium` |
| claude, coder skills | `coder effort=medium skills=jira [repository]` | the same, then `; other workers effort=medium` |
| t3code, no team | none | `the plugin's agents, effort=high` |
| t3code, coder skills | `coder effort=high skills=jira [repository]` | the same, then `; other workers effort=high` |
| copilot, no team | none | `the plugin's agents` |
| copilot, coder skills | `coder skills=jira [repository]` | `coder skills=jira [repository]` |

With no configured team, `take` and `handoff` print no `team:` line: the default is on the brief's `Team:` line only.

- A role's own effort is kept (claude and t3code; coder `low`, verifier `xhigh`, inspector `default`):
  `Team: coder effort=low [repository]; verifier effort=xhigh [repository]; other workers effort=medium`
  (t3code: `... other workers effort=high`). The reset inspector falls under "other workers".
- Stack driver, t3code, no team: `brief stack-driver stack` holds `Team: the plugin's agents, effort=high`.
- A record with `effort` removed from `batch.json` by hand (stands for a batch opened before the key), t3code:
  `Team: the plugin's agents`; with a team, `team: coder skills=jira [repository]`. No effort.
- Before (71600ca copy, `git archive`), t3code: `Team: the plugin's agents`; `team: coder skills=jira [repository]`.

Targeted tests, from the worktree: `uv run --locked python -m pytest -q -p no:cacheprovider` on
`test_driver_prompt.py test_host_rows.py test_playbook_config.py test_playbook_escalation.py test_playbook_layers.py`
-> `117 passed in 38.76s`.

## 2. The `worker-effort` scorecard target (302a676): PASS

Command: `uv run --locked python work/verifier/target_probe.py <worktree> <run 9 JSON from 4cd1c8af> evals/results/cost-real-foreman-2026-12-03-run8.json`
-> `verifier/evidence/worker-effort-target-302a676.txt`:

```
run9.json t3code worker-effort missed verifier high 2, medium 14, inspector high 4, medium 7, coder high 2, medium 4, conflict-resolver medium 3
cost-real-foreman-2026-12-03-run8.json t3code worker-effort met coder high 6, inspector high 13, verifier high 17, conflict-resolver high 6
planted claude medium met / claude high missed / t3code high met / t3code medium missed / copilot unknown
```

It reads real results rightly (run 9 missed, run 8 all `high` met). `eval-dry-run` not run again: the gate log
`work/gates/dry-302a676.log` has `ok cost-scorecard: ...` and `dry run: 35 of 35 cases as expected`.

## 3. The three pr-template links (302a676): PASS

- `git grep -nE "\[pr-template[^]]*\]\(" -- skills` -> three lines, each `[pr-template.md](...)`:
  `chief-of-staff.md:49`, `topics/inspector-audit.md:3`, `topics/verifier-description.md:10`.
- `git grep -nE "\[pr-template\]\(" -- .` -> no match (exit 1). `ls skills/chantier/references/pr-template.md` exists.
- `chantier help pr-template` -> still `error: no topic pr-template (did you mean pr-images?)`: no topic was made.
  Whether the new text stops the requests is UNVERIFIED (listed in Known gaps).

## 4. The posted description (302a676): PASS

`gh pr view 573` -> `OPEN`, not draft, `headRefOid` 302a676..., `baseRefOid` 1e2d475.... `diff` of `work/pr-body.md` and the
posted body: one extra trailing line only. Rendering judged from the source only; the page was not viewed. No `STALE` mark.

- Run 9 figures: report at 4cd1c8af (`evals/results/real-foreman-2026-12-04-run9.md`, lines 100-128): four of six CR
  Drivers never read the row and passed nothing, 28 workers at `medium`; its effort table totals 36 workers
  (28 medium, 8 high); finding 4 is `help pr-template` refused six times.
- "Printed ... the host's default included", the two `Team:` examples, "A role with its own effort keeps it; Copilot,
  and a batch opened before the key, print none": claim 1.
- The target "fails no run": the dry run's cost-scorecard case wants exit 0 with `missed` lines, and passed.
- Three links: claim 3.
- Test plan counts: `work/gates/check-302a676.log` -> `3803 passed, 39 skipped in 188.10s`; dry log 35 of 35.
- Review box: `chantier log CR-576` -> `r5 inspector approved at 71600ca`, `r5 committed as 302a676`.
- Evidence box "the `playbook` command is untouched since": the move's `playbook/lines.py` change touches `team_lines`
  only (called by `brief`, `driver`, `facts`), not what `playbook` prints.
- "Long scenario not run on Windows at 302a676 (passed at 71600ca)": `work/gates/20261204-022644.log` ->
  `head 71600ca...`, `result: pass at 71600ca...`. Ubuntu scenario at 302a676: `gh pr checks 573` -> `pass`.
- "Tests of the final code ran in 174 s": `work/coder/r5.md:26`. The later gate run at the head took 188.10 s; the
  bullet says the budget is not established, so this is noted, not failed.
- The two verification and CI boxes are unticked.

## 5. Carried claims

Carried from 71600ca: the added commit changes none of the key's parsing, layers, frozen record, host rows, shipped
defaults, Griller or agent files (`git diff --stat 71600ca 302a676` on those paths lists two test files only). Commands
and full outputs: `verifier/verify-71600ca.md` and `verifier/evidence/probes.txt`.

- carried from 71600ca: with nothing configured, `chantier playbook` adds `effort=medium` on the four Driver lines
  only (claude, t3code), none on copilot; base 1e2d475 prints none.
- carried from 71600ca: set, reset (`default`, `~`, `null`) work; `effort "huge" is not one of low, medium, high,
  xhigh, max` (exit 2); Copilot refuses the key (exit 2, row `effort-at-start`).
- carried from 71600ca: `playbook --batch` keeps the effort the batch opened with.
- carried from 71600ca: `chantier host effort-at-start` rows; board save and Griller `--effort` tests (24 passed).
- carried from 71600ca: the description's `yaml` example is accepted (`playbook` exit 0).
- carried from 71600ca: `evidence/effort-inheritance.md` Claude transcript lines hold the efforts. The T3 Code
  capability readings were not re-read: UNVERIFIED.

## Not checked, UNVERIFIED

- UNVERIFIED: that a Driver now passes the printed effort to every worker (no eval run since the change).
- UNVERIFIED: the five values against each host; that the new link text stops the `help pr-template` requests.
- Not run: the long gate (as asked), `just check`, `just eval-dry-run` (logs cited), the QA and release Drivers' briefs.
- `gh pr checks 573` when last read: `just check` ubuntu and macos, `just eval-dry-run`, `just scenario` pass;
  `just check (windows-latest)` pending: not judged.

The scratch repositories (`work/scratch/v2`) were removed. No background task was started.

## 6. Description pass on the posted body (302a676): FAIL

Only the description was judged. Sections 1 to 3 and 5 stand; no gate was run. This section replaces section 4's PASS.
Command: `gh pr view 573 -R gsemet/chantier --json body,headRefOid` -> head 302a676...; `diff` with `pr-body.md`: one blank line.

Holds:
- `gh pr checks 573 -R gsemet/chantier` -> `just check` (ubuntu, macos, windows), `just eval-dry-run`, `just scenario (ubuntu-latest)` all `pass`.
- `work/gates/check-302a676.log` -> `3803 passed, 39 skipped in 188.10s`; dry log 35 of 35; `20261204-022644.log` head 71600ca.
- Size budgets +100 bytes each: `git diff 1e2d475 302a676 -- .../test_brief_bytes.py` -> 7_800 to 7_900, 9_500 to 9_600.
- Review box: `chantier log CR-576` -> `r5 inspector approved at 71600ca`, `r5 committed as 302a676` (the round's committed SHA).
- Section order and the fold, from the source (page not viewed); no `STALE` mark; no image.

Fails:
- Human decisions (audit 8, and 7). `02-answers.md`: "The items below without the owner's words are cautious defaults
  taken for the owner"; effort-Q7 to Q9 "taken for the owner", Q10 "its questions taken for the owner". Only effort-Q1
  (settable, Drivers at `medium`) carries the owner's words. The body lists effort-Q2 to Q7, Q9 and Q10 as the user's
  decisions (bullets 2 to 7: only the four Drivers; per role and host, board out of scope; every host with a means,
  Copilot refused; escalation; no silent lowering of workers). They are decisions taken without the user: they belong
  under Autonomous decisions.
- Known gaps (audit 10; template: "a defect accepted rather than fixed, a cosmetic one included"). `chantier log CR-576`
  -> `minor left: test_driver_prompt.py:263 copilot handoff check is weaker than the brief check`. No bullet.
  (Line 263 with `effort=None` for copilot tests for the text ` effort=None`; `handed == printed` limits the effect.)
- Known gaps, same rule: `work/coder/r3.md` "Open points" leaves the reverted topics saying "agent and model" at a start
  (r4 and r5 keep it). At 302a676, `git grep -nE "agent and model" -- skills/chantier/references` -> `topics/demo.md:5`,
  `grill-critic-steps.md:4`, `grill-specify.md:3`, `retro-critic.md:3`, `retro-route.md:8`: a user-set effort for the
  demo explorer, spec writer, spec critic or retro critic is not named where they are started. No bullet.

## Verdict

NOT VERIFIED
