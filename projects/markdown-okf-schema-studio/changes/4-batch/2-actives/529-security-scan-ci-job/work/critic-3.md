# Spec critic, round 3 (2026-12-01)

Blocking
B1. The `conflicts` split gives 7 packages two version sets (click, jsonschema, mcp, pyee, rich,
sphinx, wrapt). Syncing `uv run` lines without `--group security` (justfile 215 release-tests, 578
bump, 586 version) swap the main .venv to the other set: semgrep then runs on click 8.5.0 /
jsonschema 4.26.0 / wrapt 2.5.1, against its pins (`uv pip check` shows 4 incompatibilities), and
local dev differs from CI. Evidence: the critic's scratch copy (scratchpad/uvtest).
Chief of Staff's decision: the `security` group also gets its own nested env `.venv/security/`
(`UV_PROJECT_ENVIRONMENT="$root/.venv/security" uv sync --only-group security`), like plugin-scanner.
The main env never includes either conflicting group, so `dev`/`dev-ci`/`update` keep their current
main `uv sync` line; detect-secrets and semgrep run with
`UV_PROJECT_ENVIRONMENT="$root/.venv/security" uv run --no-sync --project "$root" ...`;
`dev-ci security` syncs both nested envs; the summary script (stdlib only) runs from the security
env; CONTRIBUTING.md explains both nested envs. A check (unit test or proof) that the main env after
`just dev` has no semgrep/plugin-scanner and that `uv pip check` passes in each of the three envs.

Should fix
S1. The #556 comment lists "a manifest check" in the offline scan runnable through `just`.
Decision: `just security-scan` also runs `test_plugin_manifests.py` (it stays in `just check` too),
so the `security` job includes it; section 8's mapping updated.
S2. Section 3 "Resolution and environments" lists the 7 packages with two versions; section 8's
Dependabot line says a grouped `uv` update moves both version sets.

## Applied (spec-writer, 2026-12-01)

- B1: section 3 (seven forked packages, why no conflicting group in the main env, three-env check),
  4.2 item 4 (`.vscodeignore` covers both nested envs), 4.4 (main sync lines unchanged, the two
  nested sync lines in `dev`, `dev-ci security`, `update`; `dev-ci security` also runs `uv pip check`
  on both), 4.5 (groups, command forms), 4.6 (detect-secrets and semgrep from `.venv/security`), 4.7
  (summary run from the security env, stdlib only), 4.8 (job env), 9. The check is both a unit test
  and a proof: `test/build/test_workflows.py` guards that no justfile `uv sync`/`uv run` names
  `--group security` or `--group plugin-scanner` and that each nested sync sets its
  `UV_PROJECT_ENVIRONMENT`; proof 10 checks after `just dev` then `just release-tests` that the main
  env has none of the scan tools and `uv pip check` passes in all three envs, and that the scan still
  gives item 1's result. Verified on my own copy (scratchpad/uvprobe2): main env without
  semgrep/plugin-scanner, `.venv/security` (semgrep 1.187.0, jsonschema 4.25.1, click 8.4.2) and
  `.venv/plugin-scanner` (3.61.0), `uv pip check` clean in all three, the nested envs survive a
  syncing `uv run --group release`.
- S1: 4.4 (new bullet), 4.7 (summary input, line, failure, unit test), proof 1 (manifest line), proof
  10 (a broken manifest turns `ci-security` red), section 8 mapping. CI proofs renumbered 11 to 13.
- S2: section 3 lists the seven; section 8 "cannot be proved before the merge" says a grouped `uv`
  update moves both version sets, proved by the `security` job and `ci-static` on that PR.

## Contradictions and consequences (for the steering session)

- The manifest check needs `pytest` and `jsonschema` (`test_plugin_manifests.py` imports both). The
  `security` job has no main environment, so `pytest>=9.2.0` (the `docs` group's bound) is added to
  the `security` group; `jsonschema` already comes with semgrep (4.25.1 there, 4.26.0 in the main
  env). Checked: the 9 tests of `test_plugin_manifests.py` at 860e9424 pass from the security env
  of my copy (pytest 9.2.0, jsonschema 4.25.1); the Driver reruns them at the head. Checked: the lock still resolves and `uv pip check` passes in `.venv/security`.
- The manifest check reads the checkout, not the export (as in `just check`): in CI the two are the
  same; locally an uncommitted manifest edit is seen by this one check only.
- `sphinx` has three lock entries, not two (one split by Python version); listed as such.

## Chief of Staff (2026-12-01)

Accepted: `pytest>=9.2.0` in the `security` group for the manifest test; the manifest check reads the checkout. Spec final after 3 critic rounds.
