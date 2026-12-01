# CR-525: before and after

- Before: base `b600ec4f93ff5b137bcc294d4c045165de3215e5`, a detached worktree made by the
  Verifier (removed at its end).
- After: pushed head `00b7fed76807dfdb783de51d3117b06684d6625c`, the CR's worktree.

All runs are on scratch git projects with a bare origin and fake `gh`/`glab`, or on a copy of the
live records. The live planning folder was only read. In the logs, `<scratch>`, `<worktree>`,
`<code>`, `<copy>` and `<home>` stand for local paths.

## Pairs

| # | Before (base) | After (head) | What it shows |
|---|---|---|---|
| 1 | `item1-base.log`, `second_release` | `item1-head.log`, same case | a second `order add --release`: refused, then accepted |
| 2 | `item1-base.log`, `add_after_start` | `item1-head.log` | `order add` after the release started: refused, then queued |
| 3 | `item1-base.log`, `drop_destinations` | `item1-head.log` | `order drop <release>`: trash only, then ready, P2 and trash |
| 4 | `item1-base.log`, `acted` and `old_drop_then_head_cancel` | `item1-head.log`, `acted` | a release that acted: trashed and cancelled, then refused; `order abandon` and the close preview |
| 5 | `item1-base.log`, `order_after` | `item1-head.log` | `order after <release>`: always refused, then allowed until it starts |
| 6 | `item1-base.log`, `grant_budget` | `item1-head.log` | `grant budget=`: sets the batch's budget, then the release's amount |
| 7 | `compat-base.log` | `compat-head.log` (differences: `compat-diff.log`) | the live batch's records read and written by each build |
| 8 | `tests-base.log` (head's tests on base source) | `tests-head.log`; per spec row: `rows.log` | the new tests fail before and pass after; web board order and strings included |
| 9 | `old-sayings.log`, base part | `old-sayings.log`, head part | the old rules' sentences under the paths of section 11 |
| 10 | `quotes.log`, base run | `quotes.log`, head run | each protective-rules row quotes a text that exists |
| 11 | `old-build-reads-head.log`, base CLI | same file, head CLI | what the old build does with records the head wrote |

## After only (the behaviour does not exist at base)

- `item2-head-leaving.log`, `item2-head-abandoned.log`: the mark, "do not merge", the draft and
  `ship` rails, on a real git repository.
- `gaps-head-spent.log`, `gaps-head-former.log`, `gaps-head-next.log`: a spent release amount, a
  former release's return, the next release after an abandonment.
- `granted-line-head.log`: the hand-back line of a granted release in each batch mode.
- `after-ended-head.log`: `order after <release>` keeps ended entries.
- `tests-existing.log`, `ci-head.log`, `windows-units-coder.log` (the Coder's runs, not rerun).

## How to reproduce

The scripts are in `../probes/`. Replace `<worktree>` in them with the CR's worktree, copy them to
an empty folder under the CR's `work/scratch/`, and add there a detached worktree `base` at the
base SHA. Environment: `PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8`, and `core.longpaths`
for git (`GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.longpaths GIT_CONFIG_VALUE_0=true`).

- Pairs 1 to 6 and the rails: `python flow.py <base|head> <case>`; cases `second_release`,
  `add_after_start`, `drop_destinations`, `acted`, `old_drop_then_head_cancel`, `order_after`,
  `grant_budget`, `rails_leaving`, `rails_abandoned`, `spent_amount`, `former_release`,
  `next_release_after_abandon`.
- Pair 7: `python copy_live.py <live surface root> <code repository> k`, then `python compat.py`;
  then `python afternote.py`.
- Pair 11: `python oldreads.py`, after `flow.py head second_release` and `flow.py head acted`.
- Pairs 8 and 10: the commands and the scripts are at the top or the end of each log
  (`junit.py` tallies the junit files).
- `held.py`: with `PYTHONPATH` on the CLI's `src` and `tests`.

## Not captured

- A forge refusing the merge of a draft PR or MR: it needs a real repository; the fake forges
  refuse none. In the PR's Known gaps (the two `UNVERIFIED` bullets).
- The CR board pane in a real session: it needs a user's Claude Code session running the head. In
  the PR's Known gaps (first bullet).

The web board's change is shown by tests that read the shipped web files (the evidence plan's
technique), not by screenshots. No image or video is in the evidence or the PR.
