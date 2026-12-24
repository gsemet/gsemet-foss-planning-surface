# CR-671 verification (delta pass)
Result: VERIFIED (claims 1-6 hold; one minor deviation, disclosed in the PR, under "Deviations")
Head: 1e52a7c583e40235d19aed215d2706605ac79771
failed: none
UNVERIFIED (evidence not captured, carried): "4. Overdue reminder" with real CR worktrees on my own scratch project; shown with prepared records
CI at this head: all 6 checks pending at 08:17, none read as passed (see "Delta pass")
Owed, not run by me: the Windows long gate `gate CR-671 scenario`

## Delta pass, f214b49..1e52a7c (base eb06a9e)
- Head: `git rev-parse HEAD`, `origin/<branch>` and PR 718 `headRefOid` are all 1e52a7c583e40235d19aed215d2706605ac79771; `git status --short` empty; PR draft.
- Restack: `git range-diff 030746f8..fcb339c6 eb06a9e0..1e52a7c5` shows both commits identical (`=`). Against f214b49 the CR's first commit differs in surrounding context and raised test totals only.
- `ship` refusal move (judged 1e52a7c): `git show 1e52a7c5` moves `foreign_crs` and `refuse_foreign` to `commands/foreign_head.py` with the same bodies, renamed without the underscore; `_ancestor` is no longer imported by delivery.py. `grep` finds one caller, delivery.py, same condition and arguments. delivery.py 367 lines.
- `ship` refusal, direct call (judged 1e52a7c): `verifier/probe4.py checks` (probe2.py with the new import), on prepared records, exit 0. Its five refusal and three release-check outputs are identical to the f214b49 run once SHAs are masked (`diff` exit 0). Log: `verifier/probe-checks-1e52a7c.log`.
- Placed-study chain and `ship` way out, real flow (judged 1e52a7c): `uv run --no-sync python scenario/run_scenario.py --unit stack --verbose`, exit 0: `stack (github): 337/337 checks, 693.8 s` (budget 750; 594.6 s at f214b49, the move adds no work to the flow). Section 13o: `ship CR-105 <PR #48>` refused with the way out (carries CR-108), `stack --draft CR-105` exit 0, `stack #201 ... (PRs bottom to top: #51 #48 #49 #50)`, `4 PRs in order, stack complete`, CR-106 (the study) `ready to merge`. Log: `verifier/scenario-stack-1e52a7c.log`.
- `tests/test_code_targets.py` (judged 1e52a7c), run because the commit adds a module to what this check covers: `uv run --no-sync pytest .../tests/test_code_targets.py -q` -> `5 passed in 13.29s`.
- CI: `gh pr checks 718`: `just check` (ubuntu, windows 1/2, 2/2), `just scenario (ubuntu-latest)`, `just eval-dry-run` (ubuntu, windows) all pending. The pipeline's scenario job is the project's long gate: the Driver owes its pass.
- Claims 1, 2: carried from f214b49: the CR's commit is unchanged by the restack; the scenario above passes at this head.
- Claim 3: judged again above, holds.
- Claim 4: carried from f214b49: `git diff --stat 19ec4d0 eb06a9e0` touches no `stack_upkeep.py`, `stack_rows.py` or watcher file.
- Claims 5, 6: carried from f214b49: the move changes no scenario case, card or doc.
- `handoff CR-671`: no local long-gate pass; the Windows long gate is owed before this PR is called ready to merge if it is still the top of its stack.
- My background tasks (two scenario runs, the first stopped at once on a missing `psutil` under plain `python`) ended; probe scratch `scratch/p4` removed.

## Pass at f214b49 (kept as judged)

## How it was judged
All claims judged at f214b49a456f56e8740d206f9c9b21dca5b223d9 (`git rev-parse HEAD`; PR 718 `headRefOid` is the same; `git status --short` empty).

