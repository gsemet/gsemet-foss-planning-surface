Short name: issue-griller.

# Answers

This CR is part B of the split (Q34, Q42). The answers below are the whole feature's, copied from the part A folder; keep those that bear on this part. Later answers supersede earlier ones.

- Q1 (user, 2026-12-09): the trigger is a comment by the project's owner in a forge issue, e.g. "@chantier, grill this issue". It starts a Griller sub-session that studies the question and answers in the issue. A simple grill is enough: a pre-analysis waiting for a feasibility answer and maybe a P1/P2 classification or a rejection.
- Q2: for now only the project's owner can trigger it.
- Q3: the trigger runs on the server the watcher connects to: polling the forge API (about every 30 min), or better a webhook (it would have to cross the owner's WireGuard).
- Q4: the issue becomes an item (inbox/backlog) unless rejected; issue and CR stay in sync, the CR richer than the issue.
- Q5 (user, 2026-12-09): the reply in the issue carries a visible chantier signature (not in the owner's name).
- Q6: the owner asks for an analysis, an estimate, even options, and wants the answer as a comment. Less interactive than a board grill, but there can be several answers: the owner replies with "@chantier ..." to trigger it again, and the Griller is woken again by the watcher when an answer is given. The comment should tell the owner to reply with the "@" to re-trigger.
- Q7: it could go as far as planning, even specifying, then launching in the running batch if there is one.
- Q8 (user, 2026-12-09): a "@chantier" comment can analyse and specify; launching into the batch needs a second owner comment, which counts as the owner's yes ("analyser et spécifier, lancer sur ton oui").
- Q9: the issue first arrives in 1-inbox with the priority proposed by the pre-analysis written in the CR; the owner confirms the priority later.
- Q10 (user, 2026-12-09): one Griller session per issue that stays open (not one short session per comment).
- Q11: after an outage of the server or the watcher, every comment missed since the last one read is caught up and answered in order.
- Q12 (user, 2026-12-09): the session closes after a period without comment (the length is still to fix); a new "@chantier" reopens it with the issue's thread.
- Q13: one Griller = one issue (a session per issue; no cap number was named: the number of issues open at once is the number of Grillers).
- Q14 (user, 2026-12-09): the session closes after 24 hours without a comment; a new "@chantier" reopens it with the issue's thread.
- Q15: a rejection is the owner's word: "@chantier no, we drop it" in a comment; the owner then probably closes the ticket himself, and the CR is abandoned (on the owner's word, never by the pre-analysis alone). The pre-analysis may propose a rejection with its reason; nothing is abandoned until the owner says so.
- Q16 (user, 2026-12-09): sync toward the issue = a priority label P1..P4 that follows the CR, plus one comment with the CR's state (inbox, backlog, batch, delivered) and a link.
- Q17: the CR is the reference; the issue is a summary and a discussion thread. A change made in the issue is taken into the CR by the Griller at the next comment.
- Q18 (user, 2026-12-09): the owner is recognised by his forge login named in the project's configuration (e.g. `issues.owner`); only that login's comments trigger.
- Q19: a cost limit per issue, announced before it is passed: the Griller says so in the issue and waits for the owner's yes to go on (the amount is still to fix; 5 $ was the example).
- Q20 (user, 2026-12-09): polling interval 30 min by default, adjustable in the configuration.
- Q21: polling first or both together is open: the user asked first how a GitHub webhook could reach the server through his WireGuard.
- Q21 (answered, user, 2026-12-09): polling first in this CR; the webhook is a separate P1 item (receive-forge-webhooks-across-the-owner-), wanted for every forge use.
- Q19 (amount, user, 2026-12-09): 5 $ per issue. Q22: before the specification, the user wants a full restatement to confirm.
- Q23 (user, 2026-12-09): the restatement was shown; 'not yet' ready for the specification (the grill resumes later).
- Q24 (user's correction, 2026-12-09; supersedes whatever above gives the session's start, the notifications' routing and the specification to another actor): the Chief of Staff turns the listening on issues on or off. The Chief of Staff receives the first "@chantier" notification of an issue, creates the Griller and delegates that issue's notifications to it. The Chief of Staff stays subscribed to every "@" in the issues except those of an issue that has a live Griller.
- Q25: the Griller reports back to the Chief of Staff, e.g. "the user accepts and wants the implementation started". The Chief of Staff checks again that it is a legal use case, verifying that the comment's author has the right permissions, and if so specifies it and launches it in the batch, or does another legal action.
- Q26 (user, 2026-12-09): confirmed: yes, the Chief of Staff starts a new Griller when the issue's Griller session has expired (its cache is cold anyway). The restatement as corrected (Q24, Q25) is right: specify now.
- Q27: the specification includes the dedicated documentation (a Markdown page on configuring a project), and the chantier skill gets a reference file explaining how to configure a project and how to turn the listening on; the listening costs GitHub API calls (rate limit), so it is not harmless.
- Q28: the design is to be as optimal as possible, with the Fable review of it.
- Q29: the server receives the events, as it does today for the CRs (the user's understanding, to confirm against the code).
- Q30 (user, 2026-12-09): the state comment links to the PR only, once it exists (no link to the planning surface).
- Q31: the Griller warns at 80 % of the per-issue budget.
- Q32: the issue Griller uses the board Griller's model list (Opus first).
- Q33 (2026-12-09, checked): `@chantier` is an existing GitHub user account (created 2017), so it cannot be the trigger word. The user asked: could a label turn it on, e.g. adding `~chantier-watcher`, then writing "~chantier-watcher do XXX" in a comment? (open)
- Q34 (user, 2026-12-09): three CRs: A listening and the Chief of Staff's answers with the docs page; B the issue Griller and its budget; C the label and state comment sync.
- Q35: turning the listening on is the owner's yes for the Griller's answers and the state comment; the reporter's ticket summary keeps its own yes.
- Q36: while the listening is on, the watchers are re-armed continuously (the Chief of Staff's and each live issue Griller's), the cost said when it is turned on.
- Q37 (user, 2026-12-09): an owner's comment edited after posting does not trigger.
- Q38: the 5 $ per issue counts the issue Griller's sessions only; the limit notice says so.
- Q39: the allow rules for the issue Griller's `gh` commands are shown and added when the listening is turned on, on the user's yes.
- Q40: on the activation, the user asked whether GitHub has no completion of a label in a comment's body, as GitLab has with `~` (trigger word and label still open).
- Q41 (user, 2026-12-09): activation: the owner puts the label `chantier` on the issue, then his comments start with `/chantier` (no "@": `@chantier` is another person's account). Only labelled issues are read. This supersedes "@chantier" everywhere above.
- Q42 (the split, Q34): this CR is part A, listening and the Chief of Staff's answers, with the docs page. Part B (the issue Griller, its watcher and routing, claim, budget) and part C (the P1-P4 label, the state comment, the reminder lines, the PR link) are their own CRs, after A.

## issue-griller · Grilled enough (2026-12-10)

« Oui, batch-35 », after a restatement of parts B and C (one CR, part A is CR-601). The CR's title and summary still name part B only: the specification covers both.

Grilled enough: yes.
Spec critic: yes (a role's contract, host behaviour, what the user sees on the issue).
Destination: running batch batch-35.

## issue-griller-Q43 · A launch comment with no batch running

« 3-ready »: the CR waits for the next batch, and the issue says so.

## issue-griller-Q44 · Past the 5 $ limit

The user verbatim: « Il demande dans le chat de rajouter 5$ mais ne parle pas d'argent dans le commentaire sur issue. Il dit juste qu'il est bloqué ». So the ask to add 5 $ is made in the chat; the comment on the issue says only that the Griller is blocked, with no amount or money. This supersedes Q19 and Q38 on the notice in the issue. Each yes adds 5 $.

## issue-griller-Q45 · The 80 % warning

« Dans le chat »: the warning is told in the chat; nothing on the issue.

## Settled by the Chief of Staff (the user chose « Les importantes seules »)

- A session's spend that cannot be read: the Griller stops as at the limit until the owner's yes.
- A CR abandoned on the owner's word: the state comment says "dropped" and the P label is removed.

The critic's findings are in `work/critic-findings.md`: apply them as the lines above settle them, and every other one as its stated fix.

## issue-griller-Q46 · Hosts

« T3 Code seul »: on the other hosts the `start-issue-griller` row says it is not done here and the Chief of Staff keeps CR-601's acknowledgement.

## issue-griller-Q47 · The idle wakes

« Compter et le dire »: they count in the issue's budget; the docs and the activation line state the idle cost per 24 h (not the comment on the issue, which names no money: Q44).

## Settled by the recommended option

- Finding 4: one more read and allow rule, shown at `issues on`, to check "never edited" on the whole thread.
- Apply findings 3 and 5 to 10.

## issue-griller-Q48 · Which chat asks for the 5 $ more

The user verbatim: « Le griller et le cos. ». The ask is made in both chats: the issue Griller's session asks, and the Chief of Staff is told and asks too; a yes in either one counts, recorded once.

## Settled by the Chief of Staff

- A yes for an unread spend holds for that Griller session, as written.
