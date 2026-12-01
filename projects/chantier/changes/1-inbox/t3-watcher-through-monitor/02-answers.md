# Answers

Short name: `t3-watcher`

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
7. t3-watcher-Q4: asked again after the correction (`Monitor` comes from Claude Code, not from T3 Code). Not answered. The owner asked for a trial: « Et un modèle antigravity dans t3 il a accès à ce tool ? Lance un sous agent ou un autre thread pour tester »
