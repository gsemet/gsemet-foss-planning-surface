# CR-520 verification

Head: f95efe1ae3e945bf4742afd074e39560ce4b37e7

Every claim was judged at f95efe1 (head) against a11c696 (base, a detached worktree at `chantier.worktrees/v520-base`). The CLI ran from each worktree's own src, NO_COLOR unset:
- head: `chantier.__file__` = `C:\Users\gaeta\Projets\chantier.worktrees\batch-33-CR-520\skills\chantier\scripts\cli\src\chantier\__init__.py`
- base: `...\chantier.worktrees\v520-base\skills\chantier\scripts\cli\src\chantier\__init__.py`

Every brief and `msg` probe ran against scratch projects under `work/scratch/` (`vproj`, a fresh git repo; `vsurf`, a copy of `4-batch/` without `work/`), so no live brief or journal was touched. The evidence files are in `work/verifier/evidence/{head,base}/`.

## 1. Steering and Driver briefs name their rows on one line; the coder's brief is unchanged (f95efe1)

Command: `CHANTIER_HOST=claude python -m chantier --project <scratch vproj> brief <role>`, for chief-of-staff, foreman, cr-driver and coder, on head and on base. Every run exited 0.

The `=== host rows: claude` section at head is 3 lines (the header, one line, a blank) for chief-of-staff, foreman and cr-driver. The line reads:

```
`$CHANTIER host <capability>` prints one: start-foreman, own-session-id, set-own-title, skills, ... allow-rules, auto-mode, windows-powershell-args
```

- chief-of-staff and foreman list 53 ids. That list is equal, in the same order, to the capabilities of claude-code.json, copilot.json and t3code.json (a Python check printed `same order as brief list: True` for each of the three).
- cr-driver lists: start-driver, start-generic-agent, driver-hand-back, driver-messages-steering-direct, stop-own-background-task, end-turn-background, compact, write-guard.
- coder at head still prints `end-turn-background: End a subagent's turn with nothing running in the background (proved)` and its means lines.

Coder byte for byte: the raw files differ only on the `CLI ($CHANTIER)` line, because the two worktrees' paths differ. After the worktree path and the scratch path are normalized, `cmp head/brief-coder.norm.md base/brief-coder.norm.md` prints "identical".

Sizes, with the paths counted as one byte each (the figure `test_brief_bytes.py` uses), from `pytest -s tests/test_brief_bytes.py`:

| role | base | head |
|---|---|---|
| chief-of-staff | 25901 | 8696 |
| foreman | 23839 | 6663 |
| griller | 6446 | 5036 |
| cr-driver | 11170 | 8164 |
| release-driver | 10571 | 7534 |
| stack-driver | 10385 | 7348 |
| qa-driver | 6300 | 3263 |

The 11 worker, review-step and critic figures are identical on both sides (for example coder 4018 and verifier 5497).

- The head's test ceilings are chief-of-staff 8_700 and foreman 6_700, both at most 9,000.
- The base figures were measured by running the base's `test_brief_bytes.py` with the base src (18 passed). They match the PR body's "before" column, and the head figures match its "after" column.

Observation, not a failure: with full paths, the raw file size depends on the path. In the scratch run, chief-of-staff was 9,629 bytes (the 150-character scratch path appears 6 times). With the facts section of the live `none-chief-of-staff.md` swapped in, it is 8,976 bytes. So the 9,000 bound holds by the test's measure but has little margin with long real paths.

## 2. `host` accepts every listed name and is unchanged (f95efe1)

Command: in one process, `chantier.cli.main(["--project", S, "host", cap])` for each of the 53 names, with CHANTIER_HOST set to claude, then copilot, then t3code. Output: `bad: 0`.

For every name on every host, the exit is 0, line 1 is `host: <host> (this session)` and line 2, the first row line, starts with `<cap>: `.

The subprocess loop at head and at base made 159 `host <cap>` calls and found `diffs_vs_base=0`: every output is identical on all three hosts.

Plain `chantier host`, head against base, compared with `cmp`:
- claude: identical (18707 bytes)
- copilot: identical (16181 bytes)
- t3code: identical (18026 bytes)

## 3. The diff touches no host code and no worker card, and only adds pointers to the cards (f95efe1)

Command: `git diff --stat a11c696..f95efe1 -- commands/host.py host_rows.py references/hosts coder.md inspector.md verifier.md tests/test_host_rows.py`. Output: empty. The full `--stat` lists 47 files, none a worker card.

