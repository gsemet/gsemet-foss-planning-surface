# Answers

Grill of 2026-12-16 (in French, recorded in English). Theme: initialising a new project on a planning surface.

## Findings read before asking

- `chantier init --project <surface>/projects/<name>` refuses when the project folder does not exist ("no project folder … in a planning surface"); it only creates the eight stage folders (and the `.gitignore`). `project.md`, `checkout.yml`, the clone of the code repository and the project's `- planning:` line in its `AGENTS.md` are written by hand.
- A surface's project is recognised by `projects/<name>/checkout.yml` or `projects/<name>/changes/`; `mcp-router` in the user's surface has only `changes/1-inbox` (half initialised); `agentic-planning-surface` has `project.md` but no `checkout.yml`.
- The surface's README project table is by hand; there is no `chantier.yaml` written at init.

## Q1. Entry point

A CLI command (`chantier init --project <surface>/projects/<name> --remote <url>`) that creates the mechanical parts; the Chief of Staff asks the tour's questions after it.

## Q2. Starting cases (all four)

1. Code repository already on GitHub/GitLab.
2. Local repository with no remote.
3. A pure idea, nothing exists yet (planning before code, like `mcp-router`).
4. A project already tracked in `.agents/changes/` (migrate it to the surface).

## Q3. What the init creates or proposes (all four)

- `project.md` and `checkout.yml`, generated from the remote (name, default branch, `Archive in the PR` line).
- A project `chantier.yaml`.
- The clone of the code repository at `checkout.yml`'s path, on the user's yes.
- The `- planning:` line of the project's `AGENTS.md` and the row of the surface README's project table (text proposed, never written without a yes).

## Q4. After the creation

A check that says what is left to do: clone missing, remote unreachable, no long gate, planning sync, `gh` not logged in.

## Q5. Pure idea, no repository, no remote

