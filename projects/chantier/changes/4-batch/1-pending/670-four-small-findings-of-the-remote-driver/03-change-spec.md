# Change Specification: small findings of the remote Driver trial

Short name: `four-small-findings-of-t`

## Goal

A real trial (a Windows Board, a Driver on a Mac, CR-101 of an iOS project, chantier 0.19.0 on Windows and 0.15.0 on the Mac) left four small findings. After this CR:

1. On T3 Code, the batch's record names the Foreman's real thread, even when the Foreman typed another id.
2. Every lease time the CLI prints says which clock it is on.
3. The T3 Code host row on the write guard says what happens there.
4. `status` keeps its read-only link: no leak was found.

## Decision

From `02-answers.md`, not grilled. It is the Chief of Staff's default, not the owner's answer, and is reviewed at the PR.

- **D1**: fix findings 1 to 3. For finding 4, change nothing unless a real leak is shown, and say so in the PR.

D1 does not say how each finding is fixed. The means below are the Spec-writer's reading of the code. The PR body lists them as such.

## What changes

Paths are relative to the repository. `cli/` stands for `skills/chantier/scripts/cli/`.

### 1. `foreman set` records this session's thread id on T3 Code

**Cause.** `_claim` in `cli/src/chantier/commands/seat.py` stores `args.value` unchecked. In the trial the Foreman gave the id seen in its scratchpad path instead of its thread's id. The epoch was then used, so a second `foreman set` was refused and `foreman get` kept the wrong id. `foreman.md` already points to `host own-session-id`, and the T3 Code row already asks for `$T3CODE_THREAD_ID` exactly as printed: the card alone did not prevent it.

**Change.** In `foreman set`, when `detect_host()` is `t3code` and `own_transcript("t3code")` gives an id:

- record that id, whatever value was typed;
- when the typed value differs, add one line after `foreman <id> epoch <n>` and before `next:`:
  `recorded this session's own thread id ($T3CODE_THREAD_ID), not <typed value>`;
- when it is the same, the output is unchanged.

The `foreman` event's `session` holds the recorded id. The command is not refused: the Foreman goes on with the right record.

In every other case (another host, no host known, `T3CODE_THREAD_ID` empty) the typed value is recorded, as today. Claude Code's session id is not its transcript id, so the CLI has nothing to compare it with there.

Unchanged: the epoch check and its refusal, `foreman get`, `foreman transcript` and its `_whole_id` rule, `seat take`. The module's docstring says the new rule.

### 2. Lease times say UTC

**Cause.** `took CR-101 (…), lease 1 until 00:10:00` prints a UTC time with no zone, while `status` prints local times (`clock.local_hhmm`). `help lease` says the lease's times are UTC; the lines do not.

**Change.** Keep UTC and say it. The Board and a Driver may be on two machines, so a local time would be ambiguous. `hms` and `hm` in `cli/src/chantier/core/leases.py` return the time followed by ` UTC`, which covers every text built from them:

| Where | Text after the change |
|---|---|
| `commands/driver.py`, `take` | `lease 1 until 00:10:00 UTC` |
| `core/leases.py`, `line` | `live until 00:10:00 UTC (renewed 00:00:00 UTC)`; `ended at 00:15 UTC`; `not confirmed since 00:10 UTC (1 min ago)` |
| `core/leases.py`, refusals and marks (`not_confirmed_text`, `_late_ship_tail`, `check_free`, `lost`) | the same forms |
| `commands/access.py` | `not confirmed since 00:10 UTC`; `ended at 00:00 UTC` |
| `rails_idle.py` | `holds lease 1 until 00:10:00 UTC` |

The stored stamps, the lease's length and its rules do not change. `clients/tui/times.py` has its own `hms` and is not touched. `references/topics/lease.md` already says UTC and stays as it is.

### 3. The T3 Code rows on the write guard

**Cause.** The `write-guard` row of `skills/chantier/references/hosts/t3code.json` says no guard exists on T3 Code and that the `writes:` line is advisory. In the trial, a Coder on the Mac was refused with the guard's own text, `refused: <path> is outside the folders this agent may write in (…); write there`. The guard is the plugin's mod (`hooks/register.tsx`), so it runs wherever a Claude session loads the plugin, T3 Code included. It hooks `agent.spawn`: it covers a subagent started with `Agent`, not a `delegate_task` child, which is a thread of its own.

**Change.**

