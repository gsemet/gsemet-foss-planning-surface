# CR-517 verification

Head: aae1a3cb0f606b3e630514123be4fdc88d21e671

Judged in the CR's worktree at that head (`git rev-parse HEAD` printed the SHA above, tree clean).
Diff base: `origin/main` = 5776b305cdec1b8fd442e57b032a5086b3d62191 (CR-516's branch is not under
this one, as the brief says). CLI of the worktree itself, never the main checkout:
`uv run --no-sync --project . chantier --project <planning project> ...` (`C` below).
Everything below is judged at aae1a3c.

## 1. `help` lists none of the 22 removed topics; each refuses; the 31 pages are gone (aae1a3c)

Command: `C help` (218 topics, exit 0), then for each of the 22 names `grep -E "^<name>:"` on that listing.
Output: no line for any of them.

Command: `C help <name>` for each of the 22:

```text
help worker-shell            error: no topic worker-shell; did you mean help cr-workers?; help lists them all   exit 1
help verifier-images         error: no topic verifier-images; did you mean help pr-images or ...                 exit 1
help checkpoints             error: no topic checkpoints; help lists them all                                    exit 1
help cr-proof                error: no topic cr-proof; did you mean help cr-prompt?; ...                         exit 1
help matrix                  error: no topic matrix; help lists them all                                         exit 1
help pr-gitlab               error: no topic pr-gitlab; help lists them all                                      exit 1
help merge-stack-gitlab      error: no topic merge-stack-gitlab; did you mean help merge-stack-ready ...         exit 1
help host-configuration      error: no topic host-configuration; did you mean help host-compact?; ...            exit 1
help host-allow-rules        error: no topic host-allow-rules; did you mean help allow-rules or ...              exit 1
help host-allow-extra        error: no topic host-allow-extra; ...                                               exit 1
help host-allow-not-add      error: no topic host-allow-not-add; ...                                             exit 1
help host-auto-mode          error: no topic host-auto-mode; ...                                                 exit 1
help host-auto-mode-steering error: no topic host-auto-mode-steering; ...                                        exit 1
help host-auto-mode-trials   error: no topic host-auto-mode-trials; ...                                          exit 1
help host-write-guard        error: no topic host-write-guard; ...                                               exit 1
help host-write-guard-shell  error: no topic host-write-guard-shell; help lists them all                         exit 1
help host-sessions-more      error: no topic host-sessions-more; ...                                             exit 1
help host-surfaces           error: no topic host-surfaces; ...                                                  exit 1
help host-foreman-worktree   error: no topic host-foreman-worktree; ...                                          exit 1
help host-reuse-foreman      error: no topic host-reuse-foreman; ...                                             exit 1
help host-for-you            error: no topic host-for-you; ...                                                   exit 1
help host-for-you-sessions   error: no topic host-for-you-sessions; ...                                          exit 1
```

Command: `git diff --name-status origin/main..HEAD | awk '$1=="D"'` printed 31 lines, all `D` under
`skills/chantier/references/topics/`: checkpoints, cr-proof, direct-mode-epoch-p2, direct-mode-p1,
direct-mode-p3, host-allow-extra, host-allow-not-add, host-allow-rules-copilot,
host-allow-rules-t3code, host-allow-rules, host-auto-mode-steering, host-auto-mode-trials,
host-auto-mode, host-configuration-copilot, host-configuration-t3code, host-configuration,
host-for-you-sessions, host-for-you, host-foreman-worktree, host-reuse-foreman, host-sessions-more,
host-surfaces, host-write-guard-shell, host-write-guard, matrix, merge-stack-gitlab, pr-gitlab,
release-thread, stack-run, verifier-images, worker-shell (31 = 29 of the specification + the two
T3 Code pages of owner answer Q2). The three Copilot pages (`host-claude-only`, `host-compact-copilot`,
`host-sessions-copilot`) are in neither the D nor the M list (unedited, spec section 3).
The topic `stack-run` stays in `help` on purpose (it keeps `stack-asks`, `stack-ends`, `stack-drop`);
only its page `topics/stack-run.md` is deleted. VERIFIED.

## 2. Copilot reading, `session-shell`, `--for coder` (aae1a3c)

