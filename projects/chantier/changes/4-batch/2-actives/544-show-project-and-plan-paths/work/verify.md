# Verify CR-544, Show the project and plan paths in the pane and on the web Home

Head: 873da35a35bfb251560f326c3ea322b6395cd21f

All runs below were made in the worktree at this head with its own `.venv` (`uv run --no-sync --project <worktree> chantier`, which imports the worktree's code), on Windows, in a throwaway project (`alone`) and a throwaway planning surface (`surf`, project `demo`, clone `projects/demo/.repo`) under the CR's `work/scratch/v/` (git-initialised, aimed at by `--project` or by cwd, never the live project; removed at the end). Paths below show the scratch root as `<scratch>` and the home user as `<user>`. No image was captured, so none shows the user name or home folder.

## 1. A project alone: STATUS.json holds `project_path` and `plan_path: null`; STATUS.md unchanged in form (873da35)

Command (cwd = `<scratch>/alone`, its own `.agents/changes/`): `chantier file "A probe item" --title Probe` (writes the index through `write_dashboard`).
Output: `filed .agents/changes/1-inbox/probe; ...`; then `.agents/changes/STATUS.json` read back:
`{'schema': 3, 'project_path': '<scratch>/alone', 'plan_path': None}`; keys: active_crs, backlog, batches, merged, merged_total, plan_path, project_path, schema, services, trashed, trashed_total, updated.
STATUS.md: `grep -c "project_path|plan_path|alone|Users"` gives 0; its head is the usual `# Change requests`, `> Updated ...: 0 active CRs in 0 batches.`, `## Active`, `No batch.`, `## Backlog` table. `git diff base...HEAD --stat` shows `status/markdown.py` untouched. PASS.

## 2. A project in an external surface: `project_path` is the code repository, `plan_path` is `<surface>/projects/<name>` (873da35)

The surface's writer must run for a write to the surface (the CLI said so: "the surface's writer is not running"), so the throwaway board was started on a free port (`chantier --project <scratch>/surf/projects/demo serve --host 127.0.0.1 --port 0 --stop-idle`, PID 31620), then `chantier --project <scratch>/surf/projects/demo file "A probe item" --title Probe`.
`projects/demo/changes/STATUS.json`: `schema 3`, `project_path` = `<scratch>/surf/projects/demo/.repo` (the checkout, as `checkout.yml`'s `repo: .repo` says), `plan_path` = `<scratch>/surf/projects/demo`. The surface project's STATUS.md has no path in it (grep 0). PASS.
An index without the keys still draws: pane test `an index without the paths draws neither line and no error` passes (claim 4).

## 3. The board's API payload; `dashboard_view` has neither key (873da35)

Command: `work/verifier/probe_board.py` calls the board's `board.get` op over HTTP with each throwaway board's public (read-only) key (the alone board on its own free port, PID 32876). Output kept in `work/verifier/evidence/api-payloads.txt`:

- surface: `{'id': 'demo', 'folder': 'projects/demo/', 'repo': '.repo', 'repo_path': '<scratch>/surf/projects/demo/.repo', 'plan_path': '<scratch>/surf/projects/demo'}`
- alone: `{'id': 'alone', 'folder': None, 'repo': None, 'repo_path': '<scratch>/alone', 'plan_path': None}`, and the key list of that project line has no `plan_path` at all (the surface line's has it).

`dashboard_view(repo, stage_layout(repo))` in the surface project: keys `['active_crs', 'backlog', 'batches', 'merged', 'merged_total', 'schema', 'trashed', 'trashed_total', 'updated']`; `'project_path' in v` False, `'plan_path' in v` False (`work/verifier/evidence/dashboard-view.txt`). PASS.
Both boards were then stopped by the `server.stop` op behind their private keys (`work/verifier/stop_board.py`): `{'stopping': True, 'pid': 31620}` and `{'stopping': True, 'pid': 32876}`; the `server` entry of each `server.json` was gone after.
Tests at this head: `pytest skills/chantier/scripts/cli/tests/test_status_index_services.py .../test_board.py .../test_board_web_menu.py`: `33 passed in 8.61s`.

## 4. The pane (873da35)

`hooks/register.tsx` `Board`, under `{v.name !== null && <Text bold>{v.name}</Text>}` and above the "N live ... waiting" line, draws, when `index.project_path` is a non-empty string, dim `Project  ${project_path}` and, only when `plan_path` is a non-empty string, `Plan  ${plan_path}`. No process or write added (the diff of register.tsx is 8 lines).
`uv run --no-project python scripts/mod.py` (that is `just mod`): `claude plugin validate .` (only the known marketplace-description warning), then `claude plugin test .`: `123 pass / 0 fail, Ran 123 tests across 1 file` (`work/verifier/evidence/just-mod.txt`). Among them:

- `the board says the project's path, and the plan's only in a surface: a project's own folder` pass
- `... a project with a planning pointer` pass
- `... a session in the surface with two projects` pass
- `an index without the paths draws neither line and no error` pass

PASS. The pane screenshot from a real session is not captured (AGENTS.md's rule); the PR's Known gaps names it ("No screenshot of the pane from a real session"), as the rule asks.

## 5. Web Home (873da35)

Shipped files read (diff and grep): `home.js` render is `${projectBlock(state)}${batchBlock(state)}${prsBlock...}`, `projectBlock` first among the blocks, tiles above; `home-project.js` draws `t('project.p_repo')` (repo_path), then `t('project.p_plan')` (only with `plan_path`), then Upstream, each path in `<code title="path">`; `en.js` `'project.p_repo': 'Project'`, `'project.p_plan': 'Plan'`; `fr.js` `'Projet'`, `'Plan'`; grep for `p_folder` in `clients/web/js` finds nothing. `DESIGN.md` has no sentence on the Project block's lines or place (grep), so nothing to keep true; `css/views/home.css`'s header comment names the block's new place.
The real client modules run in node (`work/verifier/render_home.mjs`, stubbing only `localStorage` and `document`) on the real `board.get` payloads of the two throwaway boards (`work/verifier/evidence/home-render.txt`):

- surface, en: `<h2>Project</h2><dl><dt>Project</dt><dd><code title="<scratch>/surf/projects/demo/.repo">...</code></dd><dt>Plan</dt><dd><code title="<scratch>/surf/projects/demo">...</code></dd><dt>Upstream</dt>...`
- surface, fr: `<dt>Projet</dt>... <dt>Plan</dt>... <dt>Amont</dt>`
- alone, en: `<dt>Project</dt>...<dt>Upstream</dt>`, no Plan row.

Static test `test_home_opens_on_the_project_and_plan_paths` (3 parametrized checks: Project block before the batch block; `project.p_plan` used and no `p_folder`; same keys in en and fr, `p_plan` present, `p_folder` absent) is in the 33 passed of claim 3. (The spec names `test_board_design.py`; the PR puts the checks in `test_board_web_menu.py` and says why under Autonomous decisions: the size check refuses a file over 400 lines.) PASS on content.
Screenshot: NOT captured. The scratch project lives under the user's home folder, so a browser capture would show it; no browser preview tool was available to me, and I did not mask a picture by editing it. The PR's Known gaps says "No screenshot of Home yet", so this is its known gap and does not alone change the verdict.

## 6. CI, gates and the PR description (873da35)

`gh pr checks 522` (head `873da35a35bfb251560f326c3ea322b6395cd21f` by `gh pr view 522 --json headRefOid`): `just check` macos, ubuntu, windows pass; `just eval-dry-run (ubuntu-latest)` pass; `just scenario (ubuntu-latest)` pass.
Long gate: waived for this CR (`gate: waived (O-11, stack): run no long gate; validated by CR-548`), so none run here.
PR description read as posted: its Deliverables, Changes and Blast radius match the 14-file diff (paths_view, project_paths `plan_path`, types, pane, web client, i18n, scenario fix); the pane sketch's column alignment of `Plan` is only illustrative; Known gaps lists both missing screenshots; no image attached; no `STALE` mark. Its checked `just check (3143 passed...)` figure is the Driver's local run, which I did not repeat; CI is cited instead. PASS.

VERIFIED
