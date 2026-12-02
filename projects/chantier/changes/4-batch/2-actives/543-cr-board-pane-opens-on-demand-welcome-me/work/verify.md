# Verify CR-543 "Board pane opens on /chantier-board only; welcome lists entry points"

Head: 1c5ec2aad26e620cd3bd970387edd7721363e90f

PR: https://github.com/gsemet/chantier/pull/521 (draft, base `chantier/batch-33/cr-540-…`). Verified in the
Driver's worktree at that head (`git rev-parse HEAD` = the SHA above, `git status --short` empty before and
after: nothing in the worktree was edited). Negative checks ran on throwaway copies under
`work/scratch/` (`base-55f9b451/`, `hostid-neg/`). Raw outputs: `work/verifier/evidence/`.

## Claim 1: the hooks. A skill load opens no pane; the role is still recorded; `/chantier-board` unchanged

SHA: 1c5ec2a. Command: `just mod` (= `claude plugin validate .` then `claude plugin test .`), in the worktree.

Output (`evidence/just-mod-1c5ec2a.log`): exit 0, `122 pass / 0 fail / Ran 122 tests across 1 file`, and:

```
(pass) loading the chantier skill opens no pane and returns its prompt unchanged
(pass) loading the chantier:chief-of-staff skill opens no pane and returns its prompt unchanged
(pass) loading the chantier:griller skill opens no pane and returns its prompt unchanged
(pass) loading the chantier:status skill opens no pane and returns its prompt unchanged
(pass) loading the another skill opens no pane and returns its prompt unchanged
(pass) /chantier-board opens the pane, then closes it
(pass) a compaction of a session that loaded a role skill ends with the reload line, manual or auto
(pass) a session that loaded no role skill, or only another, gets its compaction unchanged
```

The five-skill parametrized test asserts `out.text === 'THE PROMPT'` and `w.calls.open === 0`
(`hooks/register.test.tsx:207-216`). `git diff 55f9b451 HEAD -- hooks/register.test.tsx` shows the
`/chantier-board` test and the compaction tests (the ones calling `$.skill.prompt` with `chantier:chief-of-staff`,
`chantier:griller`, `chantier:status`, `chantier`, at lines 1103-1159) are not in the diff: unchanged.
The other tests only swap the helper `skill($)` for `openBoard($)` (opens through `/chantier-board`).

`hooks/register.tsx` at the head: `grep -n "PANE_SKILLS\|ROLE_SKILLS" hooks/register.tsx` gives only
`27:const ROLE_SKILLS = [...]` and `1002:    if (ROLE_SKILLS.includes(name)) await update($, roles, ...)`;
no `PANE_SKILLS`. The `skill.prompt` hook (lines 996-1004) is `const result = await next(e)`, the `roles`
update, `return result`: no `open($)`. The comment above it now says it records the role and opens nothing.

VERIFIED.

## Claim 2: the new test proves the change (fails on the previous code)

SHA of the code under test: base 55f9b45176bdfaa83d7bc95dbd5dfec4adccbab8 (`git archive 55f9b451`, extracted to
`work/scratch/base-55f9b451/`, the head's `hooks/register.test.tsx` copied over it; base `hooks/register.tsx`
still has `PANE_SKILLS`, `grep -c PANE_SKILLS` = 2). Command: `claude plugin test .` there.

Output (`evidence/mod-base-newtest.log`): exit 1, `120 pass / 2 fail`:

```
(fail) loading the chantier skill opens no pane and returns its prompt unchanged   Expected: 0  Received: 1
(fail) loading the chantier:chief-of-staff skill opens no pane and returns its prompt unchanged   Expected: 0  Received: 1
(pass) loading the chantier:griller / chantier:status / another ... (these never opened it)
```

So the test fails on exactly the two skills that opened the pane, and passes at the head.

VERIFIED.

## Claim 3: the welcome ends with the three entry points (CLI as a user's session calls it)

SHA: 1c5ec2a. Command: `uv run --no-sync --project C:/Users/gaeta/Projets/chantier.worktrees/batch-33-CR-543 chantier help first-turn`
(exit 0, `evidence/help-first-turn.txt`). Its last line:

```
- End with the board's entry points, one short line each: `/chantier-board` shows or hides the board pane (only when the session's host, `$CHANTIER host`, is `claude`: the pane is its mod; elsewhere leave this line out); `chantier live` is the terminal client of the surface server, at the address of the `server` entry of `STATUS.json`'s `services` (its `url`, which holds no key), or, with no server running, say so and that `chantier webui` starts one; `chantier webui` prints the web board's link with its key and starts the server when none runs. Name the command, never its link or key, and do not run `webui` for this.
```

