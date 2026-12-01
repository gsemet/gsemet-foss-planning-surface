# /chantier:configure: set up models and limits by questions in the chat

## The owner's words (2026-12-01), verbatim

« Aussi prépare une autre CR pour le prochain batch: /chantier:configure pour setup les modèles, taille de contexte etc, par questions réponses dans le chat. Le but est d’aider le user configurer ses modèles favoris dans son harnais (ex: dans T3 code on a accès à Claude codex,.. ). Chacun aura ses préférences mais tu peux donner des recommandations. Il faut au moins 1 ou 2 fallback en cas de problèmes de weekly limits etc par ex »

## What is asked

- A command, `/chantier:configure`, that sets chantier up by questions and answers in the chat: models, context size and the like.
- It helps the user configure their favourite models in their harness (for example T3 Code, which gives access to Claude, Codex and others).
- Each user has their preferences; chantier may give recommendations.
- At least one or two fallback models for problems such as a weekly limit being reached.

## To settle in the grill

- The fallbacks conflict with today's rule "No fallback: no look-alike model, tool or agent and no workaround in the skill or the CLI" (`AGENTS.md`) and floor 3 (`references/floor.md`). The grill settles how that rule changes: for example an ordered list the user wrote themselves, who switches, when, and whether the user is asked first.
- Context size overlaps `2-backlog/P1/context-limits-of-the-drivers-configurab` (grilled; its answer 10 changed what is asked) and `1-inbox/drivers-compact-not-hand-back`: merged here or kept apart.
- Where the preferences are kept (per project, or the user's own for every project).
