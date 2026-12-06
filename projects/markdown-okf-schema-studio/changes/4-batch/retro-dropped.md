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

## 2026-12-06: CR-540, CR-541, CR-542, CR-543, CR-544, CR-545, CR-546, CR-547 (critic: kept 10, dropped 18)

- Dropped: [project] PR 606 (CR-543) was merged by the owner at 82e1868 while rounds 9-11 were uncommitted in the worktree and in work/rounds-9-11.patch, not Inspector-approved; CR-545 had to be created to carry them: keep a PR a draft until the last round is pushed, and say in the PR body when rounds are still owed.
  - why: the rule already exists: pull-request.guidelines.md "Draft until mergeable" puts a PR back to draft when its CR goes back for a new round; it happened once.
- Dropped: [chantier] Round limits were reached or raised again and again on the comment CRs: CR-543 took 13 rounds (grants O-101, O-104, O-106), CR-545 8 (grants O-113, O-118, then a hard cap, O-120), CR-541 9 of 3; with a storyboard or placement hunt the 3 rounds of the card are never enough: let the specification set the round budg...
  - why: covered by `round-counter-lags-the-real-count-each-e` (chantier inbox), which lets one standing grant replace a grant per CR; the batch-09 point on rounds versus spec size asked the same thing.
- Dropped: [chantier] The old CR-545 Driver was asked twice (15:57Z) to ping the Foreman's thread when the r6 coder handed back; no ping came before the kill order: a Foreman request to a running Driver has no guaranteed delivery check; let `note` to a Driver show whether the Driver took it (a "got:" note, as the later Driver did).
  - why: one occurrence, part of the same incident as the coder sweep point; the kill order was the owner's call whether or not the ping had arrived.
- Dropped: [project] The PR 607 security job was red at e315377 on two detect-secrets false positives that `just check` does not run (`security-scan` is not in `check`), found only by CI: have the Driver's local gate run the detect-secrets baseline check before the first push, or add it to `just check`.
  - why: covered by `set-up-gitleaks-on-the-repository-and-on` (P1); on 2026-12-02 the same "add the scan to check" point was dropped because CI runs it at the first push.
- Dropped: [project] The dompurify advisory (3.4.17 fixed in 3.5.0, commit a56486d7) broke the gates of every open CR in the middle of the batch: a security advisory on a bundled library needs an automatic bump PR (Dependabot security updates) so that it lands before the Drivers rebase.
  - why: the fix would not change the outcome: a56486d7 was itself a Dependabot bump (.github/dependabot.yml exists), and open branches would still fail their gates until they rebase.
- Dropped: [project] The heavy `integration (1)` job failed on the reverse-migration-suite flake at e315377 and the main run 47280337900 needed a re-run before CR-543 and CR-545 could be called green: find the cause of that flake or quarantine it, as a re-run is the only fix today.
  - why: the main-run failure was `checkbox-toggle`, covered by `integration-checkbox-toggle-render-timeout` (P3); the reverse-migration flake happened once and cost one re-run.
- Dropped: [chantier] After the machine's reboot (2026-12-06 08:18Z) the surface writer, server and watcher were gone: `take CR-547` was refused with "error: take: the surface's writer is not running: nothing written; for the Chief of Staff: start the watcher...", the heartbeat had a 2183-minute gap, and the post-merge release Driver ...
  - why: it happened once, after a reboot; the refusal already named the fix, and the ask came from the reboot, not from the tool.
- Dropped: [chantier] Each cr-driver and release-driver prompt had to restate by hand "Assisted-by only, no Co-Authored-By, no Generated with" because the host's harness reminder asks for the opposite footer: carry the project guideline's trailer rule in the brief's own lines.
  - why: AGENTS.md "Instruction precedence" item 6 already covers this; the same point was dropped on 2026-12-02, and no wrong commit is cited.
- Dropped: [project] The 1.15.0 notes may leave out two behaviour changes of the comment work (Copy as Markdown for the {abbr} role and for tables without outer pipes), not compared with 1.14.1; step 2's safety net checks one changelog line per feat/fix commit, so a change inside a larger commit slips by: have the PR body list the cop...
  - why: not measured: "may leave out" and "not compared" are not evidence of a defect.
- Dropped: [project] A package log written under `out/` went into the local VSIX, so it had to be removed and the package made again; `.vscodeignore` excludes only named folders of `out/`: exclude `out/**/*.log` (or everything in `out/` that is not shipped) and keep a check on the VSIX file list.
  - why: it happened once and was caught in the local VSIX before any publish (`just package` scans it); the cost was one repackage.
- Dropped: [project] The release CR could not pass `ship`'s long gate: `chantier.yaml` names none (`refused: no long gate passed at 4ae77c2ce49ffa40430780fa0e39bf0309b032d3 (gate CR-546 <name>..., or --no-gate "<the project's rule>")`): name the project's long gate in `chantier.yaml`, or write the rule that exempts a release CR.
  - why: one refusal in events.jsonl (4ae77c2c), costing one retried command.
- Dropped: [project] The guideline says the owner merges the version PR and a grant gave the merge to the steering session, so the PR body had to state the conflict: say in the release guideline that an owner's grant may delegate that merge.
  - why: ceremony: a grant from the owner is already the user's word for the merge (floor 1), and only a PR-body line was spent.
- Dropped: [chantier] `take`, `handoff` and the briefs print the `uvx --from` CLI form while this batch had to run the live `uv run --no-sync --project` form, which every new Driver had to be told: print the form the batch really runs.
  - why: covered by `simplify-cards-and-prompts` child 17 (chantier P1, a launcher that runs the dev-mode `uv run --no-sync --project` form).
- Merged into the open vsx registry-poll point (release): [project] Open VSX served 1.15.1 about 13 minutes after its publish step (9 minutes for 1.15.0), and the guideline gives no command for the "poll about once a minute" while an agent may not write a sleep loop: add the one-command form to step 6, `curl -sS -f -o /dev/null --retry 14 --retry-delay 60 --retry-all-errors <url>`...
  - why: the same missing registry-poll command; this point adds the figures.
- Dropped: [project] The notes folder was renamed from `2026-12-04-v1.15.1` to `2026-12-06-v1.15.1` when the PR date changed, but the CR's recorded drafts line kept the old path: the guideline says the folder is named by the PR date; have the release CR's facts name the folder by a pattern, or update them at the rename.
  - why: it happened once and no cost from the stale path is cited.
- Dropped: [project] A single `acceptance (trust-security)` shard ran on the version push, so "every acceptance shard" in step 4 reads as one job: say in CONTRIBUTING which shards a release run lists, to avoid wondering whether a shard is missing.
  - why: the only cost was a moment of wondering; no ask, round or defect.
- Dropped: [chantier] `phase` refuses a detail over 40 characters only after the command ran with a long text: print the limit in `help` or in the card's `phase` line.
  - why: it happened once and cost one retried `phase` call.
- Merged into the `gh run watch` point (release): [chantier] `gh run watch` of a CI run longer than the shell tool's 10 minutes returns by timeout, and the card's foreground wait has no form for it (same as the 1.15.0 retro): give the card the loop-free repeat (`lease hold`, then one bounded watch, then the list of jobs) as the wait to use.
  - why: the same `gh run watch` timeout gap; the point itself says so.
