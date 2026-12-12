# Answers

## Request (2026-12-12), from the Driver of CR-597 through the Foreman

- The sample application under the desktop CSP shows "Schema validation failed to run": Ajv builds its validator with `new Function`. The full finding is in `intake/request.md`.

## Settled by the Chief of Staff (2026-12-12)

- Order: after CR-597, before the release CR (CR-611). CR-597 keeps its CSP scenario as `todo:` until this CR turns it on.
- The VS Code extension must keep its behaviour: same results for every schema it accepts. The choice of an eval-free validator (or another way) is the specification's to propose with its bundle size and any difference in supported keywords; a difference that narrows what an author can write is a question for the owner, not a quiet loss.
- The "no unsafe-eval" check must also cover what the embed bundle pulls from `node_modules`.

## Settled after the spec (2026-12-12)

- One validator in both hosts: accepted. Two validators that can disagree are worse than one change, and the parity corpus against Ajv, with the stop rule (the CR lists the cases it cannot match for the owner and ships no difference), guards the extension.
- `ajv` stays a development dependency used only by the parity test: accepted.
- The extended "no eval" scan covers the package's own bundle with the `node_modules` it pulls in, not the engine bundles (Mermaid, draw.io, Excalidraw, PlantUML, Vega, KaTeX): they stay with the browser check of scenario 3, as CR-597 decided. The allowlist stays for occurrences that never run, nothing on the validation path.
