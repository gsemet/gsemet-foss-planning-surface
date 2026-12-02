# Verify CR-540

Head: 55f9b45176bdfaa83d7bc95dbd5dfec4adccbab8

All commands ran in the worktree `<worktree>` (batch-33-CR-540) at this head; `git status --short` was empty before and after. Paths with the home folder are shown as `<HOME>`. The long gate is waived (O-11, stack, validated by CR-548): none run. CI at 55f9b45: five checks green (as the brief says; not re-run by me).

## 1. The skill (55f9b45)
Commands: a python compare of the launch paragraph of `skills/configure/SKILL.md` and `skills/status/SKILL.md`; grep of the version and the links; `cat .github/plugin/plugin.json`.
Output:
- `launch para equal: True 2328` (identical 2,328-char paragraph).
- front matter `name: configure`; `chantier-version: 0.15.1` in the file; `__version__ = "0.15.1"` in `skills/chantier/scripts/cli/src/chantier/__init__.py`; `pyproject.toml` `version = "0.15.1"`.
- line 18 of the skill: ``Cards: `../chantier/references/`; CLI: `../chantier/scripts/cli/`.``
- `.github/plugin/plugin.json` `skills`: `./skills/chantier`, `./skills/chief-of-staff`, `./skills/configure`, `./skills/griller`, `./skills/status` (configure between chief-of-staff and griller). `.claude-plugin/plugin.json` lists no skills (unchanged, as the spec says); neither marketplace.json lists skills.
PASS.

## 2. The card (55f9b45)
Commands: read `skills/chantier/references/configure.md` whole; python link check of the skill and the card; grep of each required word in the card.
Output:
- six parts: `## 1. Read first` (playbook, host models, host ask-questions), `## 2. Ask` (1 Models, 2 Fallbacks, 3 Context size, 4 Not asked), `## 3. Restate, then ask for the yes`, `## 4. Write` (`hosts.<host>.roles.<role>.model`, `hosts.<host>.fallback`, `default`, `access`), `## 5. Show the result`, `## 6. When it applies` ("next batch"; "started from now on").
- word counts in the card: playbook 7, host models 1, host ask-questions 1, `hosts.<host>.fallback` 1, `hosts.<host>.roles.<role>.model` 1, default 3, access 1, restatement 2, yes 3, next batch 1, started from now on 1.
- links: `skills/configure/SKILL.md ../chantier/references/configure.md True`; card: `concepts.md True`, `topics/config.md True`; `concepts.md` has `## Starting an agent` (line 73) as the card quotes.
- no host tool named: the card names none (read whole; the guards in `test_card_homes.py` and `test_host_rows.py` pass, claim 5).
PASS. Observation (not a failure): the spec lists `topics/host-configuration-t3code.md` for an edit; no such file exists at this head (`ls skills/chantier/references/topics | grep -i host` shows none, no file mentions the name); the coder says so in `work/coder/r1.md`. Nothing to edit.

## 3. The host rows (55f9b45)
Command: `CHANTIER_HOST=<host> uv run --no-sync --project . chantier host models` and `... host skills`, for claude, copilot, t3code (all exit 0).
Output (quoted lines):
- claude models: "Accepted: `claude-opus-5-5` (Claude Opus 5.5), `claude-sonnet-5-5` (Claude Sonnet 5.5), `claude-haiku-5-5` (Claude Haiku 5.5); the name works too." then "This path was never tried for real here."
- copilot models: "Offered models: `skills/chantier/scripts/cli/src/chantier/playbook/copilot-models.json` (plugin root): each `id` (name in lower case), `name`, status, plans." then the never-tried sentence. `ls -l` of that file: 17073 bytes, it exists.
- t3code models: row `Models (proved)`, unchanged (names `orchestrator_capabilities`).
- skills rows: claude "`/chantier:chantier` ..., `/chantier:configure`, `/chantier:griller`, `/chantier:status`" (names the five commands, does not write the word "five"); copilot "The same five skills ... `skills/configure` ..."; t3code "The same five skills: ... `skills/configure` ..." under the header `The skills (untested)`. Each not-proved row ends "This path was never tried for real here."
PASS. Note: the Claude Code row lists five names without the word "five"; the count is carried by the list.

## 4. The five-skill ripple (55f9b45)
Commands and output:
- `scripts/version.py` line 39: `(ROOT / "skills" / "configure" / "SKILL.md", rf"^chantier-version: {V}$", 1),` once (the path is written as parts, so a grep of the joined path finds 0).
- `scripts/install_t3code_skills.py` line 12: `SKILLS = ("chantier", "chief-of-staff", "configure", "griller", "status")`; run with `--dest <scratchpad>/skills-dest --dry-run` (writes nothing; the dest folder was not created): five `would link ...` lines, in that order. Nothing of `~/.agents/skills/` touched.
- `grep -rniE "four skills|..."` over the repo excluding `.git`, `.venv`, `docs/proofs/`: two lines only, `AGENTS.md:346` ("in each of the four skills", the past measure sentence) and `skills/chantier/references/topics/config.md:3` ("Four layers, weakest to strongest": config layers, not skills). No "four skills" left.
- `AGENTS.md` lines 28-30: "`/chantier:configure` session's own edit of the project's `chantier.yaml`, after the user's yes (an agent's file edit, not the CLI's)".
PASS.

## 5. The fast tests (55f9b45)
Command: `uv run --no-sync --project . python -m pytest test_plugin_files.py test_launch_modes.py test_cli_stop.py test_host_rows.py test_card_homes.py test_brief_bytes.py test_t3code_host.py -q -p no:cacheprovider` (all under `skills/chantier/scripts/cli/tests/`), in the worktree.
Output: `149 passed in 36.65s`. The gate log the brief cites (check-55f9b451.log): `3138 passed, 39 skipped in 281.73s`; CI green on the five checks (brief).
PASS.

## 6. Dry walk of the card against `playbook` (55f9b45)
Command: `CHANTIER_HOST=claude uv run --no-sync --project . chantier --project <planning surface>/projects/chantier playbook` (read-only, exit 0); copilot and t3code also run.
Output (claude):
- first line: `playbook: projects/chantier/chantier.yaml, <repo>/chantier.yaml, valid, host claude` (copilot and t3code: `host copilot`, `host t3code`).
- each role's line, sixteen roles, e.g. `coder: agent=chantier:coder model=(its file's) escalation=opus (claude-opus-5-5, Claude Opus 5.5)`.
- `escalate: coder opus (claude-opus-5-5, Claude Opus 5.5); conflict-resolver opus (...); debugger opus (...)`.
- `fallback: (none)`.
- also `limits: specifying 4, markers 0; batch slots 4`, `long gate`, `timing`, `events` lines.
Every element the card asks the session to read is in the output. PASS. Observation (not a failure): on all three hosts a role's `model=` prints `(its file's)`, not a model name, while card 2.1 says "The recommendation for a role is the default `playbook` prints for it". The concrete default comes from `host models` (Claude: Opus 5.5 for the spec roles, Sonnet 5.5 for the others), which part 1 of the card also reads, so a session must join the two outputs.

## UNVERIFIED
The interview itself (a host's question tool, the free answer, the user's yes, the edit of `chantier.yaml`, the second `playbook`) cannot be run here: no host question tool and no real session. It is UNVERIFIED on Claude Code, Copilot and T3 Code, as the spec's Known gaps say; the PR keeps that gap and the T3 Code `skills` row stays `untested`. Not a claim.

VERIFIED
