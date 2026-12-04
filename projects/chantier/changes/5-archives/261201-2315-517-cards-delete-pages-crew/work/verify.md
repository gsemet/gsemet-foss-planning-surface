# CR-517 verification (re-verification after a move)

Head: f0af4792cd26d9e0d2dd2fe7b6ffd3956020524a

Judged in the CR's worktree at that head (`git rev-parse HEAD` printed the SHA above; `git status --short` empty).
Move judged: kind `conflict`, `aae1a3c..f0af479`, new base `b27aca74` (CR-516's pushed head). The CR's own
diff is `git diff b27aca74..HEAD`. CLI of the worktree itself, never the main checkout:
`uv run --no-sync --project . chantier --project <planning project> ...` (`C` below). The previous judgment
(VERIFIED at aae1a3c) is carried only where stated. Raw outputs are in `work/verifier/evidence/`.

Scope of the move: `git diff --quiet aae1a3c HEAD -- <file>` is true (same blob) for `topics/session-shell-p1.md`,
`session-shell-p2.md`, `cr-ship.md`, `cr-rounds.md`, `merge-recorded.md`, `retake.md`, `seat-p2.md`,
`direct-mode-p2.md`, `forges/gitlab.md`, `hosts/claude-code.md`, `hosts/claude-code.json`, `hosts/copilot.json`,
`hosts/t3code.json`, `verifier.md`, `review-step.md`, `release-template.md`, `release-notes.md`. The move touched
`chief-of-staff.md`, `topics.json`, and the two tests named in the brief. `git diff b27aca74..HEAD --name-status`
outside the 31 deletions lists 49 `M` files: docs/incidents.md, docs/proofs x3, the cards, `topics.json`, the
topics repaired, hosts x4, `permissions.py` (one comment) and six tests; no conflict marker
(`git grep -n -E "^(<<<<<<<|>>>>>>>) " HEAD` empty).

## 1. `help` lists none of the removed topics; each refuses; every named file exists (f0af479)

Command: `C help` (exit 0, `topics: 202`, 203 lines; evidence/help-list.txt). Topic keys read from
`topics.json` by `git show <rev>:...topics.json` at the three revisions: 240 keys at 6c7d03f9 (before CR-516), 224 at
b27aca74, 202 at HEAD; none added by this CR. Removed by this CR (`comm -23`): 22, exactly the specification's 22
(checkpoints cr-proof host-allow-extra host-allow-not-add host-allow-rules host-auto-mode host-auto-mode-steering
host-auto-mode-trials host-configuration host-for-you host-for-you-sessions host-foreman-worktree host-reuse-foreman
host-sessions-more host-surfaces host-write-guard host-write-guard-shell matrix merge-stack-gitlab pr-gitlab
verifier-images worker-shell). Removed by CR-516: 16 (asks board-lines compacting cost foreman-start-more
forge-permissions-gitlab grill-example griller-cost options orders-queue pr-template-own qa-order ready-asks
refused-forge-chain retro-lines sync-offer).

Command, for each of the 38 names: `grep -E "^<name>:" help-list.txt` and `C help <name>`
(evidence/removed-help.txt). Output: no name is listed (0 matches each); 38 of 38 printed
`rc=1 error: no topic <name>; ...` (e.g. `checkpoints rc=1 error: no topic checkpoints; help lists them all`).

Command: python reading every `readings` entry of every topic in `topics.json` (file part before `#`) against
`skills/chantier/references/`. Output: `386 []`: 386 readings, none missing. VERIFIED.

## 2. Copilot reading, `session-shell`, `--for coder` (f0af479)

`C help host-allow-broad --host copilot` printed, exit 0: `topic host-allow-broad: a broad rule, a moved path
(chief-of-staff)` / `--- references/topics/host-claude-only.md ---` / `# Claude Code only` ...

`C help session-shell` header: `topic session-shell: a shell call that chains, assigns, waits, backgrounds or changes
folder; a file write; a text for the forge; a step that is the user's (cr-driver, release-driver, stack-driver, qa-driver,
chief-of-staff, foreman, griller, spec-writer, spec-critic, retro-critic, coder, conflict-resolver, debugger,
investigator, verifier, demo-explorer, inspector)`; the seven workers are in the list. Body holds
`session-shell-p1.md` ("The shell calls of a Driver, a steering session, a worker, a Griller and a specification or retro
agent.", "A worker runs no `sleep` and no background task.", "A `$CHANTIER` that cannot run is a stop (floor 4) ...") and
`session-shell-p2.md` (BOM, raw-log, Write-or-Edit grill files, the user's-step lines).

`C help --for coder | grep -n session-shell` printed
`1:session-shell: a shell call that chains, assigns, waits, backgrounds or changes folder; a file write; a text for the forge; a step that is the user's`.
(evidence/claim2.txt). VERIFIED.

## 3. Host rows on three hosts (f0af479)

The batch's recorded host (t3code) wins over `CHANTIER_HOST`, so the rows were read from a fresh empty folder
outside any repository (`--project <that folder>`, no batch; `host: <h> (this session)` printed each time).
`CHANTIER_HOST=<h> C host <row>` for h in claude, copilot, t3code and rows allow-rules, auto-mode,
windows-powershell-args: 9 runs, exit 0 each, 9 headings ending `(untested)`, 9 lines `This path was never tried for
real here.` (evidence/claim3.txt). Examples: `allow-rules: How an allow rule matches (untested)` / "A rule matches as the
host's permissions page says: https://code.claude.com/docs/en/permissions" (claude); the copilot rows read "No allow
rule or permission setting is recorded on this host: recommend none." and "No auto mode is recorded on this host."

`CHANTIER_HOST=claude C host start-foreman` (same empty folder) printed four means: the `mcp__ccd_session__start_session`
line, the model line, "A stopped last Foreman may be reused at epoch 1: first tell the user its old context has a cost,
and recommend `/compact` (never `/clear`)." and "Never tell the user that a message wakes a closed session.", mark
`(untested)` (evidence/claim3-start-foreman.txt).

Proof headings: `grep -n "^## \(allow-rules\|auto-mode\|windows-powershell-args\|Other: Config\)"`: claude-code.md lines
431, 439, 447 before `## Other: Configuration` at 569; copilot.md 329, 337, 345 before 368; t3code.md 306, 314, 322 (no `## Other: Configuration` heading there).
`hosts/*.json` blobs are identical to aae1a3c (see scope). VERIFIED.

## 4. No page name left; rule N1 (f0af479)

Command, for each of the 31 names (list = the `D` lines of `git diff --name-status b27aca74..HEAD`, 31 lines, all under
`skills/chantier/references/topics/`): `git grep -n -E "help <n>([^-a-z0-9]|$)|topics/<n>\.md|\`<n>\`" HEAD -- . ':!docs/proofs'`
(evidence/claim4-grep.txt). Output: one line, `skills/chantier/references/topics/stack-deliver.md:4` naming `help stack-run`,
the kept topic (its page `stack-run.md` alone is deleted). Second search `git grep -n -w -F <n>` (evidence/claim4-word.txt):
38 lines, 36 the ordinary word "matrix" (ci.yml, concepts, `verifier-delta-matrix`, `matrix-r<n>.md`, `matrix probe`) and 2 the
kept topic `stack-run`; no other name appears. No `help <name>` or `topics/<name>.md` pointer to a deleted page remains.

Command: `git diff b27aca74..HEAD -- docs/protective-rules.md | wc -c` printed `0`.
Command: `git grep -n -E "host-foreman-worktree|foreman-start-p2" HEAD -- docs/protective-rules.md` printed one line, 204,
rule N1: "... | `held` | `topics/foreman-start-p2.md` "one the user allows for that batch only is passed to the Foreman in their words, never made a rule"". N1 cites
`foreman-start-p2.md` only. VERIFIED.

## 5. Protective statements' homes (f0af479, with carried parts)

Carried from aae1a3c: the new lines of `session-shell-p1/p2`, `cr-ship` (lines 4, 5, 10), `cr-rounds`, `retake`,
`merge-recorded`, `forges/gitlab.md`, `seat-p2`, `direct-mode-p2`, `hosts/claude-code.md`, the `hosts/*.json` rows,
`verifier.md`, `release-template.md`, `release-notes.md`: the move's patch cannot touch them, `git diff --quiet aae1a3c HEAD -- <file>` is true for each.

Re-read at f0af479 (files CR-516 or the conflict could touch):
- `chief-of-staff.md:35` Direct mode paragraph keeps CR-516's wording and holds "An ask is recorded with `$CHANTIER asks "<text>"` and told at once; nothing is sent to yourself. A Driver's work stays not yours (`help direct-mode`)."; line 39 "A step that is the user's is one block: where, do, paste (complete, no placeholder), what you should see, cost first; say a path the host does not mark proved is untested."; line 12-13 "Asks first ... Editing `~/.claude/settings.json`: only the P10 allow rules preflight named, merged, nothing else there."; line 29 "... or as fact what the host marks unproved." `git diff b27aca74..HEAD -U0 -- chief-of-staff.md` shows exactly those two added lines and the one replaced Direct mode line: CR-516's reports line is intact.
- `concepts.md:81` ("works without it, never without `$CHANTIER`"); `foreman.md:7` (worktree check and ask), `:13` ("pass the `brief:` output of `take`, `take stack` or `order qa` unchanged ... then `agents set`"), `:25` (`take --reclaim` a live lease without the user's word); `release-driver.md:17` ("post the announcement thread"); `topics/allow-rules-more-p1.md:3,7` (the strong warning); `topics/foreman-start-p2.md:3`; `coder.md:13-14`, `verifier.md:17` (scratch rules); `topics.json` `pr-extras` roles include `verifier` (python: `True`), `cr-ship` roles `['cr-driver','stack-driver','release-driver']`; `message-limit` row in each of the three `hosts/*.json` (grep count 1 each). VERIFIED.

## 6. New topic-card lines name no forge tool, forge or host (f0af479)

Command, per file: `git diff b27aca74..HEAD -U0 -- <file> | grep -E '^\+[^+]' | grep -w -E "gh|glab|GitLab|GitHub|Claude|Copilot"`
(evidence/claim6.txt). Files and added-line counts: session-shell-p1 5, session-shell-p2 5, cr-ship 5, cr-rounds 2,
merge-recorded 1, retake 1, chief-of-staff 2 (the merged file), seat-p2 1, direct-mode-p2 2. Output: empty for eight files.
One hit, `cr-ship.md` line 4 ("Push with `chantier push ...` (`gh pr create --draft ...`, `glab mr create --draft`)"):
the word diff (`git diff --word-diff=plain`) shows the only change on that line is `[---draft`; GitLab: `help pr-gitlab`),-]` replaced by
`{+--draft`),+}`: the `gh`/`glab` words are the unchanged part, the added text names none. VERIFIED.

## 7. Targeted tests and the two test edits (f0af479)

Command: `uv run --no-sync --project . pytest -q skills/chantier/scripts/cli/tests/test_brief_bytes.py test_help_topics.py test_host_rows.py test_plugin_files.py test_triage_moves.py test_launch_modes.py test_cli_stop.py test_card_homes.py -p no:cacheprovider` (paths under the tests folder).
Output: `155 passed in 14.06s` (evidence/claim7-tests.txt).

Ceilings at HEAD (`pytest -s test_brief_bytes.py`): cr-driver 11106 (11,200), release-driver 10512 (10,600), stack-driver 10326
(10,400), coder 4018 (4,100), conflict-resolver 3950 (4,000), inspector 4445 (4,500), investigator 3901 (4,000), spec-writer
3026 (3,100), demo-explorer 2864 (2,900), chief-of-staff 25901 (26,000), foreman 23834 (23,900): each measured value is under its ceiling, eleven
ceilings raised (`git diff b27aca74..HEAD -- test_brief_bytes.py`: 24,500 to 26,000 for chief-of-staff, the others as the PR).
`test_help_topics.py`: `MIN_POINTERS = 380` becomes `360` (comment: "413 before CR-516, 361 after CR-517's 31 pages; the cards' own,
none dead"); the line `assert "# Commits and checkpoints" not in text` is removed; `test_host_rows.py` KNOWN 53;
`permissions.py` one comment line (`git diff b27aca74..HEAD --stat -- skills/chantier/scripts/cli/src`: 1 file, 2 lines).
Observation, not a failure: the floor `MIN_POINTERS`, a guard CR-516 set, is lowered by this move because 31 pages go; the
conflict note and the PR's Autonomous decisions say so, and the steering session is to confirm it. VERIFIED.

## 8. The PR description against the diff (f0af479)

Command: `gh pr view 499 --json headRefOid,baseRefName,isDraft,title`: `f0af4792cd26d9e0d2dd2fe7b6ffd3956020524a main draft=true docs(cards): delete 31 dead help pages of the Foreman, Driver, worker and host side`. The body equals `work/pr-body.md` (one trailing blank line differs; evidence/pr499-body.md).
`gh pr checks 499`: just check macos 11m9s, ubuntu 3m3s, windows 10m41s pass; just eval-dry-run (ubuntu) pass; just scenario (ubuntu-latest) pass.
Gate pass: the brief's `last gate log ship2-eval-dry-run.log` first line reads "dry run: 26 of 26 cases as expected"; the Driver's
notes record `just check: pass` and `just eval-dry-run: pass` at f0af479; the long gate is waived (O-11, stack; validated by CR-545);
I ran no whole gate.

Claims of the body, each against the diff:
- "deletes 31" and the 31-name list: equals the 31 `D` lines of claim 4 (`evidence/deleted31.txt`).
- "`topics.json` drops 22 topics whole": claim 1 (22 keys removed).
- "eleven ceilings", chief-of-staff 24,500 to 26,000, foreman 22,700 to 23,900, and the others: claim 7 (values equal the diff).
- "three new rows on three hosts", `start-foreman` 2 to 4 means, `KNOWN` 50 to 53: claims 3 and 7 (`git diff b27aca74..HEAD --stat -- hosts`: claude-code.json +47, copilot.json +44, t3code.json +43).
- "`MIN_POINTERS` goes from 380 to 360 (361 pointers remain)" and the conflict resolution: claim 7 (the pointers test passes at 360).
- Rule N1 "on the branch below this one it cites `foreman-start-p2.md` only": claim 4.
- The Test plan's `[ ] Evidence`, `[ ] Verified`, `[ ] CI green` boxes are unchecked: for the Driver after this verdict, not claims.

Observations, not failures: the two `*-t3code` pages are deleted beyond the specification's 29 and named so in the body; the
chief-of-staff ceiling is a 1,500-byte raise (25,901 measured), named as owed to CR-520.

VERIFIED
