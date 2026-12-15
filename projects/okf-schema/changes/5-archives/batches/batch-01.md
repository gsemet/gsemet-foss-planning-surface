# batch-01

Opened 2026-11-25T17:15:41Z, closed 2026-12-15T08:38:37Z, stack, steered by direct (the Chief of Staff), no budget, final cost $87.18. [batch-01.json](batch-01.json)

## Completion

| CR | Subject | Result | PR | Rounds | Cost |
| --- | --- | --- | --- | ---: | ---: |
| [CR-101](../261125-2244-101-show-extensionless-names/) | show: resolve concept names without .md, stay inside the bundle | merged | https://github.com/gsemet/okf-schema/pull/68 | 2 | $11.05 |
| [CR-102](../261126-0633-102-index-broken-root-links/) | index: no broken links in subdirectory summaries, W2 in index.md | merged | https://github.com/gsemet/okf-schema/pull/70 | 3 | $19.58 |
| [CR-103](../261126-0633-103-show-as-stored/) | show: print the stored file; new trust command for the tier | merged | https://github.com/gsemet/okf-schema/pull/73 | 2 | $13.17 |
| [CR-104](../261125-2308-104-trust-actor-forms/) | Trust tier: count the actor forms allowed by OKF 0.2 | merged | https://github.com/gsemet/okf-schema/pull/69 | 2 | $13.19 |
| [CR-105](../261126-0701-105-release-0-19-0/) | Release 0.19.0 | merged | https://github.com/gsemet/okf-schema/pull/76 | 0 | $2.14 |

## Cost

- Total: $87.18, no budget
- Chief of Staff, steering the batch $24.11 (28%), Drivers $27.35 (31%), workers $35.72 (41%)
- Most: CR-102 $19.58, CR-104 $13.19, CR-103 $13.17
- Chief of Staff, steering the batch: 90 wakes, context 180,119 tokens on average, 267,677 at its peak
- Driver chantier:cr-driver with its workers: $53.66 (1633 calls)
- Driver chantier:stack-driver with its workers: $7.27 (237 calls)
- Driver chantier:release-driver with its workers: $2.14 (84 calls)
- Chief of Staff, steering the batch (outside the budget): unknown (Chief of staff transcript not found: C:\Users\gaeta\.claude\projects\C--Users-gaeta-Projets-gsemet-foss-planning-surface\12c7835c-347b-43be-baa5-24723d8e703c.jsonl)
- Chief of Staff, grill and specifications with the user (outside the budget): unknown (Chief of staff transcript not found: C:\Users\gaeta\.claude\projects\C--Users-gaeta-Projets-gsemet-foss-planning-surface\12c7835c-347b-43be-baa5-24723d8e703c.jsonl)
- Chief of Staff, whole session: unknown (Chief of staff transcript not found: C:\Users\gaeta\.claude\projects\C--Users-gaeta-Projets-gsemet-foss-planning-surface\12c7835c-347b-43be-baa5-24723d8e703c.jsonl)
- Not counted: compaction calls, which leave no record (about $0.12 each)

## Retro

## 2026-11-26: CR-101, CR-102, CR-103, CR-104, CR-105 (critic: kept 15, dropped 20)

- [project] `just preflight` leaves the tree dirty after a passed gate: it regenerates `CHANGELOG.md` (CR-101 and CR-104 spent round 2 on it, CR-104's verdict was refused and the user was asked (A-3), while CR-103's specification said not to edit the file) and on Windows it rewrites 14 files under `examples/okfreq-examples` with line endings only: make the gate check the changelog without writing it, generate it at release time, and fix the line endings in `.gitattributes` or in the generator.
- [chantier] A passed long gate that leaves generated files modified has no rule: a Driver may not restore them, `verdict` refuses the dirty tree and the stack driver neither restores nor commits: have `gate` report the files it changed and give one rule for them.
- [chantier] The user chose one long gate on the top of the stack (order O-1), yet CR-101 to CR-104 each ran `just preflight` on their own heads, several times: apply the stack waiver to CRs taken before the stack forms, or say at the go that it will not apply to them.
- [chantier] Drivers ran out of context 18 times over five CRs (CR-102 6, CR-103 5, the release Driver once before its first push); 19 of 23 CR Driver agents restarted a CR that already had one, orchestration is 57% of the spend, and a broad file listing matching virtual environments in another CR's `work/scratch` helped CR-103's Driver reach 131556 tokens before round 1: reduce what a CR or release Driver reads and keeps per phase, and keep disposable environments out of listings.
- [chantier] A Verifier answered NOT VERIFIED on pull request description claims only on CR-101 (twice), CR-102 (spending its round 3), CR-103 and CR-104, each costing a fix and another Verifier pass: check the description's checkable claims (SHAs, test changes, known gaps) before the Verifier starts, and do not count a description-only fix as a round.
- [chantier] CR-104's verdict recorded with base equal to head, so `ship` refused to carry it over an identical rebase and a new Verifier ran: have `verdict` refuse a base equal to the head.
- [chantier] The forge rebased the upper branches of the stack when the bottom pull request merged while the local worktrees lagged, and CR-102's Driver ran a rebase command not named for it: after `order merged`, have the CLI adopt the forge's rebased heads, or name that command in the Driver's rewrite scope.
- [chantier] `forge-stack show` failed check 2 after bottom merges because the forge stack still listed the merged pull request (CR-102, CR-103, stack take): accept merged bottom pull requests in the check, or rebuild the stack automatically.
- [chantier] Eight stack driver runs ($4.96, 6% of the spend) for a stack of at most three open pull requests, one of them ordering a single pull request because the next CR was not on its place yet: start the stack driver only when it has a join or a rebuild to make.
- [chantier] `take` put CR-103 on CR-104 while CR-104 did not yet hold CR-101, CR-103's other dependency, so no Coder could start and the Driver ended: have `take` wait until the chosen base contains every open dependency.
- [chantier] Workers had no scratch folder of their own: the write guard refused the session scratchpad the host tells them to use (refused `Write <scratchpad>/probe_links.py`, `... | xargs -0 sha256sum > <scratchpad>/pre-preflight.sha`, `uv run --no-sync -- cz changelog --dry-run > <scratchpad>/cz-dry.md`, `rm <scratchpad>/edits.json`, `Write <scratchpad>/acceptance_windows.py`, `mkdir -p <scratchpad>/probe103/bundle && printf ... > .../bom.md`, `Write <scratchpad>/edits.py`) (every batch), other writes outside the write folders still passed (shell redirects, tool caches, virtual environments: CR-101 Verifier, CR-103 Coder, move Inspector and description Verifier), and CR-101's round 2 Coder set TEMP inside the worktree, failing 4 tests: give each worker a scratch folder in its brief, have the guard cover redirects, and keep the system temporary folder for gate commands.
- [project] A detached worktree of the base failed with `Filename too long` under `skills-evals/results/` on Windows, so CR-102's before side was not captured and CR-103's was carried over: shorten those paths or stop committing the results, and create Verifier worktrees with long paths enabled.
- [chantier] The watcher monitor ends every 30 minutes and each restart costs a steering turn, all night (steering row: 417 calls, 24% of the spend): use a watcher that persists, or one whose expiry does not wake the steering session.
- [project] (release) `just bump-version` failed on the default Python 3.15 (librt 0.12.0 needs MSVC to build): pin the development Python version in the repository so uv does not pick one without wheels.
- [project] (release) The docstrings of `show` and `show_bundle` date the concept lookup change to 0.18.2, a version that was never released: do not write a future version number in code, or have the version recipe fill it in.

Release retro: ../261126-0701-105-release-0-19-0/work/retro.md
