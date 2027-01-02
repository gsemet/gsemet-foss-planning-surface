# CR-749 verification

Result: VERIFIED (C1 to C8, carried over the stack move); C9 UNVERIFIED (CI still running)
Head: 647c55afc0e1a35d5d3776e5458ac147f89c2c75
Base: c1fcadab8c7a23a1945f5e7d19b5d651029bfac8 (head of CR-746's branch)
PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/905 (draft); description not judged
open: C9 UNVERIFIED (see "Claims")

## The move (judged at 647c55a)

- `git rev-parse HEAD origin/<branch>`, `git ls-remote origin <branch>`, `gh pr view 905 --json headRefOid`: all 647c55afc0e1a35d5d3776e5458ac147f89c2c75; `git status --short`: clean.
- `git ls-remote origin <CR-746 branch>`: c1fcadab8. `ls-remote origin main`: fe8faaf1a. PR 905's `baseRefName` is `main`, so until CR-746 lands the PR's diff against it also holds CR-746's two commits (3aaae65fd, c1fcadab8).
- `git range-diff fe8faaf1a..38601f693 c1fcadab8..647c55afc`: commit 2 `=`; commit 1 `!`, the differences shown are context in `CHANGELOG.md`, `docs/user/charts.md` and `requirements/tiers/log.md`.
- `git diff <base> <head> -- . ':(exclude)CHANGELOG.md' ':(exclude)requirements/tiers/log.md' | git patch-id --stable`, old and new: 289194d8468b2db61a22f49afcbdb4204bcbddb2 both.
- The `+`/`-` lines of those two logs are the same old and new (`diff`), and both are additions only against the new base (`--numstat`: 1/0 and 7/0): no line of CR-746 lost.
- `git grep -nE '^(<<<<<<<|>>>>>>>)( |$)' 647c55afc`: no match (exit 1).
- `git diff --name-only`, base delta against CR files: shared are `CHANGELOG.md`, `docs/user/charts.md`, `requirements/tiers/log.md`. No Vega source, unit test, chart scenario or writing skill file is changed by the base.

## Claims

C1: PASS carried from 2b3a955: the CR's patch is unchanged (patch-id above; 2b3a955 to 38601f6 was `AGENTS.md` only) and the base changes no chart source or test. Judged then by `work/verifier/head-2b3a955-unit.log`: a full Vega text mark with no colour is drawn in the page foreground and font, in light and dark; it failed on the base f2b88ee (`base-unit.log`).

C2: PASS carried from 2b3a955: same reason. Same log: the mark's `fill` and `config.text.fill` win over the foreground.

C3: PASS carried from a896079: the CR's patch is unchanged and the base changes no chart source, scenario or chart example. Judged then by `head-capture.log` and `base-capture.log` (v27, v28).

C4: PASS carried from a896079: same reason. 5 links from node centre to node centre within 1 px; they miss on the base.

C5: PASS carried from a896079: same reason. No link crosses a label and the treemap labels are black.

C6: PASS carried from a896079: same reason; v29 (export, JavaScript off) and v30 (Restricted Mode). The base's changes are edit-mode sources.

C7: PASS carried from 2b3a955: same reason as C1. Same log: `tests 65, pass 65, fail 0, skipped 0` over `vegaChart`, `chartCsp`, `writingSkill`.

C8: PASS carried from a896079: no picture is new or changed, so none was opened.

C9: UNVERIFIED at 647c55a: CI is not finished. `gh pr checks 905` at 16:18:35Z (run 52561043691, started 16:13:15Z): pass `visual-scope`, `embed`, `security`; pending `static`, `static-unit`, `static-windows`, `static-windows-unit`, `visual` 1 to 4, `equality` 1 to 4, `viewer-graph`; none failed. Skipped, not counted as green: `acceptance`, `integration`, `perf`, `stress`, `toc-loop`, `release-check`. No `just check` at this head is recorded. The green run at 38601f6 (52555467889) is on another base and proves nothing here. It took 22 minutes; not waited for, as the prompt said. C9 holds only once every run job of this head passes.

## Images

No new or changed image; none opened in this pass. The earlier look (no username, no home folder) stands.
