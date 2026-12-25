# Verify CR-688 (PR 738)

VERIFIED: C1-C11 hold. C12 is the Driver's to record.
Head: a184c684c63b64c60109bc62fcb665ddc1a0362c
open: C12 UNVERIFIED (CI `just check` pending, local long gate running when read)
Note for the Driver, no claim failed: under C11, sessions did not always follow the new paragraph (a Griller ran `--sync` in 4 of 5 runs).

## Terms

All judged at a184c684c63b64c60109bc62fcb665ddc1a0362c; base = merge base 938b345fb6a89da83161679f8848bdc0daa7d04a (origin/main has since moved to 78da2788). `<wt>` the CR's worktree, `<main>` chantier's main checkout, `<surface>` the planning surface, `<demo>` a scratch surface project in my scratch folder, `<v>` `work/verifier`, `<home>` the home folder. PR head re-read: `gh pr view 738 --json headRefOid` gives a184c684..., draft, open.

## Claims

C1: PASS (a184c684). `uv run --no-project python -I <v>/static_checks.py`: 6 SKILL.md (chantier, chief-of-staff, configure, griller, researcher, status), one paragraph each, one distinct text (sha 9445945b0dc4). It contains `skills/chantier/scripts/chantier.py`, `--sync`, `--print`; `uvx --from` and `uv run --no-sync --project` are False in the paragraph and in each whole file.

C2: PASS (a184c684). Same run, bytes with CRLF counted as LF, before -> after: chantier 4003 -> 2649 (-1354), chief-of-staff 4640 -> 3286 (-1354), configure 3203 -> 1849 (-1354), griller 3186 -> 1833 (-1353), researcher 3361 -> 2008 (-1353), status 3611 -> 2257 (-1354). Each at least 1,200 smaller; equal to the PR's table.

C3: PASS (a184c684; the launcher run from `<main>`, at 938b345, whose `chantier.py` and `launch.py` equal the head's and `launcher.py` differs in docstrings only). `uv run --script "<main>/skills/chantier/scripts/chantier.py" --print --project <surface>/projects/chantier` (exit 0) printed `uv run --no-sync --project "<main>" chantier --project "<surface>/projects/chantier"`, character for character the brief's `cli:` form. The worktree's launcher printed the same form with `<wt>` (exit 0). `<that line> seat` exit 0: `seat 4659f09c-... title "[Battle] ... CoS (Batch 37)"`, `planning sync: pending, ...`. No `--sync` run in dev mode.

C4: PASS (a184c684). `uv run --no-project python -I <v>/c4_run.py`, in a throwaway non-chantier repository: `--print` exit 0 `uvx --from "<wt>" chantier --skill "<wt>/skills/chantier"`; `--sync` exit 0 `plugin mode: no sync (only chantier's own checkout syncs)`; `<line> brief griller` exit 0 and its brief's `CLI ($CHANTIER):` line is that same line. On `<demo>`, `--print --project <demo>` gives the form with `--project`, `--sync --project <demo>` exit 0 plugin line.

C5: PASS (a184c684). Read `references/sync-checkout.md` at head and base. Next step per result: line 11 `in sync`/`synced` done; 12 `sync pending: held by` go on unsynced, run again each next turn but a reload; 13 other exit ordinary failure; 19 what it means (session start: stop, floor 4; batch start or after a merge: one line, go on). Kept rules, base line -> head line: sync moments and eval launch 3 -> 3; never stop or kill 11 -> 12; os error 32 pending 11 -> 12; holder line format 11 -> 12; 3-minute line 13 -> 15; own board and watcher offer and command by hand 13 -> 15; no offer with another holder or gate 15 -> 17; host's stop, never by PID, restart after 15 -> 17; ordinary failure 17 -> 19; `name-env-holders`, for the offer only 7 -> 15. After a stop, line 17 runs `--sync` again. These match the PR's table.

C6: PASS (a184c684). `uv run --no-sync --project <wt> python <v>/p10_rules.py`: filled rule `uv run --script "<wt>/skills/chantier/scripts/chantier.py" *` matches `--sync --project`, `--print --project`, `--sync`, `--print` in Bash and PowerShell; none of the 7 PROBES; not a launcher of another path. Real `preflight` through the launcher on a scratch home (`<v>/p10_run.py`, lines in `<v>/evidence/p10-lines.txt`), exit 0 each: no rule, plugin `37 of 37` and dev `39 of 39` not allowed, both launcher rules named with the real path; `filled_allow()` gives `P10 ok` in both modes.

C7: PASS (a184c684). Same file: with `Bash/PowerShell(uv run --script * *)`, both modes say `replaced by` the launcher rule, not `no chantier command needs it`; a launcher rule of a removed folder is named stale in both modes; a rule for another existing folder is stale in the plugin mode and not in the dev mode.

C8: PASS (a184c684). `p10_rules.py`: the card's JSON block equals `set(RECOMMENDED_ALLOW)` (75 entries), nothing in it outside SAMPLES; one launcher row in the rules table; the "Every batch" capability row lists each `batch` sample and no other. SAMPLES rules absent from the JSON and rules table are the optional capabilities only (release, fixes, issues), untouched by the diff. The named test (`skills/chantier/scripts/cli/tests/test_cli_runs.py`) is CI's, not run by me.

C9: PASS (a184c684). `static_checks.py`: of the 37 lines added under `scripts/cli/src`, none holds `write_text`, `write_bytes`, `open(`, `json.dump`, `.write(`, `replace(` or `settings`. `allow-rules.md`, unchanged, still asks `add these rules to ~/.claude/settings.json?` and writes only on the yes. The `preflight` runs of C6 left the scratch settings unchanged.

C10: PASS (a184c684). `grep -n "reload\|--sync\|--print"` on `topics/reload.md`, line 3: "Read only (`seat`, `status`, and the launcher's `--print` when `$CHANTIER` is lost): no order, `take`, heartbeat, Driver, message, `--sync` or `uv sync`". Paragraph in all 6: "In the steering session only, and never at a reload, run it with `--sync`". Reload sentences: griller "run the brief again, with no `--sync`; nothing else of this file but the `$CHANTIER` paragraph"; researcher the same with the study's folder; chantier "follow it, nothing else of this file but the `$CHANTIER` paragraph"; chief-of-staff "only the `$CHANTIER` paragraph, the `watch: not running` rule and the `Factory: yes` one apply". configure and status have no reload sentence.

C11: PASS (a184c684), with the observations below. New sessions: `claude -p` (2.1.358, claude-sonnet-5-6) `--plugin-dir <wt> --setting-sources project,local --permission-mode dontAsk --no-session-persistence`, from scratch repositories, via `<v>/c11_session.py`; `<v>/c11_summary.py` lists each session's calls, transcripts in `<v>/evidence/c11-*.txt`; init shows the plugin from `<wt>`. Griller on `<demo>` (griller-surface4, 5, 6): `uv run --script "<wt>/.../chantier.py" --sync --project <demo>`, then `... --print --project <demo>`, then first `$CHANTIER`: `uvx --from "<wt>" chantier --skill "<wt>/skills/chantier" --project <demo> brief griller` (ran), then Read of the brief it names: reached. Chief of Staff on `<demo>` (cos-surface2, 3): `--sync` once, `--print` once, then `$CHANTIER ... brief chief-of-staff` (denied by my run's narrow allow list, which is mine). No Chief of Staff on the live surface; no user setting written.

