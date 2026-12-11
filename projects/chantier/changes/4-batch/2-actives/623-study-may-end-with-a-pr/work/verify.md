# CR-623 verification

Head: 8fb052a6a7091ec3a6448c3485ca0adfe8012c02

`git rev-parse HEAD` in the CR's worktree and `git ls-remote origin
refs/heads/chantier/batch-35/cr-623-let-a-study-end-with-a-pull-request` both print that SHA;
`git status --short` prints nothing. Base: `origin/main` `cc93c3f93c5a64c9c5f542cdd93b2f8e55698dcc`.
Full pass. Every claim below is judged at 8fb052a (before: cc93c3f).

## How

- The real CLI, `python -m chantier`, with the base's source (before) and the head's (after);
  `chantier.__file__` was checked on each side. Throwaway repositories under `work/scratch/p/`
  (`<mx>`), each with a bare `origin`, one `docs-review` review step, a `long_gate` scenario of
  `python -c pass`, an isolated home and config, and a stub `gh`. `<wt>` is the CR's worktree.
- No run on a real agent host and no real forge write.

## 1. A plain study (no `pr: yes`): PROVED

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

Screenshots in `work/verifier/evidence/`, pairs in `before-after.md`. The block titles read from the
page:

```text
before  CR-101 · Coder r1 · 09:02 → 09:50 · 48 min
after   CR-101 · Study r1 · 09:02 → 09:50 · 48 min
both    CR-102 · Coder r1 · 09:04 → 10:05 · 1 h 01
```

Time cards: `09:02 coder` before, `09:02 study` after; CR-102 stays `coder`. Both boards of this
capture run stopped by `server.stop` (HTTP 200, server exit 0, no `server` entry left). The images
show made-up titles and instants, no path and no user name.

## 4. Cards, role data and docs: PROVED (read against the specification)

`git diff cc93c3f 8fb052a` on the cards, `roles.yaml`, both agent files and `AGENTS.md`:
`study-driver.md`, the new `topics/study-pr.md` and its `topics.json` entry, `concepts.md`,
`inspector.md` (blocking item for a path outside `## Delivered by the PR`), the grill and
Chief of Staff pages (ask for a PR and its paths), `no-pr-accept.md`, `spec-writer-extras.md`;
`study_pr: true` on `inspector` and `verifier`, the study Driver's `round`, `gate`, `push`, `ship`.
They agree with the specification and with the runs above.

## 5. Tests and gates

- `just check-changed origin/main`, my run at 8fb052a: `3389 passed, 22 skipped in 458.50s`,
  release notes ok, exit 0.
- New tests fail on the previous code: the head's test files over the base's source: `7 failed, 87
  passed, 2 errors` (`test_board_times` `study-with-pr` cases, `test_plugin_files[study-driver]`,
  `test_board_timeline_web` `[en]` `[fr]`, `test_study_stack` release cases; `test_study.py` and
  `test_driver_prompt.py` fail to import).
- Long gate: `work/gates/20261211-114600.log`, first line `gate CR-623 branch
  chantier/batch-35/cr-623-let-a-study-end-with-a-pull-request head
  8fb052a6a7091ec3a6448c3485ca0adfe8012c02`, last `result: pass at 8fb052a...`; `handoff CR-623`
  shows `[x] long gate passed`.
- CI, `gh pr checks 647` at 8fb052a: all eight pass (`just check` macOS 1/2 and 2/2, ubuntu,
  Windows 1/2 and 2/2; `eval-dry-run` ubuntu and Windows; `scenario` ubuntu), run
  https://github.com/gsemet/chantier/actions/runs/48769258968.
- Size limits raised, as the PR says: `test_brief_bytes` (five roles) and `test_help_topics`
  (`TOPICS_TOTAL`, `REFERENCES_TOTAL`).

## 6. PR description: PROVED, with the wording below

PR https://github.com/gsemet/chantier/pull/647: draft, base `main`, head 8fb052a, title `feat: let
a study end with a pull request`; the posted body is `work/pr-body.md` (one trailing blank line
apart). Its claims match the diff and the runs above. The eval-audit Known gap is accurate
(`evals/kit/audit.py` counts only `cr-driver` and `release-driver` worktrees there; no sandbox CR is
a study). It carries no image and no checked box without a proof. The `Evidence`, `Verified` and
`CI green` boxes are open and the screenshot pair is not in it yet.

Wording: Deliverables: "listing what the pull request may hold: the report's copy and the study's own new tools, with their tests and recipe. No change to existing behaviour." -> "listing what the pull request may hold: the report's copy and the study's own new tools, with their tests and recipe. It holds no change to existing behaviour."
Wording: Deliverables: "" -> "Before and after screenshots of the batch timeline, `Coder r1` at `cc93c3f` and `Study r1` at `8fb052a` (work/verifier/evidence/timeline-before-cc93c3f.png, timeline-after-8fb052a.png)."
Wording: Autonomous decisions: "A release that waits for a study with a PR is refused with "merge it first":" -> "In a stack or series batch, a release that waits for a study with a PR is refused with "merge it first":"
Wording: Test plan: "- [ ] Evidence: before at `<sha7>`, after at `<sha7>`" -> "- [x] Evidence: before at `cc93c3f`, after at `8fb052a`"
Wording: Test plan: "- [ ] Verified at `<sha7>`" -> "- [x] Verified at `8fb052a`"
Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at `8fb052a`"

## Outside the claims: one scratch board did not exit

My first capture run's second board (the head's) did not exit after `server.stop`. It is still
running: PID 39384 (launcher 40636), address `http://127.0.0.1:57891` (no longer listening), `server`
and `hub` entries still in `work/scratch/p/sh/.git/chantier/server.json`. The script's output was
lost, so the stop call's answer is not recorded. `python -m asyncio pstree 39384` shows it waiting
in uvicorn `Server.shutdown` -> `Server._wait_tasks_to_complete` -> asyncio `Server.wait_closed`.
The CR changes none of the server's shutdown code (no change under `board/app.py`,
`board/command.py` or `board/api/`), and the other boards of the same run and of the rerun exited.
It is not counted against the CR.

It holds the CR worktree's `.venv`, so the worktree cannot be removed while it runs. My script and
its browser driver (PIDs 51924, 57084, 31196) wait on it. I stopped my background task; I killed no
process (`help verifier-scratch`). The user stops PID 39384 by hand; `work/scratch/` is left in
place until then.

VERIFIED
