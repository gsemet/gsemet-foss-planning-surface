# CR-623 verification

Head: 7510f127077a391f26af05144fe497a562834c06

`git rev-parse HEAD` in the CR's worktree and `git ls-remote origin
refs/heads/chantier/batch-35/cr-623-let-a-study-end-with-a-pull-request` both print that SHA;
`git status --short` prints nothing. Base: `origin/main` `7fd0c725057a56b5cc6e4219b6a809a6e79ca503`.
This is a pass after a move: 8fb052a (base cc93c3f) to 7510f12 (base 7fd0c72).

**Outcome: every claim about the code and the posted PR description are proved at 7510f12.**

Second pass at this head: only the posted description changed since the first
(`verifier/verify-7510f12-first.md`, `NOT VERIFIED` on the missing screenshots), so section 6 is
judged again and sections 0 to 5 are carried from that pass at 7510f12: same head, same base.
Checked again here: `git rev-parse HEAD` prints `7510f127...`, `git status --short` nothing, and
`gh pr view 647` gives `headRefOid` `7510f127077a391f26af05144fe497a562834c06`.

## 0. The move: PROVED a clean rebase

- `git range-diff cc93c3f9..8fb052a 7fd0c725..7510f127`: one commit pair; the only differences are
  context lines of `clients/web/DESIGN.md` (CR-621's new Timeline bullet).
- `diff` of the `+`, `-` and `diff` lines of `git diff cc93c3f9 8fb052a6` and
  `git diff 7fd0c725 7510f127`: no output, `added and removed lines identical, file by file`. (The
  patch-ids differ, `70f7dbd1` and `663a149f`, from the context alone.)
- `git diff --name-only cc93c3f9 7fd0c725`: only `clients/web/` files, `docs/web-board.md` and
  `tests/test_board_pan_web.py`. Shared with the CR: `DESIGN.md`, `en-batch.js`, `fr-batch.js`.
- Touched, so judged again: the board (3), tests and gates (5), the description (6).

## How

Judged at 8fb052a, carried from 8fb052a: the move changed no Python, card, role data or agent file of what this proof runs, and the CR's added and removed lines are identical (section 0).

- The real CLI, `python -m chantier`, with the base's source (before) and the head's (after);
  `chantier.__file__` was checked on each side. Throwaway repositories under `work/scratch/p/`
  (`<mx>`), each with a bare `origin`, one `docs-review` review step, a `long_gate` scenario of
  `python -c pass`, an isolated home and config, and a stub `gh`. `<wt>` is the CR's worktree.
- No run on a real agent host and no real forge write.

## 1. A plain study (no `pr: yes`): PROVED

Judged at 8fb052a, carried from 8fb052a: the move changed no Python, card, role data or agent file of what this proof runs, and the CR's added and removed lines are identical (section 0).

Both sides, `study_pr=None`. At cc93c3f, for `round`, `push`, `ship`, `gate scenario` and
`handback CR-101 ready <link>`:

```text
error: refused: CR-101 is a study: it opens no PR; its Driver hands back with handback CR-101 ready <report> --no-pr
[exit 2]  record unchanged: True
```

At 8fb052a, the same five:

```text
error: refused: CR-101 is a study with no PR (no "pr: yes" in its specification): its Driver hands back with handback CR-101 ready <report> --no-pr
[exit 2]  record unchanged: True
```

Unchanged on both sides:

- brief fact `worktree: <mx>\...\batch-01-CR-101 (detached, the study Driver's own, removed at its
  end)`, with no `writes:`, `workers:`, `Team:` or `Rewrites:` line;
- `next`: `answer the question in your detached worktree, then write the report <...>/04-study-report.md`;
- `handback CR-101 ready 04-study-report.md --no-pr`: exit 0, `CR-101 findings ready: it opens no PR`;
- `judge`: `ask: findings-ready CR-101 ... a study; its report: <...>; accept: order accept ...`;
- `status`: `CR-101 findings ready r0/3`.

The study Driver's card and agent tools do change for every study (they name `help study-pr` and
may start a worker); the PR's Changes section says so.

## 2. A study with a PR: PROVED

Judged at 8fb052a, carried from 8fb052a: the move changed no Python, card, role data or agent file of what this proof runs, and the CR's added and removed lines are identical (section 0).

**Before (cc93c3f), same specification with `pr: yes`:** `study_pr=None`, detached worktree, and
`round`, `push`, `ship`, `gate`, `handback ready <link>` all refused with the old text.

**After (8fb052a):**

- `open`: `record: id='CR-101' kind='study' study_pr=True`.
- `order add --note <folder>`: `added CR-103, queued`, `kind='study' study_pr=True`.
- `validate` on a `pr: yes` with no `kind: study`: `gap 1-inbox/stray/03-change-spec.md: `pr: yes`
  has no effect without a `kind: study` line`.
- `brief study-driver CR-101 --lease 1`:
  - `worktree: <mx>\wa.worktrees\batch-01-CR-101 branch chantier/batch-01/cr-101-look-into-it base origin/main; not created yet`
  - `workers: ... (roles: inspector, verifier)`
  - `writes: <mx>/wa/.agents/changes/4-batch/2-actives/101-look-into-it`
  - `Rewrites: git -C ... rebase origin/main, then $CHANTIER push CR-101 --lease 1 ... on your own CR branch only`
  - `Team: the plugin's agents; review step docs-review: ...`
