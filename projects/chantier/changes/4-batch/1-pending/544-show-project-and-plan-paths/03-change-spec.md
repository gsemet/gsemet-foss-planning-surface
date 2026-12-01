# Show the project and plan paths in the pane and on the web Home

## Goal

The owner is never sure which project and which plan they are looking at. After this change, the
mod's CR board pane and the web board's Home page both say, in the same words:

- **Project**: the full path of the project's code repository, always;
- **Plan**: the full path of the project's plan, only when it is not the project itself (a project
  planned in an external planning surface). A project that plans in its own `.agents/changes/`
  shows no Plan line.

The paths are shown whole, as the owner's own screen holds them (no `~`, no shortening), so the
owner can read which checkout and which surface the board is on. On Home they are the first thing
on the page, so the owner sees them at once.

## Decisions (`02-answers.md`)

- Answer 1 (2026-11-27): the mod shows the project's path and, when it differs (a planning
  surface), the plan's path; the web UI shows the same on its home page. Why: the owner is never
  sure.
- Answer 2 (2026-12-01): this CR goes into batch-33 tonight; no further grill.
- Defaults for the night, taken by the Chief of Staff for the owner (they stand as decisions until
  the owner says otherwise):
  1. the full path, as the user's own screen;
  2. the plan's path only when it differs from the project's;
  3. the same words in the pane and on the Home page;
  4. a PR screenshot hides the user name and the home folder (floor rule 8);
  5. a card sentence is edited only where an old one becomes false;
  6. tests are parametrized, in existing files;
  7. the pane's change follows AGENTS.md's screenshot rule; it goes after the pane CR (it edits the
     same pane file, `hooks/register.tsx`).
- Answers to the writer's three questions (2026-12-01, the Chief of Staff, for the owner):
  1. the plan's path is `<surface>/projects/<name>` (the project's folder in the surface);
  2. the owner wants to see it at once on Home: the Project block (Project, Plan, Upstream) moves
     to the top of Home, above the other blocks, with no other layout change;
  3. the order is a dependency the Chief of Staff declares (`after` the two pane CRs, which edit
     the same `hooks/register.tsx`); this spec does not name those CRs.

## What changes

### The words

