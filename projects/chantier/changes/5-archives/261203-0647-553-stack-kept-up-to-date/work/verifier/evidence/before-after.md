# CR-553 before and after

Before: base `022626fa0dae255a3346b16ed67932465bf08ce6` (detached worktree `work/scratch/b`, removed at the end).
After: head `8a74b971e81b734c7c6433ba4d70b800b6f12614` (the CR's worktree).

Technique: `work/verifier/probe.py` writes a prepared stack-batch record (`.agents/changes/4-batch/batch.json`
and `events.jsonl`, handback times relative to the run's clock) in a scratch git repository
(`work/scratch/p`, `git init`, removed at the end), then runs the real CLI (`python -m chantier`, cwd the
scratch repository, no `CHANTIER_*` variable, `PYTHONPATH` the tree's `src`) once at the base and once at
the head. Each file holds the record, then both outputs. Reproduce: recreate `work/scratch/p` and
`work/scratch/b` as above and run `python probe.py [case]` from `work/verifier/`.
Machine local time at the run: UTC+01:00.

| File | Shows |
|---|---|
| c1-beside-standing.txt | one ready CR beside a standing stack: base prints no `stack:` line, no take item, no `judge` `next:`; head prints `stack: take stack now: CR-3 (<PR>) …`, `due: take stack now: …`, and `judge CR-3` ends with `next: take stack now: …` |
| c2-note-driver.txt | driver `agent-s`; CR-3 ready before the `take`, CR-4 after: head names CR-4 only (`note to the stack driver agent-s: CR-4 (<PR>) … send it the note \`ready: CR-4\``) in `status`, `next`, `judge CR-4`; base nothing |
| c2b-driver-all-held.txt | driver recorded, only CR-3 ready before the take: no note line at head |
| c2c-driver-shape.txt | `status --refresh` with a driver: the shape line and the note line agree |
| c3-overdue-31.txt / c3-overdue-29.txt | completing hand-back 31 min ago: `stack overdue: CR-1, CR-2 (<PRs>) ready since 18:58` (17:58 UTC) right after the `stack:` line; 29 min: none |
| c3-overdue-cleared.txt / c3-overdue-cleared-35.txt | the previous driver's clearing later than the hand-back moves the time: cleared 20 min ago, none; cleared 35 min ago, `ready since 18:55` (the clearing, not the 50-min-old hand-back) |
| c6-refresh-beside.txt | `status --refresh` carries `stack:`, `stack overdue:` and the state line; base's shape line already said `next take stack` while its `status` was silent (the disagreement), head's agree |
| c4-grown-no-ask.txt | CR-1, CR-2 out of draft, CR-3 a working draft on top: head `stack: 2 of 3 PRs mergeable: merge CR-2 <PR> …; to come: CR-3` and `due: stack mergeable up to CR-2 (2 PRs), no ask yet for it`; base `nothing due` |
| c4-asked-both.txt | last stack ask named CR-1 and CR-2: no item (head and base) |
| c4-asked-one.txt | last stack ask named CR-1 only: head item due; base nothing |
| c4-lone.txt | no stack stands, a lone ready CR out of draft: no state line, no grown item at head |
| c5-judge-alone.txt | a CR alone: `judge` gives its ask and `decide:` line, no `next:` line, at base and head |
| c7-paused-shape.txt | a paused stack batch with two ready CRs, no stack: shape line `next take stack` at base, `next parallel until 2 ready with a PR` at head (the PR's Blast radius sentence) |
