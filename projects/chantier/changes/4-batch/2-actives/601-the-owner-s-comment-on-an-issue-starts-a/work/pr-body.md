## Summary

A project owner can now ask chantier a question from a GitHub issue: label the issue `chantier`, write a comment starting with `/chantier`, and the answer is posted in that issue, signed as chantier. For now the answer is an acknowledgement: the request is filed, and its analysis comes in a later change. The listening is off until the owner asks for it.

## Deliverables

- `chantier issues`, `issues on` (`--create-label` creates the missing label) and `issues off`.
- The board server reads the labelled issues every `issues.every` (30 minutes by default) and records one event per new `/chantier` comment of `issues.owner`.
- The Chief of Staff's watcher wakes on it and stays up while the listening is on.
- A help topic `issues`, and a new page, [Configuring a project](https://github.com/gsemet/chantier/blob/ba5a57a/docs/configuring-a-project.md).

```
owner's /chantier comment ─▶ server read (gh) ─▶ issue-comment event ─▶ session checks it on the forge ─▶ one reply in the issue
```

## Blast radius

Off by default: with no `issues on`, the server reads no issue and the watcher keeps its 2 h end. A revert restores the previous behaviour; a local `issues.json` left behind is then ignored by the code, and stays ignored by git (the `.gitignore` line remains).

Grade: 2

## Autonomous decisions

- `issues.json` records no off time, so `issues` prints `listening off (last turned on <time>)`.
- `issues on` runs its checks again when already on, and writes nothing.
- The printed origin address has its credentials removed.
- The allow rules named by `issues on` are checked on Claude Code only, as the existing permission check is.

## Known gaps

- **UNVERIFIED:** no real `/chantier` comment was posted on GitHub; the forge answers in the tests are prepared.
- The long gate ran in CI on Linux only; Windows and macOS are covered by the CI checks.
- GitLab issues are not read; `issues on` refuses a GitLab origin.
- An `issues` key that is not a mapping is refused by code that no test covers.
- The read cursor is the local clock and GitHub filters on its own: a local clock running ahead can skip a comment written just after a read.

- Some secondary texts still leave out the new reads and calls: the CLI's forge-call lists in `concepts.md` and `CONTRIBUTING.md`, the hub's description in `docs/surface-server-texts.md` and its diagram, the watcher's 2 h end in `docs/web-board.md`, and the ignored files list in `docs/planning-folder.md`.

<details>
<summary>Details</summary>

## Changes

- Configuration: an `issues` section (`owner`, `every`), checked like the other sections.
- `issues.json` in the planning folder (never published) holds the switch and the read cursor.
- GitHub connector: two read-only calls (labelled issues changed since, their comments since), one label read and the label creation.
- Server: a read per listening project, also with no batch running; a failed read keeps the cursor and is named by `chantier issues`.
- A new event type `issue-comment@1`; duplicate by the comment's link.
- Filter: owner's comment, starts with `/chantier`, never edited, no chantier marker, written after the listening started.
- Rules and docs: `AGENTS.md`, the Chief of Staff's card, concepts, host allow rules (capability `issues`).

## Human decisions

- Only the owner's comments, on issues labelled `chantier`, trigger; the command word is `/chantier`.
- The server polls, every 30 minutes by default; no webhook here.
- Turning the listening on is the owner's yes for the replies; each reply ends with a visible signature.
- An edited comment does not trigger.
- Until the next part, the reply only acknowledges; no analysis of its own.
- `issues on --create-label` creates the label, on the owner's yes.
- The cost is said when the listening is turned on.
- The allow rules are shown at `issues on` and added only on the owner's yes.

## Impacts

- Users: a new command group and configuration section, off by default. While listening, the board and the session's watcher stay up, and the server uses the `gh` rate limit.
- Developers: the shipped-defaults check and the `issue@1` model moved to their own modules.

## Test plan

- [x] New or changed tests (the new test files cover code that did not exist before)
- [x] Local gates at `ba5a57a` (carried from `6f71e75`): `just check-changed origin/main` passed on this content; the PR's CI is the pre-push gate
- [x] Evidence: before at `511b6e3`, after at `ba5a57a` (carried from `6f71e75`): the command flow run in a scratch project with a stand-in `gh`; no live GitHub run
- [x] Review: approved at `ba5a57a` (carried from `6f71e75`)
- [x] Verified at `ba5a57a` (carried from `6f71e75`)
- [ ] CI green at `ba5a57a`

</details>

## Internal references

CR-601, part A of three; parts B (issue Griller) and C (issue sync) are their own change requests.
