## Summary

Reviews and PR screenshots show pieces of what a stack or a batch delivers, rarely the whole product. This adds a Demo driver: before a finished stack is merged, and near the end of a batch, the owner is offered a guided visit of everything delivered. The Demo driver prepares a detached worktree on the right commit with made-up data and writes the visit; the Chief of Staff guides the owner through it one step at a time, and the owner clicks. It is a visit, not a test, and never an approval.

It replaces the `demo-explorer` role, whose trigger never fired for a stack.

## Deliverables

- A `demo-driver` role on the three hosts (agent files, defaults on the `cr-driver` model lists with medium effort, the `stop-own-background-task` row for it and for the Chief of Staff) and its card.
- `brief demo-driver` takes four facts (the kind `stack`, `batch` or `asked`, the CRs, the commit, the CR that carries the record) and prints the output folder, also for a CR already archived. The options a role takes are declared in `roles.yaml`, so the CLI still names no role.
- The Chief of Staff's rules for the offers (a complete stack, the end of a batch, a factory batch, an owner's own ask), the restack that suspends the merge ask and brings it back, and the record `work/demo/record.md` that follows the CR to the archive.
- A `demo:` line in the `chantier` section of a project's `AGENTS.md` says how to start its demo; it is never taken for a review step. Chantier's own line points to the new "A live demo" section of `docs/demo/README.md`.
- An old `demo-explorer` entry in a `chantier.yaml` is ignored with one warning naming `demo-driver` (`rules`, `models`, the board's Configuration page).
- Quiz cases for the offers, the restack, the record and the stop of a server.

## Blast radius

Grade: 2. It touches the roles data, `brief`, the configuration loader and many cards. A `git revert` restores the previous behaviour; a user's `chantier.yaml` is never rewritten.

## Autonomous decisions

- The two parallel coders' work was merged into one commit; the size caps of the cards and topics were raised to the measured totals.

## Known gaps

- No real demo with the owner is made before this merges, so the role is untested for real on every host (Claude Code, Copilot and T3 Code); the first one is at the first offer or the owner's first ask after the merge.
- The guided visit rests on a background server that outlives the Chief of Staff's turn; this is untested on every host. If a host ends the server with the turn, the check before each step starts it again.
- The release notes do not yet name the rename of `demo-explorer`; the release CR carries it.

<details>
<summary>Details</summary>

## Changes

- `roles.yaml`, `brief` (`commands/brief*.py`), `playbook/` (gone-role warning), `plugin_files.py` (`demo` pointer).
- `references/demo-driver.md`, `references/topics/demo.md` and the cards and topics that name the trigger or the role; `docs/demo/README.md`.
- Evals: kit renames and quiz cases.

## Impacts

Owners are offered a demo at the end of a stack or a batch. Users who set `demo-explorer` models see a warning and set them under `demo-driver`.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `4fb0ef0`: `just check-changed`: pass (4866 passed); the long gate `scenario` on Windows: pass
- [x] Evidence: command output and tests, recorded in the verification at `4fb0ef0`
- [x] Review: approved in round 4 (4 rounds); the head `4fb0ef0` is a clean rebase move of the approved diff
- [x] Verified at `4fb0ef0`

</details>
