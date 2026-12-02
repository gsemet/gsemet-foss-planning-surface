## Summary

It is easy to lose track of which project and which plan the board is showing. The Claude Code board pane and the web board's Home page now both say it in the same words: **Project** is the full path of the project's code repository, always; **Plan** is the full path of the project's plan folder, shown only when the plan is kept outside the project (in an external planning surface). On Home, this block is now the first one under the attention tiles.

## Deliverables

Pane (dim lines under the project's name):

```
chantier
  Project  C:/…/chantier
  Plan     C:/…/planning-surface/projects/chantier     (only with a planning surface)
  3 live · 1 waiting for you
```

Home, before and after (the block that held Folder / Repository / Upstream, last on the page, becomes the first block):

| Before (last block) | After (first block, under the tiles) |
|---|---|
| Folder `projects/<name>/` | Project `<repository path>` |
| Repository `<repository path>` | Plan `<surface>/projects/<name>` (only with a planning surface) |
| Upstream | Upstream |

```mermaid
flowchart LR
  W["status/write.py: paths_view"] --> I["STATUS.json: project_path, plan_path"]
  I --> P["hooks/register.tsx: Board"]
  S["board/state.py: project_paths (+plan_path)"] --> H["web home-project.js: projectBlock"]
  H --> HH["home.js: first block"]
```

Choices: paths are shown whole (no `~`, no shortening); each path on Home is in `<code>` with the full path in its `title`; French labels "Projet" and "Plan"; the pane's Plan line and Home's Plan line appear only when the plan is not the project itself.

## Blast radius

Grade: **1** — read-only display. One optional key added to the status index (`project_path`, `plan_path`; older files still draw, without the lines) and one optional key on a project's line of the board's API (`plan_path`). A plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The web Home checks (Project block first, `project.p_plan` used, `project.p_folder` gone, same keys in both languages) live in `tests/test_board_web_menu.py`, not `tests/test_board_design.py`: that file is 396 lines and the repository's size check refuses a file over 400 lines.
- The block goes first among the blocks, under the five attention tiles (not above them), as the specification reads it.

## Known gaps

- No screenshot of the pane from a real session. The repository's rule asks for one, taken from a real Claude Code session at the PR's head with the user name and home folder hidden.
- No screenshot of Home with the Project block at the top. A capture needs a throwaway board whose paths hide the user name and the home folder; the block was instead checked by running the shipped client on real board payloads.

<details>
<summary>Details</summary>

## Changes

- `scenario/run_scenario.py`: the check that compares the status files of two project copies blanks each copy's own root first (the index now names it).
- `status/write.py`: `paths_view(repo)` gives `project_path` and `plan_path`; `write_dashboard` merges them into the index (schema stays 3; `dashboard_view`, which the board also uses, does not grow; `STATUS.md` unchanged).
- `board/state.py`: `project_paths` adds `plan_path` for a project in a planning surface.
- `types/index.d.ts`: `ChantierIndex.project_path?`, `plan_path?`.
- `hooks/register.test.tsx`: the two tests that called `skill($)` now call `openBoard($)` (one commit, `eff8f3c`, after CR-543's change to the helper).
- `hooks/register.tsx`: `Board` draws the Project and Plan lines in dim text above the "live · waiting" line; none when the index has no `project_path`.
- Web: `home-project.js` draws Project, Plan, Upstream (Folder and Repository labels removed); `home.js` renders it first among the blocks; `en.js`/`fr.js`: `project.p_repo` is "Project"/"Projet", new `project.p_plan`, `project.p_folder` removed; `css/views/home.css` header comment says where the block is.

## Human decisions

- The pane shows the project's path and, when it differs (a planning surface), the plan's path; the web Home shows the same, because the owner is never sure which project and plan they are on.
- The plan's path is the project's folder in the surface (`<surface>/projects/<name>`).
- The Project block moves to the top of Home, with no other layout change.

## Impacts

Users see the full Project path (and Plan path when planned in a surface) in the pane and at the top of Home. Developers: two optional keys in the status index and one on a project's line of the board's API. No visual change elsewhere.

## Test plan

- [ ] New or changed tests (they fail on the previous code): `tests/test_status_index_services.py`, `tests/test_board.py`, `tests/test_board_web_menu.py`, `hooks/register.test.tsx`; the end-to-end scenario's STATUS comparison blanks each project copy's own path
- [x] Local gates: `just mod` at `eff8f3c` (130 pass, 0 fail), at `f09e9c5` carried from `eff8f3c`: clean rebase; at `873da35`: `just mod` (123 pass, carried from `873da35`: conflict-resolved restack onto CR-543, then the two-call test fix), `just check` (3143 passed, 39 skipped, carried from `873da35`: same), `just eval-dry-run` (26 of 26) at `9e3e5d3` (carried from `9e3e5d3`: later commits touch only the scenario runner), the scenario's summary section (35 of 35, Windows, carried from `873da35`: same)
- [ ] Evidence: no screenshot yet (see Known gaps); the client's rendering was proved at `873da35` on real board payloads (carried from `873da35`: restack onto CR-543)
- [x] Review: approved at `873da35` (three passes: the feature at `9e3e5d3`, the scenario fixes at `29a5794` and `873da35`; carried from `873da35`: restack onto CR-543 and the two-call test fix since)
- [x] Verified: VERIFIED at `eff8f3c` (re-verification; second judgment earlier at `fb62818`, the restack move, `work/verify.md`); at `f09e9c5` carried from `eff8f3c`: clean rebase
- [ ] CI at `f09e9c5`: pending (`gh pr checks 522`: all five jobs pending when read); green at `873da35` (carried from `873da35`: restack and test fix since)

## Internal references

CR-544 show-project-and-plan-paths (batch-33).

</details>