- `next`: `` `round CR-101 --lease 1` before your work ``.
- `round`: `round 1 of 3 for CR-101`; record `phase='study' round=1`; `status`: `step: study r1`.
- `next` after it: `answer the question in your worktree, then write the report ..., the delivered
  paths in <wt> and work/pr-body.md; then the Inspector and the review steps; commit; then the long
  gate (...); nothing to deliver: `help study-pr``.
- `brief inspector`, `brief verifier`: exit 0. `gate CR-101 scenario`: log written, exit 0. `push`:
  exit 0. `ship`: `recorded .../pull/7 (base main, head 2920437, draft)`.
- `handback ready <link>` before a report and a verdict, exit 2:
  `refused: no verdict VERIFIED at 2920437...` and `refused: CR-101's report .../04-study-report.md
  is missing: write it, or `handback CR-101 blocked <reason>``.
- With the report and `verdict CR-101 VERIFIED`: accepted. Draft PR: `status` `CR-101 PR in draft`;
  `judge`: `pr-in-draft CR-101 ... a study; its report: <...>; delivered by the PR: evals/bench.py;`.
- Not a draft: `status` `CR-101 ready to merge r1/3 .../pull/9 | long gate passed`; `judge`:
  `ask: ready-to-merge CR-101 ... a study; its report: <...>; delivered by the PR: evals/bench.py;`.
- `order merged CR-101 --epoch 1`: `merged CR-101: moved to 3-done`, `cleanup: ... worktree ... and
  branch ... removed`; `git branch` then lists no CR branch.

**Handed back with `--no-pr`:**

- With one commit of its own, exit 0, with `warning: CR-101's specification asks for a PR ("pr:
  yes"); handed back with none` and `warning: 1 commit of its own on ...: the branch and worktree
  will be kept`. `judge` and `status` carry the warning. `order accept CR-101 --note ok`:
  `cleanup: ... kept: 1 commit of its own at its hand-back`; worktree and branch remain.
- With none: the "asks for a PR" warning alone; `order accept` removes the worktree and branch.

**No chain, and the release gate** (CR-101 study with PR handed back ready, CR-102 change, CR-103
release), in stack, series and parallel batches:

- `take CR-102`: exit 0, `base origin/main`, in all three.
- `take CR-103`, stack and series, exit 2: `error: CR-103: CR-101 is a study with a PR, merged
  apart from the stack: merge it first`.
- `take CR-103`, parallel, exit 2 with the ordinary text: `CR-103 waits for CR-101 ready, CR-102
  ready: it starts once each is merged or cancelled`.
