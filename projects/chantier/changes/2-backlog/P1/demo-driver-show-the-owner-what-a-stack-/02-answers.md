Short name: demo-driver
Destination: a Demo driver role, its card, the Chief of Staff's and the Release driver's cards
Spec critic: not run yet

# Answers

Q1. What is wanted?
A1. A Demo driver, a new driver (the existing `demo-explorer` is never seen running): after merged pull requests, and ideally once before each release, it demonstrates what was delivered since the last release or by one finished stack, as a supervised review for the project owner (user, 2026-12-13).

Q2. What does it do?
A2. Finds the bounds (from which version, what to show); guides the owner through the software, mainly the UI: writes or shows captures of the before, opens the page at the right place and says what is there now and what clicking does; lets the owner experience the behaviour they agreed in the grill and spot implications or design choices they missed; also shows the big choices and architecture changes (performance, simplification), pointing to the docs or other resources.

Q3. When does it start?
A3. (a) When a stack is delivered entirely and the batch pauses: the Chief of Staff offers a demo of the whole stack before the merge; never for one PR of a stack. (b) Before a release: the Release driver notes the parts not yet demonstrated and starts the Demo driver on them.

Q4. Limits?
A4. Not remote: it needs the project running locally (a UI or an integrated browser).

Q5. Priority?
A5. P1, to be done next time. Not grilled yet.

