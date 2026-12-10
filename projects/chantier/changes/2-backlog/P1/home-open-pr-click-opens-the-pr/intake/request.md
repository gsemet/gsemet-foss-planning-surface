# Home pages: a PR click opens the PR; new layout of a project's Home

On the all-projects Home, a click on an open PR's line opens the PR directly.

Owner request, 2026-12-10, with a screenshot of the surface's Home (block "Open PRs"). Verbatim (French): "quand je clique sur une PR dans la home page principale, ca me dirige vers l'autre homepage du projet. je veux que ca ouvre directement la PR". Priority P1, to run after batch-35 (not in it).

Seen in the code (chantier 0.17.0, clients/web): `js/views/overview.js`, `prRow`, draws the line as a `div` with `data-project`, so a click opens the project; only the small `#<n>` chip is a link to the PR. The project's own Home (`js/views/home-prs.js`) already makes the whole line a link to the PR, with the CR number opening the CR's folder. `DESIGN.md` ("All projects' Home blocks") and the page's note (`overview.note`) go with the change.

## Layout of a project's Home

Owner request, 2026-12-10, with an annotated screenshot of the `chantier` project's Home; the restatement below was shown to the owner, who answered (French): "yes, en gardant bien la division qui n'est pas a 50% horizontalement". Same CR as the click above.

Wanted, under the tiles (left column / right column):

| Left (wide) | Right (narrow) |
|---|---|
| Project card | Open PRs |
| Current batch | Earlier batches |
| Recent activity | Pipeline and Last merged |

Today: the Project card spans the full width, Open PRs sits beside the batch, and Earlier batches is at the bottom left. The two columns keep their present unequal split, not 50/50: `.home .wide` spans 7 of 12 columns, `.home .side` 5 (`clients/web/css/views/home.css`). So the Project card takes the left column's width and Open PRs the right's.

## Layout of the all-projects Home

Owner request, 2026-12-10, with an annotated screenshot of the all-projects Home: Open PRs and Recent activity swap sides, and the Project card (Path, Upstream) moves from the bottom to the top. Note on the screenshot (French): "Attention % de division horizontale a bien reporter". Same CR.

Settled by the owner (ask tool):

- Recent activity on the left, wide (7/12); Open PRs on the right, narrow (5/12): each card keeps its width, as on a project's Home.
- The Project card sits right under the title, full width, above the projects table.
