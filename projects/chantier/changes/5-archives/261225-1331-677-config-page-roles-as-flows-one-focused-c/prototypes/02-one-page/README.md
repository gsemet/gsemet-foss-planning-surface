# Mock 02: the whole Configuration page, reorganised

Open `index.html`: the cards, the model menu, the order, the effort, the limits, Save and Cancel work in the page. Nothing is written to a file. Pictures: `page.png` (the whole page), `picker.png` (the model menu open; taken before the page became one and the cards showed the fallback).

What it proposes:

- One single page, no tab: the team, then the settings (limits, environments, timing). "Team" and "Settings" at the top only jump to their part.
- A card shows the role, the model, the effort and the first fallback.
- "Everywhere, replace <model> by <model>", for the host shown.
- One host at a time, chosen at the top right, in place of one table per host.
- The roles as flows of cards; the card in focus is edited under its flow. A role used in two flows says so.
- One menu per choice, by family: "Newest Opus, now 5.6". An exact version can still be pinned.
- The escalation list is "If the task is hard", in the same editor. The effort is one setting per role.
- One Save bar, shown only when something changed.

What is not real, or not checked:

- The roles' lists follow `chantier playbook` of 2026-12-24 for each host, every model shown as "newest"; the efforts are the ones it printed. "Newest" does not exist in the project's lists today, except Claude Code's own `opus`, `sonnet` and `fable`.
- The older versions offered under "Pin an exact version" are examples.
- The order of the Deliver flow is a proposal.
- The Environments section holds example rows. Its meaning belongs to the CR `run-drivers-on-other-t3-code-environment`; only its place is drawn here.
- The page's words are drafts; the real ones go through i18n, in English and French.
