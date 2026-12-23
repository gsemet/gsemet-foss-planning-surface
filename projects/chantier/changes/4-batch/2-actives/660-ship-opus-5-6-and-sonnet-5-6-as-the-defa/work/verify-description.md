# CR-660 description check

Result: NOT VERIFIED
Head: 9279f80228d9c7606390f5b7d4cf595bbb03d1f6
Checked: the body of PR 698 as posted (draft), same text as `pr-body.md`.
Failed: "A user's list naming a removed model is still accepted as written on Copilot" is false.
The specification states the same sentence, so this is also a CR claim that does not hold.
`verify.md` (VERIFIED) did not test it: my earlier pass missed it.

## Failed: removed models on Copilot (9279f80)

`chantier playbook --host copilot` on a scratch repository, `hosts.copilot.roles.coder.model: ["<id>"]`,
once with the head's code and once with the base's (`1c95153`). Full output: `verifier/names-head-base.log`.

| Configured id | Base | Head |
| --- | --- | --- |
| `claude-opus-5` | accepted | exit 2: ambiguous, `claude-opus-5.5`, `claude-opus-5.6` |
| `claude-fable-5` | accepted | exit 2: ambiguous, `claude-fable-5.1`, `claude-fable-5.2` |
| `claude-opus-4.8-(fast-mode)` | accepted | exit 2: not a valid model identifier |
| `kimi-k3` | `kimi-k3` | exit 0, but resolves to `kimi-k3.1-pro`, another model |
| `gemini-4-argon`, `gpt-5.6-terra`, `grok-4.6`, `mai-code-1.1-flash` | accepted | accepted as written |

Refusal text: `role "coder": model "claude-opus-5" is ambiguous on Copilot: it matches claude-opus-5.5
(Claude Opus 5.5), claude-opus-5.6 (Claude Opus 5.6)`.

Cause: the catalog refresh removes these ids, so they now go through short-name matching.
A user of one of the first three gets a refused `chantier.yaml` after the upgrade.
Accepting that (and saying so in the PR) or changing the code is not the Verifier's call.

If it is accepted, the body should say, in Changes:
"On Copilot, a user's file naming `claude-opus-5`, `claude-fable-5` or `claude-opus-4.8-(fast-mode)` is now
refused, and `kimi-k3` now resolves to `kimi-k3.1-pro`; the other four removed identifiers are still accepted
as written." and Blast radius should name the Copilot refusals beside the `claude` one.

## Failed: short names (9279f80)

Impacts says "`opus` and `sonnet` in a user's file now mean 5.6". Same run, `model: opus` and `model: sonnet`:
- claude: start 5.6 (true);
- t3code: kept as written (`model=opus`), base and head;
- copilot: exit 2, `model "opus" is ambiguous on Copilot: it matches claude-opus-4.8, claude-opus-5.5,
  claude-opus-5.6` (the same for `sonnet`); refused on the base too.

Replacement: "Roles run Opus 5.6 or Sonnet 5.6 by default; on Claude Code, `opus` and `sonnet` in a user's
file now mean 5.6."

## The rest of the body: holds

- Renders: sections, fold, table-free lists and the code block; head unchanged, no `STALE` mark.
- Images: the four attachments download (HTTP 200) and have the SHA-256 of the four files in
  `verifier/evidence/`. Each opened: captions match, only "5.5" to "5.6" differs, no username or home path.
- Box "New or changed tests (they fail on the previous code)": no proof was recorded before this pass.
  Run now (the CR adds and changes these tests): base tree `1c95153` with the head's `tests/`, 12 changed
  test files, `pytest -q`: `72 failed, 215 passed`; each changed test function has a failing case, the new
  price test both cases. Log: `verifier/base-tests.log`. Holds.
- Other boxes: before and after (`verifier/evidence/before-after.md`); Review ("r1 approved at 1c95153,
  committed as 9279f802", `log CR-660`); Verified (verdict at 9279f80 in the log, now superseded by this
  one); CI (8 check runs `SUCCESS` on the forge at 9279f80).
- Changes, Autonomous decisions, Human decisions (`02-answers.md`), Known gaps, Copilot output and ids,
  prices: agree with the diff and `verify.md`.