One pair of words, in both places: **Project** and **Plan**. In the pane they are fixed English
strings, like the rest of the pane. On the Home page they go through the i18n keys in
`clients/web/js/i18n/en.js` and `fr.js` (DESIGN.md's "Words" rule): French "Projet" and "Plan".

### 1. The index says where (`status/write.py`)

The pane reads `STATUS.json` of the planning folder, which the CLI writes; the CLI alone knows the
project's checkout when the session is in the surface. So the index carries the two paths, added
in `write_dashboard` beside `services` (not in `dashboard_view`, which the board's server also
calls, so its payload does not grow):

- a small function next to `services_view` returns `project_path` (the project's code repository,
  `repo.root.as_posix()`, always a string) and `plan_path` (the project's folder in the surface,
  `repo.project_dir.as_posix()`, that is `<surface>/projects/<name>`, when `repo.project_dir` and
  `repo.surface` are both set; else `null`); `write_dashboard` merges both keys into the index
  it writes.
- The schema number stays 3: both keys are optional for the reader, as `services` is ("absent from
  an older file"), so an index written before this change still draws, without the lines.
- `STATUS.md` (the Markdown view) is unchanged.

### 2. The pane (`hooks/register.tsx`, `types/index.d.ts`)

- `types/index.d.ts`: `ChantierIndex` gains `project_path?: string` and `plan_path?: string | null`
  (documented "Absent from an older file").
- `Board(v)` draws, under the project's name line (when there is one) and above the
  "N live · M waiting for you" line, a small block in dim text of one line per path:
  `Project  <project_path>` and, only when `plan_path` is a non-empty string, `Plan  <plan_path>`.
  It shows in every case the pane draws a board: the project's own folder, a planning pointer, and
  a session in the surface (one block per project, under each project's name).
- With no `project_path` in the index (an older file), no line is drawn and no error is said.
- The pane still writes nothing and runs no process beyond those it runs today; it reads the two
  values from the index it already reads. The `site` atom does not change.
- AGENTS.md's rule for the pane applies: the PR's Deliverables carry one screenshot of the pane
  from a real Claude Code session running the PR's head, captioned with the head's SHA (seven
  characters), and hiding the user name and the home folder (floor rule 8: the screenshot's paths
  are cropped or masked). Until it is there, the PR's Known gaps says "no screenshot of the pane
  from a real session".

### 3. The web Home page (`board/state.py`, `clients/web/js/views/home-project.js`, `home.js`, i18n)

Home already has a "Project" block (`home-project.js`, `projectBlock`) with three lines: Folder
(the project's folder in the surface, relative: `projects/<name>/`), Repository (the repository's
absolute path, `repo_path`) and Upstream. It is the last block of the page. The change:

- `project_paths` (`board/state.py`) adds `plan_path`: `repo.project_dir.as_posix()`, in the same
  external branch that gives `folder` and `repo`. In-project mode adds nothing (no `plan_path`),
  as it adds no `folder` today. This is the only server change; the board's API shape gains one
  optional key on a project's line.
- `projectBlock` draws, in this order: **Project** (`repo_path`, always), **Plan** (`plan_path`,
  only when present), then Upstream as today. The relative **Folder** line and the **Repository**
  label go: the Project and Plan lines say the same thing in full. Each path is in `<code>` with
  the whole path in the element's `title`, so a path that the block's ellipsis cuts stays readable.
- The block moves to the top of Home: in `home.js`'s `render`, `projectBlock(state)` becomes the
  first of the `.blocks`, before `batchBlock`. It keeps its own full-width rule (`.pjt`,
  `grid-column: 1 / -1`, in `css/views/home-project.css`), so it sits alone on its row above the
  other blocks; no other block, tile, token or rule changes, and the tiles stay above the blocks.
  On "All projects" nothing moves (`surfaceBlock` in `overview.js` is unchanged).
- i18n keys, in `en.js` and `fr.js` together: the `project.p_repo` label becomes "Project" /
  "Projet", a new `project.p_plan` is "Plan" / "Plan", and `project.p_folder` is removed from
  both files (it has no other use: the picker's own `project.folder`/`project.repo` keys, which the
  menu uses, stay).
- DESIGN.md is read first and stays true: tokens only, no new component. Its sentences that name
  the Project block's lines or its place at the end of Home, if any, are kept true; the file's
  Home description in `css/views/home.css`'s header comment ("then the batch, the open PRs, the
  activity and the backlog") says where the Project block now is.
- The PR's Deliverables carry a screenshot of Home with the Project block at the top, in a
  surface and in a project alone if practical, the paths masked as above.

## Out of scope

- The project picker's menu lines (`pathsOf`), the "All projects" page, the Costs and other pages.
- A path in the web header or sidebar, or any other change of Home's layout than the Project
  block's place.
- Any path in `STATUS.md`, in `status` output, in the CLI's help, or in a card.
- Any change to what the board's server reads or writes, beyond the one optional `plan_path` key.
- A path "shortened" with `~` or relative to the project: the paths are shown whole.
- Naming or ordering the pane CRs (the Chief of Staff's dependency).

## Evidence

All in existing test files, parametrized, and fast (AGENTS.md's budget for `just test`).

- `tests/test_status_index_services.py` (it already reads the written `STATUS.json`): a project
  alone gives `project_path` equal to its repository's absolute path and `plan_path` equal to
  `null`; a project in a surface gives `plan_path` equal to `<surface>/projects/<name>` and
  `project_path` the checkout's path (parametrize the two modes); `dashboard_view`'s payload to the
  board holds neither key. Its module docstring is kept true.
- `tests/test_board.py`: the test that checks `repo_path` (line 264) gains a surface case: a
  project of a surface carries `plan_path`; the project alone carries none.
- `hooks/register.test.tsx`: parametrized over the planning folder's three cases (a project's own
  `.agents/changes/`, a project with a planning pointer, a session in the surface with two
  projects): the pane's text holds `Project` and the path, and `Plan` and its path only in the
  surface cases; an index without the keys draws neither line and no error.
- `tests/test_board_design.py` (it reads the shipped client files and checks both language files):
  `home.js` draws `projectBlock` before `batchBlock`; `home-project.js` uses `project.p_plan` and
  no `project.p_folder`; `en.js` and `fr.js` hold `project.p_plan` and not `project.p_folder`, with
  the same keys in both; the rest of the file stays green (no literal value, every string through
  `t()`).
- `just check` passes on the three systems; because the change is under the CLI's `src/` it also
  owes `just eval-dry-run`; and, the cards being unchanged, the long gate `scenario` is owed as for
  any change to the CLI.
- The proof the owner reads: the two screenshots named above, from real sessions at the PR's head.

## Questions for the Chief of Staff

1. **Above the tiles or under them.** The answer says "the top of the Home page, above the other
   blocks". The spec reads it as the first of the blocks, under the five attention tiles (they are
   not blocks, and putting a block above them changes the page's structure). If the owner means
   above the tiles, the spec's line in section 3 changes to that, and nothing else.
