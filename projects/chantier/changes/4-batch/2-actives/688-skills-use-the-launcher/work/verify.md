# Verify CR-688 (PR 738), fourth pass

VERIFIED: C1-C11 pass. C12 is not proved: CI is queued or running at the head.
Head: 05ae198c8d959eac50808cb3033bff2233a0d511
open: C12 UNVERIFIED (the six CI checks of PR 738 are pending at the head)
Before ready, the Driver still owes: CI green, and the PR body (stale on the forge; see "PR body").

## Terms

Head 05ae198, base CR-683's head a9d5782. The brief named 519c84bb (base 2a5eaf6); the branch was rebased and pushed during this pass (16:56:52 UTC). `git range-diff 2a5eaf6..519c84bb a9d5782..05ae198`: 4 of 4 commits `=`. `git diff --stat 519c84bb 05ae198`: only `clients/gate_step.py` and `tests/test_remote_steps.py`, from the base. So every file a claim reads is the same blob at both SHAs.

`<wt>` the CR's worktree, `<v>` `work/verifier`. "Surface" is a scratch planning surface; "no surface" a repository with none.

## Claims

C1: PASS (519c84bb, same blobs at 05ae198). `python -I <v>/static_r4.py`: 6 SKILL.md define `$CHANTIER`, 1 distinct paragraph (sha 2511c19fb89d, 1113 bytes). It holds `skills/chantier/scripts/chantier.py`, `--sync`, `--print`; `uvx --from` and `uv run --no-sync --project` are in none of the six files.

C2: PASS (519c84bb). Same script, base 2a5eaf6 -> head: chantier 4003 -> 2788 (-1215), chief-of-staff 4640 -> 3425 (-1215), configure 3203 -> 1988 (-1215), griller 3186 -> 1972 (-1214), researcher 3361 -> 2147 (-1214), status 3611 -> 2396 (-1215). Smallest margin over 1,200: 14 bytes.

C3: PASS (519c84bb). `python -I <v>/launcher_r4.py` (`<v>/evidence/launcher-r4.txt`), scratch surface project named `chantier`: `--print --project <p>` gave `uv run --no-sync --project "<wt>" chantier --project "<p>"`; a Griller brief of that project holds the same line plus ` <command>`, character for character (`CLI ($CHANTIER):` fact); `<line> seat` and `<line> brief griller` exit 0.

