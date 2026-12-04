# Verify CR-543 "Board pane opens on /chantier-board only; welcome lists entry points"

Head: 3613d64b6092fc9c6ae50e648ebf063218728270

PR: https://github.com/gsemet/chantier/pull/521 (draft; `gh pr view 521 --json headRefOid` = the SHA above).
Re-verification at 3613d64 after the first pass failed at b2cfdf3 (the web Help still said "or by loading the Chief of
Staff"; the scan test read `*.md` only). `git diff b2cfdf3 HEAD --stat`: only `en-help.js`, `fr-help.js` and
`tests/test_help_topics.py` changed (3 files, 7 insertions, 5 deletions); `hooks/`, the cards, `SKILL.md`, `docs/` and
`README.md` are identical to b2cfdf3. `git status --short` empty after every run. Raw outputs:
`work/verifier/evidence/*-3613d64.log`.

## Claim 1: the hooks. A skill load opens no pane; the role is still recorded; `/chantier-board` unchanged

SHA: 3613d64. Command: `just mod` in the worktree (`evidence/just-mod-3613d64.log`): exit 0, `126 pass / 0 fail`,
including
```
(pass) loading the chantier skill opens no pane and returns its prompt unchanged
(pass) loading the chantier:chief-of-staff skill opens no pane and returns its prompt unchanged
(pass) loading the chantier:griller skill opens no pane and returns its prompt unchanged
(pass) loading the chantier:status skill opens no pane and returns its prompt unchanged
(pass) loading the another skill opens no pane and returns its prompt unchanged
(pass) /chantier-board opens the pane, then closes it
(pass) a compaction of a session that loaded a role skill ends with the reload line, manual or auto
```
`git diff b5e111f8 HEAD -- hooks/register.tsx`: `PANE_SKILLS` and the `open($)` call of the `skill.prompt` hook are gone;
`ROLE_SKILLS` and the `roles` update stay; the comment says the hook records the role and "opens nothing: the pane
opens on `/chantier-board` only". `COMMAND`, `command.run` untouched.

VERIFIED.

## Claim 2: the new hook test fails on the previous code

carried from b2cfdf3: `hooks/register.test.tsx` and `hooks/register.tsx` are identical at 3613d64 (the diff since
b2cfdf3 touches neither). Judged then on base b5e111f8 with the head's test copied over it:
`claude plugin test .` exit 1, `124 pass / 2 fail`, the `chantier` and `chantier:chief-of-staff` cases,
`Expected: 0 Received: 1` (`evidence/mod-base-b5e111f8-newtest.log`).

VERIFIED (carried from b2cfdf3).

## Claim 3: the welcome ends with the three entry points, no key

SHA: 3613d64. Command: `cd skills/chantier/scripts/cli && uv run --no-sync python -m pytest tests/test_help_topics.py -q`
(`evidence/test_help_topics-3613d64.log`): `31 passed in 0.89s`, exit 0. It includes
`test_the_welcome_ends_with_the_boards_entry_points_and_no_key[first-turn|router]` (the three commands, the host id
`claude` and not `claude-code`, no `?k=`, no URL with a key, no "run webui"). Shipped text: the
`first-turn` topic's last bullet (`skills/chantier/references/topics/first-turn.md:8`) names `/chantier-board` (host
`claude` only), `chantier live` with the `url` of `STATUS.json`'s `services` `server` entry (or "no server" and
`chantier webui` starts one), `chantier webui` (link with its key); "Name the command, never its link or key, and do not
run `webui` for this." `skills/chantier/SKILL.md:17`, the router's role question, ends with the same three. No
`https?://` and no `?k=` in either (the test checks it).

VERIFIED.

## Claim 4: no shipped text under `skills/`, `agents/`, `com.github.copilot/agents/` says a skill load opens the pane

SHA: 3613d64. Spec section 2: "a search of `skills/`, `agents/` and `com.github.copilot/agents/` for those words must
find none left".