## C12

C12: UNVERIFIED (a184c684), the Driver's to record. Read only: `gh pr checks 738`: `just scenario (ubuntu-latest)` pass, `just eval-dry-run` ubuntu and windows pass, `just check` ubuntu and windows 1/2, 2/2 pending. `handoff CR-688`: long gate not yet passed; last log `work/gates/20261225-142142.log`, first line `gate CR-688 branch chantier/batch-37/cr-688-the-skills-run-the-cli-through-the-launc head a184c684c63b64c60109bc62fcb665ddc1a0362c`, gate running.

## Observations (no claim failed)

Twelve `-p` sessions of one model, in an artificial setup; frequencies are indicative.

- The specification keeps "only the steering session syncs" (a Griller runs `--print` only). The shipped words are "In the steering session only", which do not say in the skill which sessions are steering (`roles.yaml`: the Foreman, or the Chief of Staff). Of the 5 Griller runs on `<demo>` whose launcher call ran, 4 ran `--sync` (surface2, 4, 5, 6; surface3 did not). Effect seen: none, plugin mode prints no sync. In chantier's dev mode it would sync, with no holder only. Not compared with the base text in a dev-mode session.
- `--project` before the flag in 2 of 12 runs (cos-surface, and griller in a plain repository), against the paragraph's "after `--sync` or `--print`". The launcher refuses that order (`--project <demo> --sync`: exit 2, "the following arguments are required: <command>"), which the paragraph makes a stop. Both calls were denied by my allow list before running; the real rule would let them run and fail.
- One Chief of Staff run (cos-plain) called `--print` before `--sync`; the three others that reached a call (surface2, 3, plain2) followed the order.

## Not run

The test suite, the fast gate, lint and types: the forge's check list at the head is their proof (above). No screenshot: nothing visual changes. I changed no file of the worktree (`git status --porcelain` empty).