The init also creates the repository: it proposes `gh repo create` (private or public, the user's choice), then clones it, on the user's yes (one forge action).

## Q6. Re-running on a half-initialised or complete project

Completes what is missing without overwriting: creates the missing, leaves every existing file as it is, lists `created` / `exists` / `differs` (for instance a `checkout.yml` that does not match the given remote).

## Q7. Migration of a project tracked in `.agents/changes/`

Moves: the CRs leave `.agents/changes/` for the surface's `projects/<name>/changes/`. A running batch blocks the migration.

## Q8. Writing in the surface while the Board (planning sync) is not running

Writes locally, unpublished, says so, and the final check reminds it; published at the next Board (as an isolated Griller does).

## Q9. Who creates the repository and the clone

The CLI, as a named exception: `init --create-repo` runs `gh repo create` and `git clone` itself, on the user's yes (the flag is the yes). The exception is written in `CONSTITUTION.md` (a new forge write and a new git write of the CLI, like `issues on --create-label`) and in the "no setup" bullet of `AGENTS.md` for the network use.

## Q10. Default visibility of a created repository

Private; made public only on the user's word.

## Q11. Destination (asked at the first restatement)

Destination: the running batch (batch-36).

The user answered "reformule" to "grilled enough?": the restatement was not accepted as is; to be restated again before the spec starts.

## Added from the mechanics review (2026-12-23, another Griller session)

The user, asked which proposals of a review of chantier's mechanics to file and grill, kept "C1 projet neuf en une commande": `init` reads the project (justfile, `package.json`, Makefile), proposes the fast gate and the long gate, and writes on the user's yes; to grill together with `2-backlog/P2/surface-getting-started`. Seen in the review: none of the surface's five other projects declares a long gate in its `chantier.yaml` (each holds `hosts:` only). Not grilled; a point to raise at this item's next restatement, which is still owed (Q11).

- init-surface-plan: **All in the running batch, grilled against a Fable advisor.** 2026-12-24, the user, after the plan of the mechanics review (nine steps, this item among them): "je pense qu'on peut faire tous ces éléments là dans le batch actuel donc grille-moi tout ça tu vas griller principalement contre un advisor fable et tu me présentes tous les impacts en termes architecturaux et utilisateurs et j'approuve ou pas le plan". The Griller had said that the steps touching cards belong to the next batch, since batch-37 has CRs that edit cards; the user chose the running batch. The grill questions go to a Fable 5.2 advisor first; the user approves or not the whole plan with its impacts.

Destination: the running batch (batch-37).

- init-surface-advisor: **Advisor (Fable 5.2, read-only, 2026-12-24), consulted in place of the user; nothing here is the user's answer.** Correction of the review's premise: the long gates are declared in the code repositories (okf-schema, PrintFamilyPhoto, chantier), where the surface file's commands are ignored by design; only markdown-okf-schema-studio has none, after 15 batches, and nothing says so. Gate detection already exists as agent behaviour (init.md §2, topics/init-checks.md); moving it into the CLI is speculation. Smallest version, one CR: init --project creates the project folder with checkout.yml and a project.md skeleton, never overwrites (created/exists/differs), and ends with left: lines naming what is missing (among them: no long gate command). Cut: --create-repo (Q5, Q9, Q10), the migration (Q7), surface-getting-started (another module; its spec is owed). What the refused restatement probably missed: no cut was made (Q2, Q3 "all four"); who holds the yes is contradictory (Q1, Q3, Q9); Q4, the "what is left" check, is the real product. Must sit above CR-659 (reuses its reader) and CR-661; medium, 12 to 15 files; recommended for the next batch, after a new restatement.

- plan-answer (2026-12-24): **The user's answer to the plan after the advisors.** Shown: five items in batch-37 (B2 study of calls, A2 launcher, B3 Foreman prompt, A3 text-read target, A4 study of help topics), three in the next batch (A1, B1, C1 in reduced form), against the advisors' advice not to add A1, B1 and C1 to this batch. The user, verbatim: "Tu fais les études tout de suite en parallèle dans des des sous-agents opus cinq point six xhigh. Et je veux tout dans ce bat, je veux pas d'études qui sera dupliqué sur le qui dé qui débouchera sur une sur un un batch suivant d'ailleurs je veux qu'on retravaille cette notion de R d'études, une serre d'études en fait, c'est quelque chose qui se passe dans un dans une session dédiée un peu comme un griller, donc c'est quelque chose qui est exploratoire où l'utilisateur peut intervenir, donc c'est une sorte de super griller, une session exploratoire, c'est pas une session qui part dans un dans une dans une C R et qui détermine qui qui tombe sur quelque chose de pas de de qui débouche pas sur une P R, donc il peut y avoir des serres qui débouchent pas sur une P R, mais ça doit être extrêmement rare et souvent c'est juste que la C R, elle a été retravaillée et découpée en plusieurs d'accord donc ou ça peut être par exemple une serre de cybersécurité avec debug et puis on décide de la couper en en trois ce genre de chose, mais quand il y a des études telles que l'on veut le faire mainten maintenant, tu dois le faire dans des work tree dans un dans une session dédiée présentée. L'utilisateur le résultat de l'étude et c'est à la fin de cette étude si on décide, si on crée une C R ou si on crée rien du tout." The Griller's reading: every item of the review goes in batch-37; the two studies (calls and Driver start; help topics by real use) run now, in this Griller session, by Opus 5.6 subagents at xhigh effort, in worktrees, and are no CR of the batch: their result is shown to the user, who then decides whether a CR is made or nothing.

Destination: the running batch (batch-37).

- eleven-answer (2026-12-24): **After the two studies, the user chose the CRs for batch-37.** Asked which of eleven proposed CRs go in batch-37 (1 workers wait in slices, 2 native spec-writer on T3 Code, 3 shorter AGENTS.md, 4 summary commands and help, 5 ci page and PR template, 6 a worker's start, 7 launcher, 8 Foreman prompt, 9 scorecard targets, 10 lighter Driver card in reduced form, 11 init), the user answered "(Recommandé) Les onze". Asked how to end the grill: "(Recommandé) Recommandations des advisors" (the Griller applies the advisors' recommended answers, shows a restatement per CR and asks only what is truly the user's choice). Note: the message holding the table of the eleven (gain, architecture, impact) was refused by the host for its length, so the user answered on the questions' own text; the detail is shown again in each CR's restatement.

Destination: the running batch (batch-37).

## Q12. Grilled enough, destination confirmed (2026-12-24)

The user: "c'est bon, tu peux l'envoyer dans ce batch". Grilled enough. batch-36 is closed; the running batch is batch-37.

Destination: running batch batch-37.

- init-surface-open: **Choices still the owner's.** The advisor's reduced scope reverses answers the owner gave: no `--create-repo` (Q5, Q9, Q10), no migration from `.agents/changes/` (Q7), and `surface-getting-started` kept apart. It keeps: `init --project` creates the project folder with `checkout.yml` and a `project.md` skeleton, never overwrites (Q6), and ends with `left:` lines (Q4), one of them a missing long gate command; gate detection stays the agent's (`init-checks`). The owner has not confirmed these cuts, and the restatement refused at Q11 is still owed. Above CR-659 and CR-661.

- handover (2026-12-24): **The Chief of Staff takes this CR and specifies it.** The owner, asked in the Chief of Staff's thread who plans the eleven CRs kept for batch-37, answered "Je les prends (Recommended)" (the Chief of Staff takes them). The Chief of Staff relayed it to the Griller through the Griller's pending question: stop the per-CR restatements, start no spec-writer, ask nothing more. The Griller read the owner's answer in that thread before complying. No restatement was accepted by the owner for this CR; the detail answers are the advisors' and the studies' recommendations, on the owner's word "Recommandations des advisors".

Destination: the running batch (batch-37).

## Q13. Reduced scope accepted (2026-12-24, the owner, asked by the Griller)

The two cuts are accepted: no `--create-repo` (creating the repository becomes its own CR if still wanted) and no migration from `.agents/changes/` (its own CR if still wanted). This overrides Q5 and Q7 for this CR and removes the need for Q9's named exception and Q10.

## Q14. The agent clones

`init` prints the exact `git clone` command; the agent runs it on the user's yes. The CLI does not clone (no new git exception in `CONSTITUTION.md`). This overrides Q9.

Destination: running batch batch-37.

## Q15. Gates (spec critic point 1)

The tour proposes the gates (`init.md` section 2, `help init-checks`); `init` only prints `left: no long gate command`. The mechanics review's C1 is not part of `init`.

## Q16. A placeholder in `project.md` filled later (point 3)

A later `init` leaves the file and prints `differs` with the exact lines to put, which the agent writes on the user's yes.

## Q17. The surface README row (point 4)

The agent writes the line on the user's yes and the user commits it; the planning sync pushes that commit. No named exception for the Chief of Staff.

## Q18. A git root with no `projects/` folder (point 6)

`init` creates `projects/`, prints the git root it took as the surface, and refuses when that root holds `.agents/changes/`.

## Q19. A local repository with no remote (point 2)

`init` does not learn where it is: when nothing sits at `checkout.yml`'s path, a `left:` line says to edit `repo:` and `worktrees:` there.

Destination: running batch batch-37.
