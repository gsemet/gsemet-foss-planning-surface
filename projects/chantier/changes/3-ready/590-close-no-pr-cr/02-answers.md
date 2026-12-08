Short name: `no-pr`

1. no-pr (the user's words, 2026-12-08, asked where to put CR-580, a validated study with no PR): « Ah il faut rajouter une capacité de pouvoir faire des CR sans PR. Par exemple une CR d’analyse ou une CR de QA, sa sortie c’est un ensemble de findings trouvé. Donc oui il faut cette possibilité de passer une CR depuis l’étude (grille) en archive avec justification et explication ».
2. no-pr-Q1: **Cases covered** (all three chosen, 2026-12-08): (a) in a batch, an analysis or QA CR ends done with its findings instead of a PR link, then is archived; (b) a CR whose grill is enough to answer goes straight to the archive with a justification, with no batch; (c) the findings of an analysis or QA CR become items of the inbox.
3. CR-580: **Meanwhile.** A: CR-580 waits in the batch, on hold, and is ended with this capability once merged (2026-12-08).
4. no-pr-Q2: **Destination.** A: the running batch batch-34 (2026-12-08).

Spec critic: yes, it changes the CR lifecycle and what the CLI refuses.

Destination: running batch batch-34.

5. no-pr-Q3: **How a CR may open no PR.** A (2026-12-08, "La spec le dit"): the specification says so and the Driver passes `--no-pr`; the CLI refuses a branch with commits of its own; the user's acceptance is the check.
6. no-pr-Q4: **Findings.** A: the Chief of Staff lists them and files the ones the user keeps.
7. no-pr-Q5: **Cleanup.** A, "Retirer si vide": a done CR's worktree and branch are removed with the merged CRs' at the batch's end, without `--force`; with a commit of their own they are kept and named in a `kept:` line.
8. no-pr-Q6: **`triage --done` on an item with a branch or a PR.** A: it refuses while the branch holds unmerged commits or a PR is recorded.
9. no-pr-Q7: **Diagrams.** A: this CR updates the lifecycle and folder diagrams of the docs, on top of CR-583 (diagrams-retro-loop).
10. no-pr-Q8: **CR-580 meanwhile.** A, "La garer": the Foreman parked it on 2026-12-08, waiting for the merge of this CR's PR; it is then taken back (on top of the stack) and ended with this capability. This replaces answer 3's "on hold, in the stack".

## Spec-critic fixes for the writer (apply each, or say why not)

1. "CR-580 once this is merged" and the grill's CR-580 decision: follow answer 10; a head that moves at the take-back needs a new `VERIFIED`.
2. Section D: each filed item names the CR number or slug and the file's path inside the CR folder, not "the archived file" (it does not exist until `close`).
3. Evidence: the accepted path (hand-back, accept, `3-done`, `close`, cleanup) goes to `just scenario`, with its line in the scenario README's coverage list; `tests/` keeps refusals and readers (`AGENTS.md`, Tests).
4. Say that a CR with no PR gets no archive copy in the code repository, whatever `Archive in the PR` says, and that `delivery.md` records it.
5. Out of scope: remove the claim that another CR of batch-34 redraws the new end (answer 9).

## User's correction after the spec (2026-12-08)

The user was told of the limit that follows from the answer "Il refuse" (an item with a recorded PR, even closed, can never use `triage --done`) and answered: "oui ca me gene. il faut guider l agent pas trop le contraindre" (it bothers me: guide the agent, do not constrain it too much). The specification must be revised; the exact form is being asked.

Answers (2026-12-08). They replace answer 8 ("Il refuse") and the refusal of a branch with own commits in answer 3's reading. Principle, in the user's words: "il faut guider l agent pas trop le contraindre".

- `triage <item> --done` with a recorded PR (open or closed) or a branch with unmerged commits: "Prévenir et archiver". The CLI names the PR or the branch, says what to check, archives and keeps the trace. The branch is not deleted.
- `handback <cr> ready ... --no-pr` on a branch with its own commits: "Prévenir aussi". The CLI lists the commits, the user sees them before accepting, and the branch is kept.

For the writer: remove both refusals and the out-of-scope line about removing a PR record. Check the rest of the specification for other refusals this capability adds with no way out, and name them as open questions rather than deciding.

## Answers to the writer's open questions (2026-12-08)

1. PR recorded on a batch CR ending with no PR (even closed): "Prévenir". The CLI names the PR, the user sees it before "done"; chantier never closes it.
2. Release CRs: the user: "une CR de release oui peut se traduire pas de PR, si par exemple il suffit de tagger pour declencher la release. la CR va juste suivre si la release se passe bien etc" (a release CR may have no PR, e.g. a tag alone triggers the release and the CR only follows that it goes well). So a release CR can end with no PR; its irreversible actions still wait for the user as today. The answer says nothing of release fix CRs: decide the simplest guiding form and say which you took.
3. No VERIFIED verdict (NOT VERIFIED, or cannot be verified): "Prévenir". The verdict is shown clearly before the user's "done"; the user decides.
4. Stack, a CR above carrying these commits: "Prévenir". The warning names the CR above; only the CRs below are excluded from the count of own commits.
