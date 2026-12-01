# CR-525: verification

Head: 00b7fed76807dfdb783de51d3117b06684d6625c

Base: b600ec4f93ff5b137bcc294d4c045165de3215e5. `<worktree>` is the CR's worktree. Logs named
below are in `verifier/evidence/` (list and reproduction: `verifier/evidence/before-after.md`),
probe scripts in `verifier/probes/`. In a probe log, `$ chantier ...` is the real CLI of the side
named (its `src` on `PYTHONPATH`) on a scratch git project with a bare origin and fake forges.
`[00b7fed]` and `[b600ec4]` are the SHA a claim was judged at.

Three passes at this head. The first (sections 0 to 11): no claim failed, one disclosed departure
from the specification's wording (claim 9). The description pass on the body as posted
(section 12): one claim of the body failed (12.2). The second description pass, on the edited
body (section 13): no claim failed. The verdict is the last line's.

## 0. The head

[00b7fed] In `<worktree>`:

```text
$ git rev-parse HEAD                      -> 00b7fed76807dfdb783de51d3117b06684d6625c
$ git status --porcelain | wc -l          -> 0
$ git ls-remote origin refs/heads/chantier/batch-32/cr-525-any-cr-can-leave-a-batch-and-a-batch-can
00b7fed76807dfdb783de51d3117b06684d6625c  (same)
$ git rev-list --count b600ec4f..HEAD     -> 1
$ git diff --shortstat b600ec4f..HEAD     -> 196 files changed, 4530 insertions(+), 1248 deletions(-)
$ gh pr view 494 --repo gsemet/chantier --json headRefOid,baseRefOid,isDraft,state,mergeable
head 00b7fed..., base b600ec4f..., isDraft true, state OPEN, MERGEABLE
```

## 1. Gates at the head

[00b7fed] Run by the Driver, not rerun. `work/gates/`, each written after the commit
(15:49:33+01:00); the SHA is in the file name and in `handoff`, not in the log's first line.

| Log | First line | Result line | `handoff` note |
|---|---|---|---|
| `prepush-just-check-00b7fed.log` (15:51) | `uvx ruff@0.17.5 format --check skills scripts` | `2958 passed, 19 skipped in 119.44s (0:01:59)` | `before first push at 00b7fed: just check: pass` |
| `prepush-eval-dry-run-00b7fed.log` (15:55) | `uv run --locked python evals/kit/dry_run.py` | `dry run: 26 of 26 cases as expected` | `... just eval-dry-run: pass` |
| `prepush-just-mod-00b7fed.log` (15:56) | `uv run --no-project python scripts/mod.py` | `119 pass`, `0 fail` | `... just mod: pass` |

Long gate: `gate: waived (O-40, cr): run no long gate; follow-up long-gate-after-any-cr-leaves`.
None run here.

CI, `ci-head.log` (`gh pr checks 494`, run 46673341930, `headSha` 00b7fed..., success): `just
check` macOS, Ubuntu, Windows pass; `just eval-dry-run` pass; `just scenario (ubuntu-latest)`
pass, its table all ok (parallel 311/311, stack 292/292, release 216/216, gates 176/176,
series-deps 136/136, direct 106/106, surface-board 391/391, qa-driver 94/94, gitlab 48/48).
Rechecked at the end: the five checks read `pass`.

## 2. Before and after with the real CLI (evidence plan, item 1)

`python flow.py <base|head> <case>`; `item1-base.log` [b600ec4], `item1-head.log` [00b7fed].

2.1 A second release. `order add --release --note <item>`:

```text
base: exit 2 "CR-102 is already the release CR of batch-01; a batch has one. ..." (batch.json unchanged)
head: exit 0 "added CR-103 (release), queued, after CR-101, CR-102; ..."
```

2.2 `order add` once a release started. `order add --note <item>`:

```text
base: exit 2 "CR-102 has started (working, attempts 1) and ships the work under it. ..."
head: exit 0 "added CR-103, queued"
```

2.3 A release leaves for any destination. `order drop <release> --note <dest>` on a queued one:

```text
base: ready, P2: exit 2 "it leaves the batch only to the trash (--note trash)"; trash: exit 0
head: ready: exit 0 3-ready/102-release-ready; P2: exit 0 2-backlog/P2/104-release-p2;
      trash: exit 0 6-trash/...-106-release-trash; each folder exists, status cancelled
```

2.4 A release that acted (`release go` answered `go: tag v1.0.0`):

```text
base: order drop --note trash: exit 0; cancel: exit 0 (cancelled, in 6-trash);
      order abandon: exit 1 "order kind: one of add, after, ..." (no such command)
head: while working, order drop --note trash|ready|P1|P4: exit 2 "CR-102 of batch-01 did what
      cannot be undone (go: tag v1.0.0): it stays until it is released or the user declares it
      abandoned (`order abandon CR-102 --note "<the user's words>"`)"; the same four after a
      blocked hand-back; batch.json unchanged each time
      cancel CR-102: exit 2 "cancel CR-102: no destination recorded; ..." (unchanged)
```

