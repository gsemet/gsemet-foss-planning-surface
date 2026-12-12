# CR-619 verification

Head: b4629c1edac251dbb62d75a7831b310fdcce86a4

Base: `2b2a9bc7cabc1f2a61d337468ec93de3ec2fab9a`. PR https://github.com/gsemet/chantier/pull/643 (draft). `git rev-parse HEAD` in the worktree gives the head above; `git status --porcelain` is empty. Every claim below was judged at `b4629c1` unless it says base.

Short names: `$WT` the worktree; `$S` this CR's `work/scratch`; `$S/b` a detached worktree of the base; `T` is `skills/chantier/scripts/cli/tests`.

Browser proofs: `uv run --script "$S/probe.py" <checkout> <label> <evid dir> <name> <board>`, Playwright on the demo surface of `scripts/docs_screenshots.py`, laptop and 375px phone (touch taps), against a scratch board. Outputs: `$S/after.log` (head), `$S/before.log` (base), both kept unpublished; the lines quoted are theirs.

## 1. A click on an Open PRs line with a web address opens the PR (all projects)

At head, each of the four lines (CR-142, 143, 144, 149):

```
{"tag": "A", "cls": "x", "key": "ovr-shop-api-CR-142", "href": "https://github.com/example/shop-api/pull/14", "target": "_blank", "rel": "noopener", "title": "open the PR", "project": null, "tabindex": null, "links": 0, ...}
click line 0: new tabs=['https://github.com/example/shop-api/pull/14'] | board page url changed=False | board page: p=['*']
click on 'b' of line 0: new tabs=[.../pull/14] | board page url changed=False   (same on the state chip and the PR number)
Enter on focused line 1: new tabs=[.../pull/15] | board page url changed=False
tap line 0 .. 3 (phone): new tabs=[.../pull/14 .. 17] | board page url changed=False
```

`links: 0`: no link nested in the line; the CR number opens nothing of its own.

On base, the same four lines are `DIV` with `data-project`, and `click line 0: new tabs=[] | board page url changed=True | board page: p=['shop-api']`.

## 2. A line with no web address, a merge request, the table's CR link

Demo data changed by the probe (one line with no address, one GitLab MR), at head, laptop and phone:

```
{"tag": "DIV", "cls": "x", "key": "ovr-shop-api-CR-142", "href": null, ..., "project": "shop-api", "tabindex": "0"}
click line with no web address: new tabs=[] | board page: p=['shop-api'] v=['home']
{"tag": "A", ..., "href": "https://gitlab.com/demo/shop-api/-/merge_requests/15", "title": "open the MR", "project": null}
click GitLab MR line: new tabs=['https://gitlab.com/demo/shop-api/-/merge_requests/15'] | board page url changed=False
click the table's CR link: new tabs=['https://github.com/example/shop-api/pull/16'] | board page url changed=False
click a project table row (shop-api): new tabs=[] | board page: p=['shop-api']
```

## 3. Hover and page note

At head:

```
hover *: tag=A rest=rgba(0, 0, 0, 0) hover=rgb(246, 247, 248) deco=none color=rgb(26, 28, 33) cursor=pointer
hover shop-api: tag=A rest=rgba(0, 0, 0, 0) hover=rgb(246, 247, 248) deco=none color=rgb(26, 28, 33) cursor=pointer
note: One line per project of the surface. A click opens the project; a CR link, or a line of Open PRs, opens the PR to review.
fr note: Une ligne par projet de la surface. Un clic ouvre le projet ; un lien CR, ou une ligne des PR ouvertes, ouvre la PR à revoir.
```

The two merge-request notes were not drawn in the browser: `git diff 2b2a9bc b4629c1 -- <web>/js/i18n` shows `en-mr.js` and `fr-mr.js` carrying the specification's words, and `_overview_notes` (claim 7) checks the four keys. `Open MRs` and `MR ouvertes` are the blocks' own headings (`mr.home.open_prs`).

## 4. All projects' layout

At head (`$S/after.log`):

```
pc:    Project x=280 y=139 w=1088 | table y=249 | note y=515 | Recent activity x=280 y=544 w=629 | Open PRs x=923 y=544 w=445
phone: Project y=168 | cards y=278 | note y=662 | Recent activity y=706 | Open PRs y=1061
```

On base: laptop, Open PRs left (x=280 w=445), Recent activity right (x=739 w=629), Project card at the bottom (y=793); phone, Open PRs `display=none`.

