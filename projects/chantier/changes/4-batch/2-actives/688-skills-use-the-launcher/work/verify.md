# Verify CR-688 (PR 738), second pass

NOT VERIFIED: C11 fails in ordinary repositories. C1-C10 hold. C12 is the Driver's to record.
Head: 5f998b7163074c0e3b294373fdd09b353d76f5ca
Failed: C11 (the head's paragraph makes sessions in a repository with no planning surface pass `--project`, and `$CHANTIER` then reads `<repo>/.repo` and `<repo>/changes`)
open: C11 FAIL; C12 UNVERIFIED (all six CI checks pending, long gate queued)
The two faults of the first pass are gone: no Griller asked `--sync` (0 of 21), no `--project` before the flag (0 of 31).

## Terms

Head 5f998b7163074c0e3b294373fdd09b353d76f5ca, base CR-683's head 4543d9ece585880d514fd0dd005749bbdd8973d6; `gh pr view 738` gives that head, draft, open. `<wt>` the CR's worktree, `<v>` `work/verifier`, `<demo>` a scratch surface project in my scratch folder, "ordinary repository" one with no planning surface (in-project layout). Carried claims: the interdiff is the round 2 commit (the paragraph in six SKILL.md, `test_launch_modes.py`, `test_plugin_files.py`) and the rebase (byte totals in `test_help_topics.py`).

## Claims

C1: PASS (5f998b7). Python over `git show` of each SKILL.md: 6 files, one paragraph each, one distinct text (sha cd95e687deb0, 1123 bytes, was 2328). It holds `skills/chantier/scripts/chantier.py`, `--sync`, `--print`; `uvx --from` and `uv run --no-sync --project` are in no file.

C2: PASS (5f998b7). Blob bytes, CR-683's head -> head: chantier 4003 -> 2798 (-1205), chief-of-staff 4640 -> 3435 (-1205), configure 3203 -> 1998 (-1205), griller 3186 -> 1982 (-1204), researcher 3361 -> 2157 (-1204), status 3611 -> 2406 (-1205). Each at least 1,200 smaller; the smallest margin is 4 bytes. Line counts unchanged.

C3: PASS (a184c684). carried from a184c68: `launcher.py` and `launch.py` unchanged since; CR-683 touched `plugin_files.py` only in `config_warnings`, not `cli_command`. Then: `--print --project <surface>/projects/chantier` gave the brief's `cli:` form exactly and `<line> seat` exit 0.

C4: PASS (a184c684). carried from a184c68: same files unchanged. Then: throwaway repository, `--print` gave the `uvx --from` form, `--sync` `plugin mode: no sync (...)`, exit 0 each. This is the launcher called with no `--project`; what sessions of the head type there is C11.

C5: PASS (a184c684). carried from a184c68: `sync-checkout.md` unchanged by round 2 and by CR-683. Then: a next step for each result and every kept rule, base line -> head line.

C6: PASS (a184c684). carried from a184c68: `permissions.py`, `allow_samples.py` and the host card unchanged since. Then: the filled rule matches `--sync`/`--print`, with and without `--project`, Bash and PowerShell, none of PROBES; `P10 ok` in both modes. The head's paragraph keeps the flag first, inside that rule.

C7: PASS (a184c684). carried from a184c68: same files unchanged. Then: the broad rule said replaced, a removed folder's launcher rule named stale.

C8: PASS (a184c684). carried from a184c68: the card's tables and `SAMPLES` unchanged by round 2 and CR-683. `test_cli_runs.py` (changed by CR-683) is CI's, pending at the head.

C9: PASS (a184c684). carried from a184c68: no source file of the CR changed since. Then: no added write to a settings file, `allow-rules.md` still asks first.

C10: PASS (5f998b7). `git grep` at the head. Paragraph, six files: "first runs the command with `--sync` in place of `--print`, never at a reload". `reload.md` line 3: "no order, `take`, heartbeat, Driver, message, `--sync` or `uv sync`". griller: "run the brief again, with no `--sync`"; researcher: the same "with your study's folder, with no `--sync`"; chantier and chief-of-staff keep only the `$CHANTIER` paragraph and named rules; configure and status have no reload sentence.

C11: FAIL (5f998b7). See below.

C12: UNVERIFIED (5f998b7), the Driver's to record. Read only: `gh pr checks 738`: the three `just check`, two `just eval-dry-run` and `just scenario (ubuntu-latest)` all pending. `handoff CR-688`: long gate not passed; `work/gates/20261225-145512.log` first line `gate CR-688 branch chantier/batch-37/cr-688-the-skills-run-the-cli-through-the-launc head 5f998b7163074c0e3b294373fdd09b353d76f5ca`, waiting for CR-689's gate.

## C11 in detail

New sessions: `claude -p` (2.1.358, claude-sonnet-5-6), `--setting-sources project,local --permission-mode dontAsk --no-session-persistence`, no user settings written. Same prompts as the first pass. 31 sessions on the head's text (21 Griller, 10 Chief of Staff), 9 on the text before round 2.

### Where it holds: a planning surface

`<v>/c11_session.py` unchanged, run by `<v>/c11_r2_run.py`; `<v>/evidence/c11-r2-summary.txt` and `c11-r2-*.txt`. On `<demo>`:
- Griller, 8 of 8: `uv run --script "<wt>/.../chantier.py" --print --project <demo>`, then `$CHANTIER ... brief griller` (ran). No `--sync`. First pass, old text: 4 of 5 ran it.
- Chief of Staff, 3 of 3: `... --sync --project <demo>` once, `... --print --project <demo>` once, then `$CHANTIER ... brief chief-of-staff` (ran).

### Where it fails: an ordinary repository

The paragraph now writes the command whole, `... chantier.py" --print --project "<the project's folder>"`, with "(planning surface only)" after it. Sessions there copy the flag and give their repository's root.

- Head text, Griller, 13 sessions: 12 added `--project` (8 their own root, 4 my live surface's folder), 1 none.
- Side by side, same place, prompts and permissions (`<v>/c11_ab.py`, `<v>/evidence/c11-ab.txt`, 6 Griller and 3 Chief of Staff per text, every command denied): text before round 2 (6e95f0a7), own root 0 of 9; head, own root 5 of 9. The surface-folder picks show in both (the old text 4 of 9), so they come from my scratch folder sitting inside a surface; the own-root ones come from the new text.
- Real plugin, end to end (`<v>/c11_e2e.py`, `<v>/evidence/c11-e2e.txt`; allowed `--project` only for the scratch repository's own root): 3 of 4 Grillers ran `--print --project "<repo>"`, it was accepted, and each went on with `$CHANTIER ... --project "<repo>" brief griller`, then `seat`.

What that form does (same file; `brief griller` in one repository that has `.agents/changes`):

```text
without --project:
    Repository: <repo>
    planning folder: <repo>/.agents/changes
    project instructions: <repo>/AGENTS.md
with --project "<repo>":
    Repository: <repo>/.repo
    planning folder: <repo>/changes
    project instructions: none
```

The brief that Griller session 1 made itself holds the second set. Cause: `core/repo.py`, `Repo.find`: any `--project` takes the external (surface) path, with no refusal for a repository that is not a surface. So the user's backlog and rules are not seen, and writes would go to a new `<repo>/changes`. The specification asks for the flag "in a planning surface" only.

Possible wording, not tried in a session: end the command's code span at `--print`, then "In a planning surface only, add `--project "<its folder>"` after the flag; elsewhere never." That is 20 bytes shorter than the sentence it replaces, so C2 holds; the two changed tests quote the span and would follow.

## Other observations (no claim of their own)

- Chief of Staff, 1 of 10 on the head wrote one call `--print --project "<repo>" --sync` (denied). The launcher would print and sync nothing.
- `--project` before the flag: 0 of 31 on the head; 1 of 9 with the old text in the side-by-side run.

## Not run

The test suite, the fast gate, lint and types: CI's, pending at the head. The long gate: not run and not stopped. No `--sync` in dev mode. No screenshot: nothing visual changes. My scratch folder is removed; `git status --porcelain` of the worktree is empty.