A drop that the base recorded before the upgrade (`old_drop_then_head_cancel`, head CLI on the
base's record): `cancel` exit 2 "did what cannot be undone", `release go` exit 2 "release: CR-102
is leaving the batch", batch.json unchanged.

P2 and P3 were not run on an acted release; the check (`check_stays`) does not read the
destination.

2.5 `order abandon` [00b7fed]:

```text
while working: exit 2 "CR-102 is working: abandon is taken once its Driver has handed it back"
on a change:   exit 2 "order abandon names a release CR; CR-101 is not one (`order drop` takes it out)"
after hand-back: exit 0 "abandoned CR-102: 4-batch/3-done/102-release-one / what it did stays
  done: go: tag v1.0.0 / its branch and worktree are kept / ... paused batch-01: every CR is
  merged, cancelled or abandoned"
record: status=abandoned, abandoned=<the user's words>, approvals=None, grant=None
release start | go | published: exit 2 "release: CR-102 was abandoned", unchanged
status: "CR-102 abandoned"; STATUS.md and STATUS.json files say abandoned
close (preview): exit 0 "kept, abandoned releases: CR-102 worktree ... branch ... PR none"
```

`close --yes` was not run (floor, rule 10); the preview needed a prepared Foreman transcript.
That the close then archives it by its word is `test_an_abandoned_release_ends_the_batch_and_is_
archived_by_its_word` (passed, claim 6).

2.6 `order after <release>`:

```text
base: exit 2 before and after its start "the CLI keeps what it waits for (every other CR of the batch)"
head: before start --remove, --add, --note: exit 0 (record follows);
      after start, all three: exit 2 "CR-103 has started: what a release waits for is changed only
      before it starts", batch.json unchanged
```

2.7 `order grant <release> --note "releases=1 budget=5"`, batch budget $40:

```text
base: exit 0; record: batch budget_usd 40.0 -> 5.0, entry grant None
head: exit 0 "... up to $5 for the release and its fixes / merge the PRs of CR-101 yourself; ..."
      batch budget_usd stays 40.0; entry grant {autonomous 1, fixes false, published 0, budget_usd 5.0}
```

## 3. The rails, real flow with git (evidence plan, item 2)

[00b7fed] `python flow.py head rails_leaving` (`item2-head-leaving.log`) and `rails_abandoned`
(`item2-head-abandoned.log`).

3.1 A working release with an open PR does not leave: `order drop CR-102 --note trash|ready|P1|P4`
each exit 2 "CR-102 is working with its release PR .../pull/41 open: drop is taken once its Driver
has handed it back", unchanged.

3.2 After the hand-back, `order drop CR-102 --note ready`: exit 0 "CR-103, CR-104 carry CR-102's
changes: do not merge them until it is out / turn the PR of CR-103 back to draft first ...";
record `carries=[{release: CR-102, heads: [171520d...]}]` on both. `release start|go|published`:
exit 2 "release: CR-102 left the batch". The abandoned case gives the same mark, after `order drop`
of the acted release is refused.

3.3 Held: `status` "PR in draft CR-103 ... do not merge: carries CR-102's changes"; `judge` words
no merge ask in the stack ("no ask", leaving case) and "ask: pr-in-draft ... do not merge: carries
CR-102's changes" (alone); `next` "restack owed: CR-103 carries CR-102's changes: ...";
`stack --out-of-draft CR-103 --lease 1`: exit 2 "it stays a draft: it carries CR-102's changes".

3.4 `ship` refuses and records nothing (batch.json unchanged each time):

```text
leaving, head holds the release commit: exit 2 "CR-103: its head b2fb28a still holds changes of
  CR-102, which left the batch unmerged (171520d): rebase ... without them ...; nothing recorded"
head holds a cherry-picked copy (same patch, other SHA): exit 2, "its head 3010c53 still holds ..."
CR-104 before the one under it is clean: exit 2 "CR-103 under it carries them too and ships
  without them first; ...; nothing recorded"
abandoned: exit 2 "... d33682c still holds changes of CR-102, which was abandoned unmerged (5e6f78c) ..."
```

3.5 A rebased head clears the mark, bottom up: `ship CR-103` at 5940ef9: exit 0, `carries=None`,
CR-104 still marked; `ship CR-104` on the old base: exit 2 "branch not based on CR-103's head";
rebased f960789: exit 0, `carries=None`; `stack --out-of-draft CR-103`: exit 0 "CR-103 ready to
merge"; all open CRs read "ready to merge". Abandoned case: 1231cad ships, mark cleared, `judge`
"ask: ready-to-merge".

## 4. Other behaviour the description states

4.1 [00b7fed] `gaps-head-spent.log`: release amount $1, recorded cost set to $2 (prepared; a
scratch project has no transcripts). `round`, `release go` (release, then fix), `order add
--fix-for`, `take` of the fix: exit 5 "budget spent: $2.00 of CR-102's $1 (the release and its
fixes) ..." / "no: CR-102's amount is spent". An unrelated CR: `order add`, `take`, `round` exit 0.