## 5. A project's Home

At head, laptop (shop-api; mobile-app has the same three rows at y=251, 388, 552):

```
Project  x=280 y=251 w=629 | Open PRs        x=923 y=251 w=445
batch-03 x=280 y=550 w=629 | Earlier batches x=923 y=550 w=445
Recent   x=280 y=763 w=629 | Pipeline        x=923 y=763 w=445
```

Phone (shop-api): tiles y=135, Project 257, Open PRs 390, batch-03 685, Earlier batches 1017, Recent activity 1127, Pipeline 1527; every block `display` other than `none`. Horizontal overflow 0px on every page. On a row, both blocks have the same height (aligned rows).

On base: Project card full width (w=1088), Earlier batches alone at the bottom left (y=1107); on the phone Open PRs and Pipeline are `display=none`.

## 6. The phone sidebar stays hidden; the desktop look

At head: `sidebar display=none` on every phone page, `sidebar display=flex` on every laptop page. The rules are now `aside.side` (`css/shell.css`, `css/sidebar.css`).

Right-column blocks on a laptop: Open PRs and Pipeline already read `display=flex dir=column gap=4px h2gap=14` on base (the sidebar's bare `.side` rule), and read the same at head. Only Earlier batches changes, from `h2gap=10` to `h2gap=14`, because it became `block side`: it now matches the blocks of its column. No odd difference seen in the screenshots.

## 7. Source test: passes at head, fails on base

At head:

```
uv run --no-sync --project $WT pytest -q -p no:cacheprovider $WT/T/test_board_home_layout.py $WT/T/test_board_phone.py $WT/T/test_board_design.py
52 passed in 0.40s
```

On base (the new test file copied into `$S/b`, run, then removed; `$S/b` clean after):

```
uv run --no-sync --project $WT pytest -q -p no:cacheprovider $S/b/T/test_board_home_layout.py
FAILED ...[_open_pr_line_is_a_link]  [_overview_blocks_in_order]  [_home_blocks_in_order]
FAILED ...[_home_columns]  [_overview_notes]  [_no_rule_hides_a_side_block]
6 failed in 0.23s
```

## 8. Scope, DESIGN.md, docs

`git diff --stat 2b2a9bc b4629c1`: 15 files, +151 -25: `docs/web-board.md`, the web client (`DESIGN.md`, CSS, four string files, `views/home.js`, `home-history.js`, `overview.js`) and `tests/test_board_home_layout.py`. `git diff --name-only` outside the web client, `docs/` and `tests/`: nothing (no server, topic, op, CLI or card change). `*.png` in the diff: 0. The only added CSS value is `margin: var(--space-3) 0` (an existing token).

`DESIGN.md` "All projects' Home blocks" and the new "A project's Home blocks" table, and `docs/web-board.md`, read in the diff, state the layout and click measured in claims 1, 4 and 5.

## 9. `just check` and the long gate

`gh pr checks 643 --repo gsemet/chantier`, head `b4629c1edac251dbb62d75a7831b310fdcce86a4` (`gh pr view 643 --json headRefOid`):

```
just check (macos-latest, 1/2)    pass
just check (macos-latest, 2/2)    pass
just check (ubuntu-latest)        pass
just check (windows-latest, 1/2)  pass
just check (windows-latest, 2/2)  pass
just eval-dry-run (ubuntu-latest)  pass
just eval-dry-run (windows-latest) pass
just scenario (ubuntu-latest)      pass
```

Run https://github.com/gsemet/chantier/actions/runs/48730758511. The long gate is that `just scenario (ubuntu-latest)` job (`AGENTS.md`). I ran no `chantier gate`: `handoff CR-619` shows no local pass, and whether this CR owes the local Windows run depends on its place in the stack (`AGENTS.md`: the top of the stack), which is not decided here.

## 10. The PR description, as posted

`gh pr view 643 --json body` equals `work/pr-body.md` (3098 characters).

- Renders: headings, lists, a `<details>` fold, task boxes; no image yet.
- Matches the diff: Deliverables 1 to 3 are claims 1, 2, 4 and 5; "no longer hidden on a phone" is claim 5 and 6 against base. Blast radius is claim 8.
- "The click opened the project instead of the PR": claim 1, on base.
- Autonomous decisions: claims 2, 3 and 8. Human decisions agree with the specification's "Decisions"; none invented, none dropped. No `issue:` line, no ticket owed.
- Known gaps: aligned rows (claim 5); committed `docs/web-board/` screenshots unchanged (claim 8, 0 `*.png`). The third bullet is now false (Wording below).
- "fail on the previous code": claim 7. "Local gates ... the PR's CI is the pre-push gate": `AGENTS.md` and claim 9. "Review: approved at b4629c1": `chantier log CR-619`, 2026-12-11T06:44:47Z "r2 approved at 2b2a9bc, committed as b4629c1e".

The bullets above judged the first posting (no image, a bullet and boxes to fix). The current posting is judged in claim 12, which replaces the render and Known gaps bullets.

## 11. The look of the evidence images

All 14 images of `verifier/evidence/` opened: only `/home/demo/...` paths and `github.com/demo/...` addresses; no username, no home folder.

## 12. Description pass on the new posting, at b4629c1

`gh pr view 643 --json headRefOid,body`: head `b4629c1edac251dbb62d75a7831b310fdcce86a4`, equal to `git rev-parse HEAD`. The body equals `work/pr-body.md` (one trailing blank line apart). No new browser run, test or server in this pass.

Renders (`gh api repos/gsemet/chantier/pulls/643`, `body_html`): 10 headings, 4 tables, 8 images, one `<details>` fold, 6 task boxes all checked, no stray `**`.

Images: the 8 links answer `200 image/png`. Each download (`work/scratch/pr-images-643/`) has the same sha256 as the file of that name in `verifier/evidence/` (`home-pc`, `full-shop-api-pc`, `full-all-projects-phone`, `full-shop-api-phone`, before and after), so no pair is swapped. Each was opened again: `/home/demo/...` paths and `github.com/demo/...` addresses only; no username, no home folder. They show what the Deliverables say; the blank under the Project card (Known gaps) shows in `after-full-shop-api-pc`.

`.agents/guidelines/screenshots.guidelines.md`: the images are in Deliverables, each pair captioned before `2b2a9bc`, after `b4629c1`, laptop and phone.

The four wordings of the first pass are applied: the browser bullet is gone from Known gaps; Evidence, Verified and CI green are checked with their SHAs. "CI green at `b4629c1`": `gh pr checks 643` shows the 8 jobs of claim 9 as `pass`, macOS included. "Review: approved at `b4629c1`": `chantier log CR-619`, as in claim 10. "Verified at `b4629c1`": this file. The rest of the text is as judged in claim 10. No wording left.

## Note for the Driver: two scratch boards still run

My first two probe runs started a board from the probe script, not as a host background task. Each answered `server.stop` and closed its port, but its process did not exit. I killed nothing. The later boards ran as host background tasks, were stopped, and their ports are silent.

1. `server.stop -> 200 {"ok":true,"status":200,"data":{"stopping":true,"pid":33240},...}`; a second call: `URLError` WinError 10061. Address `http://127.0.0.1:51283` (silent). PID 33240, chain `uv.exe` 60552 > 30796 > `chantier.exe` 47804 > `python.exe` 4252 > 33240. Launcher: `uv run --locked --project $WT chantier serve --host 127.0.0.1 --port 0 --clock 2026-06-18T10:30:00Z --stop-idle`.
2. `server.stop -> 200 {... "pid":20212}`; `STOP NOT COMPLETED: launcher pid 59440 still running 90 s after server.stop`. Address `http://127.0.0.1:55454` (silent). PID 20212, chain `uv.exe` 59440 > 30628 > `chantier.exe` 6960 > `python.exe` 11716 > 20212, run from `$S/b`.

Effect: board 1 runs from this CR's worktree `.venv`, so removing the worktree may fail on Windows until the user stops it; board 2 holds `$S/b` the same way. Both `server.json` files (`$S/s`, `$S/t`) still name them. The second happened with the base's code, and the CR changes no server code: not this CR's fault, but a board that does not exit after `server.stop` may be worth an inbox item.

Base worktree: `git -C <main checkout> worktree remove "$S/b"` exited 255 with `error: failed to delete '.../work/scratch/b': Invalid argument`. `git worktree list` no longer names it; part of the folder remains in the gitignored scratch (not forced, nothing killed). `$S/s`, `$S/t` and `$S/b` can be deleted once PIDs 33240 and 20212 are gone.

VERIFIED
