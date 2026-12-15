# Systemic review: guided session tuning the team to its own objective

# Systemic review: a dedicated, guided session that tunes the whole team toward the team's own objective

Filed 2026-12-13 from the batch-35 cost study. That study (Haiku explorers, one Fable advisor) found levers worth 35 to 45 % of a batch's spend (`verify-once`, `lighter-context`). The per-batch retro never proposed them. It is incident-driven: it has no baseline, the retro critic judges each point locally with no objective, nothing proposes a removal, and nothing is remembered across batches. The sum of its micro-fixes can be worse than doing nothing; it does not converge on a global optimum.

The user's request (in French, kept verbatim):

> les retro identifient des problemes, le critic filtre pour eviter de mettre trop de charge, mais par exemple aléger le AGENTS.md, deplacer dans des guidelines thematiques, etc, c'est quelque chose que les utilisateurs de chantier voudront a chaque retro. et dans chantier en lui meme il faudrait que cette retro action converge vers un cout maitrisé. [...] j'ai souvent l'impression que les retro proposent des micro optimisation et que la somme de ces micro optimisation est en fait pire que de n'avoir rien faire.

> systemic-review, dans une session dédiée. a acces a des advisors, explorer subagent,... on a bien un role pour des sous agent d'exploration en utilisant des tous petits modeles comme GPT 6 Luna ou Haiku ? il faudra qu'elle fonctionne comme un griller, donc avec intervention de l'humain, MAIS attention, il doit y avoir de la pedagogie dedans. les humains ne sont pas specialistes des AI, ils se concentrent sur leur features. et plusieurs equipe pourraient avoir des objectifs différents: 3 axes, precision, temps, couts. une equipe qui a token illimités preferera le temps , une autre tres contrainte preferera controler les couts, etc.

What it should be, as said so far:
- `/chantier:systemic-review`, a session of its own, run now and then (not every batch), beside the Chief of Staff.
- It measures across several batches (cost per CR, spend by role and token kind, loaded text such as AGENTS.md and the cards, rounds, wakes) against the team's objective. It proposes removals first, each one priced.
- It has advisors (a strong model) and explorer subagents on very small models (Haiku, GPT-5.6 Luna) to read transcripts and records cheaply.
- It works like a Griller: the human decides each lever. It teaches as it goes: plain words, what a cache write is and why it costs, what each lever trades away. The people it serves build features; they are not AI specialists.
- A per-team objective over three axes: precision (quality), time and cost. A team with unlimited tokens favours time; a constrained team favours cost. It is set in `chantier.yaml`, and the systemic review and its critic judge every lever against it.
- Possibly: one fixed drift line in each per-batch retro (cost per CR against its trend and the objective, and the size of the loaded text), which says when a systemic review is due.

Gap found while filing: chantier has no cheap explorer role. The `investigator` (read-only, maps a CR's code for a Driver) and the `demo-explorer` run on `gpt-5.6-luna` on Copilot. On the Claude host they run on `claude-sonnet-5-5`; on T3 Code they run on Sonnet first, then `gemini-4-hydrogen`, then `gpt-5.6-luna`. No role uses Haiku anywhere.
