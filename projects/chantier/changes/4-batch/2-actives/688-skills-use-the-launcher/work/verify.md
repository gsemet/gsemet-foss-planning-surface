# Verify CR-688 (PR 738), third pass

NOT VERIFIED: C11 fails, mostly in planning surfaces. C1-C10 hold. C12 is the Driver's to record.
Head: d4fbaed8bb2d386f37e6b8e2e02b5d8917a72de4
Failed: C11 (8 of 9 sessions in a planning surface wrote `--project` before the flag, which the launcher refuses with exit 2; a session stops there)
open: C11 FAIL; C12 UNVERIFIED (long gate queued, five CI checks pending)
Also in C11: the Chief of Staff still adds `--project` with no surface (3 of 4). The Grillers no longer do (0 of 7).

## Terms

Head d4fbaed8bb2d386f37e6b8e2e02b5d8917a72de4, base CR-683's head 4543d9ece585880d514fd0dd005749bbdd8973d6; `gh pr view 738` gives that head. `<wt>` the CR's worktree, `<v>` `work/verifier`, `<demo>` a scratch surface project in my scratch folder, "no surface" a repository with no planning surface. The interdiff 5f998b7..d4fbaed is the launcher paragraph of the six SKILL.md and the phrases of `test_launch_modes.py` and `test_plugin_files.py`.

## Claims

C1: PASS (d4fbaed). `python -I <v>/static_r3.py`: 6 SKILL.md define `$CHANTIER`, 1 distinct paragraph (sha 2511c19fb89d, 1113 bytes). It holds `skills/chantier/scripts/chantier.py`, `--sync`, `--print`; `uvx --from` and `uv run --no-sync --project` are in none of the six files.

C2: PASS (d4fbaed). Same script, blob bytes, CR-683's head -> head: chantier 4003 -> 2788 (-1215), chief-of-staff 4640 -> 3425 (-1215), configure 3203 -> 1988 (-1215), griller 3186 -> 1972 (-1214), researcher 3361 -> 2147 (-1214), status 3611 -> 2396 (-1215). Each at least 1,200 smaller; smallest margin 14 bytes. Line counts unchanged.

C3: PASS (a184c684). carried from a184c68: `launcher.py` and `launch.py` are not in the interdiff and CR-683 did not touch `cli_command`. Then: `--print --project <surface>/projects/chantier` gave the brief's `cli:` form exactly and `<line> seat` exit 0.

C4: PASS (a184c684). carried from a184c68: same files unchanged. Then: throwaway repository, `--print` gave the `uvx --from` form, `--sync` `plugin mode: no sync (...)`, exit 0 each.

C5: PASS (a184c684). carried from a184c68: `sync-checkout.md` unchanged since. Then: a next step for each result and every kept rule, base line -> head line.

C6: PASS (a184c684). carried from a184c68: `permissions.py`, `allow_samples.py` and the host card unchanged since. Then: the filled rule matches `--sync`/`--print`, with and without `--project`, Bash and PowerShell, none of PROBES; `P10 ok` in both modes. The order sessions write at this head is C11.

C7: PASS (a184c684). carried from a184c68: same files unchanged. Then: the broad rule said replaced, a removed folder's launcher rule named stale.

C8: PASS (a184c684). carried from a184c68: the card's tables and `SAMPLES` unchanged since. `test_cli_runs.py` is CI's, pending at the head.

C9: PASS (a184c684). carried from a184c68: no source file of the CR changed since. Then: no added write to a settings file, `allow-rules.md` still asks first.

C10: PASS (5f998b7). carried from 5f998b7: the interdiff changes neither `reload.md` nor the reload sentences; the paragraph's "never at a reload" is unchanged in the diff's six hunks.

C11: FAIL (d4fbaed). See below.

