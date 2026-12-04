# CR-579 verification

Head: ee2b8a6c563b99c287e6773bacea609711e4fd1b

Section 4 of the specification applies (no means proved), plus section 2. No `delegate_task` or agent
trial was started. All claims are judged at ee2b8a6. `<wt>` is the CR's worktree, `<CR>` the CR's
folder, `<projects>` the Claude transcripts folder of this repository. Transcripts were read with
read-only inline Python of my own (`python -I`, JSON lines), not with the scripts in `work/scratch/`.

## C1. The start-driver row states the limit, keeps delegate_task and its mark (ee2b8a6)

Command: `uv run --no-sync --project <wt> chantier --project <planning> host start-driver --batch batch-33`
(`python -c "import chantier; print(chantier.__file__)"` under the same `uv run` prints `<wt>\skills\chantier\scripts\cli\src\chantier\__init__.py`).

Output (exit 0):
- `start-driver: Start a Driver or a worker (proved)`
- `A Driver, from the steering session: delegate_task with task: <prompt>, mode: "async", isolation: "shared", title, role.`
- `Driver's whole first call in chantier's repo: 62-69k tokens, host text 45-52k; no delegate_task setting lowers it: docs/proofs/t3code.md#start-driver.`
- `A worker (demo explorer too), brief unchanged: ways below; ...`

`git diff <base>...HEAD`: only the two means lines of that row change (the two worker lines are merged,
one limit line added); the mark is untouched. `grep -n "^## " docs/proofs/t3code.md`: `77:## start-driver`,
next heading at 190; the added paragraphs are inside it.

## C2. The figures match the transcripts (ee2b8a6)

First call = input + cache write + cache read of the first assistant record; tools and characters from
`api-request-shape`. All model `claude-sonnet-5-5`, version 2.1.332, 2026-12-04.

| Session | Read | Tools / chars |
| --- | --- | --- |
| 9f1c7833 (T0) | 68589 (w 31770, r 36817), effort medium | 20 / 92147 |
| fde80f7c, 93fc129a, c92deeb6, 0d584da5 | 68585, 68587, 68574, 68574 | 20 / 92147 |
| 8757fea2, 1e5fb995, c4a2462b | 62169, 62172, 62172 | 26 / 73360 |
| 4ad1111e (effort low) | 62170 | 26 / 73360 |
| 8edbe23f (ultracode) | 68461 | 26 / 73360 |
| 5fda2b82 (real Driver) | 62385 | 26 / 73360 |
| agent ab4f7e34e4b4d1c48 | 35283 | 12 / 43515 |
| agent a7534b1c6be4b2a24 | 35698 | 12 / 43515 |
| agent adabf1b8ecf21ce55 | 35848 | 12 / 43515 |
| agent a63be47096a93aeba (inspector) | 27675 | 6 / 21216 |

All T1 rows were read, not only two. Every 20-tool call has `Artifact`; every 26-tool call has the seven
`mcp__claude-artifacts__*` tools. The parent's `delegate_task` calls show each trial's role,
interactionMode, mode `async`, isolation `shared` and options as the table says. Each of the ten T0/T1
transcripts ends `end_turn` with `0.15.1` in the reply. The parent's `orchestrator_capabilities` result
lists `effort` and `ultracode`, and no `fastMode`, for `claude-sonnet-5-5`.

Parts of T0: tools 92147 (Artifact 37533, PowerShell 10207, Workflow 5837, Agent 5403,
AskUserQuestion 5368, ScheduleWakeup 4778, Bash 4758); first user message text 51867; environment
message = skills 20301 (38) + agent types 10198 (26) + 7630 (107 deferred names and the rest); system
prompt 15438 (blocks 94, 2699, 12645), of which the `## T3 Code orchestration` part is 4589. Total
197581. chantier's entries: 5 skills 1806 + 15 agent types 4799 = 6605 (3.3 %). The system prompt holds
"Background agent: `delegate_task`, never a background `Agent`". The T0 transcript's cwd is the main
checkout on `main`; the reflog has `main` at b3ac8275 from 00:46:55 +0100.

