# Verify CR-543 "Board pane opens on /chantier-board only; welcome lists entry points"

Head: b2cfdf32709f473f8b8c968116d37a7893e50975

PR: https://github.com/gsemet/chantier/pull/521 (draft; head `gh pr view 521 --json headRefOid` = the SHA above).
Re-verification after the amend b9de5c2 -> b2cfdf3 and the restack onto CR-542 (b5e111f). Judged in the Driver's
worktree at that head; `git status --short` empty after every run. The negative check ran on a throwaway
`git archive` copy under `work/scratch/base-b5e111f8/`. Raw outputs: `work/verifier/evidence/*-b2cfdf3.log`.

## Claim 1: the hooks. A skill load opens no pane; the role is still recorded; `/chantier-board` unchanged

SHA: b2cfdf3. Command: `just mod` in the worktree (`evidence/just-mod-b2cfdf3.log`): exit 0, `126 pass / 0 fail`,
including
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
`git diff b5e111f8 HEAD -- hooks/register.tsx`: `PANE_SKILLS` and the `open($)` in the `skill.prompt` hook are gone;
`ROLE_SKILLS` and the `roles` update stay (`grep -n "PANE_SKILLS\|ROLE_SKILLS" hooks/register.tsx` = lines 27 and 1008
only); the comment now says the hook records the role and opens nothing. The two-line amend (`skill($)` ->
`openBoard($)`) only swaps the helper in tests; no `skill(` helper is left (the suite is green).

VERIFIED.

## Claim 2: the new hook test fails on the previous code

SHA of the code under test: base b5e111f8 (CR-542 head), with the head's `hooks/register.test.tsx` copied over it
(`grep -c PANE_SKILLS` of its `register.tsx` = 2). Command: `claude plugin test .` there
(`evidence/mod-base-b5e111f8-newtest.log`): exit 1, `124 pass / 2 fail`: the `chantier` and `chantier:chief-of-staff`
cases, `Expected: 0 Received: 1`; the other three cases (never opened it) pass.

VERIFIED.

## Claim 3: the welcome ends with the three entry points, no key

SHA: b2cfdf3. `chantier help first-turn` (exit 0, `evidence/help-first-turn-b2cfdf3.txt`), last bullet: `/chantier-board`
(host `claude` only), `chantier live` with the address from `STATUS.json`'s `services` `url` (or "no server" and
`chantier webui` starts one), `chantier webui` prints the link with its key; "Name the command, never its link or key,
and do not run `webui` for this." `tail -1 … | grep -c -E '\?k=|https?://'` = 0. Router: `skills/chantier/SKILL.md:17`
ends its role question with the same entry points (`git diff b5e111f8 HEAD`). The card tests pass:
`python -m pytest tests/test_help_topics.py` in `skills/chantier/scripts/cli`: `31 passed`, exit 0
(`evidence/test_help_topics-b2cfdf3.log`), covering the welcome's pins for `first-turn` and `router`.
The host id `claude` was judged at 1c5ec2a (`CHANTIER_HOST=claude-code` refused, `plugin_files.py` `HOSTS`); the
sentences are unchanged since (`git diff 1c5ec2a b2cfdf3` touches none of them: the CR's own files are identical).

VERIFIED.

## Claim 4: no shipped text under `skills/`, `agents/`, `com.github.copilot/agents/` says a skill load opens the pane

SHA: b2cfdf3. The spec (section 2): "At the head under test, a search of `skills/`, `agents/` and
`com.github.copilot/agents/` for those words must find none left."

Command: `grep -rn -i -E "opens it too|by loading|loading the (Chief|chantier)|opens the pane|pane opens" skills agents
com.github.copilot/agents docs/boards.md README.md CONTRIBUTING.md hooks/register.tsx` (excluding `tests/`), and a
second `grep -rn -o -i ".{0,60}/chantier-board.{0,80}" skills`. Output, two hits left under `skills/`, both on a base
file this CR does not touch:

```
skills/chantier/scripts/cli/src/chantier/clients/web/js/i18n/en-help.js:63: ... - A read-only pane in Claude Code,
    opened with /chantier-board or by loading the Chief of Staff.\n- chantier live, a view of a running board ...
skills/chantier/scripts/cli/src/chantier/clients/web/js/i18n/fr-help.js:66: ... - Un volet en lecture seule dans
    Claude Code, ouvert avec /chantier-board ou en chargeant le Chief of Staff.\n- chantier live, ...
```

These are the web board's Help view ("The same record is shown three ways"), shipped to the user: the sentence says
loading the Chief of Staff opens the pane, which this CR makes false (`git diff b5e111f8 HEAD --stat --
skills/chantier/scripts/cli/src/chantier/clients/web` is empty). The shipped test
`test_no_shipped_card_says_a_skill_load_opens_the_pane` scans only `*.md` (`p in rglob("*.md")`,
`tests/test_help_topics.py:328`), so it passes without seeing them (`31 passed` above): it is not proof of the claim.
`docs/boards.md:22`, `README.md:239`, `CONTRIBUTING.md` and the cards are clean.

NOT VERIFIED: the web client's Help text (en and fr) still tells the user a skill load opens the pane. Remedy: say
`/chantier-board` only in both strings (the web client's `DESIGN.md` is read first, per AGENTS.md) and make the test
scan the web client's `.js` strings too, or the spec's search is not met.

## Claim 5: `just check` and CI

SHA: b2cfdf3. `gh pr checks 521` at this head: `just check (ubuntu-latest)` pass 3m55s, `just eval-dry-run` pass 1m27s;
`just check (macos)`, `just check (windows)` and `just scenario (ubuntu)` still pending when read. `just check` itself
was not re-run here; the Driver's record is at 1c5ec2a (carried from 1c5ec2a: the CR's files are unchanged but for the
two-call test fix, which `just mod` covers). The gate is waived for the stack (`gate: waived (O-11, stack)`).
Not a verdict on its own: the three pending jobs must be green at this head before the PR is ready.

## UNVERIFIED

- The pane's screenshot from a real Claude Code session (spec evidence 5): not capturable here; named in the PR's
  Known gaps.
- The welcome as the model words it live; only the shipped text is proved.

NOT VERIFIED