- **Scenario (real flow, my run):** `python scenario/run_scenario.py --unit stack --verbose` at head, exit 0: `stack (github): 337/337 checks, 594.6 s` (budget 750). Log: `verifier/scenario-stack.log`, section `13o`.
- **Probe (my scratch project, prepared records):** `verifier/probe2.py <part> <source> <scratch>`. The batch is opened and driven by the real CLI; the CR branches, PR records and `status`/`handback`/`ship` events are written by the script, not by `ship`/`handback`. It is not the whole real flow. Clock pinned by `verifier/pin.py`. Logs: `verifier/probe-{listing,overdue,checks}.log`; the same on an export of the base 19ec4d0: `verifier/probe-{listing,overdue}-before.log`.
- **Real CR worktrees on my own scratch project: not captured.** `verifier/probe.py` failed in the CR worktree because the path under `scratch:` is too long for Windows: `chantier gate CR-101 tests` and `ship` exit 4, `error: git rev-list --count ecf7229113f07b2d7aa15ebe85f0df254d04ae72..48583c5ec3e86a35e2d0645ea2b0f99ec5d4900e: fatal: failed to stat 'ecf7229113f07b2d7aa15ebe85f0df254d04ae72..48583c5ec3e86a35e2d0645ea2b0f99ec5d4900e': Filename too long` (`verifier/probe-chain.log`). No workaround tried. Claims 1-3 rest on the scenario's real flow instead.

## 1. A placed study with a PR stays in the chain (f214b49): holds
Scenario 13o:
```
$ chantier stack CR-108 CR-105 CR-106 CR-107 --lease 1   -> exit 0
stack order: CR-108 → CR-105 → CR-106 → CR-107
$ chantier stack
CR-105 ... base chantier/batch-24/cr-108-study-fix-below
CR-106 ... base chantier/batch-24/cr-105-study-base        (the study)
CR-107 ... base chantier/batch-24/cr-106-study-probe       (planned on the study's branch)
```
`push CR-106 --unit stack` pushed; `forge-stack create` printed `PRs bottom to top: #51 #48 #49 #50`; `forge-stack show` `4 PRs in order, stack complete`; all four read `ready to merge` (CR-106 is the study).
Probe: `stack CR-101 CR-102 CR-104` prints `CR-101 → CR-102 → CR-104`, the next `stack` puts CR-104 on `b/102`. On the base export the same command records CR-102 `stacked=True`, but `stack` reads `CR-101 → CR-104` with CR-104 on `b/101` (the reported fault).
A study below its dependency stays refused: `stack CR-102 CR-101 CR-104` -> exit 2 `error: CR-102 depends on CR-101: it cannot sit below it`, record unchanged.

Release checks, direct call of `check_release_branch` (probe `checks`): study placed with its head held by the top, `no refusal`; head not held, `CR-103: b/102 does not hold CR-101's head f1239f4: the stack driver stacks the CRs first`; study with a PR not placed, `CR-103: CR-101 is a study with a PR, merged apart from the stack: merge it first`.

## 2. A study with no PR takes no place; an unplaced one with a PR is listed (f214b49): holds
```
$ chantier stack CR-101 CR-103 CR-104 --lease 1   -> exit 0
stack order: CR-101 → CR-104
not in the chain: CR-103 (study with no PR)
record: CR-103 stacked=False
$ chantier stack        (and: chantier take stack --epoch 1)
not in the chain: CR-102 (study, PR https://github.com/acme/demo/pull/42 on b/101): name it in "stack <cr>…" to place it
```
Base export: `stack order: CR-101 → CR-103 → CR-104`, CR-103 `stacked=True`, and no `not in the chain:` line from `take stack`.
`stack CR-103` alone exits 0, prints an empty `stack order:` line, then `not in the chain: CR-103 (study with no PR)`, and changes no record (cosmetic).

## 3. The `ship` refusal gives the stack's way out (f214b49): holds
Scenario 13o, `ship CR-105 <PR #48>` -> exit 2: `... carries CR-108 (...): merging it would merge them too. They are below CR-105 in the stack: first put the PR back to draft on the forge, stack --draft CR-105, and ship again; then forge-stack rebuild (create when no stack stands) puts it on CR-108's branch (...)`. Following it (`stack --draft CR-105`, `ship`, `forge-stack create`) ends `4 PRs in order`.
Direct call of `_refuse_foreign` (probe `checks`): two foreign CRs below give the same way out, on the higher one's branch; a foreign CR above, a CR not stacked and a series batch each keep the former text (`rebase it onto main without their commits`).

