## 2026-12-01: CR-521, CR-522, CR-523 (critic: kept 13, dropped 1)

- Merged into point 1: [chantier] CR-521 round limit: each block asked only for one more round (A-3 to A-8; grants to 4, 5, 6, 7, 8, 10). Fix: after two rounds in a row that end on a new case of the same class, the Driver's hand-back and the ask offer a change of approach or an accepted known gap beside another round.
  - why: the claim is false, the asks already offered other ways out (accept the gap, another approach, drop) and the Chief of Staff chose another round each time; the lesson is about those choices, not the tool.
- Dropped: [project] On Windows the narrow visual tests v04, v05, v15 and v16 fail locally (no PlantUML, Windows include stub) and `just preflight` runs its static stage only. Fix: those tests skip with a stated reason when PlantUML is absent.
  - why: one mention only; the static-only preflight on Windows is how AGENTS.md documents it; no time lost and no ask raised.

## 2026-12-02: CR-524, CR-526, CR-527, CR-528, CR-529, CR-530, CR-531, CR-532, CR-533, CR-534, CR-535, CR-536, CR-537 (critic: kept 3, dropped 7)

- dropped: stale brief file for a stack Driver (lease 3) and a wrong brief path for CR-537's first Driver: only one Driver started from a stale brief, the existing claim check refused it at once with nothing recorded, so the guard exists; the CR-537 path was a wrong path in a message (one steer); the wider cause is already filed as `a-worker-can-be-started-before-its-brief`.
- dropped: command flags disagree (`--epoch`, `--batch`, `next stack`): each wrong flag cost one retried call, no ask or round; the real cost, `next stack` refused for a stack driver, is already filed as `next-stack-refused-stack-driver`.
- dropped: `ship CR-528` refused "branch not based on CR-534's head" with a status cycle and an unidentified rebase: once, no ask, no round; the order was recorded about five minutes after the refusal and CR-528 was handed back ready; no defect came of the unidentified rebase.
- dropped: security scan flagged CRs already in flight (CR-527's string timer, CR-535's vendored draw.io, CR-528's traceability round): the scan was new this batch and the branches were cut from bases without it; on main, CI runs it at a CR's first push, so moving it into `just check` changes no future outcome; CR-528's round 4 was about `@tests_req` markers pointing to valid ids but wrong scenarios, which only an Inspector catches.
- dropped: local real-window runs fail on the Windows machine identically on main (CR-537 A17, A-22): already filed as `local-integration-acceptance-fail-on-windows`.
- dropped: harness `Co-Authored-By` reminder against the project's `Assisted-by` rule: AGENTS.md "Instruction precedence" item 6 already says the automatic attribution line loses; every agent applied it correctly, with no ask, round or wrong commit.
- dropped: detached helper worktrees left outside the CR set: the cards already say it (`topics/cr-workers.md`, `topics/verifier-before-after.md`, `topics/cleanup.md`); the fix restates a rule that was broken, it does not add one.

## 2026-12-02: CR-537, CR-538, CR-539, CR-540 (critic: kept 4, dropped 1)

- dropped: v1.14.0 reached the Marketplace before Open VSX refused the VSIX (Firebase key in the Excalidraw bundle), leaving the registries out of step: fixed by CR-539 (bundle stripped, `just package` scans the VSIX before any publish); v1.14.1 reached both registries on the first try, nothing left to carry.
- narrowed: a release CR shown "merged" at the draft hand-back: the events show O-63 only after the merge (hand-back 14:32:11, release go 14:35:05, PR 595 merged 14:35), so only the double record is kept.