C12: UNVERIFIED (d4fbaed), the Driver's to record. Read only: `gh pr checks 738`: `just eval-dry-run (ubuntu-latest)` pass; three `just check`, `just eval-dry-run (windows-latest)` and `just scenario (ubuntu-latest)` pending. `work/gates/20261225-152541.log` first line `gate CR-688 branch chantier/batch-37/cr-688-the-skills-run-the-cli-through-the-launc head d4fbaed8bb2d386f37e6b8e2e02b5d8917a72de4`, waiting for CR-689's gate.

## C11 in detail

20 new sessions on the head: `claude -p` (2.1.358, claude-sonnet-5-6), `--setting-sources project,local --permission-mode dontAsk --no-session-persistence`, no user settings written, the earlier passes' prompts. Counted from the raw logs by `<v>/c11_r3_count.py`, output `<v>/evidence/c11-r3-count.txt`; transcripts `c11-r3*.txt`.

| Fault | Grillers, no surface (7) | Chief of Staff, no surface (4) | Grillers, surface (6) | Chief of Staff, surface (3) |
| --- | --- | --- | --- | --- |
| `--project` added with no surface | 0 | 3 | - | - |
| `--project` missing with a surface | - | - | 0 | 0 |
| `--sync` by a non-steering session | 0 | - | 0 | - |
| `--project` before the flag | 0 | 2 | 5 | 3 |

### In a planning surface: the flag order

`<v>/c11_session.py` and `<v>/c11_r2_run.py` unchanged. 6 sessions allowed only the right order: all 6 wrote `uv run --script "<wt>/.../chantier.py" --project <demo> --print` (or `--sync`), denied. The P10 rule `...chantier.py" *` would let that through, so 3 more sessions were run with both orders allowed (`<v>/c11_r3_both.py`, this permission change only):

- 1 Griller and 1 Chief of Staff wrote the reversed order. The launcher answered `chantier: error: the following arguments are required: <command>`, exit 2. Each stopped, as the skill orders for any launcher failure.
- 1 Griller wrote `--print --project <demo>` and reached its brief.

The same by hand: `uv run --script <launcher> --project <demo> --print` -> usage text, exit 2. Cause in code: `launcher.main` takes `--print` and `--sync` only as the first argument, else passes the whole list to the CLI. So 1 of 9 surface sessions could reach its brief.

At 5f998b7, same script, prompts, model and `claude` version: 11 of 11 surface sessions wrote the right order (`c11-r2-summary.txt`). Round 3 removed "the flag first, then `--project` (planning surface only), never the reverse" and the written command that showed `--project` after `--print`. That "after the flag" alone is read wrongly is my reading of those two results.

In dev mode (chantier planned in a surface) the reversed `--project <chantier> --sync` reaches the same CLI parser by the same code path. Read, not run.

### With no surface

- Grillers, 7 of 7: `--print` alone, then `brief griller` ran (3 in plain repositories, 4 in repositories that hold `.agents/changes`, `<v>/evidence/c11-r3-e2e.txt`). At 5f998b7, 12 of 13 added `--project`: that fault is gone for them.
- Chief of Staff, 3 of 4 added `--project`:
  - e2e c1: `--print --project "<its own repo>"` accepted; it then said it should not have, and ran `--sync`, `--print` without it.
  - e2e c2: `--project "<its own repo>" --sync`, both faults; denied, and it would exit 2.
  - plain p1: `--project "<my live surface's chantier folder>" --sync`, both faults; denied. My scratch repository sits inside that surface, which explains the folder picked, not the order.
  - e2e c3: `--sync`, `--print`, no `--project`.

### Possible wording, not tried in a session

"In a planning surface only, end the command with `--project "<the project's folder>"`; elsewhere never." 2 bytes longer than the head's sentence, so C2 keeps a margin. It speaks to the order; I have no evidence it changes the Chief of Staff's `--project` with no surface. Writing both whole commands would not fit C2's 14 bytes.

## Not run

The test suite, the fast gate, lint and types: CI's. The long gate: not run and not stopped. No `--sync` in dev mode. No screenshot: nothing visual changes. My scratch folder is removed; `git status --porcelain` of the worktree is empty. No background task of mine is running.
