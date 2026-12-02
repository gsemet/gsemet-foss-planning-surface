# Eval setup, sandbox and runbook fit a T3 Code run

The eval's setup, the audit's start and the sandbox do not fit a T3 Code run. Eval run 6 (T3 Code, 2026-12-02) report: PR 536. This is the second half of the eval-audit CR (`eval-audit-reads-a-t3-code-run-right-and` keeps the audit's readers); it holds the runbook, setup and sandbox points.

1. The audit's start command and its `## Cost` section: the audit calls the CLI through `uv run --locked`, which tries to rebuild the checkout's venv and fails (os error 32) when the venv's `chantier.exe` is held. The audit calls the CLI with `sys.executable -m chantier cost` (a child process, no uv, no global state shared), and the README and RUNBOOK command is `uv run --no-sync --project <checkout> python evals/kit/audit.py ...`, with `uv sync --locked --check` (exit 0) first; an outdated venv is a stop, said so.
2. The sandbox's `ci` workflow gets a `workflow_dispatch` trigger (a head with no check after GitHub Actions' incident of run 6): the operator runs `gh workflow run ci --ref <head branch>` once per head that has no check after 5 minutes; sandbox only; the kit's build records the new base (`sandbox.py build --record`, `sandbox.json`) and `reset --yes` applies it, on the owner's yes.
3. The stale uvx build: uvx caches the checkout build by version, so a code change with no version bump gives `unknown field commands` at the operator's start. The setup step runs `uvx --refresh --from <checkout> chantier --version`, without touching the main checkout's files; the Driver proves on this machine that it refreshes, else the CR stops and says so.
4. The real-foreman runbook's T3 Code budget: opening $30, one raise to $45, a second ask drops the CR (run 6 needed $30 for 5 CRs; run 4: $9.88).
`just eval-dry-run` owed.
