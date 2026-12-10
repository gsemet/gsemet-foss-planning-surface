# All-projects Home: a click on an open PR opens the PR

On the all-projects Home, a click on an open PR's line opens the PR directly.

Owner request, 2026-12-10, with a screenshot of the surface's Home (block "Open PRs"). Verbatim (French): "quand je clique sur une PR dans la home page principale, ca me dirige vers l'autre homepage du projet. je veux que ca ouvre directement la PR". Priority P1, to run after batch-35 (not in it).

Seen in the code (chantier 0.17.0, clients/web): `js/views/overview.js`, `prRow`, draws the line as a `div` with `data-project`, so a click opens the project; only the small `#<n>` chip is a link to the PR. The project's own Home (`js/views/home-prs.js`) already makes the whole line a link to the PR, with the CR number opening the CR's folder. `DESIGN.md` ("All projects' Home blocks") and the page's note (`overview.note`) go with the change.