## 4. Overdue reminder after a driver that did not place (f214b49): holds
Probe `overdue` (B=CR-101, C=CR-102, X=CR-103 held before the take):

| time | command or event | `status` and a fresh watcher read |
| --- | --- | --- |
| T0+29 | no take | nothing |
| T0+31 | no take (control) | `stack overdue: CR-101, CR-102` |
| T0+32/33 | `take stack`, `agents set stack -` | take event `crs: [CR-101, CR-102]` |
| T0+34, +64, +100 | | no `stack overdue`; `status`: `stack not formed: CR-101, CR-102 (...) left unplaced by the stack driver taken at 06:26; read its hand-back` |
| T0+120 | `order unhold CR-103` | |
| T0+149 | | nothing |
| T0+151 | | `stack overdue: CR-101, CR-102, CR-103` |
| second take, cleared; `ship` event of CR-102 | at +29 nothing, at +31 | `stack overdue` |
| third take, cleared; `handback ready` of CR-101 | at +29 nothing, at +31 | `stack overdue` |

`stack: take stack now:` stays in `status` after the take. Base export: at T0+64 and +100, after the same take and clearing, `stack overdue: CR-101, CR-102` is told again (the reported repeat).

## 5. The new scenario case fails unfixed and passes at head (f214b49): holds
Saved run `evidence/scenario-before.md` (not rerun, as the prompt allows): HEAD 19ec4d0, CLI unfixed, `331/337 checks passed`, six `- [ ]`: the `take stack` listing, the chain read by `stack`, `push --unit stack`, the `ship` way out, `forge-stack create` of four PRs, the study reading `ready to merge`. My run at head: those same six checks are `- [x]`, `337/337`. My base-export probes (claims 1, 2, 4) show the faults independently.
The PR body states the unit's time against 750 s (601.5 s; mine 594.6 s) and the raised card size limits.

## 6. Cards and docs say what the CLI does (f214b49): holds
`git diff 19ec4d0 f214b49 -- CONSTITUTION.md skills/chantier/references scenario/README.md docs`: a study or pruning CR stands in a stack only when the stack driver places it (concepts.md, cr-lifecycle texts and SVG), `not in the chain:` lines name them (stack-restack.md), `note rebase: stacked on <cr below>` for its Driver (study-pr.md, pruning-driver.md), the reminder is not told again until something new (CONSTITUTION.md, watcher-events.md). This matches claims 1-4, but for the deviation below.
Minor: study-pr.md sends a study Driver to `help retake-stack`, whose topic header lists `(cr-driver, pruning-driver)` only; the topic does print for any caller.

## Deviations
- A later event on a joined CR restarts the 30 minutes. Spec §5 counts "from that moment" of the join. Probe: X unheld at T0+120, told at +151; `note CR-103 a later note` at +160; at +161 `stack overdue` is gone and the watcher silent; told again at +191 with a later `ready since`. It only delays the reminder. PR body, "Known gaps", says it.
- Spec §5 says nothing new is recorded; the `take` event now fills its existing `crs` field. PR body, "Autonomous decisions", says it.

## Gates and checks
- `handoff CR-671`: no local long-gate pass at this head. The project's long gate is the pipeline's `just scenario (ubuntu-latest)` job: pass at f214b49 (10m26s).
- The Windows long gate (`gate CR-671 scenario`, whole scenario) is owed before this PR, the top of the stack, is called ready to merge (AGENTS.md). I did not run it; my Windows run is the `stack` unit only.
- `gh pr checks 718` at 06:09: pass `just check` (ubuntu, windows 1/2), `just scenario (ubuntu-latest)`, `just eval-dry-run` (ubuntu, windows); pending `just check` (windows 2/2, macos 1/2, 2/2); none red.
- Not tried: a real GitHub refusal of a one-PR stack (`scenario/fake_gh.py` stands for the forge).
- No screenshot: nothing in this change is drawn anew.
- My only background task (the scenario run) ended, exit 0; my scratch folders are removed.