4.2 [00b7fed] `gaps-head-former.log`: a former release by `order add` (plain or `--fix-for`) and by
`open` without `--release`: exit 2 "CR-102 was a release CR: it comes back only as a release",
nothing changed; `order add --release`: exit 0 "joins fresh", approvals None, new default grant,
note `lapsed approved: tag v1`.

4.3 [00b7fed] `gaps-head-next.log`: while a release runs, a CR it does not wait for is asked
"pr-in-draft ... do not merge: waits for CR-102"; `take` of the next release: exit 2 "waits for
CR-102 working, CR-104 ready"; after `order abandon`, `next` "due: CR-104 handed back
ready-to-merge"; `take CR-103` exit 2 until CR-104 is merged, then exit 0.

4.4 [00b7fed] `python held.py` (`granted-line-head.log`), a granted release handed back ready:

```text
parallel, series: "ready to merge CR-2 ... | CR-2's release PR is not yours: the grant lets the steering session merge it"
stack:            "PR in draft CR-2 ... | do not merge: held for its grant"
```

4.5 [00b7fed] `python afternote.py` (`after-ended-head.log`, copy of the live records):
`order after CR-524 --note CR-525` and `--remove CR-515,CR-525`: exit 0; the merged and cancelled
entries (CR-515 to CR-523) stay in the list, the named open ones leave.

## 5. Compatibility with the running batch (evidence plan, item 3)

`python copy_live.py` then `compat.py`: each build on its own copy (420 files) of the live records;
the source was only read. `compat-base.log` [b600ec4], `compat-head.log` [00b7fed],
`compat-diff.log`.

5.1 Load and write back, both builds:

```text
batch.json loads; load then dump equals the file: True
keys in file order kept for every CR: True
batch.json: CRs 12 orders 46 asks 5
events.jsonl: 406 lines load; 406 dump back equal
```

5.2 Read-only `status`, `handoff CR-523|524|525|526`, `next`, `interests`, `judge CR-523`,
`take CR-524`: same exit codes; "batch.json differences after these commands: none" on both.
`order note`: the same record change.

5.3 Every difference in `compat-diff.log`, besides timestamps and local paths:

