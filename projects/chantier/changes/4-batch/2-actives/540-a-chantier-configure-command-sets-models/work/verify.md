# Verify CR-540

Head: a58ca183f9d8b0de043a31664209a426b6dc351d

This is the re-verification at a58ca18 after the restack move `55f9b45..a58ca18` (conflict, inspector approved), after the PR description was corrected. Commands ran in the worktree (batch-33-CR-540) at this head; `git status --short` was empty. Paths with the home folder are shown as `<HOME>`. The long gate is waived (O-11, stack, validated by CR-548): none run. `git ls-remote origin <branch>` returns `a58ca183f9d8b0de043a31664209a426b6dc351d`, and `gh pr view 516 --json headRefOid` returns the same: the pushed head. The earlier pass (VERIFIED at 55f9b45, kept in git history of this folder) is not carried by name below: each claim is re-judged at a58ca18.

## 1. The move changed nothing of the CR's own patch but the brief-size ceilings (a58ca18)
Command: `git diff 55f9b45~1 55f9b45 > old.patch; git diff a58ca183~1 a58ca183 > new.patch; diff <(grep -E '^[+-][^+-]' old.patch) <(grep -E '^[+-][^+-]' new.patch)` (scratchpad, outside the CR).
Output: the only differing changed lines are in `test_brief_bytes.py`: the old patch had the docstring clause "(CR-540)" and `"chief-of-staff": 26_800`, `"foreman": 24_600`; the new patch has none of them. Every other added or removed line is identical (skill, card, host rows, five-skill ripple, tests). `git diff --stat a58ca183~1 a58ca183 -- .../test_brief_bytes.py` is empty. `conflicts.md` says the same (kept HEAD's figures 9_100 / 5_700 / 6_800).
PASS.

## 2. The skill and the card (a58ca18)
Command: read `skills/configure/SKILL.md` and `skills/chantier/references/configure.md` whole at the head.
Output: front matter `name: configure`, `icon`, `color`, a `description`; `chantier-version: 0.15.1`; the `$CHANTIER` paragraph; `Cards: ../chantier/references/`; `CLI: ../chantier/scripts/cli/`; the body says no role, seat, epoch, lease or brief, any session, one file after the yes, reads only `configure`. The card has the six parts of the specification in order: 1 Read first (`playbook`, `host models`, `host ask-questions`, exit 2 stops with the exact text), 2 Ask (Models, Fallbacks, Context size, Not asked), 3 Restate then yes, 4 Write (`hosts.<host>.roles.<role>.model`, `hosts.<host>.fallback`, `default`, no commit or push, `$CHANTIER access`), 5 Show the result, 6 When it applies ("next batch", "started from now on"). It names no host tool. Its two links (`concepts.md`, `topics/config.md`) resolve; `concepts.md` has `## Starting an agent` (line 73), which at this head says the fallback list is read live and names the user's `fallback` list for a limit.
PASS.

## 3. The card against the part (a) pieces the stack brought in, at this head (a58ca18)
Commands, in a scratch project `work/scratch/proj` (its own `git init`; no `--project`, `$CHANTIER` not used as printed; the scratch folder is removed at my end): write a `chantier.yaml` as the card says, then `CHANTIER_HOST=<host> uv run --no-sync --project <worktree> chantier playbook`.
Output:
- claude, `roles.coder.model: claude-haiku-5-5` and no fallback: `coder: agent=chantier:coder model=haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository] escalation=opus ...`, `fallback: (none)`, exit 0.
- claude, `fallback: [claude-sonnet-5-5, claude-haiku-5-5]`: `fallback: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5), haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository]`, exit 0 (the `[repository]` mark is the layer name the card's step 5 relies on).
- t3code, `fallback: [claude-sonnet-5-5]`: `fallback: claude-sonnet-5-5 (claude-sonnet-5-5, claude-sonnet-5-5) [repository]`, exit 0.
- t3code, `fallback: [inherit]`: `playbook: the configuration (chantier.yaml) is not valid (1 problems)` / `chantier.yaml:4: hosts.t3code.fallback: "inherit" is the parent's own model on T3 Code: a fallback names another model`, exit 2 (the card's "never `inherit` on T3 Code" and its exit-2 rule).
- claude, `fallback: default` and `roles.coder.model: default`: `fallback: (none)`, coder back to `model=(its file's)`, exit 0 (the card's `default` for a value taken back).
- The live project (`--project` of the planning surface, read-only, exit 0) on claude, copilot and t3code prints `playbook: ..., valid, host <host>` and `fallback: (none)`.
- `host ask-questions` (claude): "at most 4 questions per call, at most 4 options per question, plus its own free answer".
PASS. Observation (not a failure, as in the earlier pass): a role's `model=` prints `(its file's)` when no model is set, so the "default" the card says `playbook` prints is read together with `host models`.

## 4. The host rows and the five-skill ripple (a58ca18)
Command: `git diff a58ca183~1 a58ca183 -- skills/chantier/references/hosts`; `scripts/install_t3code_skills.py --dest <CR folder>/work/scratch/skills-dest --dry-run`; `grep -rniE "four skills" . --exclude-dir=.git --exclude-dir=.venv --exclude-dir=proofs`.
Output: claude `models` row gains "Accepted: `claude-opus-5-5` (Claude Opus 5.5), `claude-sonnet-5-5` ..., `claude-haiku-5-5` ..."; copilot `models` row names `skills/chantier/scripts/cli/src/chantier/playbook/copilot-models.json`; the three `skills` rows name `configure`, t3code's mark goes `proved` to `untested`; the install script's dry run prints five `would link` lines in the order chantier, chief-of-staff, configure, griller, status and creates no folder; "four skills" remains only in `AGENTS.md:347` (the past measure the specification keeps) and as the negative assertion in `test_card_homes.py:276`.
PASS.

## 5. `just check` at the head (a58ca18)
Command: `just check` in the worktree at `a58ca183f9d8b0de043a31664209a426b6dc351d`, `git status --short` empty before; output in `work/scratch/just-check-a58ca18.log`.
Output: exit 0; `3283 passed, 39 skipped in 257.77s (0:04:17)`; `release-notes: docs/release-notes/2026-11-23-v0.15.1/release-notes.md ok`; biome `Checked 191 files ... No fixes applied`. (This is this Windows machine; the pipeline's ubuntu and windows `just check` and `just scenario`, `just eval-dry-run` are green at the head per `gh pr view 516 --json statusCheckRollup`, macOS IN_PROGRESS at my read.)
PASS. The long gate is waived (O-11, stack, validated by CR-548): none run.

## 6. The PR description (a58ca18), re-judged
Command: `gh pr view 516 --json body -q .body` compared with `pr-body.md` (`diff`: identical but a trailing blank line); `grep -n "STALE\|26,800\|brief_bytes\|55f9b45\|6324ed0\|a58ca18" pr-body.md`; `git diff --name-only 508b9e9a a58ca183 | grep -c brief_bytes`; `git ls-tree -r --name-only HEAD | grep -c host-configuration-t3code`.
Output: the posted body no longer claims the brief-size ceilings: `test_brief_bytes.py` is named only in the test-plan line as a test the verifier ran (not as a change) and as dropped in the move; the diff against the base has 0 `test_brief_bytes.py` files; Changes lists the same files as `git diff --stat` (skill, card, three host rows, plugin.json, install script, justfile, version.py, SKILL.md, README, tutorial, hosts.md, agents-and-models.md, CONTRIBUTING, AGENTS.md, five test files); each proof names its SHA (`a58ca18`, `6324ed0` for the conflict-resolver's check, `55f9b45` and `fd6529a` with `carried from` and the reason); no `STALE`; Known gaps carries a bullet for the `**UNVERIFIED:**` claim, the T3 Code `untested` row, the dormant context step, and the absent `topics/host-configuration-t3code.md` (confirmed: 0 files at the head). The boxes Local gates, Verified and CI are left unchecked on purpose and say so: the `just check` of claim 5 is a verifier's run at the head and is recorded here, and the macOS job was still running at my read. The description's "five test files" matches the diff (`test_plugin_files`, `test_launch_modes`, `test_cli_stop`, `test_host_rows`, `test_card_homes`).
PASS. Observation for the Driver, not a failure: the Local gates box can be ticked now with `just check` at `a58ca18` (3283 passed, 39 skipped), citing this note.

## UNVERIFIED
The interview itself (a host's question tool, the free answer, the user's yes, the edit of `chantier.yaml`, the second `playbook`) cannot be run here: no host question tool and no real session. UNVERIFIED on Claude Code, Copilot and T3 Code, as the specification's Known gaps say and the PR keeps. Not a claim.

The CR's code, card, host rows, tests and the PR description do what the specification says at a58ca18.

VERIFIED