Router: `skills/chantier/SKILL.md` line 17 (first bullet) now reads "ask the user which role they want …, the Chief
of Staff or a Griller, ending the question with the board's entry points as the `first-turn` topic gives them
(`/chantier-board` on the host `claude` only, `chantier live` and the server's address, `chantier webui` for the web
board's link with its key, which you never write or fetch), then load that skill …".

Host id (`evidence/host-ids.txt`): `CHANTIER_HOST=claude chantier host` prints `host: claude (this session)`;
`CHANTIER_HOST=copilot` prints `host: copilot`; `CHANTIER_HOST=t3code` prints `host: t3code`;
`CHANTIER_HOST=claude-code` is refused: `error: unknown host \`claude-code\`: one of claude, copilot, t3code`
(`plugin_files.py:27 HOSTS = ("claude","copilot","t3code")`, `detect_host`). `references/hosts/claude-code.json`
line 2 is `"host": "claude"`; the file stem `claude-code` is not an id. So the sentences name the CLI's id
`claude`, and leave the pane line out for `copilot` and `t3code` (per the PR's Autonomous decisions and spec open
question 3: T3 Code left out until answered).

No key, no link, `webui` not run: `tail -1 first-turn.md | grep -c -E '\?k=|https?://'` = 0; the same grep on SKILL.md's
first bullet finds nothing. Every `webui` occurrence in both texts names the command (`` `chantier webui` starts one``,
``prints the web board's link with its key``, "which you never write or fetch", "do not run `webui` for this"); none
asks to run it. I ran `chantier host` only, never `webui` or `serve`.

VERIFIED.

## Claim 4: no card says a skill load opens the pane

SHA: 1c5ec2a. Commands and output in `evidence/search-pane.txt`:
- `grep -rn -i -o -E ".{0,90}\bpane\b.{0,70}"` over `skills/chantier/references`, `skills/chantier/roles.yaml`, every
  `skills/*/SKILL.md`, `agents/`, `com.github.copilot/agents/`, `CONTRIBUTING.md` found, besides the new
  `first-turn.md` line: `concepts.md:67` ("shown by the board, `status` and the pane", the phase), `merge-gaps.md:8`
  (a screenshot of the pane asked of the user), `orders.md:6` (an evidence note: the user's screenshot of the pane),
  `CONTRIBUTING.md:182,185,193,315,319` (the mod; line 184 lists the hooks `skill.prompt`, `session.compact`, the
  `/chantier-board` command: the spec says that stays true). None says a skill load opens it. `agents/` and
  `com.github.copilot/agents/` have no sentence about the pane (`chantier-board-griller` is the Griller's name).
- `grep -rn -E "chantier-board|opens it too|PANE_SKILLS|by loading the|loading the .(chantier|chief)"` over the same
  folders plus `docs/boards.md`, `README.md`, `hooks/`: only `first-turn.md:8`, `SKILL.md:17`, `docs/boards.md:22`,
  `README.md:239`, `CONTRIBUTING.md:184`, `hooks/register.tsx:26,997`, the test file, and the unrelated
  `x-chantier-board-key` header. No "opens it too", no "by loading".
- `docs/boards.md` "How to open it" (lines 20-23) now: "`/chantier-board` shows or hides it. Loading a skill opens
  nothing; the first-turn welcome names the command."
- `README.md:238-239`: "On Claude Code, a read-only pane shows the same record beside it; open it with
  `/chantier-board`. See [boards]…" (the "or by loading the Chief of Staff" is gone).

VERIFIED.

## Claim 5: the card tests pass; the host-id pin fails with `claude-code`

SHA: 1c5ec2a. Command: `python -m pytest tests/test_help_topics.py -p no:cacheprovider -v` in
`skills/chantier/scripts/cli` (via `uv run --no-sync --project <worktree>`), `evidence/test_help_topics-1c5ec2a.log`:
`30 passed in 4.72s`, including
`test_the_welcome_ends_with_the_boards_entry_points_and_no_key[first-turn]` PASSED,
`…[router]` PASSED, `test_no_shipped_card_says_a_skill_load_opens_the_pane[skills]`,
`[agents]`, `[com.github.copilot/agents]` PASSED.

Negative: `git archive HEAD skills` into `work/scratch/hostid-neg/`, `` `claude` `` replaced by `` `claude-code` `` in the
`first-turn.md` line and in `SKILL.md` line 17 (`grep -c claude-code` = 1 in each), then the same pytest with
`-k "welcome or no_shipped"` (`evidence/hostid-negative.log`):

```
E       AssertionError: first-turn
E       AssertionError: router
FAILED tests/test_help_topics.py::test_the_welcome_ends_with_the_boards_entry_points_and_no_key[first-turn]
FAILED tests/test_help_topics.py::test_the_welcome_ends_with_the_boards_entry_points_and_no_key[router]
```
(at `tests\test_help_topics.py:306`, `assert f"`{host_id}`" in text and "`claude-code`" not in text`.)

VERIFIED.

## Claim 6: `just check` and CI, cited, not re-run

SHA: 1c5ec2a. `gh pr checks 521 --repo gsemet/chantier` (PR head `1c5ec2aad26e620cd3bd970387edd7721363e90f`,
`gh pr view … headRefOid`): `just check` macos pass 8m2s, ubuntu pass 3m15s, windows pass 13m32s; `just eval-dry-run`
(ubuntu) pass; `just scenario` (ubuntu) pass. The Driver's `work/check-1c5ec2a.log` ends `exit 0`. No long gate is
owed: the batch record says `gate: waived (O-11, stack)`, validated by CR-548, and the head touches hooks, cards and
docs only. `just mod` was run above (claim 1).

PR description checked against the above: its Deliverables, the Claude-Code-only line, the T3 Code gap and the
no-key choice all match what the head does.

VERIFIED.

## UNVERIFIED

- The pane's screenshot from a real Claude Code session (the spec's evidence item 5, `AGENTS.md`): not capturable
  here. It is named in the PR's Known gaps ("No screenshot of the pane from a real session"), so the Chief of Staff
  asks the user for one. This does not change the verdict (the project's rule is the Known-gaps line until the
  image is there).
- Welcome behaviour as the model gives it in a live session (the sentence's wording in the user's language) was not
  run; only the shipped text is proved.

VERIFIED