- A change whose `depends.json` names the study: refused while the study works; once the study is
  ready and not merged, `take CR-102` exits 0. This is the PR's second Known gap, as stated.

**Other:** `conflicts CR-102 --epoch 1` pairs the ready study: `CR-102 x CR-101: clean`. The
base's `status` and `judge` read the head's record without error and refuse `round`, `push` and
`ship` on any study, as Blast radius says for a revert.

**Host matrix** (`work/verifier/matrix-r2.md`, Head 8fb052a, my probe): `brief inspector` and
`brief verifier` start blocks are identical for a study with a PR and a normal CR on Claude Code,
Copilot and T3 Code; both `study-driver` agent files list the tool that starts a worker, with
identical bodies. No cell is a real run on a host (the PR's first Known gap).

## 3. The board: a study's round reads "Study": PROVED

Judged again at 7510f12 against the new filled, zoomable views. `work/scratch/shot_setup.py` then
`uv run --script shots2.py` (log `work/scratch/shots2.log`): the base's board (7fd0c72, detached
worktree) and the head's serve one throwaway record. `.tl .blk` titles, `[drawn text]`:

```text
before  CR-101 · Coder r1 · 09:02 → 09:50 · 48 min  [Coder r1]
after   CR-101 · Study r1 · 09:02 → 09:50 · 48 min  [Study r1]
after, zoomed out ("Zoom out")      CR-101 · Study r1 · ...  [Study r1]
after, lang=fr                      CR-101 · Étude r1 · ...  [Étude r1]
every side and view                 CR-102 · Coder r1 · 09:04 → 10:05 · 1 h 01  [Coder r1]
```

Time cards: `R1 | 09:02 coder` before, `09:02 study` after; CR-102 stays `coder`. Console errors on
both sides: `[]`. Pairs in `work/verifier/evidence/before-after.md`; the four images were opened:
made-up titles and instants, no path, no user name, no home folder.

Boards of this run, each stopped with its own stop:

```text
before  http://127.0.0.1:49791, launcher PID 36908, server PID 24572
  POST /api/v1/call/server.stop (key <key>): HTTP 200 {"ok":true,"status":200,"data":{"stopping":true,"pid":24572},...}
  server exit: 0; server.json entries left: []; address no longer answers
after   http://127.0.0.1:49815, launcher PID 8076, server PID 53676
  POST /api/v1/call/server.stop (key <key>): HTTP 200 {"ok":true,"status":200,"data":{"stopping":true,"pid":53676},...}
  server exit: 0; server.json entries left: []; address no longer answers
```

`Get-Process -Id 36908,24572,8076,53676`: none left. The base worktree and the scratch projects are
removed. The board of the 8fb052a pass that did not exit (PID 39384) is gone too: no such process,
port 57891 silent.

## 4. Cards, role data and docs: PROVED (read against the specification)

Judged at 8fb052a, carried from 8fb052a: the move changed no Python, card, role data or agent file of what this proof runs, and the CR's added and removed lines are identical (section 0).

`git diff cc93c3f 8fb052a` on the cards, `roles.yaml`, both agent files and `AGENTS.md`:
`study-driver.md`, the new `topics/study-pr.md` and its `topics.json` entry, `concepts.md`,
`inspector.md` (blocking item for a path outside `## Delivered by the PR`), the grill and
Chief of Staff pages (ask for a PR and its paths), `no-pr-accept.md`, `spec-writer-extras.md`;
`study_pr: true` on `inspector` and `verifier`, the study Driver's `round`, `gate`, `push`, `ship`.
They agree with the specification and with the runs above.

## 5. Tests and gates: PROVED

