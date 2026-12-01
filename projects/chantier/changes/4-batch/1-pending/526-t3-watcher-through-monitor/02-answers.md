# Answers

Short name: `t3-watcher`

Destination: running batch batch-32.

Spec critic: yes (a host behaviour: how a steering session is woken on T3 Code, and what it does by its cards).

## 1. 2026-12-01, which items (the owner said « Met les 2 dans ce batch »)

Asked: which two. This change request alone, with its two points (the watcher through `Monitor`; a scheduled task like `/loop`), or this one and `watcher-ends-after-2-h-with-no-event-don`.

Answer: « Mes 2 points T3 » — this change request, with its two points. The other item is not part of it.

## 2. 2026-12-01, which batch

Asked: `batch-32`, still running (its closing waits for this change request to be merged), or the next batch. Both need a grill and a specification first.

Answer: « batch-32, en cours ».

## Grill

3. t3-watcher-Q1: **Expiry.** `Monitor` expires after at most 30 minutes. A, « Réarmer toujours »: the session arms it again at each expiry while the batch runs or waits for the owner's merges; a quiet period costs one wake every 30 minutes.
4. t3-watcher-Q2: **Sessions.** A, « Toutes »: every session that runs a watcher (Chief of Staff, Foreman, direct mode) has the scheduled task that checks it.
5. t3-watcher-Q3: **Removal.** A, « À la fermeture »: the scheduled task stays during the pause in which merges are awaited and is deleted when the batch closes.
6. t3-watcher-Q4: not answered. The owner asked: « Je ne comprend pas. On parle bien du tool exposé par T3, il est bien accessible à tous les modèles qui sont dessous, non ? »
7. t3-watcher-Q4: asked again after the correction (`Monitor` comes from Claude Code, not from T3 Code). Not answered. The owner asked for a trial: « Et un modèle antigravity dans t3 il a accès à ce tool ? Lance un sous agent ou un autre thread pour tester » (result: `intake/trial-result.md`: no `Monitor` there; woken at a background command's end).
8. t3-watcher-Q4: **Agents without `Monitor`.** A, with a condition, verbatim: « A, mais attention de bien gerrer de manière efficace: tu as parfois un harnais (Claude code direct, antigravity, copilot), où les tools changent pas, mais tu as aussi des cas comme t3 ou il y a différents tools exposés au modèle et donc dans le même t3, tu as certains cas avec les tools équivalent et d’autre pas. Il faut que tu permettent à de futur testeurs de facilement rajouter le fix dans leur cas à eux et sans devoir faire de gros refactor ». (A: the scheduled task for every agent on T3 Code; agents without `Monitor` keep the background command that ends at each event; `Monitor` where the agent has it.)
9. t3-watcher-Q5: "grilled enough?" asked after the restatement. No option chosen; the owner added a point, verbatim: « Profites en pour dire dans le readme que Chantier est mieux adapté à Claude code grâce notamment à ce tool Monitor qui évite au moins un appel de tool à chaque événement »
10. t3-watcher-Q6: **Grilled enough?** A, « Oui, batch-32 ». Specify, for the running batch `batch-32`. The restatement the answer was given on:
    1. On T3 Code, an agent that has `Monitor` runs the watcher through it: it keeps running after each event.
    2. It arms it again at each expiry (30 minutes) while the batch runs or waits for the owner's merges.
    3. An agent without `Monitor` keeps the background command that ends at each event.
    4. Every session that runs a watcher sets a scheduled task that checks it and starts it again; the task goes away when the batch closes.
    5. The way is chosen by the tools the session really has, not by the provider's or the host's name. Each way has its own small entry (the tool it needs, what to do, tried or not); a tester adds theirs by a pull request, with no refactor and no local setting.
    6. An agent never tried follows point 3, marked untested.
    7. Other harnesses do not change; `watcher-ends-after-2-h-with-no-event-don` stays apart; `Monitor` on T3 Code is called proved only after a real trial.
    8. The README says Chantier is better suited to Claude Code, notably thanks to `Monitor`, which avoids at least one tool call at each event; it says too that `Monitor` costs one re-arm every 30 minutes when nothing happens (the owner was told, and offered the sentence alone instead; they chose A).

## After the spec critic (6 findings, 5 fixed without the owner)

11. t3-watcher-Q7: **Interval.** How often the scheduled task checks the watcher. B, « 30 min ».
12. t3-watcher-Q8: **The Foreman's second task.** A, « Une seule »: while its heartbeat is armed, the heartbeat's wake also restarts the watcher; the watcher's own task serves a pause only, never both at once.
13. t3-watcher-Q9: **No batch running or paused.** A, « Rien »: no scheduled task and no re-arm; the watcher stops at `Monitor`'s expiry and starts again at the owner's next message (what the owner does on the board meanwhile reaches the session only then: told with the question).
14. t3-watcher-Q10: **Claude Code's row** says `Monitor` runs "with no timeout", while the tool caps at 30 minutes (default 5), as seen on T3 Code, not seen on Claude Code outside it. B, « Corriger ici »: this change request corrects that row too. It narrows answer 10, point 7 ("other harnesses do not change"), for this correction only.
15. t3-watcher-Q15: **Claude Code at `Monitor`'s expiry.** A, « Relancer si batch »: the session arms it again only while a batch runs or is paused, the rule of T3 Code.
16. t3-watcher-Q16: **T3 Code, an agent without `Monitor`, no batch, the watcher's 2-hour end.** A, « Non »: it is not started again; it starts at the owner's next message, as with `Monitor`.

## Approval (the specification after the critic's second pass)

17. t3-watcher-Q17: **Approval.** A, « Oui, batch-32 »: the specification is approved; the change request joins the running batch `batch-32`, above `CR-525`.
18. t3-watcher-Q18: **The local long gate on Windows.** Asked: with it (it would cover `CR-525` too, whose run was put off), or without, put off to the follow-up change request as for `CR-525`. B, « Sans ».
