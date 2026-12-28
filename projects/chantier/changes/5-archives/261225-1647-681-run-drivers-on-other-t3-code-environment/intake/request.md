# Run Drivers on other T3 Code environments, allocated by the Foreman

# Run Drivers on the other T3 Code environments, allocated by the Foreman

Today every Driver runs on the user's one machine. On 2026-12-15 that machine could not carry batch-36 plus two other batches (Studio batch-15, okf-schema batch-02) and the user had to stop everything. T3 Code links other machines (environments); one is reachable, "mediacenter" (Linux, 8 CPU, 16 GB).

## The user's words (2026-12-15)

Principle: one Driver goes to one environment, for example the machine called "mediacenter".
Scope: the whole Driver runs on an environment (its session, worktree, tests and gate), not only the heavy commands.
Allocation: dynamic; the Foreman allocates an environment to each Driver according to the loads and the needs.

## Study findings (read-only; nothing run on any environment)

- Linked: battlestation (Windows, 16 CPU, 33 GB, CPU 97 % at the read), mediacenter (Linux, 8 CPU, 16 GB, idle, T3 server 0.1.16, no project registered there), a MacBook (unreachable). `delegate_task` accepts `target.environmentId`.
- Assumed to be one machine today: the Driver's worktree is made in the parent's checkout (`isolation: shared`); one surface server and writer per machine (`hub.lock`); `cli.run` runs in the server's planning folder and worktrees, and `gate` and `push` are refused through a profile; `cost`, `close`, `status --refresh` read this machine's T3 Code store, so a remote Driver's transcripts are not priced; briefs and facts carry absolute local paths; lease, `push` and `gate` assume a local worktree.
- Related P1: `a-maximum-of-active-workers-per-surface-` (cap per surface, not per machine).
- Not tried: anything on mediacenter (clone, `uv`, `gh`, host CLI and logins), network latency, cross-machine messages.
