# CR-122 description check (PR #99, posted again at b897228), short pass

Result: VERIFIED
Head: b89722857240cbc5447e2b3b7f9da33c593c3ba6
open: none

Judged: the item the last pass failed and the lines changed with it, on the body as posted (`gh pr view 99 --repo gsemet/okf-schema --json body,title,headRefOid,statusCheckRollup`). The posted body equals `work/pr-body.md` (compared, line ends and outer blanks apart). PR head and worktree HEAD are both b897228; title unchanged; PR still draft.

The diff from `scratch/pr-body.checked-2.md` to `work/pr-body.md` is five lines, all below. The rest is carried from the last pass at b897228: same head, lines unchanged.

## 1. Failed item: fixed (b897228)

Posted: `- [x] New or changed tests`. The claim that they fail on the previous code is gone.
Proof of the box: `git diff --name-status 24c205b..b897228 -- tests`: two test files added (`test_okfreq_html_example.py`, `test_okfreq_html_example_colours.py`), two test files and one fixture changed.

## 2. The four other lines: hold (b897228)

| Posted | Proof |
| --- | --- |
| "... or no example when none qualifies" | `verify.md`, carried claim: `The report shows no example.` |
| "after at `0b9e655` (screenshots carried from `0b9e655`: no file they exercise changed since)" | `git diff --stat 0b9e655..b897228`: CI, CONTRIBUTING, release notes, specs, version in `pyproject.toml` and `uv.lock`; `verify.md` D6 |
| "approved at `a4698a9` (reviewed head of the code, its last fix committed as `a055544`), at `a055544` (changelog), `ec1c51c` ..." | `chantier log CR-122`: inspector approved at a4698a9, committed; changelog approved at a055544; approved at ec1c51c, move to b897228 approved |
| "feature claims carried from `0b9e655`: no code, test or `docs/source` file changed since" | same `git diff --stat`: no `src/`, `tests/` or `docs/source/` file |

## 3. Checks and images (b897228)

`statusCheckRollup` now: preflight 3.12, 3.13 and Windows SUCCESS, macos CANCELLED, as the body says. The image lines are unchanged since the last pass: not opened again.
