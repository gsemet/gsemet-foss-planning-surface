## Summary

Add **T3 Code** (`t3code`) as a supported host alongside `claude` (Claude Code) and `copilot` (GitHub Copilot):

- **Detection & preflight:** detect `t3code` automatically from `T3CODE_THREAD_ID` ahead of Claude/Copilot environment variables (with explicit `CHANTIER_HOST` taking precedence), read `own_transcript("t3code")` from `T3CODE_THREAD_ID`, and support both direct and Foreman `preflight` checks without requiring a third agent wrapper directory.
- **Open multi-provider model configuration:** add `hosts.t3code` in `config/chantier.defaults.yml` (`model: inherit` for all 15 roles, `steering_wake: 15m`, `cache_ttl: 5m`, `ci_reruns: 1`), allow free-form `inherit`, `<model>`, or `<provider>/<model>` values in `playbook/models.py`, and render free-text inputs on open-model hosts in the web board Configuration page.
- **Host reference card, help topics, and proofs:** add `skills/chantier/references/hosts/t3code.json` (all 50 capabilities mapped to T3 Code MCP primitives), `docs/proofs/t3code.md` (with 11 capabilities proved in a live macOS T3 Code session and the rest marked `untested`), and `t3code` host-map entries in `skills/chantier/references/topics.json` + `topics/host-*-t3code.md`.
- **Skill exposure helper & docs:** add `scripts/install_t3code_skills.py` (`just install-t3code-skills`) to symlink the four skills into `~/.agents/skills/`, and update `docs/hosts.md` and `README.md`.
- **Liveness, costs, and board Griller boundaries:** track liveness/close by leases (like Copilot), report clearly that T3 Code multi-provider transcript cost pricing is not yet implemented, and refuse headless `board-griller` runs cleanly on `t3code`.

## Verification

- `just lint` (`ruff format --check`, `ruff check`, `mypy` strict on 538 files, `uv lock --check`, `biome check` on 188 files): passed.
- `just release-notes` & `just roles`: passed.
- `just test`: 2,857 passed (including new `test_t3code_host.py`); the single local failure (`test_writer_edges.py::test_an_lfs_push_that_cannot_reach_the_lfs_server_is_offline`) reproduces identically on `main` (`067362f1`) in this local macOS `git-lfs` environment.
- `just eval-dry-run`: all 26/26 cases passed (including all 6 `quiz-*` cases after updating `evals/kit/quiz.py` for `t3code`).

## Internal references

- Planning surface CR: `1-inbox/t3code-host-support`
