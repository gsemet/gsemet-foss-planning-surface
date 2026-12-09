# Answers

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
