# CR-728 description check: VERIFIED

Result: VERIFIED. D1 is fixed and the applied wording lines add no false claim.
Head: 55bce02297802d21a2e7e5b09c648d91ddd64a63
open: none

Short pass on the posted text: PR 874 body, equal to `work/pr-body.md` (only a final newline differs). Against the copy checked before (`work/scratch/pr-body.checked-1.md`), four text lines changed. Paths are relative to `work/`. The first pass's other checks (look, figures, sections) are carried from 55bce02: same head, those parts of the text are unchanged.

## D1 passed: Test plan "Local gates" (judged at 55bce02)

As posted: "`just check` at 95ea213 (55bce02 only extends one existing test)".

- `git diff --stat 95ea2139..55bce022`: one file, `test/session/commentWorkerHosts.test.ts`, +19 -9.
- `git diff 95ea2139..55bce022 | grep -nE '^[+-]\s*(test|it)\('`: no output, so no test added or removed.

## Wording lines applied (judged at 55bce02)

- Deliverables, "Measured before the last rebase": the Node figures come from the `coder/perf/` logs, which the first pass checked; no figure changed.
- Deliverables, "was 3115 to 6943 ms before and 250 to 825 ms after": a rephrasing, same figures.
- Impacts, VS Code: `src/node-services/renderWorker.ts` `failed()` rejects the job of a ready worker that dies, counts it, and calls `disable` at `MAX_CONSECUTIVE_CRASHES = 3`; a `done` message resets the count; once disabled, `submit` runs comment jobs through `inProcess`, on the extension host thread. The count covers renders and comment jobs.
- Impacts, web Studio: `src/host-memory/endpointRenderer.ts` `onError` stops the worker and rejects the job with "The render worker stopped"; there is no in-process path. The text claims the fallback for VS Code only.