- Row `write-guard`, `means` replaced by these facts, in at most four lines:
  - in a thread on the Claude provider whose machine has the chantier plugin loaded, a worker started with `Agent` is guarded as on Claude Code: it starts in the first `writes:` folder (a `worktree:` line wins), and a write outside the folders is refused with `refused: <path> is outside the folders this agent may write in (...); write there`;
  - the paths of the `writes:` line must exist on the machine the worker runs on: paths of another machine refuse every write there; report the refusal, never work around it;
  - a `delegate_task` child, another provider, or a machine without the plugin has no guard: the `writes:` line is advisory and the card's rule alone covers the writes.
- Row `driver-start-folder`, second line: a Driver is a `delegate_task` child, so the write guard does not move its start folder (see `write-guard`). It no longer says that no hook exists.
- `docs/proofs/t3code.md`, section `write-guard`: replace "Chantier ships no PreToolUse write-guard hook for T3 Code" with what was seen (2026-12-19, a Mac, plugin 0.15.0, a Coder refused on the Board's Windows paths; reported by the trial's session, not seen by the Griller) and what is read from `hooks/register.tsx` only (`delegate_task` children are not covered).
- The mark of `write-guard` stays `untested`: one reported refusal on an older plugin is not a proof of the whole row.

No change to `hooks/`, `types/` or the other hosts' rows.

### 4. The read-only link in `status`: no change

Checked on 2026-12-23, at `1c951531`:

- `server_line` (`cli/src/chantier/status/figures.py`) prints the public read-only link, on purpose since `673e6f2a`. That key shows the board and acts on nothing. `test_status_names_the_server_with_its_public_link_only_and_the_watcher` checks that the private key is never printed.
- Only the `status` command prints this block. `STATUS.md` and `STATUS.json` do not hold it.
- The trial saw the link on the Mac through a profile. A profile runs commands only with the private key, so that reader already had more access than the link gives.
- A search of the tracked files under the planning surface's `projects/` for a link with a key found test data and one verifier's file of a throwaway board. Neither of the running board's two keys is in that file.

The PR body says that finding 4 was checked and changes nothing, with these reasons and no key or link in it.

## Out of scope

- Paths, briefs, `gate` and `push` for a Driver on another machine, and lease handling when clocks differ: the CR `run-drivers-on-other-t3-code-environment`.
- Correcting a wrong Foreman id already recorded, and any check of the typed id on Claude Code or Copilot.
- Sending `T3CODE_THREAD_ID` through a profile: it is not in `FORWARDED_ENV` (`core/remote_wire.py`), so `foreman set` run through a profile records the typed value, as today.
- The `reload-after-compact` row of T3 Code (see the questions).
- Showing lease times in local time.

## Evidence

Tests, in the existing files, parametrized:

1. `foreman set`, beside the `CLAIMS` cases of `cli/tests/test_watcher_line_seat.py`. Each cell checks the output, `batch.json`'s `foreman` and the event's `session`:

| Host | Own id | Typed | Recorded | Extra line |
|---|---|---|---|---|
| T3 Code | set | the same | own id | no |
| T3 Code | set | another id | own id | yes |
| T3 Code | empty | any | typed | no |
| Claude Code | set | another id | typed | no |
| Copilot | set | another id | typed | no |
| none known | none | any | typed | no |

   A claim with a wrong epoch is still refused, with nothing recorded.
2. The lease texts: the expected strings of `test_leases.py`, `test_lease_commands.py` and `test_access.py` carry `UTC`. Between them they cover `take`, `lease`, a live and a not confirmed refusal, `claim lost`, `access` and the `holds lease` line.
3. The host rows, read from the shipped `t3code.json` at the head under test, not from a copy: `write-guard` names the refusal and the `delegate_task` exception, and neither it nor `driver-start-folder` says that T3 Code has no guard hook.
4. Finding 4: the existing `status` test passes unchanged.

Gates: every `check` job and both `just eval-dry-run` jobs green at the PR's head (the dry run reads `take`'s `lease <n> until` line and claims a Foreman). The CR changes the CLI, so it also owes the long gate: `just scenario (ubuntu-latest)` green at the PR's head, and the Windows run `chantier gate <cr> scenario` before "ready to merge", by the batch's mode. `just mod` is not owed.

By hand, by the Verifier: on a test batch with `CHANTIER_HOST=t3code` and a made-up `T3CODE_THREAD_ID`, run `foreman set` with another id, then `foreman get`, `take` and `host write-guard`, and quote their output.

## Questions for the Chief of Staff

None blocks the work.

1. The `reload-after-compact` row of T3 Code says chantier has no compaction hook there. The same mod carries that hook, so the row may be wrong for the same reason, but nobody has seen it run on T3 Code. File a trial for it?
2. Should `T3CODE_THREAD_ID` be forwarded through a profile? It would also change which host the Board's machine detects, so it seems to belong to `run-drivers-on-other-t3-code-environment`.
