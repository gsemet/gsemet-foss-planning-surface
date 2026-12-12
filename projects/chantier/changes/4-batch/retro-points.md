- [chantier] `next` and `status` print "take stack now" for a single ready PR that stands alone (nothing under it, nothing to stack yet): the Foreman starts a stack driver that only finds "no stack to make" and hands the PR back unchanged. Fix: when the mergeable part is one PR and `forge-stack show` check 1 would fail only for that reason, `next` says "record the ask: asks stack-ready-to-merge ..." instead of "take stack"
  evidence: batch-35 CR-631 (stack driver hand-back "no native stack was made", about one Driver run, ask A-18) and CR-632 (ask A-19, the `next` line stayed "take stack now" at three heartbeats); events.jsonl 2275, 2346
  home: next: line
  count: 2 CRs
  why not code: it is a code fix
- [chantier] A Driver whose host task "completed without an assistant result" is restarted by hand through `help lost-restart`, five commands each time, and a second silent end must be recorded by hand as `blocked driver ended twice`. A single command could do the restart, cause included
  evidence: batch-35 CR-629, two restarts (events 2097, 2170), last note "resume: host failure: Child task completed without an assistant result."
  home: CLI
  count: 1 CR, 2 restarts
  why not code: it is a code fix