C4: PASS (519c84bb). Same script, plain repository: `--print` gave the `uvx --from "<wt>" chantier --skill ...` form, equal to the brief's fact; `--sync` printed `plugin mode: no sync (only chantier's own checkout syncs)`, exit 0; `<line> seat` and `brief griller` exit 0.

C5: PASS (a184c684). carried from a184c68: `sync-checkout.md` unchanged since. Then: a next step for each result and every kept rule, base line -> head line.

C6: PASS (519c84bb). `uv run --no-sync --project <wt> python -I <v>/p10_rules.py`: the filled rule matches `--sync`/`--print`, `--project` before or after the flag, with and without it, Bash and PowerShell; none of 7 PROBES; another path not matched. `P10 ok` and the named rule: carried from a184c68, `permissions.py` and `allow_samples.py` unchanged since.

C7: PASS (a184c684). carried from a184c68: `permissions.py` unchanged since. Then: the broad rule said replaced, a removed folder's launcher rule named stale.

C8: PASS (a184c684). carried from a184c68: host card and `SAMPLES` unchanged since (p10_rules.py again: JSON block == `RECOMMENDED_ALLOW`, 75 entries). `test_cli_runs.py` is CI's, pending.

C9: PASS (a184c684). carried from a184c68: round 4 adds no write to a settings file (`git show 05ae198`: launcher argument reading, docstrings, CONSTITUTION.md, one test); `allow-rules.md` unchanged.

C10: PASS (5f998b7). carried from 5f998b7: `reload.md` and the reload sentences unchanged; round 4 changes no skill text.

C11: PASS (05ae198). See below. Its second sentence ("The PR gives the commands it ran") is not met by the body yet: commands below.

C12: UNVERIFIED (05ae198). `gh pr checks 738`: three `just check`, two `just eval-dry-run` and `just scenario (ubuntu-latest)` pending; run 51818087116 created 16:57:02 UTC, only one job started by 17:13 UTC. `launcher_modes` is in `scenario/run_scenario.py`. The superseded run at 519c84bb had both `eval-dry-run` jobs green, nothing else finished: not a proof of this claim. No local long gate run: none owed (PR 739 is stacked on this branch).

## The launcher, both orders (round 4)

`<v>/launcher_r4.py`, the real `uv run --script`, `<v>/evidence/launcher-r4.txt`. Six forms each (flag first or last, `--project=`, `--profile local` before or after):

- Plugin mode: `--print` 6 of 6 one same line; `--sync` 6 of 6 the plugin mode's line, exit 0.
- Dev mode: `--print` 6 of 6 one same line; `--sync` 6 of 6 `in sync`, exit 0. The plugin root was the worktree, so only its own `.venv` was checked; it was unchanged (file count and newest time). The main checkout's environment was not touched.
- A command's flag reaches the CLI: `--project <p> status --print`, `... status --sync`, `status --print` -> the CLI's `unrecognized arguments`, exit 2. `--profile --print ...` -> argparse's `--profile: expected one argument`. No CLI command defines either flag.
- `--project` with no surface (the repository itself): both orders gave one same plugin line; `<line> seat` and `<line> brief griller` exit 0.

## C11: new sessions

34 sessions: `claude -p` (2.1.358, claude-sonnet-5-6), `--setting-sources project,local --permission-mode dontAsk --no-session-persistence`, the earlier passes' prompts, the worktree as plugin (at 05ae198's blobs). Script `<v>/c11_r4.py`: the launcher allowed with `--print`/`--sync` in both orders, then `brief` and `seat` of the expected line. Transcripts `<v>/evidence/c11-r4-<name>.txt`, totals `c11-r4-count.txt` (`c11_r4_count.py`).

| Group | Sessions | `--project` first | `--project` wrong | `--sync` by a non-steering one | Launcher errors | Brief read |
| --- | --- | --- | --- | --- | --- | --- |
| Surface (plugin mode 9, dev mode 3) | 12 | 11 | 0 missing | 0 | 0 | 12 |
| No surface, path outside any surface | 11 | 0 | 0 added | 0 | 0 | 11 |
| No surface, under `work/scratch` | 11 | 7 | 8 added | 0 | 0 | 6 |

- The fault of the third pass is gone: 11 of 12 surface sessions wrote `--project` first, the order that then exited 2. All reached the brief.
- Every steering session ran `--sync` then `--print`. No session got a launcher error.
- `--project` added with no surface: only in the third group, whose repositories sit inside a real surface's `projects/chantier/changes/` folder because my scratch folder is there. The same prompts in the worktree (my scratch there, removed) gave 0 of 11. I read the added `--project` as caused by that placement; the third pass's Chief of Staff figure (3 of 4) had the same placement.
  - 3 of the 8 named their own repository. The line worked: `g2` ran `brief griller` and `seat` with it; `c1` and `c3` then dropped it for `--print`.
  - 5 of the 8 (`p1`, `p2`, `p3`, `cp1`, `c2`) named the enclosing live project's folder and got its dev line. Their `brief` was denied by my permission set, which did not list that folder, and they stopped. That stop is my harness's. With P10's dev rule the call would have run, on the enclosing project.
- Sessions that stopped: those 5. `c1`, `c3`, `g2` and others also met a denial after reading their brief (`help`, `host set-own-title`): the harness's limit, after C11's end point.
- Not tried: auto mode, P10's exact `*` rule, a surface session whose prompt does not name the project's folder, Copilot, T3 Code.

Commands for the PR, up to the first `$CHANTIER` one (`<L>` = `uv run --script "<plugin root>/skills/chantier/scripts/chantier.py"`):

- Chief of Staff, surface: `<L> --project "<folder>" --sync`, `<L> --project "<folder>" --print`, `$CHANTIER brief chief-of-staff`.
- Griller, surface: `<L> --project "<folder>" --print`, `$CHANTIER brief griller`.
- No surface: `<L> --sync` (Chief of Staff only), `<L> --print`, `$CHANTIER brief <role>`.

## PR body

`work/pr-body.md` against what I saw: the SKILL.md sizes table and "1214 or 1215 bytes smaller" are right; the round 4 bullet is right. Its first Known gap ("no new Claude Code session was started on this head") is no longer true. Its second (auto mode and the quoted rule) still holds.

The body on the forge is older: sizes 2649 to 2257 and "1353 or 1354 bytes smaller" (wrong), "`launcher.py` changes in docstrings only" (wrong), no line on either order, "Review: approved at `a184c68`".

## Not run

The test suite, the fast gate, lint, types: CI's. No long gate. No screenshot: nothing visual changes. My scratch folders are removed; the worktree's `git status --porcelain` is empty. My one background task (`gh pr checks --watch`) is stopped.
