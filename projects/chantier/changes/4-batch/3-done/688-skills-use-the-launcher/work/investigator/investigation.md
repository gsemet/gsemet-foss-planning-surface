# CR-688 investigation (base 938b345f)
- Smallest change: a short launch paragraph in six SKILL.md, `--sync` for steps 1-4 of sync-checkout.md, one launcher allow rule, docs and tests. `launcher.py`, `launch.py`, hooks unchanged (no `just mod`).
- Questions for the user: open: none.
- R1 The scenario's broad-rule check breaks (not in the spec)
- R2 Tests break, one of them not in the spec's list
- R3 C2 leaves about 230 bytes of headroom
- R4 The launcher rule needs one SAMPLES row per mode
- R5 A holder listing failure now stops the session start
- R6 `--project` is needed in both launcher calls, the sync card's too
- R7 The `uv sync` rules and the wording around them lose their caller
- R8 The batch's closing eval can meet a prompt before the rule is accepted
- R9 C11 needs a session that loads the head, away from the live surface

## Files and entry points
Entry point: `skills/chantier/scripts/chantier.py` -> `launcher.py` `main` (`--print`, `--sync`). `launch.py` already has `launcher_line` and `launcher_rule`.

1. `skills/<s>/SKILL.md`, one line each (`chantier`:15, `status`:15, `configure`:16, `griller`:16, `researcher`:16, `chief-of-staff`:18): spec section 1's paragraph. `griller` and `researcher` reload line "with no uv sync" -> no `--sync`.
2. `skills/chantier/references/sync-checkout.md`: intro and steps 1-4 become the `--sync` call and its results; the holder, offer, restart and failure text stays. `references/reload.md`: no `--sync`, `--print` allowed.
3. `skills/chantier/scripts/cli/src/chantier/commands/allow_samples.py`: two rows, `fill_rule`, `fill_sample` (`RECOMMENDED_ALLOW` follows). `commands/permissions.py` `_stale`: a launcher-rule pattern (the "replaced by" comes from the rows). `references/hosts/claude-code.md` (rules table, capability row in SAMPLES order, JSON block), `references/topics/host-allow-broad.md`, `docs/proofs/claude-code.md`.
4. `CONSTITUTION.md`, "The package and how it runs" (the spec names the `AGENTS.md` bullet, but 938b345f moved its text here), `CONTRIBUTING.md`, `docs/protective-rules.md` row B19 (quotes the old sentence).
5. `skills/chantier/scripts/cli/tests/`: `test_launch_modes.py`, `test_cli_stop.py`, `test_plugin_files.py`, `test_command_names.py`, `test_allow_rules.py`; `scenario/run_scenario.py`.

## Risks
### R1 The scenario's broad-rule check
`scenario/run_scenario.py:1221-1237` maps `uv run --script * *` to None and counts "no chantier command needs it". With the launcher rows P10 says "replaced by" the launcher rule. Map it to `launcher_rule` (import it), else the long gate fails.

### R2 Tests
- `test_command_names.py:113` takes the line starting `4. With any holder`: it fails once the steps collapse. Not in the spec's list.
- `test_plugin_files.py:393-396` wants the `uv sync --locked --check` line in five SKILL.md. It leaves the skills; keep the command and rule asserts.
- `test_launch_modes.py` wants `uv run --no-sync --project`, `uvx --from`, the old first words and the dev-mode requirement in `skills/chantier/SKILL.md`. `test_cli_stop.py` wants the old stop sentence.

### R3 Sizes
The paragraph is 2,329 bytes in all six; the spec draft is about 896 (saves about 1,433; C2 needs 1,200 per file). Other value taken from the old size: `CONSTITUTION.md` "about 2.3 KB in each of the four skills".

### R4 Allow rule rows
`permissions.py` `_advice` keeps only samples with `s[1] == mode` and capability `batch`: an "any" row would never be named as the replacement. Add a `dev` and a `plugin` row with the same rule (`RECOMMENDED_ALLOW` dedups). Edge, as specified: in plugin mode a launcher rule for chantier's dev checkout is named stale although its folder exists.

### R5 Listing failure
`--sync` exits 1 when it cannot list holders; that is an ordinary failure, so a stop at session start. The card says so; the launcher does not change.

### R6 Surface
By reading `launcher.py`: without `--project` in a multi-project surface the launcher can decide plugin mode, and `--sync` then prints "no sync" with exit 0. The command written in `sync-checkout.md` carries it too.

### R7 `uv sync` rules
No card makes an agent type `uv sync` after this (the launcher runs it itself). The two rules stay (out of scope). Reword "(the skills' `$CHANTIER` paragraph)" and "the steering session's checked sync" in `hosts/claude-code.md` and `docs/proofs/claude-code.md`, and check the `allow_samples.py` comment on commands the cards make agents write. The card must also say the launcher rule lets through every chantier subcommand and dev mode's sync.

### R8 Closing eval
`evals/kit/setup.py:360-376` writes only merge and release rules; the run relies on the user's settings for the CLI. Offer the launcher rule (written on the user's yes only) before the eval, else its start may wait on a prompt. `evals/kit/audit.py` `CLI_CALL` will count a launcher call as a CLI call; its subcommand checks do not match `--print` or `--sync` (read, not run).

### R9 C11
The installed plugin loads from the main checkout, so the session must load the worktree (for instance `claude --plugin-dir <worktree>`, not tried). Do not start a Chief of Staff on the live chantier surface (batch-37 holds its seat): use a throwaway repository (plugin mode). If no such session can be started, say C11 is unproved.

## Questions for the user
None. The new allow rule is accepted (`02-answers.md`, owner's answer). Steering-only sync and the stack order are the Chief of Staff's defaults; CR-676 (35cb2da4) and the `AGENTS.md` move (938b345f) are already in the base.

## Evidence plan
Kind: agent instructions (text) and one CLI advice behaviour (P10). Nothing visual changes, so no screenshot; quote text before and after, real paths replaced by `<plugin root>`.

- C1, C2, C10: `wc -c` per SKILL.md, before 4023 (`chantier`), 4666 (`chief-of-staff`), 3225 (`configure`), 3208 (`griller`), 3383 (`researcher`), 3640 (`status`), and after; the new paragraph and reload texts quoted.
- C3: `--print` from the head in dev mode equals the brief's `cli:` form, then `<line> seat` runs. Baseline checked here: `--print --project <surface project>` from the main checkout matched the brief's `cli:` character for character. `--sync` was not run.
- C4: real `--print` and `--sync` on a non-chantier project (the scenario's `launcher_modes` does this).
- C5: a table of each `--sync` result and its next step; each kept rule with its line before and after.
- C6-C9: P10 lines per mode on base and head from `test_allow_rules.py` and the scenario's preflight block; `test_cli_runs.py` for card against SAMPLES; no settings write without a yes.
- C11: see R9; show the `--print` and `--sync` commands the session ran and whether the host prompted.
- C12: the PR's Linux and Windows checks and the long gate `scenario` at the head.
- Cannot be shown: Copilot and T3 Code sessions; how auto mode matches the new quoted rule beyond what the C11 session shows; macOS before the merge.
