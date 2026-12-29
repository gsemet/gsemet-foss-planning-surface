# Answers

Asked by the Chief of Staff on 2026-12-29, answered by the owner.

**Q.** The measured implementation renders a small document directly in the extension host while the
render worker is not ready. A worker can be stopped when a render hangs; the extension host cannot.
How is it delivered?

**A.** Keep the worker (recommended option). Remove the direct render, keep the other gains, start
the worker as early as possible and measure again. The gain will be smaller, by an amount not yet
measured.

Delivered as a change request of batch-16.

## Spec writer's questions, decided by the Chief of Staff (2026-12-29)

1. The first preview is the limit for starting the worker.
2. Keeping `main`'s settings watcher is right: the branch's change is not a gain.
3. Baseline method: cold VS Code 1.151.1, a fresh user-data and extensions profile per run, the
   built-in npm extension disabled; workspace root a clone of the public `pingdotgg/t3code`
   repository, document its `CONTRIBUTING.md` (147 lines, 6.4 KB); side preview and custom editor
   measured apart, to first contentful paint, medians of 3 to 5 runs.
4. A simulated host is enough for the remote and virtual cases.
