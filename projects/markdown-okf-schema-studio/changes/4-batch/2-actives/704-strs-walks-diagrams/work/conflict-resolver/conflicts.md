# CR-704 rebase on origin/main (1b846272): done, 7 commits, head 0bf3978f, tree clean, nothing pushed
Gate: `CI= fnm exec -- just check`: passed (all 18 steps; unit 8799 pass, 0 fail, 93 skip, 1 todo).
Also: `requirements_log.py` unchanged; `just requirements-ids-check` passed; `just check-no-merge-commits` passed.
Also: compile, bundle, then `npm run test:walks` (STUDIO_REQUIRE_CHROMIUM=1): 47 pass, 0 fail, 1 skip (no JAR).
Unproven: the per-shard `timeout-minutes` expressions have not run on GitHub; CI of 746941d and 441826b0 is stale.
open: none

## Hunks

### 92940824, CHANGELOG.md, Unreleased
Both lines kept, CR-704 above CR-703 (newest first).

### 6c49c9ff, test/walks/bench.ts
- Imports: `node:os` kept (ours); `node:http` and `AddressInfo` dropped (main moved the server to `pageServer.ts`).
- Server: main's `openPageServer` reused; our `withheld` is a rejecting `read`, which it answers with 404, as before.
- Shutdown: main's `server.close()`, then our removal of the temporary workspace.
- Main's `vscodeWindow.ts` is another bench: no option of `bench.ts` is doubled.

### 6c49c9ff, requirements/guidelines/project.guidelines.md
- Both bullets kept: our simulated inputs of the walk bench, then main's workspace window bench.
- Shards listed: `rendering-core`, `diagrams`, `lifecycle-sync`, `trust-security`.

### 9dbb2be3, .github/workflows/ci.yml (acceptance job)
- Matrix: the four groups, in the order of `e2eGroups.ts`.
- Limits: main's 5 and 3 minutes (run 52125631064) for the other shards, ours for `diagrams` at this commit, 30 and 20,
  as `${{ matrix.group == 'diagrams' && N || M }}`. The step line merged without a marker to 20 for all: fixed.
- Beyond the markers: `test/build/test_workflows.py` reads the expression per shard (`_shard_minutes`).

### 9dbb2be3, docs/how-we-test.md
Both paragraphs kept (workspace window, PlantUML JAR walk); the four groups listed.

### 746941dd, .github/workflows/ci.yml
- `diagrams` 12 and 7 (run 52141737466), the others 5 and 3; one comment gives both sources.
- Beyond the markers: `ci.guidelines.md` rule 11 and the CONTRIBUTING.md sentence now give both sets of figures
  (they said 12 and 7 for every shard).
