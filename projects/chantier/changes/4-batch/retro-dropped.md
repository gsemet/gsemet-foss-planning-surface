# Retro points dropped: batch-32

## 2026-12-01: CR-515, CR-516, CR-517, CR-518, CR-519, CR-520, CR-521, CR-522, CR-523, CR-524, CR-525, CR-526

- [chantier] On a `claude`-host batch steered from a T3 Code thread, the two delegated Drivers (CR-525, CR-526) and their workers have no measured spend, so the batch's $63.57 leaves them out and a budget would not count them: read the usage of T3 delegated runs, or have `status` and `cost` name the CRs the total leaves out.
  - drop: an open item covers it: 1-inbox/a-batch-s-host-cannot-change-claude-desk ("Cost and budget": Drivers started by `delegate_task` are not counted), and 1-inbox/t3-batch-budget.
- [chantier] A batch keeps the host it opened on: the Foreman that took over from a T3 Code thread got the Claude Desktop host rows and no `watch: not running: for the Foreman` start line, so Drivers' `msg steering` lines woke nobody: a seat taken from another host records that host, or the takeover is refused with the route.
  - drop: an open item covers it: 1-inbox/a-batch-s-host-cannot-change-claude-desk names the wrong host rows, the dead Foreman watcher, the `Agent` vs `delegate_task` problem, and batch-32 itself.
- [chantier] In a stack batch whose only open CR was ready, `next` kept "due: CR-526 handed back stack-ready-to-merge, no ask yet" while `judge` worded `ready-to-merge` and that ask was recorded (A-6): `next` takes the readiness key `judge` words for a CR truly alone.
  - drop: it happened once, and nothing came of it: ask A-6 was recorded and worded correctly, and no extra ask or round followed.
- [chantier] After CR-525's merge, `next` advised `take stack` with no stack made and CR-526's PR on main, while `help stack-merge` says rebase notes before the first stack: the line names the rebase note when no stack is made.
  - drop: it happened once, and the wrong advice was never followed: no `take stack` comes after O-47, and CR-526 rebased on main as it should.
- [chantier] `help stack --batch batch-32` is refused ("chantier: error: unrecognized arguments: --batch batch-32") though the brief's CLI line puts `--batch` on every command: `help` accepts and ignores `--batch`.
  - drop: one refused `help` call, with no measured cost beyond that call.
- [chantier] Two Drivers handed back blocked for context and were restarted (CR-515, CR-522) before the owner turned the context hand-back off for the batch: a playbook setting for a host that compacts, in place of note orders.
  - drop: open items cover it: 1-inbox/drivers-compact-not-hand-back and 2-backlog/P1/context-limits-of-the-drivers-configurab.
- [chantier] 11 `lease-late` events, up to 80 minutes, a Driver waiting for a worker having no way to renew: a worker's activity renews its Driver's lease, or the CLI holds the lease at each worker start.
  - drop: none of the 11 `lease-late` events led to a reclaim, a take-back or an ask, so the fix would change no outcome; `lease hold` already lets a waiting Driver keep its lease.
- [chantier] CR-515 cost $28.95, 4 times the median $7.23: a context hand-back and restart, two inspector FIX-REQUIRED passes and a debugger run on one large reading task: split a CR that reads a whole inventory at its specification.
  - drop: the extra cost has causes other points already carry (the context restart in 1-inbox/drivers-compact-not-hand-back, the NO_COLOR debugger run in 1-inbox/live-ready-tests-no-color), and there is one CR to go on.
- [project] Two colour tests of `test_live_ready.py` fail under `NO_COLOR=1`, which the host's PowerShell tool sets: the tests unset `NO_COLOR` themselves.
  - drop: an open item covers it: 1-inbox/live-ready-tests-no-color, filed in batch-31.
- [project] After the rebase on CR-525, CR-526's two role briefs broke their byte budgets, spending its third and last round, and both caps were raised by 100 bytes: the budget test reports the headroom left.
  - drop: it happened once and spent one round, which the CR finished within; nothing reached the user.
- [chantier] A repair a rebase calls for spends one of the three rounds (CR-526 round 3): a round opened only to repair a rebase is counted apart.
  - drop: it happened once, and no grant or ask was needed because the CR finished in round 3.
- [chantier] refused `shell write to /tmp/pr-rebuild.md` (write-guard), a coder's throwaway copy on CR-515: the coder's card names the CR's scratch folder for throwaway copies.
  - drop: it happened once (the same refusal logged twice), the write guard already explains it, and the coder recovered at no measured cost.
- [chantier] CR-522's Driver opened a screenshot before upload, though its card says a Driver never opens an image: the card lets the Driver check an image before upload, or gives that check to the Verifier.
  - drop: it happened once, the image showed no username or home folder, and nothing came of it.
- [chantier] The waiver of CR-526's local long gate named the follow-up `long-gate-after-any-cr-leaves`, whose text named only `any-cr-leaves-a-batch`: `order waive` with a follow-up refuses an item that does not name the waived CR, or records it there.
  - drop: it happened once and is already fixed by hand: 1-inbox/long-gate-after-any-cr-leaves now names t3-watcher-through-monitor.
