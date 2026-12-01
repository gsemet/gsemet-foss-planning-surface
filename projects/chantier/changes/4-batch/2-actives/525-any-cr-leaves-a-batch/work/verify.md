# CR-525: verification

Head: 00b7fed76807dfdb783de51d3117b06684d6625c

Base: b600ec4f93ff5b137bcc294d4c045165de3215e5. `<worktree>` is the CR's worktree. Logs named
below are in `verifier/evidence/` (list and reproduction: `verifier/evidence/before-after.md`),
probe scripts in `verifier/probes/`. In a probe log, `$ chantier ...` is the real CLI of the side
named (its `src` on `PYTHONPATH`) on a scratch git project with a bare origin and fake forges.
`[00b7fed]` and `[b600ec4]` are the SHA a claim was judged at.

No claim failed. One disclosed departure from the specification's wording (claim 9).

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

The base passes noted are cases whose behaviour did not change. The Coder's map names one test that
does not exist (`...that_leaves...`); the real one is
`test_the_crs_above_a_release_that_is_gone_carry_its_changes`.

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

## 8. The PR description (evidence plan, item 6)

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
  `grep -rn needs_word <cli src>` gives 0 lines at head, and `git grep needs_word b600ec4f` 0.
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

VERIFIED
