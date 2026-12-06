Head: 7078fc6d36128e31bf2fe2ee12bcb04a4e1d9341

Claims, each judged at 7078fc6d (worktree batch-12-CR-551, Windows host).

1. Unknown scope is refused, nothing run. `just ci-static unknown`
   -> stderr `ci-static: unknown scope 'unknown' (expected nothing or 'windows')`, `error: recipe ci-static failed with exit code 1`, shell exit=1; no check/step line printed.
2. `just ci-static windows` runs the OS-dependent steps only. Run by me, exit 0, 2m48s (check wall 159.8 s).
   Summary lists 14 steps: format, release-tests, compile, check-min-vscode, check-boundaries, check-limits, check-exports, check-markers, check-settings, clip-kit-test, release-notes-check, unit, contracts, security, all passed; `check-no-merge-commits: passed`; then `uv run --no-sync --group docs pytest sphinx/tests/test_sphinx_preview_mapping.py` -> `4 passed`; last line `ci-static: passed`.
   `grep -ciE "requirements-lint|npm audit|generate-report|okfreq"` of the log = 0 (no requirements-lint, no audit, no report).
3. New/adapted tests fail on origin/main's justfile and ci.yml, pass at head. Temp detached worktree of origin/main (36f5a11c) with the three head test files copied in:
   `pytest test/build/test_check_runner.py test/build/test_no_merge_commits.py test/build/test_workflows.py` -> `7 failed, 152 passed` (failed: 3 new ci-static scope tests, test_the_runner_leaves_out_the_steps_named_in_studio_steps_skip, test_static_jobs_run_their_scope_of_ci_static, adapted test_ci_static_runs_the_check_first_with_the_base_of_the_ci, adapted test_static_ci_target_runs_an_online_audit_of_production_dependencies).
   Same command at head: `159 passed in 49.76s`. Temp worktree removed afterwards.
4. CI at 7078fc6d (run 47684367811, `gh pr checks 614`): static pass 6m47s; static-windows pass 6m30s (baseline 487 s, -57 s, about -12%); checks pass 3s; security 1m40s; visual 1-4 pass; report pass.
   static-windows job log: `Run just ci-static windows`, then check-no-merge-commits passed, the 14 check steps (unit 257.7 s the longest, vs 279.4 s baseline), sphinx pytest, no `requirements-lint` line (grep count 0). The `npm audit` text at 18:19:32 is the dev-ci install notice, before the ci-static step.
5. Docs match: diff of AGENTS.md, CONTRIBUTING.md, docs/how-we-test.md vs origin/main names `just ci-static` (static) and `just ci-static windows` (static-windows, without requirements-lint, audit, requirements-report); ci.yml comment and run line match the spec; preflight still runs `just ci-static` (justfile line 709).

Notes for the Driver (not failures): the PR body says the duration figures are "measured by the first CI run" and does not give them; the spec asks for them in the PR body (6m30s vs 487 s; static 6m47s). Its Test plan boxes "New or changed tests" and "CI green" are unticked. I did not run the long gate; I cited the check runs above.

VERIFIED
