# Set each role's effort in the config; Drivers at medium

The user, 2026-12-03: the effort must be settable in the configuration, and Drivers can run at `medium`.

Measured (cost study of the `real-foreman` runs, 2026-12-03): every Sonnet agent ran at effort `high` on T3 Code and `medium` on Claude Desktop; no agent file sets an effort. What an agent writes, and its re-reading, is 39 to 45 % of a run's cost. That effort `high` explains much of the extra output is suspected, not proved (estimate: 15 to 25 % of a batch).

Scope: an effort setting per role beside the model, per host, in the shipped defaults and the project's `chantier.yaml`; `playbook` prints it; each host applies it at an agent's start by its own means (T3 Code: `delegate_task` takes an `effort` option), and a host with no means says so. Shipped default: `medium` for the Driver roles (CR, stack, QA, release). The other roles are unchanged.

Done when a Driver of the batch's closing eval runs at `medium`, read from its transcript.
