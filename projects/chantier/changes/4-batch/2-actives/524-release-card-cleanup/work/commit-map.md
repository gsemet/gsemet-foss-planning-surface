# Where each `feat:` and `fix:` commit of v0.15.1..HEAD sits in the release notes

Counted on the release branch before the version commit. Each commit appears once.

| Commit | Subject | Place in release-notes.md |
| --- | --- | --- |
| 125616ba | feat(ship): agents update a CR branch by rebase only; ship refuses a merge commit | Changed: ship refuses a merge commit |
| 804a87eb | feat(live): Rich tables, local times, Agents and Ready boxes | Highlight: resize live |
| c593b743 | fix(scenario): live_once reads the Tasks State column first | Fix: cards and tests |
| f8a65f9d | feat(writer): journal a CR that a pull or another session brings into the inbox or backlog | Smaller: the record shows more |
| b4cb7066 | fix(seat): take the told mark outside the lifecycle lock and keep the scenario's journal offsets true | Fix: Foreman and seat |
| 55fed1ef | feat(cards): own CR branches: rebase and force-with-lease pre-authorized | Smaller: one command pushes a branch |
| 627bd4d2 | feat(board): start on the next free port from 8765 | Smaller: one board per surface |
| 3c29dd7c | feat(cards): local long gate by batch shape; ask the shape when a batch opens | Smaller: the local long gate by shape |
| 91956b99 | feat(cards): cut the Chief of Staff, Foreman and Driver cards by moment; each piece an action | Highlight: new role cards and help |
| ffbd2c0f | fix(scenario): read a card with its pieces | Fix: cards and tests |
| 592cd3ea | fix(scenario): read a card with its pieces (newline) | Fix: cards and tests |
| 25c8cef9 | fix(cards): Fable readings fix round 1 (CoS 1-5, Foreman 1-5, Drivers 1-5) | Fix: cards and tests |
| a94085d3 | fix(cards): name the action at three stale pointers | Fix: cards and tests |
| 2b812690 | feat(watch): stream several events from one watcher; keep it up while a batch is in flight | Smaller: the Foreman's watcher |
| 8a5be032 | feat(order): order after --add/--remove, and refs by slug or path | Smaller: the record shows more |
| 162c8cfa | feat(status): print the ready line and the batch state; add the reload rules | Smaller: the pane and status show the batch |
| 104b63ef | feat(cards): release notes kind first, plain text, framed images | Contributors: release notes and claims |
| f6e2383e | feat(stack): name the restack owed, print true bases, carry a clean restack, name each lease command | Smaller: stacks |
| e15cc01d | feat(board): restart the board on this checkout's build with serve --restart | Smaller: one board per surface |
| c0fb4d04 | feat(board): drop Kanban, Notifications menu, panel backdrop, All-projects home and History | Smaller: the Dashboard and the All-projects home; Removed: Kanban |
| 3174e841 | feat(watch): give the Foreman a watcher of its own and a 55-minute timer | Smaller: the Foreman's watcher |
| e20ca207 | fix(watch): never run the Foreman's watcher for a batch steered directly | Fix: Foreman and seat |
| 0bd42a68 | feat(board): Dashboard on All projects, chart hover band drawn behind the series | Smaller: the Dashboard and the All-projects home; Removed: Kanban |
| 10be2500 | feat(pane): show the batch's CRs by state, the board's links and services | Smaller: the pane and status show the batch |
| 3161c7fd | feat(board): one server per surface, a watcher that confirms the hub's server | Smaller: one board per surface |
| 9f13eba5 | feat(live): active panel with Tab, per-panel scroll, newest-first Flow, narrow Ago, maximize | Highlight: resize live |
| 12faa9be | feat(board): find the surface from the project's planning pointer | Smaller: one board per surface |
| 0f92cff5 | feat(cli): chantier push, a CR's own branch pushed with its lease held | Smaller: one command pushes a branch |
| 4033cfb7 | feat(cli): accept the near-miss argument forms (--lease, quoted phase, path forms, --epoch first) | Smaller: refusals name the next command |
| 3b17c6c3 | feat(cli): every batch-rail refusal names the next command, with a pytest gate (M9) | Smaller: refusals name the next command |
| 6e7458f2 | feat(hooks): let the write guard pass the session's scratchpad and a null device closing a substitution | Contributors: write guard |
| 19d68ce7 | feat(evals): measure what roles read and do from local transcripts (just behaviour) | Contributors: eval kit |
| 54af6ed8 | feat(evals): a cheap situation quiz of a role's boot, with seed cases | Contributors: eval kit |
| 888a6a98 | feat(cli): chantier help prints a rare-case topic whole and refusals name it | Highlight: new role cards and help |
| c0ca4206 | fix(cli): help needs no detectable host unless a reading is a host map | Fix: help and agents |
| 840c64ae | feat(cli): host capabilities as data and a host command, trial history in proof files | Highlight: new role cards and help |
| 027e7d6d | feat(cli): roles are data in AGENTS.md; chantier brief writes a role's whole start brief | Highlight: new role cards and help |
| 3556fd95 | feat(status): status --since and the steering watcher's state: line (SC11, part 1 of 3) | Smaller: more tools for the steering session |
| b5300e8b | feat(next): chantier next and the next: lines (SC12, part 2 of 3) | Smaller: more tools for the steering session |
| 66fe9ec2 | feat(msg): chantier msg and inbox, a Driver's line to the steering session (SC13, part 3 of 3) | Smaller: more tools for the steering session |
| 16841b87 | fix(scenario): checks tolerate the watcher's state: line and order done's next: line (CR-497 round 4) | Fix: cards and tests |
| 0da8f024 | feat(cli): chantier judge words the ready ask from the record | Smaller: more tools for the steering session |
| 63f845c6 | feat(cli): chantier conflicts runs the early conflict check | Smaller: more tools for the steering session |
| f573a849 | feat(cli): chantier retro draft drafts the retro points from the batch's events | Smaller: more tools for the steering session |
| 68d5b791 | feat(cli): one launcher that picks the mode and runs the CLI | Smaller: one launcher |
| f08cf41f | feat(cli): role data in roles.yaml and a just roles check of the wrappers | Highlight: new role cards and help |
| 24111e6d | feat(cards): SC20 new Driver cards and topics (cr, stack, release, qa) | Highlight: new role cards and help |
| 997dbbd8 | feat(cards): SC21 new Foreman card and topics (cards-next) | Highlight: new role cards and help |
| f01b01a6 | feat(cards): SC22 new Chief of Staff and Griller cards, topics and quiz cases (cards-next) | Highlight: new role cards and help |
| cfdf912d | feat(cards): new shared cards, host topics and skill texts (cards-next) | Highlight: new role cards and help |
| 7714288e | feat(cards)!: swap in the new role cards and remove the old set | Highlight: new role cards and help |
| 266b784f | fix(agents): accept the brief's Read line in the worker agent files | Fix: help and agents |
| fbdb53d2 | feat(live): wider default columns, closed up on a narrow terminal | Highlight: resize live |
| d3d8f99e | feat(live)!: resize the main columns with the mouse and keep the widths | Highlight: resize live |
| 5775a053 | feat(hosts): add T3 Code (t3code) host support | Highlight: T3 Code |
| 157674d4 | fix(t3code): resolve driver_row from roles.yaml on t3code | Fix: T3 Code |
| b600ec4f | fix(t3code): allow closing t3code batches with unmeasured cost and add eval proofs | Fix: T3 Code |
| f2035acc | feat!: let any change request leave a batch, and hold several releases | Highlight: leave a batch |
| ef507e96 | feat(hosts): stream the T3 Code watcher through Monitor and keep it with a task | Highlight: T3 Code |
| 5776b305 | fix(hosts): keep the specified Claude Code watcher wording in the briefs | Fix: cards and tests |
| 18268cc7 | fix(scenario): keep the T3 Code session out of the scenario's world | Fix: cards and tests |
| e3a7f3a0 | fix(writer): report a failing surface writer as blocked, with since when and the last error | Fix: writer |
| d1590fb6 | fix: skip a link out of the planning folder in reads and scans, remove links when a change request is done | Fix: planning folder links |
| fd348eb2 | feat: mark the requests above any change request that leaves a batch | Highlight: leave a batch |
| fa4ec376 | feat(release): stage the claims table with the release notes and refuse a release without it | Contributors: release notes and claims |
| 24367196 | feat(cost): measure and report a batch's spend on T3 Code | Highlight: T3 Code |
| 76df9ea4 | fix(cost): price one Claude transcript once over the merged windows of the T3 threads that share it | Fix: T3 Code |
| 5e8261e6 | feat(web): draw the batch graph as one vertical column in state bands and lighten the batch page on a phone | Smaller: the batch graph is one column |
| 74a70275 | fix(stack): say take stack each time a stack is due, not only the first | Fix: stacks |
| 3e785db5 | feat(brief): name the host rows of steering, Griller and Driver briefs instead of printing them | Highlight: new role cards and help |
| c456cb31 | feat(cli): group chantier --help and list each role's commands in help | Highlight: new role cards and help |
| fc5cd60b | fix(hub): name a missed merge: per-link reads, a net at the watcher's quiet end, status lines | Fix: hub |
| 21767b2b | feat(brief): a Griller's brief states its session title and its start steps | Smaller: a Griller's brief |
| b176924c | feat(config): a limit switches a role to the user's own fallback model list | Smaller: fallback models |
| b24a2d88 | feat(board): show and edit each host's fallback model list on the Configuration page | Smaller: fallback models |
| b6dfeb38 | feat(configure): a chat sets the project's models and fallbacks | Smaller: fallback models |
| 673e6f2a | feat(status): print the batch's figures, merged CRs and services, and word the pane the same | Smaller: the pane and status show the batch |
| d1e013ef | feat(board): open the pane on /chantier-board only and list the entry points in the welcome | Changed: the pane opens on /chantier-board |
| 6521744b | feat(board): show the project and plan paths in the pane and on the web Home | Smaller: the pane and status show the batch |
| d6c4d07e | fix(board): make the web board usable on a phone | Fix: board |
| 979bf2c3 | feat(hub): wake the steering session when a batch PR turns conflicting | Smaller: the Foreman's watcher |
| c1bd6e2a | feat(drivers): autocompact and maximum context settings replace the fixed hand-back figures | Changed: Driver context settings |
| 8a052bbc | feat(evals): run the eval campaigns from T3 Code | Contributors: eval kit |
| 0061e560 | feat(status): state the main checkout's lag behind its remote and name the post-merge step | Smaller: the record shows more |
| 55ae4bba | feat(order): edit what a release waits for until it has acted | Smaller: a release's waits |
| 0881a301 | fix(status): say that a running release does not wait for a held change request, and the command that fixes it | Fix: stacks and orders |
| c223dc49 | feat(stack): keep a stack batch's stack up to date as change requests turn ready | Smaller: a stack keeps itself up to date |
| 6280d72c | feat(watch): the Chief of Staff's watcher tells a stack left overdue | Smaller: a stack keeps itself up to date |
| bcf3f141 | fix(hub): start the board with no live parent on Windows so a host's Monitor expiry does not take it down | Fix: hub and board |
| b1961880 | feat(cards): every agent gets its brief unchanged from its starter, and the facts name the work folder | Highlight: less for each agent |
| 518a4eb9 | feat(evals): read a T3 Code run, a stack merge and the cleanup right in the audit | Contributors: eval kit |
| b07c3d3f | feat(status): name a missing verdict at a ready CR's head and cut once per head after a conflict | Smaller: the record shows more |
| d625d8e1 | feat(hosts): T3 Code waits inside its turn, one bounded poll at a time | Highlight: T3 Code |
| 5b0fd124 | feat(hosts): wake a T3 Code steering session every 30 minutes and explain a stack of one in help stack | Changed: steering wake |
| 309b2113 | feat(batch): clean merged worktrees from pause and from the stack agent's clear | Changed: cleanup at pause |
| 1b0771ab | fix(evals): the harnesses accept the CLI's own cleanup of merged worktrees | Fix: cards, evals and tests |
| e54593d2 | fix(scenario): the direct unit holds its Driver's agent again before closing | Fix: cards, evals and tests |
| f5ba36d7 | feat(evals): audit and price a T3 Code run with no uv rebuild, and open it with the budget it needs | Contributors: eval kit |
| ed517e63 | fix(cli): a repeated `order merged` records nothing | Fix: stacks and orders |
| df519e82 | fix(brief): give the retro critic the retro's points, numbered | Fix: agents and briefs |
| e5d9eab8 | fix(build): a checkout's plugin build runs the code the checkout holds | Fix: builds |
| e83ee5e1 | fix(cli): refuse a ready hand-back that lacks the draft or gaps text | Fix: agents and briefs; Changed: handback ready |
| 4e5c55ff | fix(costs): price a T3 Code batch and refuse to close one whose cost is unknown | Fix: cost and close; Changed: close |
| 4ec1e8d1 | fix(watch): print a watcher line that fits its session and names the seat first | Fix: Foreman and watcher |
| f79cdb25 | fix(close): let the user's yes close past a transcript that cannot be read | Fix: cost and close |
| e62e524e | fix(writer): never commit a file git holds unmerged | Fix: writer |
| 6152bb78 | feat(evals): print a cost scorecard of a run and end every batch with it | Contributors: cost scorecard |
| c0f6675a | fix(evals): read a chantier command run through a shell function or alias | Fix: cards, evals and tests |
| ef3a5868 | fix: one rule for scripts in the scratchpad, in the cards, the write guard and the audit | Fix: cards, evals and tests; Changed: scratchpad |
| 9716cdee | fix(hosts): start T3 Code workers as native subagents, not threads | Highlight: less for each agent |
| 0064db61 | feat(help): cut what agents read in help text and help round trips | Highlight: less for each agent |
| ba45fa26 | feat: set each role's effort in the config, Drivers at medium | Highlight: less for each agent |
| 5a7f1a10 | fix(cards): keep the effort wording within the brief and topic byte figures | Fix: cards, evals and tests |
| 628dd2e2 | fix: print each worker's effort for its Driver, and check it in the cost scorecard | Fix: agents and briefs |
| 22706692 | feat(cli): record phase, hold the lease and carry a note in commands a Driver already runs | Highlight: less for each agent |
