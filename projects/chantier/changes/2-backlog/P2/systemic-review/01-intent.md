# Intent

Filed from the batch-35 cost study, which found levers worth 35 to 45 % of a batch's spend that the
per-batch retro never proposed. The retro is incident-driven, judges each point locally and proposes
no removal; the sum of its micro-fixes can be worse than doing nothing. The user first asked for a
"systemic review" mode. After the grill (Q1 to Q23) the shipped scope is smaller: two new roles and a
duty in the retro. The systemic review itself is not shipped.

## What this CR delivers

- **An `explorer` role.** Read-only, on a very small model (Haiku, GPT-5.6 Luna), to read
  transcripts, records and code in bulk without paying for a large model. Shared: a Driver, the
  Chief of Staff and a Griller may use it. No role uses Haiku today; the `investigator` and the
  `demo-explorer` use Luna on Copilot only.
- **An `advisor` role.** Read-only, with a list of strong models (Fable, Astra, Neon, Opus). The
  Chief of Staff or a Griller may consult it on a hard question. Today those models serve only the
  critics and the study reviewer, each with a fixed contract; no role advises in general.
- **A retro duty to keep the loaded text lean.** The retro maintains the project's `AGENTS.md`, its
  guidelines and its custom cards: keep them short, move rules into topic guidelines. The retro
  critic weighs each constraint a point adds against the context it loads into every session, and
  drops a point that overloads the context for too little.
- Both roles on the three hosts (Claude Code, T3 Code, Copilot) from the first version, like the
  other roles.

## What it does not deliver

- The systemic review (a special skill of chantier's own project, not part of the plugin; it is
  written apart, with the answers Q3, Q7, Q10, Q12, Q15, Q16, Q22).
- The three-axis profile (precision, time, cost): dropped (Q23). No `chantier.yaml` key.
- A drift line in the retro (Q5), a write into a target project's `chantier.yaml` (Q11), a ticket
  drafted for chantier (Q9).

## Priority

P2, for later (the user's word, 2026-12-15). Not for batch-36.
