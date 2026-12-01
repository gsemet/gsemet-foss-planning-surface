# Answer 1 (the owner, 2026-11-27, verbatim)

« met un petit CR en P1: dans le mod, il faut affiche le chemin du projet ET le chemin du plan s il est different (cas d une surface de planning). parce qu a chaque fois je ne suis pas sur. pareil dans la webui il faut que ca apparaisse en homepage. on grillera plus tard »

# Answer 2 (the owner, 2026-12-01, in chat)

« On va faire show project and plan » for tonight's batch. No further grill: the request is clear. Destination: running batch batch-33.

# Defaults for the night (2026-12-01, the Chief of Staff, on the owner's word « Stop les questions » for the specification)

Cautious defaults, taken for the owner and noted in the spec: the full path is shown as the user's own screen; the plan's path only when it differs from the project's; the same words in the pane and on the home page; a PR screenshot hides the user name and the home folder (floor 8); a card sentence only where an old one becomes false; tests parametrized in existing files. The pane's change follows AGENTS.md's screenshot rule (a screenshot from a real session, or the Known gap "no screenshot of the pane from a real session"). It goes after the pane CR (it edits the same pane file).

# Answers to the writer's three questions (2026-12-01, the Chief of Staff, cautious defaults for the owner)

1. The plan's path is `<surface>/projects/<name>` (the project's folder in the surface), as taken.
2. The owner wants to see it at once on the home page (« il faut que ça apparaisse en homepage … parce qu'à chaque fois je ne suis pas sûr »): the Project block (Project, Plan, Upstream) moves to the top of the Home page, above the other blocks, with no other layout change. Rewrite the spec with this.
3. The order is a dependency: the Chief of Staff declares it `after` the two pane CRs when they join (the same pane file `hooks/register.tsx`). The spec does not name the CRs.

# Answer to the writer's last question (2026-12-01, the Chief of Staff, cautious default for the owner)

First among the blocks, under the five attention tiles, as taken (the tiles are not blocks; no change to the page's structure). Spec is final; no critic run. It joins `after CR-543`.