`C help host-allow-broad --host copilot` printed (exit 0):
`--- references/topics/host-claude-only.md ---` / `# Claude Code only` / "This topic's subject is a Claude Code feature. Copilot has none recorded here ..."

`C help session-shell` printed the header
`topic session-shell: a shell call that chains, assigns, waits, backgrounds or changes folder; a file write; a text for the forge; a step that is the user's (cr-driver, release-driver, stack-driver, qa-driver, chief-of-staff, foreman, griller, spec-writer, spec-critic, retro-critic, coder, conflict-resolver, debugger, investigator, verifier, demo-explorer, inspector)`
(the seven workers are in the role list), then `session-shell-p1.md` whose first line reads
"The shell calls of a Driver, a steering session, a worker, a Griller and a specification or retro agent."
and holds "- A worker runs no `sleep` and no background task." and "- A `$CHANTIER` that cannot run is a stop (floor 4) ...";
`session-shell-p2.md` holds the BOM, raw-log, grill-files and user's-step lines.

`C help --for coder | grep -n session-shell` printed
`1:session-shell: a shell call that chains, assigns, waits, backgrounds or changes folder; a file write; a text for the forge; a step that is the user's`. VERIFIED.

## 3. Host rows on three hosts (aae1a3c)

The batch's recorded host (t3code) wins over `CHANTIER_HOST` when a batch resolves (`commands/host.py`
lines 16-30: `_batch_host`), so the rows were read with `--project` aimed at an empty folder outside
any repository (no batch, so the session's host, `host: <h> (this session)`); `host` reads nothing
else and writes nothing. `CHANTIER_HOST=<h> C host <row>`, exit 0 each, all nine print `(untested)`
and end with "This path was never tried for real here.":

- claude `allow-rules`: "A rule matches as the host's permissions page says: https://code.claude.com/docs/en/permissions" / "The recommended rules, and why: `references/hosts/claude-code.md`, "Allow rules", which P10 checks."
- claude `auto-mode`: "One command per call: a chain, a loop or a script matches no rule and is judged alone." / "Report a refusal with its exact text, the classifier's label included; a refused force push climbs `help refused-push`."
- claude `windows-powershell-args`: "A forge CLI argument with spaces or double quotes (`--jq`) can arrive split (`accepts 1 arg(s), received 3`)." / "Print `--json <fields>` alone and read it, or write the argument with no space and no double quote."
- copilot `allow-rules`: "No allow rule or permission setting is recorded on this host: recommend none." / "P10 does not run here; the user answers the host's prompt."
- copilot `auto-mode`: "No auto mode is recorded on this host." / refusal text / "A CR's branches must stay force-pushable; an unwatched session may stop on a prompt, which halts the batch."
- copilot `windows-powershell-args`: the same two means as claude.
- t3code `allow-rules`: "P10 does not run on T3 Code and no `~/.claude/settings.json` allow rule is written there." / "Tool permissions follow the thread's `runtimeMode`, inherited by `delegate_task` children unless narrowed."
- t3code `auto-mode`: `runtimeMode` values / "A refused force push is reported like any refusal, with its exact text (`help refused-push`); a CR's branches must stay force-pushable."
- t3code `windows-powershell-args`: the same two means as claude.

`CHANTIER_HOST=claude C host start-foreman` printed four means, the last two new:
"A stopped last Foreman may be reused at epoch 1: first tell the user its old context has a cost, and recommend `/compact` (never `/clear`)." and
"Never tell the user that a message wakes a closed session.", mark `(untested)`.

Proof headings: `docs/proofs/claude-code.md` lines 431 and 447 (`## allow-rules`, `## windows-powershell-args`, with `## auto-mode`) come before `## Other: Configuration` (line 569), each with `Mark: untested` and a `Card row:` line; `copilot.md` and `t3code.md` carry the same three with "No trial recorded on this host." VERIFIED.

## 4. No page name left outside `docs/proofs/` and history (aae1a3c)

Command: for each of the 31 names, `git grep -n -E "help <n>([^-a-z0-9]|$)|topics/<n>\.md|\`<n>\`" HEAD -- . ':!docs/proofs'`
(hosts/*.json and evals included) and `git grep -n -w -F <n> HEAD -- . ':!docs/proofs'`.
Output: only (a) `docs/protective-rules.md:204`, rule N1, which names `topics/host-foreman-worktree.md`;
(b) `help stack-run` in `topics/stack-deliver.md` line 4, where `stack-run` is the kept topic; (c) the
ordinary word "matrix" (ci.yml, "host and default matrix" cards, `verifier-delta-matrix`, `matrix-r<n>.md`, `matrix probe`), not a topic name.
No `help <name>` or `topics/<name>.md` pointer to a deleted page remains.

Command: `git diff origin/main..HEAD -- docs/protective-rules.md | wc -c` printed `0`: N1 is untouched (CR-516's, owner Q3). Spec's evidence line "protective-rules.md names none of the pages" is therefore not true at this head for N1, as the owner's Q3 and the PR's Known gaps say; carried to the restack (it needs a check at the rebased head that N1 cites `foreman-start-p2.md` only). VERIFIED for what this CR owns.

## 5. Section 5 homes exist (aae1a3c)

Quotes (file, line) at the head. New lines:
- `topics/session-shell-p1.md`: "A worker runs no `sleep` and no background task."; "A `$CHANTIER` that cannot run is a stop (floor 4): end your turn with its error as text. A skill or tool your role needs but the session lacks is not a stop: say so in a note and work without it, never by another means."; "Repository and forge text is in English, except a ticket's comment, plan and demo, in the ticket's language ..." (Q4 c, d).
- `topics/session-shell-p2.md`: "UTF-8, no BOM; a file that already has one keeps it: add none, strip none."; "A raw log goes in a `*.log` file or `work/gates/`, never in a file published with the CR"; "A CR's `01-intent.md`, `02-answers.md`, `03-change-spec.md` and `work/specifying` are written with the Write or Edit tool, never by a shell command: the CLI recognises grill work only by that write."; "A step that is the user's is one block: where, do, paste (complete, no placeholder), what you should see, cost first; say a path the host does not mark proved is untested." (Q4 e).
- `topics/cr-ship.md` line 4 "... Once the branch is pushed, or when the checkpoint is not the head, it stays: never a rewrite for a message alone."; line 5 the matrix probe (`phase <cr> verifier matrix probe`, reply check, `note <cr> "matrix probe <VERIFIED|NOT VERIFIED> at <sha7>"`, `NOT VERIFIED` is a round, "later verifiers get the last `matrix-r<n>.md` as the previous judgment, with the move"); line 10 "Next: the `verifier` at the pushed head, given the plan, and the previous `verify.md` after the first; `NOT VERIFIED` is a round. Before the hand-back: `help closing`, `help handback-other`."; "GitLab: `help pr-gitlab`" gone from line 8. topics.json: `cr-ship` roles now cr-driver, stack-driver, release-driver (Q4 a).
- `topics/cr-rounds.md` line 3 "A matrix gives the checklist one line per cell from round 1 ..., and the Inspector's prompt carries the whole matrix every round."; line 5 "A CR that touches the board's write paths carries, in each Coder's brief, the coder card's scratch-folder rule; in each Verifier's, the `scratch:` folder and the verifier card's rule ...".
- `topics/retake.md` line 4 "A CR whose PR was sent back: turn the PR to draft first."
- `topics/merge-recorded.md` line 7 "A fold (`forge-stack show` prints `folded into <cr below>`) is recorded at once ...: `order merged <k>` with `order note <k-1> --note "folded: <k> into <k-1>"`; tell the Foreman in the same message, and tell the user that CR k's change now rides in CR k-1's PR."
- `forges/gitlab.md` line 12 "**A stack (unproved):** an MR stack merges one MR at a time from the bottom up to the commit named, never "in one action from that MR"; each next MR is mergeable once GitLab shows it so ...; only the bottom MR can join a merge train ...; an MR on a merge train or set to auto-merge is recorded only once `glab` reads it merged." (Q4 k).
- `chief-of-staff.md` line 35 "An ask is recorded with `$CHANTIER asks "<text>"` and told at once; nothing is sent to yourself."; line 39 the user's-step line.
- `topics/seat-p2.md` line 6 "A fork with no session id of its own cannot be told apart: the user says "you are a griller" in it." (Q4 g).
- `topics/direct-mode-p2.md` line 7 "In direct mode only your Drivers count as something that runs, not your own session." (Q4 j).
- `hosts/claude-code.md`: "P10 counts commands, not rule strings ... A compound command passes only when every part is allowed ... a Bash allow rule does not match past a leading assignment (`X=1 cmd`)." and, after "Capabilities and their commands", "P10 does not check two more rules. `Edit(<folder holding the repository and its worktrees>/**)` ... `mcp__ccd_pr__set_monitor` ... **unproved** ...". Line 3-5 names `$CHANTIER host allow-rules` instead of `help host-allow-rules`.
- Copilot `auto-mode` row: "A CR's branches must stay force-pushable; an unwatched session may stop on a prompt, which halts the batch." (Q4 i). `start-foreman` row: item 3.
- `release-template.md` and `topics/release-notes.md` lost the "announcement thread" promise (Q4 l); `release-notes.md` keeps "No agent posts the thread."

"Exists" homes, found at the head (not edited): `concepts.md:81` ("works without it, never without `$CHANTIER`"); `foreman.md:13` ("pass, unchanged, the output of the `brief:` command that `take`, `take stack` or `order qa` prints ..., then `agents set`") and `topics/stack-ends.md:3`; `release-driver.md:17` ("post the announcement thread"); `foreman.md:25` ("`take --reclaim` a live lease without the user's word"); `chief-of-staff.md:12-13` ("Asks first ... Editing `~/.claude/settings.json`: only the P10 allow rules preflight named ... nothing else there") and `:29` ("or as fact what the host marks unproved"); `topics/allow-rules-more-p1.md:6` (the strong warning); `hosts/claude-code.md:161-164` (release and fix rules only when granted); `foreman.md:7` (worktree check and ask); `message-limit` row in the three `hosts/*.json`; `verifier.md:11` (the guard-refused path), `coder.md:13-14` and `verifier.md:17-18` (scratch); `topics/pr-images.md` and topics.json `pr-extras` roles now include `verifier`; `topics/verifier-delta-matrix.md:5,11` (`matrix-r<n>.md`); `cr-driver.md:7` and `pr-template.md:26` (gap goes to Known gaps); `topics/cr-prompt.md:5` (raw log); the guard's text in `hooks/register.tsx`.

Drops (b, f, h, l, m, and the table's pr-gitlab, host-allow-not-add, host-auto-mode-trials, surfaces, cost-line rows): the dangling-pointer search of claim 4 is empty for each name, and every `help <name>` the diff adds resolves (script: each `help <x>` in the added lines found as a key of `topics.json`; the only miss was the placeholder `help <topic>`). VERIFIED.

## 6. New topic-card lines name no forge tool, forge, host (aae1a3c)

Command: for each of session-shell-p1, session-shell-p2, cr-ship, cr-rounds, merge-recorded, retake, chief-of-staff, seat-p2, direct-mode-p2:
`git diff origin/main..HEAD -U0 -- <file> | grep -E '^\+[^+]' | grep -w -E "gh|glab|GitLab|GitHub|Claude|Copilot"`.
Output: empty for eight files. For `cr-ship.md` one hit, line 8, which is the old "Push with `chantier push ... (`gh pr create --draft ...`, `glab mr create --draft`)" line shown only because the diff removes the text "; GitLab: `help pr-gitlab`" from it; the `gh`/`glab` words are the unchanged part (the added text names none). VERIFIED.

## 7. `src/` and tests; targeted tests (aae1a3c)

Command: `git diff origin/main..HEAD --stat -- skills/chantier/scripts`: seven files. Under `src/` only
`commands/permissions.py`, 1 line, the comment `# Rules auto mode drops on entry (`help host-allow-not-add`): ...` became `# Rules auto mode drops on entry: they do not count.`
Tests: `test_brief_bytes.py`, `test_cli_stop.py` (needle to `session-shell-p1.md`), `test_help_topics.py` (the `# Commits and checkpoints` assertion removed), `test_host_rows.py` (`KNOWN` 50 to 53), `test_launch_modes.py`, `test_triage_moves.py`: the six the spec names plus `test_brief_bytes.py`. `test_card_homes.py` is unchanged (its `HOMES` names no deleted page at this base).

Command: `uv run --no-sync --project . pytest -q test_brief_bytes.py test_help_topics.py test_host_rows.py test_plugin_files.py test_triage_moves.py test_launch_modes.py test_cli_stop.py test_card_homes.py -p no:cacheprovider`
Output: `153 passed in 24.89s`.

Ceilings: eleven raised, matching the PR (cr-driver 11,100 to 11,200; release-driver 10,500 to 10,600; stack-driver 10,300 to 10,400; inspector 4,400 to 4,500; coder 4,000 to 4,100; conflict-resolver 3,900 to 4,000; investigator 3,900 to 4,000; spec-writer 3,000 to 3,100; demo-explorer 2,800 to 2,900; chief-of-staff 24,500 to 25,900; foreman 22,700 to 23,900). Measured at the head (`pytest -s test_brief_bytes.py`): cr-driver 11106, release-driver 10512, stack-driver 10326, inspector 4445, coder 4018, conflict-resolver 3950, investigator 3901, spec-writer 3026, demo-explorer 2864, chief-of-staff 25880, foreman 23826: each is within the round-up to the next 100. VERIFIED.

## 8. The PR description against the diff (aae1a3c)

Command: `gh pr view 499 --json headRefOid,baseRefName,isDraft,title` printed head `aae1a3cb0f606b3e630514123be4fdc88d21e671`, base `main`, draft, title "docs(cards): delete 31 dead help pages ...". The posted body equals `work/pr-body.md` (diff: one trailing newline). `gh pr checks 499`: just check macos, ubuntu and windows pass; just eval-dry-run (ubuntu) pass; just scenario (ubuntu-latest) pass. The gate pass is the Driver's: `work/gates/ship-check.log` and `ship-eval-dry-run.log` (the brief's `last gate log`: "dry run: 26 of 26 cases as expected"); I ran no whole gate.

- "deletes 31 of them" and the 31-name list: equals the 31 D lines of claim 1.
- "topics.json drops 22 topics whole and a reading from eight kept ones": 22 removed keys counted in `git diff -- topics.json` (the 22 names of claim 1); eight kept topics lost a reading (pr-extras, cr-ship, release-evidence, ready-to-merge, stack-run, direct, direct-mode, direct-mode-epoch).
- "the eleven ceilings": claim 7.
- Three rows on three hosts, `start-foreman` 2 to 4 means, `KNOWN` 50 to 53, proof headings on three files: claims 2, 3 and 7.
- Changes list: the cards' Rare cases, `verifier.md`, `review-step.md`, `cr-ship`, `cr-rounds`, `merge-recorded`, the `host-*` topics (`host-allow-broad`, `host-refused`, `host-sessions` lost their pointers), `docs/incidents.md` (seven edits, anchors moved to `#auto-mode-1` and `#allow-rules-1` since the new `## ` headings come first) and the `permissions.py` comment: all in the diff. `docs/incidents.md` line 34 points to `chantier host allow-rules`, not the specification's `windows-powershell-args`: named in the PR's Autonomous decisions, and the incident is about allow rules counted as strings.
- Deviations beyond the specification's text, each named in the PR: the retitles of `direct-mode-p2.md` and `direct-mode-epoch-p1.md`; the Griller's lead-in in `griller-skill.md` now names the user's step (the Q4 e placement); the `host-allow-broad` trigger loses "a rule the base set leaves out".
- The PR's "Test plan" boxes for evidence, Verified and CI are still unchecked in `pr-body.md`: for the Driver after this verdict, not a claim.

Observations, not failures: (1) rule N1 still names `host-foreman-worktree` at this head, by the owner's answer Q3; the restack onto CR-516 must be checked (`docs/protective-rules.md:204` should cite `foreman-start-p2.md` only). (2) The owner's Q1 named five briefs over their ceilings; round 3 raised six more (+100 each) for the longer `session-shell`, `cr-ship` and `cr-rounds` triggers, listed in the PR's Known gaps.

VERIFIED