## C3. The quoted texts of the four abilities (ee2b8a6)

Parents c6719bba and 39cd4890, and their subagent transcripts:
1. Worker: `Agent` `chantier:inspector`, `run_in_background` false; the call returned `trial ok: # Inspector`.
2. Message: `msg: seq 277 note from CR-579 to the Foreman (batch-33): delivered to its watcher, told at its next wake`, `exit=0`.
3. End after the turn: parent 39cd4890 ended at 01:29:29; `<task-notification>` with `completed`, `Agent "trial child A" finished` at 01:40:39; answered at 01:40:49.
   `SendMessage`: `{"success":true,"message":"Message queued for delivery to ab4f7e34e4b4d1c48 at its next tool round. ...`; child B printed `got message: trial message M1`.
   `TaskStop`: `Successfully stopped task: ab4f7e34e4b4d1c48 (trial child B)`, then a notification `<status>killed</status>`.
   Run 1 of A refused: `I run inside a chantier batch only. ...`.
4. 660 s wait: `Command did not complete within its 600s timeout and was moved to the background (ID: blclesztl)`, `TaskStop` succeeded, rerun printed `checks done`.

## C4. ask-t3code.md holds T2's result and is self-contained (ee2b8a6)

Command: `cat <CR>/work/light-start/ask-t3code.md`. It states the problem with measured figures
(62,200 / 68,600; 26 / 20 tools), T2's first call (35,300 to 35,800, 12 tools, 43,500 characters), the
saving (26,300 to 33,300; 62172-35848 = 26324, 68589-35283 = 33306), the four abilities with the text
seen, what was not tried, and three asks. It needs no other file to be read, and says "Not posted".

## C5. No setting changed; no username or home path (ee2b8a6)

- `git diff --name-only <base>...HEAD`: `docs/proofs/t3code.md`, `skills/chantier/references/hosts/t3code.json`. `git status --porcelain`: empty.
- `git diff <base>...HEAD | grep -niE "<username patterns>|C:\\Users|/home/|/Users/"`: no hit. Same pattern, `grep -rniE` on `<CR>/work/light-start/`: no hit.
- Modification times: user's Claude `settings.json` 2026-11-27; T3 Code `settings.json` 2026-12-04 00:17 +0100, before the trials (02:26 +0100). T3 Code's store was not compared.

## C6. The PR body's claims (ee2b8a6)

Command: `gh pr view 576 --json title,body,headRefOid,baseRefName,isDraft`: head ee2b8a6c, base the CR-576 branch, draft.
- Table figures, diagram, 3.3 %, merged worker lines, no behaviour change: C1, C2, C5.
- The subagent's four abilities, "forbidden by the host's text": C2, C3.
- "Local gates at ee2b8a6: just check (3796 passed, 39 skipped)": `<CR>/work/just-check.log` ends `3796 passed, 39 skipped in 174.22s` (log read, not run again).
- Review at 71600ca, committed as ee2b8a6: `chantier handoff CR-579` note `r2 approved at 71600ca..., committed as ee2b8a6...`.
- The request to T3 Code is outside the diff: C5. "Verified" and "CI green" boxes are unchecked.
- "About 17,000 tokens are the project's": an estimate (47,656 characters of instructions at about 2.9 a token), consistent with C2.

## C7. CI at the head (ee2b8a6)

`gh pr checks 576`: `just check` (ubuntu, macos, windows), `just eval-dry-run (ubuntu-latest)` and
`just scenario (ubuntu-latest)` all `pass` (run 47250662116). I ran no local `gate scenario`: the
pipeline's long gate passes at this head, and `status` says `long gate owed: none`. This is not a claim
that the local Windows run passed.

## Observations (none changes the verdict)

- `ask-t3code.md` says "In one trial": messaging and stopping were on child B (from the parent's running turn), the rest on child A. Both are T2, and `docs/proofs/t3code.md` says which.
- `<CR>/work/scratch/t2b.txt` (outside the diff and `work/light-start/`) holds paths naming the home folder. The Driver may delete or redact it.

VERIFIED
