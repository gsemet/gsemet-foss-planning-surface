# CR-687 matrix probe r2: the `workers:` line

Head: 029ff381338e91d814ca202a4d637ab10868f2d4
Committed, not pushed. No verdict, no gate. All cells hold; open: none.
All cells below are judged at 029ff381338e91d814ca202a4d637ab10868f2d4.

## Method

- `work/scratch/m2/probe.py <worktree> <host> <name>`: one plain git repository per host under `work/scratch/m2/`, each with a bare local origin.
- Environment: `CHANTIER_HOST=<host>`, `CHANTIER_ROOT=<that repository>` (also the working folder), its own `HOME` and `CHANTIER_CONFIG_HOME` (no user file).
- Flow, by the worktree's launcher (`uv run --script <worktree>/skills/chantier/scripts/chantier.py`, plugin mode): `file a`, `file b`, a spec in each, `open <a> <b> --default-branch main`, `foreman set local_foreman_t --epoch 1`, `take CR-101 --note why --epoch 1`, `brief cr-driver CR-101 --lease 1 [options]`, `round CR-101 --lease 1`, `handoff CR-101`.
- The Driver's line is read from the brief file. To run it, `$CHANTIER` is that brief's `CLI ($CHANTIER):` prefix (`uvx --from "<worktree>" chantier --skill "<worktree>/skills/chantier"`), only `<role>` is replaced, and Git Bash runs it.
- Full output (home folder masked): `matrix-r2-t3.log`, `matrix-r2-claude.log`, `matrix-r2-copilot.log`, beside this file.

Below, `ROLES` = `(roles: coder, conflict-resolver, debugger, inspector, investigator, verifier)`, and `W` = `workers: $CHANTIER brief <role> CR-101 --batch batch-01 --lease 1 --hold`.

## M1 T3 Code, Driver's brief, options passed by the parent: exact values, and the line runs: PASS

Command (shipped defaults): `brief cr-driver CR-101 --lease 1 --provider claudeAgent` with `--offered` for each of `codex/gpt-6.1-terra`, `claudeAgent/claude-sonnet-5-6`, `claudeAgent/claude-opus-5-6`, `claudeAgent/claude-haiku-4-5`, `claudeAgent/claude-fable-5-2`, `codex/gpt-6.1-sol`, `codex/gpt-6.2-astra`, `copilot/claude-opus-5.6`, `codex/unlisted` (called `FULL` below). Exit 0.

```text
W --provider claudeAgent --offered codex/gpt-6.1-terra --offered claudeAgent/claude-sonnet-5-6 --offered claudeAgent/claude-opus-5-6 --offered codex/gpt-6.1-sol --offered codex/gpt-6.2-astra --offered copilot/claude-opus-5.6 ROLES
```

The three pairs no listed role can start on (haiku, fable, unlisted) are left out, and `copilot/claude-opus-5.6` keeps its provider's spelling.

The line with only `<role>` filled in, for each role listed (command: the line above from `brief` to the last `--offered`):

| Role | Exit | Printed | Model of the start block | Same start block as `FULL` |
|---|---|---|---|---|
| coder | 0 | `step: coder recorded` | claudeAgent/claude-sonnet-5-6 | yes |
| conflict-resolver | 0 | `step: conflict-resolver recorded` | claudeAgent/claude-sonnet-5-6 | yes |
| debugger | 0 | `step: debugger recorded` | claudeAgent/claude-sonnet-5-6 | yes |
| inspector | 0 | `step: inspector recorded` | claudeAgent/claude-sonnet-5-6 | yes |
| investigator | 0 | `step: investigator recorded` | claudeAgent/claude-sonnet-5-6 | yes |
| verifier | 0 | `step: verifier recorded` | claudeAgent/claude-sonnet-5-6 | yes |

`log CR-101` after them: one `phase` event per role, each with a `lease lease=1 minutes=45`, no `phase` typed.

Same cell with a configured list or an inherited Driver (`chantier.yaml`, `hosts.t3code.roles`). Each line was run for the six roles: 18 runs, all exit 0, each start block equal to the one `FULL` gives with the same `--provider` (none where the line has none).

| Configuration | Parent passed | `--provider` in the line | Note |
|---|---|---|---|
| `cr-driver: inherit`, `coder: [codex/gpt-6.1-sol, claude-sonnet-5-6]` | `--provider codex`, `FULL` | `codex` | coder starts on `codex/gpt-6.1-sol` |
| `cr-driver: inherit` | `FULL`, no `--provider` | left out | |
| `coder: [codex/gpt-6.1-sol, claude-sonnet-5-6]` | `--provider codex`, `FULL` | `claudeAgent` (the Driver's model) | coder starts on `codex/gpt-6.1-sol` |

The six `--offered` words are the same as above in the three lines.

## M2 T3 Code, Driver's brief, no option passed: placeholders and where to find the values: PASS

Command: `brief cr-driver CR-101 --lease 1`, exit 0.

```text
W --provider <provider> --offered <provider>/<model> (roles: coder, conflict-resolver, debugger, inspector, investigator, verifier; provider and offered: your brief's `workers:` line, else `$CHANTIER host models`)
```

`host models`, run in the same project: exit 0, says the values come from `orchestrator_capabilities` (`--offered` once per model of an enabled provider, `--provider` the thread's own instance).

With `--provider claudeAgent` and no `--offered`: exit 0, the same placeholder line.

## M3 T3 Code, `take`: placeholders and where to find the values: PASS

Command: `take CR-101 --note why --epoch 1`, exit 0. Its `workers:` line is the M2 line, character for character.

## M4 T3 Code, `round`: placeholders and where to find the values: PASS

Command: `round CR-101 --lease 1`, exit 0. Its `workers:` line is the M2 line (also after a Driver's brief that carried exact values).

## M5 T3 Code, `handoff`: placeholders and where to find the values: PASS

Command: `handoff CR-101`, exit 0. Its `workers:` line is the M2 line.

## M6 Claude Code, `take`, Driver's brief, `round`, `handoff`: neither option: PASS

Commands: as M3, M2, M4, M5, on a project opened with host `claude`; all exit 0. Each of the four prints:

```text
W (roles: coder, conflict-resolver, debugger, inspector, investigator, verifier)
```

No `--provider`, no `--offered`, no `host models`.

- Options passed by the parent: `brief cr-driver CR-101 --lease 1 --provider claudeAgent --offered claudeAgent/claude-sonnet-5-6`, exit 2, `error: --offered and --provider are for T3 Code only: this host is Claude Code`.
- The Driver's line run for the six roles: all exit 0, `step: <role> recorded`.

## M7 Copilot, `take`, Driver's brief, `round`, `handoff`: neither option: PASS

Commands: as M6 on a project opened with host `copilot`; all exit 0, the same line as M6 in the four places.

- Options passed: exit 2, `error: --offered and --provider are for T3 Code only: this host is Copilot`.
- The Driver's line run for the six roles: all exit 0, `step: <role> recorded`.

## Outside the matrix

- Not probed: the `pruning-driver` and `release-driver` briefs, and a copy of the line into PowerShell.
- In M2, the hint's first source (`your brief's workers: line`) is that very line; the values then come from `host models`. This is the specification's wording.
- Read in `commands/brief_start.py` (`worker_options`), not probed: when no offered pair matches any listed role, all pairs are kept (`pairs or offered.pairs`) rather than left out.