- `handoff CR-524`, `after:` line: new wording ("in an ordered batch a release starts on the branch
  of the open CR under it; ... once these are merged"). Specified.
- `order after CR-524 --remove CR-526` / `--add`: base exit 2, head exit 0. Specified (the release
  has not started).
- `order grant CR-524 --note releases=1`: exit 1 on both; the head's message also names the
  release's own amount.
- `order grant CR-524 --note budget=50`: base sets the batch budget (None -> 50.0); head leaves it
  None and moves the older batch-level grant (`release: {cr: CR-524, ...}`) to CR-524's entry with
  `budget_usd` 50.0. Specified. A base build then reads no grant for it.

5.4 Prepared state (CR-525 and CR-526 ready and stacked, CR-524 queued): `status`, `next` and
`take CR-524` identical on both. `take` exits 2 on both ("the surface's writer is not running"), so
the release was not actually taken on the copy.

5.5 `old-build-reads-head.log`: the base CLI on copies of records the head wrote (two releases; an
abandoned release) loads them, `status` and `next` exit 0; its `close` exits 2 "CR-102 is
abandoned, not merged or cancelled", where the head's previews the close. Supports the Blast radius.

## 6. The specification's Evidence tables (evidence plan, item 4)

[00b7fed against b600ec4] The changed test files, at head: `367 passed in 40.03s`
(`tests-head.log`). The same files on the base source: `87 failed, 180 passed, 8 errors`
(`tests-base.log`). Each of the 9 new files fails there: carries 25 failed, due 6 failed, grant
8 failed 2 passed, leaves 11 failed, rail 6 failed 1 passed, releases_several 13 failed; forge,
order, parts do not import. Related unchanged and changed rails files at head: `155 passed`
(`tests-existing.log`).

`python rows.py` (`rows.log`, status per test from both junit files, card lines grepped). I read
the test files: each asserts its row.

| Row | Tests (`tests/`) | Head | Base |
|---|---|---|---|
| drop | `test_order_drop_to` (any destination); `test_release_leaves` (open PR; acted) | 6 + 1 + 3 passed | fail (1 case of 6 passes) |
| abandon | `test_release_leaves`, 3 tests | 4 passed | 4 failed |
| lapse and return | `test_release_leaves` (comes back) | passed | failed |
| two releases | `test_releases_several` | 13 passed | 13 failed |
| grant and budget | `test_release_grant`, 3 tests | passed | failed |
| held release PR, both forges | `test_release_forge` | 4 passed | no import |
| stack and series order | `test_release_order` | 7 passed | no import |
| web board order and strings | `test_board_graph_arrows`, `test_board_prs_release` (read the shipped web files) | 1 + 3 passed | 1 + 3 failed |
| old record | `test_release_grant`, 2 tests | 3 passed | 3 failed |
| 19 | cards (`release-ship.md`, `merge-under-grant.md`, `foreman.md`) | lines present | - |
| 20 | `test_release_parts`; cards | passed | no import |
| 21.1 to 21.5 | `test_release_leaves`, `test_release_forge`; cards, protective row A13/B13 | passed | fail or no import |
| 21.6 | `test_release_carries`, `test_release_rail`; cards, row R2 | 25 + 7 passed | 25 + 6 failed, 1 passed |
| 22.1 | `test_release_grant` (amount or batch budget); cards | 4 passed | 2 failed, 2 passed |
| 22.2, 22.3, 22.5 | `test_releases_several`; cards, row R1 | passed | failed |
| 22.4 | `test_release_due`; cards | 6 passed | 6 failed |
| 23 | `test_order_after`; cards | 4 passed | 4 failed |
| 24 | `test_release_carries`, `test_release_rail`; cards | passed | failed (1 rail case passes) |

In the cases that also pass on base, the base gives the expected outcome too. One test the Coder's
r1 map names was renamed in round 2 (`work/coder/r2.md`, "Names changed"); the rows above use the
current name.

## 7. Section 11 and the protective rules (evidence plan, item 5)

7.1 [both] `git grep -n -i -I -E '<the old rules' sentences>' <rev> -- <section 11 paths>`
(`old-sayings.log`, with the pattern): base 46 matches, head 17. Each head match was read: none
states an old rule as current. They are unrelated uses ("A batch has one of three modes", "every
other CR" elsewhere), the new default ("a release waits for every other CR" not ended, changeable),
`forge_stack_shared.py:117` which says "the release on top" only when the top row is a release, one
scenario step, a diagram description qualified by "here", and the protective-rules section "A stack
that holds the release PR" (updated rows P6/D7, B10).

7.2 [both] `python quotes.py <tree>` (`quotes.log`): head `rows 115, quotes checked 276, missing 0`;
base `rows 111, quotes checked 261, missing 0`. New rows R1 to R4; changed rows A13/B13,
P5/A5/D5/D6, P6/D7, B10, B12.

7.3 [00b7fed] `AGENTS.md` names `order abandon` in the end-of-batch cleanup and "cancelled or
abandoned"; the web client's `DESIGN.md` has "Releases and their order"; `types/index.d.ts`
changes a comment only; `hooks/` is unchanged and its count of statuses lists any key.

## 8. The PR description (evidence plan, item 6), before the body was rewritten

Judged the earlier body; section 12 judges the posted one.

[00b7fed] `gh pr view 494 --repo gsemet/chantier --json body -q .body`, compared with
`work/pr-body.md`: `forge body equals work/pr-body.md: True | images: 0 | STALE: 0 | UNVERIFIED
lines: [68, 69]`. Title and base as the diff.

- Renders: sections, table, two mermaid blocks, the fold.
- Summary, Deliverables, diagrams: claims 2, 3, 6 (order: `test_release_order`).
- Autonomous and human decisions: claims 2 to 6; "a replaced list is still added to" and "a CR
  back without its branch has no mark" are asserted by passing tests
  (`test_what_a_release_waits_for_changes_before_its_start_only`;
  `test_the_mark_stays_on_a_cr_that_leaves_and_comes_back[stack-trash-branch-gone]`).
- Known gaps hold a bullet for both `**UNVERIFIED:**` claims and for the pane screenshot. The
  Windows scenario bullet matches `windows-units-coder.log` (release 217/217, stack 292/292, gitlab
  48/48, the Coder's runs on the tree before the commit, not rerun). The scorecard bullet:
  `grep -rn needs_word <cli src>` gives 0 lines at head; in the CLI's source at b600ec4f also 0
  (corrected in the second pass: at both SHAs the scorecard's row C18 names it, 12.6).
- Test plan: the gate counts match claim 1; "Review: approved at `00b7fed`" matches the `handoff`
  note (approved on the tree at base b600ec4, committed as 00b7fed). The other boxes are unticked.
- No image; no user name or home path; the only role name outside Internal references is the
  product term "Driver", glossed.

## 9. A departure from the specification's wording, disclosed

[00b7fed] Specification, section "The rail": `ship` refuses "a commit of its recorded heads or
remote branch tip that is neither on the default branch nor in the recorded head of the CR now
below". Taken word for word, CR-104 above a still-marked CR-103 would be accepted, because the
release commit is in CR-103's recorded head. The head refuses it (claim 3.4, "CR-103 under it
carries them too and ships without them first"). Judged not a failure: it is stricter, it keeps
the specification's own rule that a marked CR is cleared only by a head without the commits, and
the description states it under Autonomous decisions. A narrower case that still escapes is in
Known gaps.

## 10. Observations, not blocking

- `docs/release-process.md`, "Which batch" (unchanged, not in section 11's list) still says "its
  version PR on top" and "A change inserted into a stack ready to merge leaves the version PR on
  top": no longer true for a change added after the release started.
- `foreman.md`, the End line, now says `retro draft` bare (its `--epoch` bullet is gone); the bare
  command exits 2 "retro draft --epoch <n>: the steering session's command". The line's
  `help retro` gives the full form.
- `commands/orders_release.py`, `add_release` docstring still says "waiting for every other CR".
- For one marked CR the CLI prints "CR-103 carry CR-102's changes".

## 11. Not shown, not measured

- A forge refusing a draft merge, and the pane in a real session (both in Known gaps).
- The long gate and the whole scenario (waived; CI's Ubuntu job passed at the head).
- The `just test` time budget of `AGENTS.md`.

First pass's verdict, before the body was posted: VERIFIED.

## 12. The description pass: the body as posted (`help closing`, step 2)

All [00b7fed]. The body was rewritten and posted after the first pass. Long gate not run (waived,
O-40). New in `verifier/evidence/`: `desc-posted-body.md`, `desc-body.log`, `desc-base.log`,
`desc-head.log`. Probes: `verifier/probes/body.py`, and `desc.py`, run from an empty scratch folder
that holds `flow.py` with its roots set and, for the base side, `base/` = `git archive b600ec4f`.

### 12.1 What was read

```text
$ git rev-parse HEAD                     -> 00b7fed76807dfdb783de51d3117b06684d6625c
$ git status --porcelain | wc -l         -> 0
$ gh pr view 494 --repo gsemet/chantier --json headRefOid,baseRefName,isDraft,state,title
head 00b7fed76807..., base main, isDraft true, OPEN,
title "feat!: let any change request leave a batch, and hold several releases"
$ gh pr view 494 --repo gsemet/chantier --json body -q .body > desc-posted-body.md
$ python body.py desc-posted-body.md work/pr-body.md
posted body equals work/pr-body.md: True
sections: Summary, Deliverables, Blast radius, Autonomous decisions, Known gaps, Changes, Human
decisions, Impacts, Test plan, Internal references
mermaid blocks: 2 | images: 0 | STALE: 0 | <details>/</details>: 1 1
ticked boxes: 6 | unticked: 0
autonomous: 12 | known gaps: 12 | human: 14
lines with UNVERIFIED: 2
user name or home folder in the body: False
$ gh pr checks 494 --repo gsemet/chantier
just check (macos-latest) pass; just check (ubuntu-latest) pass; just check (windows-latest) pass;
just eval-dry-run (ubuntu-latest) pass; just scenario (ubuntu-latest) pass
```

### 12.2 FAILED: Summary, "a release that acted and could not finish kept its batch from closing"

The body states it as a fact about the earlier code. At b600ec4, `python desc.py base
base_acted_batch_ends` (`desc-base.log`): the release acts (an approval, then `release go` answered
`go: tag v1.0.0`), then:

```text
$ chantier order drop CR-102 --note trash              -> exit 0
$ chantier cancel CR-102 --epoch 1                     -> exit 0 "cancelled CR-102; ... every CR is
                                                          merged or cancelled, not paused: ..."
$ chantier order done O-2 | O-3 --epoch 1              -> exit 0
$ chantier pause --epoch 1                             -> exit 0 "paused batch-01: cost to date below"
$ chantier foreman transcript uuid-foreman --epoch 1   -> exit 0 (prepared: one priced call)
$ chantier close                                       -> exit 0, the preview: "close batch-01 deletes
  its files ... 1 CRs move from 3-done to 5-archives: CR-101 ... CR-102 (dropped) worktree ...
  ask the user, then `chantier close --yes`"           (`--yes` not run)
```

Code at b600ec4: `commands/orders_drop.py:37-46` refuses a release's drop only when it is merged,
already dropped, or the destination is not the trash; `commands/release.py:133-141` `cancel` refuses
only a merged CR or one with no recorded destination. So such a release did not have to keep its
batch from closing: the trash took it out and the batch's close was offered. The same sentence names
that trash route one clause earlier. The failed clause repeats the specification's "Today" line (`A
release that acted and cannot finish keeps its batch from closing`; the same section says the drop
to the trash accepts it). It holds only for a release the user does not throw away, which the clause
does not say. A narrowing the log supports: "and unless it was thrown in the trash, a release that
acted and could not finish kept its batch from closing."

### 12.3 The rest of the Summary, Deliverables, Blast radius

| Statement of the body | Proof (section) |
|---|---|
| one release per batch; a release left only to the trash, even after a tag | 2.1, 2.3, 2.4 (base) |
| any CR leaves on the user's word; several releases, one at a time | 2.3, 4.3, `test_releases_several` (6) |
| an acted release stays until released or declared abandoned | 2.4, 2.5 |
| table rows 1 to 7 | 2.1; 2.2 and `test_releases_several`; 2.3; 2.4; 2.5; 2.6; 2.7 and 4.1 |
| place of each release in a stack or series, flowchart | `test_release_order`, 7 passed (6) |
| grant: the release and its direct fixes; stack PR stays draft | 4.4, `test_release_grant`, `test_release_forge` (6) |
| mark, route, refusal and clearing, sequence diagram | 3.2 to 3.5 |
| old records read and written back | 5.1, 5.3 |
| Blast radius, grade 3; an older build | 5.3, 5.5 |

No other statement of these three sections is contradicted.

### 12.4 Autonomous decisions (12)

| Bullet | Proof |
|---|---|
| `abandoned` is a status | 2.5, record `status=abandoned` |
| place from the waits, ended releases included | `test_release_order` (6) |
| old grant moved at its first change | 5.3 |
| the filed-from note records the kind | 4.2 |
| held for its grant in a stack only | 4.4 |
| `approve`, `grant`, `confirm`, `--fix-for` refuse a leaving release | below |
| `order after` keeps ended entries, refuses removing an earlier one | 4.5, `test_order_after`, `test_releases_several` |
| back without its branch: no mark | `test_the_mark_stays_on_a_cr_that_leaves_and_comes_back[stack-trash-branch-gone]` (8) |
| cleared bottom up, a departure | 3.4, 9 |
| board sorts by the sent place; French "retirée" | `test_board_graph_arrows` (6); below |
| terminal view: no new code, no ended change listed | below |
| marked breaking | the title (12.1); 2.4, 2.7 |

```text
$ python desc.py head head_leaving_refusals      (desc-head.log; the release is working, its drop
                                                  recorded)
order approve | grant | confirm CR-102           -> exit 1 "... names a release CR of batch-01 that
                                                    has not ended (open: none)"; batch.json unchanged
order add --fix-for CR-102 --note <item>         -> exit 1, the same; batch.json unchanged
$ git grep -n dropped b600ec4f -- .../js/i18n/fr-history.js
'history.kind.dropped': 'abandonnée'
$ grep -n -E "dropped|abandon" .../js/i18n/fr-history.js          (head)
'history.kind.dropped': 'retirée',   'history.kind.abandoned': 'abandonnée'
$ git diff --name-only b600ec4f..HEAD | grep -c clients/tui       -> 0
clients/tui: boxes.py `tasks` lists working and blocked rows; model.py `agents` working rows and
`review` to_review rows; the flow box lists events: no list of ended CRs
```

### 12.5 Human decisions (14) against `02-answers.md`

In the body's order, the answers each bullet records: 1 (A1, A3); 2 (A4, A16, A17.1); 3 (A21.1-5);
4 (A21.6); 5 (A5, A6, A17.2, A17.7); 6 (A7, A8, A17.5, A11.7, A22.2); 7 (A22.5, A23); 8 (A17.4,
A22.3, A22.4); 9 (A9, A17.8, A22.1); 10 (A18, A19); 11 (A13, A20); 12 (A12, A24); 13 (A15); 14 (A2,
A26). Each shaping decision is there; none contradicts an answer or is invented. Clauses left out
are listed in 12.9.

### 12.6 Known gaps (12)

| Gap | True by |
|---|---|
| no pane screenshot | 0 images in the body (12.1) |
| GitHub draft merge unverified; GitLab the same | the fakes refuse no draft merge: `scenario/fake_gh.py` and `fake_glab.py` refuse a merge only on `merge_refused`, `evals/kit/forge.py` `merge` only when not open or not green, `evals/kit/sandbox_forge.py` `merge` only when not open or on another head |
| whole scenario not run on Windows; follow-up | `windows-units-coder.log` (release, stack, gitlab); `1-inbox/long-gate-after-any-cr-leaves` exists, in intake |
| a rewritten release commit is unseen | `release_rail.py` `_holds`: same SHA or same patch (`git cherry`) only; read, not run |
| the narrower case that still loses a mark | `release_rail.py` `cleared_marks`: the nearest head under it without the mark excuses; read, not run |
| a returned release excuses none of its commits | `stacks.under_without` takes the marked releases out of what is under; read, not run |
| only a release's changes are held back | specification "Out of scope"; `1-inbox/a-dropped-cr-s-changes-stay-in-the-stack` exists |
| scorecard row and two runbooks, a check that does not exist | `git grep needs_word`: `evals/SCORECARD.md:44` only, at both SHAs, 0 in the CLI source; both runbooks cite C18; `take` with no `order confirm` exits 0 in `test_a_release_runs_once_the_one_before_it_has_finished` (see 12.9) |
| `docs/release-process.md`, "Which batch" | lines 153-154; `git diff b600ec4f..HEAD` on it is empty |
| `retro draft` without its number | `foreman.md:31` bare (b600ec4: `retro draft --epoch <n>`); `core/batch.py:249` refuses a steering command with no `--epoch` |
| "carry", one docstring | `carries.py:101`; `orders_release.py:34` "waiting for every other" |

None left out: sections 9 to 11 above, `work/coder/r1.md` "PR known gaps" and "Found,
pre-existing", `r2.md` "Open" and the `handoff` closing note's UNVERIFIED line each have their
bullet or decision. The review's six findings are `done` in `r2.md`; no other review note is in
`work/`. The `just test` time budget (11) was not measured; it is no gap of the change.

### 12.7 Test plan (6 boxes ticked, 0 unticked)

| Box | Proof |
|---|---|
| tests at 00b7fed and on b600ec4 | `tests-head.log` `367 passed`; `tests-base.log` `87 failed, 180 passed, 8 errors`; each of the 9 new files fails (6) |
| local gates, Windows | gate logs: `2958 passed, 19 skipped`; `26 of 26 cases`; `119 pass`, `0 fail` (1) |
| before and after evidence | sections 2 and 5; `evidence/before-after-release.txt` (the Coder's) |
| Review at 00b7fed | `handoff`: `r2 inspector approved at b600ec4f..., committed as 00b7fed76807...` |
| Verified at 00b7fed | the first pass's verdict. This pass's NOT VERIFIED cancels it until a later pass says VERIFIED |
| CI green | the five checks of 12.1 |

### 12.8 The rest, and the template's audit list

Sections in order and filled, one fold, no image, no `STALE`, the generator line the host requires
(12.1). Changes and Impacts agree with the diff (the pane's new word: 7.3). Grade 3 fits. Internal
references only in their section; "Driver" and "Foreman" elsewhere are product terms, glossed. No
`issue:` line, so no Issues References. The body matches `work/pr-body.md`. The one claim that does
not hold is 12.2.

### 12.9 To fix in the same edit if wished (not counted as failures)

- Known gaps, scorecard bullet: only the scorecard row names the missing `rails.needs_word`; the
  two runbooks cite that row (C18). "and name a check" reads as if all three named it.
- Human decisions leave out clauses of answers: a fix of a release that left is its fix again if the
  release returns (A17.6); the user stays free to give priorities for the per-part long gate (A13);
  the batch's budget still stops everything (A17.8); an action counts even if it then failed, and a
  fix CR's merge does not (A17.1); the statement shown with A17 on a series start.
- Human decisions, first bullet: "to the backlog or the trash" does not name `3-ready` (A11.1; the
  table does).

Description pass's verdict, on the body then posted: NOT VERIFIED.

## 13. The second description pass: the edited body as posted

All [00b7fed] unless marked. Long gate not run (waived, O-40). New in `verifier/evidence/`:
`desc2-posted-body.md`, `desc2-base.log`, `desc2-head.log`. Probe: `verifier/probes/desc2.py`, run
as `desc.py` was (12), from a scratch folder removed afterwards.

### 13.1 What was read

```text
$ git rev-parse HEAD                     -> 00b7fed76807dfdb783de51d3117b06684d6625c
$ git status --porcelain | wc -l         -> 0
$ gh pr view 494 --repo gsemet/chantier --json headRefOid,baseRefName,baseRefOid,isDraft,state,title,mergeable,updatedAt
head 00b7fed76807..., base main (b600ec4f...), isDraft true, OPEN, MERGEABLE,
title "feat!: let any change request leave a batch, and hold several releases"
$ gh pr view 494 --repo gsemet/chantier --json body -q .body > desc2-posted-body.md
$ python -I body.py desc2-posted-body.md work/pr-body.md
posted body equals work/pr-body.md: True
sections: the ten of 12.1 | mermaid blocks: 2 | images: 0 | STALE: 0 | <details>/</details>: 1 1
ticked boxes: 6 | unticked: 0
autonomous: 12 | known gaps: 12 | human: 15
lines with UNVERIFIED: 2
user name or home folder in the body: False
(read again before the verdict: same head, updatedAt 2026-12-01T16:11:35Z, `cmp`: same body)
```

### 13.2 What changed since the body of section 12

`git diff --no-index --word-diff=plain desc-posted-body.md desc2-posted-body.md`, every change:

- Summary: adds "unless it was thrown in the trash," (13.3).
- Known gaps, scorecard bullet: now "the row, which the runbooks cite, names a check that does not
  exist" (13.5).
- Human decisions, bullet 1: adds "the ready list, "; bullet 2: adds ", even if the action then
  failed; a fix's merge does not count"; bullet 5: adds "While it is out, each fix is an ordinary
  change that the user merges, and it is that release's fix again if the release comes back."; the
  budget bullet: adds ", and the batch's budget still stops everything"; a new bullet on a series
  start; the stack-parts bullet: adds "; the user stays free to give other priorities" (13.4).

Nothing else differs. Every other statement is the one section 12 judged: its proofs in 12.3 to
12.8 are carried from 00b7fed: statement and head unchanged.

### 13.3 Summary, "unless it was thrown in the trash, a release that acted and could not finish kept its batch from closing" (12.2): holds

[b600ec4] `python desc2.py base base_acted_stays_open base_merged_release_stays_open`
(`desc2-base.log`). A release that acted (`release go` answered `go: tag v1.0.0`), then handed back
blocked "publication failed":

```text
$ chantier order drop CR-102 --note ready  (P1, P4 the same)
  exit 2 "CR-102 is a release CR: it leaves the batch only to the trash (--note trash)"
$ chantier cancel CR-102 --epoch 1
  exit 2 "cancel CR-102: no destination recorded; ..."
$ chantier close
  exit 2 "cannot close batch-01: CR-102 is blocked (publication failed): ... Nothing was deleted."
```

A release whose release PR is merged and whose procedure is not finished:

```text
$ chantier order merged CR-102
  exit 0 "merged CR-102: the procedure goes on with a new Release driver"; status=queued
$ chantier order drop CR-102 --note ready
  exit 2, the same refusal
$ chantier close
  exit 2 "cannot close batch-01, something still runs: CR-102 is queued, not merged or cancelled."
```

The trash route that the new clause excepts is the one 12.2 ran (drop, cancel, `close` offered).

### 13.4 The edited Human decisions against `02-answers.md` (15 bullets)

| Edited clause | Answer | Behaviour |
|---|---|---|
| leave "to the ready list, the backlog or the trash" | A11.1: `3-ready`, the backlog or the trash | 2.3 |
| "even if the action then failed" | A17.1, the same words | 2.4: refused after a blocked hand-back |
| "a fix's merge does not count" | A17.1: "A fix CR's merge does not count" | 13.5, second case |
| a fix is ordinary and merged by the user while its release is out; its fix again on return | A17.6 | 13.5, first case |
| "the batch's budget still stops everything" | A17.8, the same words | below |
| in a series, a change above a release starts when it is handed back ready, "stated to the user with the answers, not asked" | after A17: "Shown with them, as the Chief of Staff's statement", the same rule | the series test below |
| "the user stays free to give other priorities" | A13, the same rule in French; specification 8: "by the means that exist (...). No command is added for it" | a decision; no new command to show |

Budget: `rails_release.py:76` (a release's `go`) and `:117` (a fix's) answer `budget` when
`over_budget(batch)`, whatever the release's own amount;
`test_a_spent_batch_budget_stops_every_release` (batch $1, release amount $100, spent $2: `take`
refused). "Everything" is the answer's word for the batch's budget rail, whose `over_budget` and
`check_budget` (`rails.py`) are the same text at b600ec4 and the head: no Driver starts, no new round, no release `go`; the gate, the verdict, the ship,
the notes and the hand-back stay open (`rails.py:247-251`, read).

Series:
`test_in_a_series_a_cr_above_a_release_starts_once_it_is_handed_back_ready` (`take` refused while
the release works, accepted once it is ready with its PR). Both tests are in files this change adds
(`git diff --name-status b600ec4f..HEAD`: `A`), so in `tests-head.log`'s `367 passed` (carried from
00b7fed: same head, not rerun).

The 15 bullets record answers, or the statement shown with them (A22.1 for the unchanged first half
of the budget bullet); none contradicts an answer or is invented. The clauses 12.9 listed as left
out are in.

### 13.5 The head side of the two statements on fixes

`python desc2.py head head_left_release_fix head_fix_merge_not_counted` (`desc2-head.log`),
exit 0. First case, a release with the fixes granted leaves, its fix stays:

```text
$ chantier order drop CR-102 --note ready                 exit 0 "lapsed: grant: ... fixes=on ..."
(the fix taken, shipped, handed back ready)
$ chantier release go CR-103 --note merge <pr>            exit 2 "no grant for: merge <pr>; the
                                                          user merges it"
$ chantier order add --release --note <its folder>        exit 0
$ chantier order grant CR-102 --note fixes=on budget=5    exit 0
$ chantier release go CR-103 --note merge <pr>            exit 0 "go: merge <pr> (the user granted
                                                          the release's fixes)"; fix_for=CR-102
```

Second case, the fix merges under the grant, then the release leaves:

```text
$ chantier release go CR-103 --note merge <pr>            exit 0 "go: merge <pr> ..."
$ chantier order merged CR-103                            exit 0; CR-102 release_actions=None
$ chantier order drop CR-102 --note ready                 exit 0 "dropped CR-102 to 3-ready: ..."
```

Known gaps, scorecard bullet: `git grep needs_word` at HEAD and at `b600ec4f` finds
`evals/SCORECARD.md:44` only (row C18: a release that shares its batch is taken only on
`order confirm`; it names `rails.needs_word`), none in the CLI source;
`evals/claude-planted/RUNBOOK.md:103` and `evals/full/RUNBOOK.md:109` cite C18 at both SHAs. The
bullet now says that: holds.

### 13.6 CI and the Test plan

```text
$ gh pr checks 494 --repo gsemet/chantier                 exit 0
just check (macos-latest) pass; just check (ubuntu-latest) pass; just check (windows-latest) pass;
just eval-dry-run (ubuntu-latest) pass; just scenario (ubuntu-latest) pass   (run 46673341930)
$ gh api repos/gsemet/chantier/commits/00b7fed76807dfdb783de51d3117b06684d6625c/check-runs
total 5, all completed success, head 00b7fed
```

"CI green at 00b7fed" holds. "Verified at 00b7fed", which section 12 cancelled, holds again with
this pass's verdict. The other four boxes: 12.7, carried.

No claim of the posted body failed in this pass.

VERIFIED