`git diff --word-diff=plain -U0 a11c696..f95efe1 -- skills/chantier/references` shows 58 changed spans. All 58 were read; each one only adds a `$CHANTIER host <cap>` pointer, and words or punctuation that are already there may move. Some samples:
- `grill-series\`),` became `grill-series\`; \`$CHANTIER host ask-questions\`),`
- `too;` became `too (\`$CHANTIER host stop-session\`);`
- `row \`run-watcher\`)` became `row, \`$CHANTIER host run-watcher\`)`
- `\`run-watcher\`` became `(\`$CHANTIER host run-watcher\`)`, three times
- `lost-silent.md` has `($CHANTIER host driver-hand-back)` with no backticks, because it sits inside a code span

The one rewording is concepts.md:84, `rows:` became `rows (a worker's whole; the other roles' names, \`$CHANTIER host <capability>\` prints one):`. The spec names that change.

The protected quotes of `docs/protective-rules.md` are still present verbatim (grep):
- `sync-checkout.md:15` "by the host's stop of their background task, never by PID" (B19)
- `topics/direct-mode-switch.md:8` "where the host row names the means" (C7)

## 4. The guard and the tests pass, and the guard catches mutations (f95efe1)

Command, from `skills/chantier/scripts/cli` with the head venv:
`python -m pytest -p no:xdist tests/test_host_pointers.py tests/test_brief.py tests/test_brief_bytes.py tests/test_host_rows.py tests/test_msg_steering.py tests/test_card_homes.py -q -s`
Output: `121 passed in 25.26s`. `test_host_rows.py` passed unedited, and `test_card_homes.py` checks the protective-rules quotes.

Mutation check, on a `git archive f95efe1 skills/chantier` copy under `work/scratch/mut`, never the committed tree. Its `chantier.__file__` is the copy's src.
- Unmutated copy: `tests/test_host_pointers.py`, `4 passed`.
- Mutation 1, the pointer `(\`$CHANTIER host run-watcher\`)` removed from `topics/watcher.md:6`: `1 failed, 3 passed` with `AssertionError: ('topics/watcher.md', "- Start it by the host row, the printed command as is, ...")`.
- Mutation 2, `run-watcher` changed to `run-watcherz`: it fails for claude, copilot and t3code (`assert not ['run-watcherz']`).

The exemption list `NO_ROW` holds exactly the three 4c phrases that (b) catches. The "For you" gap shares a line with a `start-foreman` pointer, as the spec says.

Observation: guard (b) scans the `.md` pages only. In the CLI source, "host row(s)" and "host's means" appear only in comments, error texts about the row data, the `host` command's own help, and `msg.py`'s text. `msg.py`'s text names `chantier host driver-messages-steering-direct`. None of them sends the reader to a row without a command.

## 5. The Driver's `Steering:` line and the `msg steering` text (f95efe1)

Command: `brief cr-driver CR-520 --batch batch-33 --lease 1`, run on the scratch copy `vsurf` of the batch record, at head and at base. Every run exited 0.
- head: `Steering: the Foreman (host means: \`$CHANTIER host driver-hand-back\`, in direct mode \`$CHANTIER host driver-messages-steering-direct\`)`
- base: `Steering: the Foreman (host means: the host rows below)`
- The batch records the t3code host, and the section is `=== host rows: t3code` with the names line.

Command: `msg steering note "verifier probe in a scratch copy" --cr CR-520 --lease 1 --batch batch-33` on `vsurf`, at head. Output:
```
msg: seq 1 note from CR-520 to the Foreman (batch-33)
not delivered: no watcher subscribed; the steering session reads it with inbox; reach it by your host's means (`chantier host driver-messages-steering-direct`) or hand back
```
It exited 2. The `msg@1` line went to the scratch journal only (seq 1). `test_msg_steering.py` passed (claim 4).

## PR description (f95efe1)

`gh pr view 513` shows head f95efe1, base the CR-534 branch, draft.
- Its size table matches the measures above.
- Its Known gaps list the four 4c items.
- Its line lists cover the 4a and 4b lines and the lines the Driver's search added.

The long gate is waived for this stack (O-11, validated by CR-548). `just check` and the scenario were not run here; CI ran them at f95efe1.

VERIFIED
