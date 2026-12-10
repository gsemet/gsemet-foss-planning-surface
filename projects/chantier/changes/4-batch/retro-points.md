# Retro points, batch-35

- [project] The long `scenario` gate fails on a loaded machine for reasons unrelated to the change (`gates` units E2/E5, lease hold timing): make those units independent of timing and of event order read after a release, in `scenario/run_scenario.py`.
  evidence: events.jsonl 755 (CR-609), 790 (CR-611), 1242 (CR-617); 3-done/611-add-a-factory-alias-to-chief-of-staff/work/debugger/diagnosis.md; message #388
  home: project tests
  count: 3 CRs
  why not code: it is a code fix
- [chantier] A PR merged while its CR's local long gate ran: the gate was recorded `stopped`, the CR got no Windows result, and the batch-end cleanup later kept its worktree because the resumed Driver's agent record was still held. Record the pass or say the coverage is lost at `order merged`, and clear a completed Driver's record.
  evidence: events.jsonl (CR-602, order merged O-19); 3-done/602-gate-finish-moved-folder/work/gates/20261210-125413.log; `cleanup: CR-602 kept: agent … still held`
  home: CLI
  count: 1
  why not code: it is a code fix
- [chantier] `take stack` told the Foreman to send `rebase: stacked on CR-616` to a CR-617 whose PR was already on CR-613, the CR below it in the chain; following the row would have undone the rebase. The row's note should name the CR below in the chain.
  evidence: events.jsonl, stack anomaly message #391; 4-batch/STATUS.md
  home: CLI
  count: 1
  why not code: it is a code fix
- [chantier] The Foreman is woken twice for the same idle stretch: a 30-minute heartbeat task and a watcher Monitor that expires every 30 minutes and must be re-armed by a turn (133 wakes, 168,591 tokens of context on average, $10.77).
  evidence: `cost --explain` for batch-35; 4-batch/STATUS.md
  home: host row run-watcher
  count: every 30 minutes of the batch
  why not code: the Monitor's 30-minute limit is the host's; the row says which of the two to drop
- [chantier] A single failed `gh pr edit` (GraphQL "Something went wrong") ended a Driver `blocked: infra`; the CR was taken back and a Driver resumed to do the same edit, which passed. The Driver card should allow a bounded retry of a transient forge error.
  evidence: events.jsonl 884 (CR-614)
  home: card line
  count: 1
  why not code: the Driver, not the CLI, runs `gh pr edit`
- [chantier] A Coder wrote a one-off script outside its worktree (`chantier.worktrees/.cr614_edit.py`, a heredoc path slip the write guard did not stop) and could not remove it: it was left for the user.
  evidence: events.jsonl, CR-614 Driver message at 2026-12-10T16:43:01Z
  home: write guard
  count: 1
  why not code: it is a code fix
- [chantier] A specification set a size target that its own rules made impossible (the CR-616 Driver path page under 7,000 bytes with every rule kept; it printed 10,658), which cost an ask to the user. The spec critic should check a numeric ceiling against the text it must keep.
  evidence: events.jsonl 967, ask A-4; 3-done/*616*/ specification and 02-answers.md
  home: card line (spec-critic)
  count: 1
  why not code: judging whether a target is reachable needs reading the rules
- [chantier] refused `forge-stack show --epoch <n>` (a steering read): accept and ignore `--epoch` on it, as CR-605 did for `note`, `log`, `handoff` and `asks`.
  evidence: this batch's Foreman session; 3-done/605-steering-commands-accept-epoch/work/pr-body.md
  home: CLI
  count: 2
  why not code: it is a code fix