Q6. During the demo, who handles the software?
A6. A: the user clicks and the agent guides (user, 2026-12-15).
7. demo-driver-Q7: **Grilled enough?** Yes, after the restatement (user, 2026-12-15).
Destination: running batch batch-36.
8. demo-driver-Q8: **When is a stack's demo offered?** A, when the whole stack is ready to merge and no CR is to come, in the same report as the merge ask; the trigger that waits for `ready-to-merge` and never fires for a stack's `stack-ready-to-merge` is corrected (user, 2026-12-15).
9. demo-driver-Q9: **How does the Release driver get a demo?** It does not start it. The Chief of Staff or the Foreman, near the end of a batch, offers the owner a demo of everything delivered. A test or evaluation environment is needed, as if the top commit were merged (a "merge2"), or another way to test the top commit of the stack (user's words: "le release driver ne lance pas la demo, c'est le chief of staff ou foreman qui se dit: tiens on dirait qu'on arrive à la fin d'un batch, est-ce que la personne ne voudrait pas une demo de tout ce qui a été livré. il faudra ouvrir un environnement de test ou d'évaluation comme si c'était merge2 ou trouve un moyen de faire tester le commit tout en haut", 2026-12-15).
10. demo-driver-Q10: **Where does the owner talk with the Demo driver?** B, always with the Chief of Staff: the Demo driver prepares, the Chief of Staff guides (user, 2026-12-15).
11. demo-driver-Q11: **Where is "already demonstrated" recorded?** In the CR at the top of the stack, read back at the close. A long batch may hold several demos, hours apart (user, 2026-12-15).
12. demo-driver-Q12: **Does the Demo driver replace `demo-explorer`?** A, yes: one demo role, which prepares the document and guides the demo; `demo-explorer` leaves the role lists and the agent files (user, 2026-12-15).
13. demo-driver-Q13: **Models.** A, the CR driver's lists, medium effort (user, 2026-12-15).
14. demo-driver-Q14: **A parallel batch's own demo?** A, no: its CRs are shown before the release by the end-of-batch demo (user, 2026-12-15).
15. demo-driver-Q15: **Who says how to start a project's demo environment?** A line `demo:` in the `chantier` section of the project's `AGENTS.md`; missing, the project's docs, with the gap asked about and the line offered (user, 2026-12-15, "oui, toutes" to the recommendations of Q15 to Q22).
16. demo-driver-Q16: **Which commit if the default branch moved?** Restack first, then show the top commit (user, 2026-12-15).
17. demo-driver-Q17: **Data.** Made-up data, never a copy of the owner's real data (user, 2026-12-15).
18. demo-driver-Q18: **What may the environment use without asking?** Only what the project's instructions name, on this machine; ask first for an install, a secret, a paid service or a shared server (user, 2026-12-15).
19. demo-driver-Q19: **No screen, or the environment does not start?** A command the owner types counts as a step; anything else is explained and marked "not tried"; the merge ask does not wait (user, 2026-12-15).
20. demo-driver-Q20: **A release CR still to come on top?** It does not hold the offer back; the demo covers the CRs under it (user, 2026-12-15).
21. demo-driver-Q21: **Reach of the end-of-batch demo.** Everything since the last release, minus what was already shown (user, 2026-12-15).
22. demo-driver-Q22: **What counts as demonstrated?** Only the CRs the owner was really shown; skipped or declined ones are offered once more at the batch's end, then only named at the close (user, 2026-12-15).
Spec critic: runs (a new role's contract, two other cards, the merge ask), on Fable 5.2.

## Second spec critic round (2026-12-16)
The critic returned 12 findings on the spec. User answers via the ask tool, 2026-12-16:
23. demo-driver-Q23: **`demo-explorer` models already in a `chantier.yaml`.** Ignored, with a warning that names `demo-driver` (user, recommended).
24. demo-driver-Q24: **When is the first real demo?** After this CR merges (user, recommended).
26b. demo-driver-Q27: **A demo outside the two offers.** The owner may ask for one at any time; the Chief of Staff starts it (user, recommended).
Taken on the user's "finalise les specs" (2026-12-16), the Chief of Staff's recommendations, which the user may flip:
25. demo-driver-Q25: **Restack.** Only after the owner accepts the demo, never before it is offered (Q16 stands).
26. demo-driver-Q26: **End-of-batch demo in a factory batch** (no natural end): offered when the owner says the batch is to close, and at the Chief of Staff's end-of-batch summary; never on a timer.
Findings to apply without a question: add `demo` to `SECTION_POINTERS`; one dated file per demo; the brief carries the kind, the CRs, the commit and the output folder; add `TaskStop` and `stop-own-background-task`; no key, secret, username or home path in `demo.md`; add `docs/demo/README.md`, `docs/protective-rules.md` C21 and `test_card_homes.py`; fold Q15 to Q22 into the decisions D16 to D23.

## Critic 2 round (2026-12-16, user via the ask tool, all recommended)
28. demo-driver-Q28: **Restack before a demo.** The merge ask is suspended and the owner is told; it comes back with the new top commit when the stack is green again, and the demo starts then. The spec names the order line to the Foreman and the line that comes back (`order` has no restack kind today: say how it is done, and what `topics/stack-asks.md:7` "no ask" must say after a restack).
29. demo-driver-Q29: **Declined CRs.** Offered once, at that batch's end, then only named, never offered again. A CR that joins a declined stack gets an offer for the new CRs only.
30. demo-driver-Q30: **Remote owner.** The offer always says the demo needs the owner at the machine where the project runs; if the owner says they are away, the demo waits for their word; the merge ask does not wait. The spec states it in a section (Evidence 8 tests it).
Critic findings without a question: (2) the `demo:` lines must survive any number of later notes (`status/markdown.py` keeps only `notes[-10:]`; `close_record` in `history.py`): say where the record lives and make Evidence 7 add more than ten notes after the demo line; (5) the demo file follows the CR when its folder moves during a demo (`2-actives/` to `3-done/` to `5-archives/`); add that case to the evidence; (6) name CR-650 and CR-640 as overlaps: the `demo:` line stays in `AGENTS.md`, the `brief` facts go in `CONSTITUTION.md` once CR-650 is in, else in `AGENTS.md`; (7) write the pointer `docs/demo/README.md` as code, not a Markdown link (`chantier rules` loads linked `.md` files), also in the documentation for users' projects; (8) both the Chief of Staff and the Demo driver record the server's process id at start and stop that id when the port still answers (eval run 8), add `chief-of-staff` to the row `stop-own-background-task`; (9) name in the Known gap that the guided visit rests on a background server outliving the Chief of Staff's turn (untested on every host), and have the Chief of Staff check that the address answers before each step and start the environment again if not.
