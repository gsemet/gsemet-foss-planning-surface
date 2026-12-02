# The eval sandbox can take a new base and a workflow_dispatch trigger

The eval sandbox has no CI trigger that can start a run on a head that has no check. Eval run 6 (T3 Code, GitHub Actions incident from 16:26Z): PR heads had no check for up to 59 minutes and the merge tool refused (`PR #28 is in a stack whose merge takes #29: PR #29 has no check at its head ... after waiting 300 s`). A `workflow_dispatch` trigger in the sandbox's `ci.yml` would let the operator start a run (`gh workflow run ci --ref <head branch>`, once per head that has no check after 5 minutes).

Blocked by: the sandbox cannot take a new base. `build` makes one root commit from `evals/kit/sandbox/`, so a changed `ci.yml` gives a new unrelated SHA; `cmd_reset` then calls `check_is_sandbox`, which requires `main` and every ref to hold the recorded base, and stops with `main does not hold the recorded base ... not a chantier eval sandbox; nothing changed`; `publish` pushes only to an empty repository. To decide: `reset` accepts a repository whose `main` holds a previous recorded base (a recorded list), or the owner recreates the sandbox repository and `publish` runs again.

Found by the spec-critic of `eval-setup-sandbox-and-runbook-fit-a-t3-`; split out of it; not specified, not in batch-33.