- `uv run --no-sync pytest` on `test_board_times.py`, `test_board_timeline_web.py`,
  `test_board_pan_web.py` (the base's new test), `test_study.py`, `test_study_stack.py` at 7510f12:
  `86 passed in 24.66s`.
- The head's `test_board_timeline_web.py` over the new base's source: `2 failed, 10 passed`
  (`test_every_word_it_uses_is_in_both_languages[en]` and `[fr]`: no `batch.tl_step_study`).
- Long gate: `work/gates/20261211-125221.log`, first line `gate CR-623 branch
  chantier/batch-35/cr-623-let-a-study-end-with-a-pull-request head
  7510f127077a391f26af05144fe497a562834c06`, last `result: pass at 7510f127...` (with five
  `over its budget` warnings); `handoff CR-623` shows `[x] long gate passed`.
- CI, `gh pr checks 647` at 7510f12 (`gh pr view` gives that `headRefOid`, `MERGEABLE`, `CLEAN`):
  all eight pass (`just check` macOS 1/2 and 2/2, ubuntu, Windows 1/2 and 2/2; `eval-dry-run` ubuntu
  and Windows; `scenario` ubuntu), run
  https://github.com/gsemet/chantier/actions/runs/48777067841.
- `just check-changed origin/main` was run at 8fb052a only (my run: `3389 passed, 22 skipped`),
  carried from 8fb052a: same added and removed lines; the whole suite is green in CI at 7510f12.
- Carried from 8fb052a: the CLI's new tests fail on the previous code (`7 failed, 87 passed,
  2 errors` over cc93c3f's source; the move changed none of that source).

## 6. PR description: PROVED

Judged at 7510f12, on https://github.com/gsemet/chantier/pull/647 as posted: draft, base `main`,
head 7510f12, title `feat: let a study end with a pull request`.

- `gh pr view 647 --json body --jq .body | diff - work/pr-body.md` (CR removed): no output,
  `diff exit 0`. The claims about the change are those of the first pass, with the same diff; the
  three Known gaps stand.
- Renders: `gh api -H "Accept: application/vnd.github.full+json" repos/gsemet/chantier/pulls/647
  --jq .body_html` gives the ten sections, one `<details>` fold and two `<img>`; both image links
  answer `200 image/png`.
- Screenshots: Deliverables carries a before (`7fd0c72`) and after (`7510f12`) of the batch
  timeline. `sha256sum` of the fetched images equals the evidence files: before `3c6254ea...`
  (`timeline-before-7fd0c72.png`), after `698f2dc3...` (`timeline-after-7510f12.png`).
- The look: both posted images opened (`work/scratch/pr-images-7510f12/`): made-up titles and
  instants, `Coder r1` before and `Study r1` after; no user name, no home folder, no path.
- First pass's wording lines: applied (Deliverables, Autonomous decisions, Test plan).
- Test plan: `Local gates`, section 5; `Evidence`, section 3; `Review`: `log CR-623` has `r2
  approved at cc93c3f9, committed as 8fb052a6`, then the move's head `push ... head=7510f127...
  expected=8fb052a6...`, a clean rebase (section 0); `CI green`: the `statusCheckRollup` of
  `gh pr view 647` at that head lists eight `SUCCESS` (`just check` ubuntu, macOS 1/2 and 2/2,
  Windows 1/2 and 2/2; `eval-dry-run` ubuntu and Windows; `scenario` ubuntu). No `STALE` mark. The
  `Verified at` box is open until this pass's verdict.

Wording: Deliverables: "The batch timeline, for a study's round (CR-101) beside a change's:" -> "The batch timeline, for a study's round (first row) beside a change's:"
Wording: Test plan: "`just check-changed origin/main` passes at `7510f12` (carried from `8fb052a`)" -> "`just check-changed origin/main` passes at `7510f12` (carried from `8fb052a`: a clean rebase)"
Wording: Test plan: "- [x] Review: approved at `7510f12` (carried from `8fb052a`)" -> "- [x] Review: approved at `7510f12` (carried from `8fb052a`: a clean rebase)"
Wording: Test plan: "- [ ] Verified at `<sha7>`" -> "- [x] Verified at `7510f12`"

VERIFIED