Command 1: `grep -rn -i -E "opens it too|by loading|loading the (Chief|chantier)|opens the pane|pane opens|en chargeant|charge le Chief|loads? the (Chief|chantier)" skills agents com.github.copilot/agents docs/boards.md README.md CONTRIBUTING.md hooks/register.tsx`
(tests excluded): the only line is `hooks/register.tsx:1003`, the new comment "opens nothing: the pane opens on
`/chantier-board` only" (a negation, not a claim).
Command 2: `grep -rn -i -E "(loads?|loading|charg\w+).{0,50}(pane|volet)|(pane|volet).{0,50}(loads?|loading|charg\w+)"` over the
same folders and files (tests excluded): no line about the pane (the hits are the web board's file-panel code:
`panelFile`, `loadFile`, unrelated).
Command 3: `grep -rn -o -i -E ".{0,70}/chantier-board.{0,80}" skills agents com.github.copilot/agents`: the mentions of the
command under `skills/` are `first-turn.md:8`, `SKILL.md:17`, and the two web Help strings, now
`...opened with /chantier-board only.` (`en-help.js:63`) and `...ouvert avec /chantier-board seulement.` (`fr-help.js:66`).
Nothing under `agents/` or `com.github.copilot/agents/`.
`docs/boards.md:22-23` ("Loading a skill opens nothing; the first-turn welcome names the command."), `README.md:239`
("open it with `/chantier-board`.") and `CONTRIBUTING.md:184` (the hook list, true as the spec allows) are clean.
The web client's `DESIGN.md` has no sentence on the pane or on a skill load (grep above: only file-panel lines), so it
stays true.
The widened test is proof now: `test_no_shipped_text_says_a_skill_load_opens_the_pane[skills|agents|com.github.copilot/agents]`
scans `*.md` and `*.js` (`tests/test_help_topics.py`, in the 31 passed above). Negative check: its regex run on the b2cfdf3
text of `en-help.js` and `fr-help.js` gives 1 hit each, on the head's text 0 hits each.

VERIFIED.

## Claim 5: `just check`, `just mod`, CI, the gate

SHA: 3613d64. `just check` run here in the worktree (`evidence/just-check-3613d64.log`): exit 0, `3297 passed, 39 skipped
in 183.12s`, then `release-notes: ... ok` (this is Windows, one of the three systems). `just mod`: exit 0, 126 pass,
0 fail (claim 1). `gh pr checks 521` at this head: `just check (ubuntu-latest)` pass 3m44s, `just eval-dry-run`
pass 1m53s; `just check (macos-latest)`, `just check (windows-latest)` and `just scenario (ubuntu-latest)` still pending
when read (not red). The change under `hooks/`, the cards and the web Help strings: no long gate owed here; the gate is
waived for the stack (`gate: waived (O-11, stack)`, validated by CR-548). `just eval-dry-run` is owed for a change under
the CLI's `src/` (the two i18n files): it is green on CI at this head. The three pending jobs must be green before the
PR is called ready; that is not a failure of the CR.

VERIFIED (the two local checks at this head, the ubuntu CI jobs green; the pending jobs named above).

## Claim 6: the PR description

SHA: 3613d64. `gh pr view 521` body (`work/pr-body.md`) read against the diff: the Changes section lists the two web Help
strings, the renamed and widened test (`*.md` and `*.js`), the hook change, the first-turn bullet and the router
sentence, the docs, with the amend `3613d64` named; the test plan quotes `just check` 3297 passed 39 skipped, `just mod`
126 pass, `test_help_topics.py` 31 passed, all matching the runs above. The choices (host `claude` only, no key, no
`webui` run, address from `STATUS.json`) match `first-turn.md:8`. It states the unticked boxes honestly (the screenshot
as a Known gap; verified and CI at 3613d64 "pending"). Nothing in it is false at this head.

VERIFIED.

## UNVERIFIED

- The pane's screenshot from a real Claude Code session (spec evidence 5): not capturable here; named in the PR's
  Known gaps, as the spec says it stays until the user gives one.
- The welcome as the model words it live; only the shipped text is proved.
- `just check (macos)`, `just check (windows)` on CI and `just scenario (ubuntu)`: pending when read.

VERIFIED
