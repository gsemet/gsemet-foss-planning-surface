# Intent: run an eval campaign from T3 Code, real-foreman first

The owner holds the v0.16.0 release until an eval has run (2026-12-02: « Il faut faire une eval
avant »). The campaign chosen is the quick one, `real-foreman` in stack mode. Today the eval kit
and its runbooks start a campaign only from a Claude Desktop Code session (or the Copilot app), and
a Foreman campaign only at the desk. The owner wants the Chief of Staff to launch and run a campaign
from T3 Code, remotely included, with no one at a Claude Desktop desk: « il faut que tu puisses la
lancer depuis t3. Normalement ça devrait être possible même en remote depuis t3 ».

This CR makes `real-foreman` (stack first) a campaign that runs from T3 Code as its runbook says,
so that the v0.16.0 release (CR-524) can rest on it. The release must not be published on an eval
that did not run the way its runbook says: no look-alike run, no workaround (AGENTS.md "No
fallback").

## What the study found (2026-12-02, read in the repository)

- The kit is written for Claude Desktop: the operator is "a new Code session of the Claude Desktop
  app opened on the workspace"; global Auto-fix and auto-archive switches; the per-PR Auto-fix
  switch through `mcp__ccd_pr__set_monitor`; a trust step on the eval root; "a Foreman campaign
  needs the desk"; the 10-message limit is Claude Desktop's. `evals/kit` names T3 Code once
  (`quiz.py`).
- `setup.py` knows the hosts `claude` and `copilot` only; for `claude` it writes the workspace's
  `.claude/settings.local.json` (allow rules, `CHANTIER_CONFIG_HOME`).
- `audit.py` runs its agent checks, the J-rail checks and the scorecard only for a batch whose host
  is `claude`, reading the steering session's Claude transcript by the uuid the batch records and
  its subagents under it (`subagents/agent-*.jsonl`). On any other host it prints "Not audited: the
  <host> transcript checks are not written yet", marks no rail and prints no scorecard. On T3 Code
  the seat records the T3 thread id as the transcript, and Drivers are `delegate_task` children
  (threads of their own), not subagents of the steering transcript, so the Claude reading does not
  find them as it stands.
- The judge (`judge.py`, hidden tests on each PR head and on `main`) and the forge checks read the
  forge and the workspace: they do not depend on the host. The audit's cost lines run `$CHANTIER
  cost`, which reads a T3 Code batch's spend since CR-537.
- The T3 Code host rows: 15 proved, 35 untested; `start-foreman` (`t3_thread_launch`),
  `heartbeat`, `message-limit` and `workspace-trust` are untested; `start-driver` and
  `model-ran-on` are proved.
- On this machine: `evals/kit/eval-root.local.json` exists and its folder exists;
  `evals/kit/sandbox.local.json` does not exist, so the kit uses the maintainer's sandbox named in
  `evals/kit/sandbox.json`; `gh` is logged in with the `workflow` scope. No
  `evals/results/claims-v0.16.0.md` yet.
- Related, not this CR: `evals-rework` (P1, host-named campaigns), `415-eval-operator-from-phone`
  (P1, an operator started from the phone), `prove-eval-kit-on-host` (P3).
