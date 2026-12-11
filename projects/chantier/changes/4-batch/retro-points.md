# Retro points, batch-35 (second pause: CR-619 to CR-625)

- [chantier] A CR whose specification builds on another CR of the batch was added with no `after`, so it showed as takeable at once; the Foreman had to read the specification, hold the Driver, renew its lease at heartbeats and then `take --reclaim` with a "rebase: stacked on" note. `order add` could print the CRs of the batch that the new specification names, so the order is set at the add.
  evidence: events.jsonl 1685 (CR-622, Driver restart "rebase: stacked on CR-621"); order O-42, whose text said the CR comes after CR-621
  home: CLI
  count: 1 CR
  why not code: it is a code fix
- [chantier] Each 30 minute expiry of the Foreman's watcher costs two wakes at a large context: the expiry notice, then three start lines of the re-armed watcher that carry no news. A watcher started with `--after` for the same session could print nothing until it has an event.
  evidence: Foreman T3 thread of batch-35, at least 10 start-line wakes with "Nothing to do" on 2026-12-11; STATUS.md: Foreman 205 wakes, 166,780 tokens of context on average
  home: CLI
  count: every Foreman session on a host whose monitor expires
  why not code: it is a code fix
- [chantier] The heartbeat prompt tells the Foreman to pass `--batch` on every command, but `watch` refuses it ("unrecognized arguments: --batch"), so a watcher armed that way failed at once. `watch` could accept and ignore `--batch`, as `help` does.
  evidence: Foreman T3 thread of batch-35, watcher task failed with exit 2 on 2026-12-11
  home: CLI
  count: 1
  why not code: it is a code fix
