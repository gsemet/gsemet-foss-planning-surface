# Answers

## Request (2026-12-12), from the Driver of CR-597 through the Foreman

- The sample application under the desktop CSP shows "Schema validation failed to run": Ajv builds its validator with `new Function`. The full finding is in `intake/request.md`.

## Settled by the Chief of Staff (2026-12-12)

- Order: after CR-597, before the release CR (CR-611). CR-597 keeps its CSP scenario as `todo:` until this CR turns it on.
- The VS Code extension must keep its behaviour: same results for every schema it accepts. The choice of an eval-free validator (or another way) is the specification's to propose with its bundle size and any difference in supported keywords; a difference that narrows what an author can write is a question for the owner, not a quiet loss.
- The "no unsafe-eval" check must also cover what the embed bundle pulls from `node_modules`.
