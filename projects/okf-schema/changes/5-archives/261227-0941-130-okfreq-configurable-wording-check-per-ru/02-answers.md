# Answers

Short name: `wording-checks`

User's go (2026-12-26), verbatim: "Ok on lance ces 9 points".
Common to the nine CRs launched together: the text and code baseline is `origin/main` 5bfe42a (0.21.0); the Studio restructure that inspired several requests is already done with its own script, so nothing here migrates Studio. The release is out of scope.

wording-checks-Q1. In what state are the wording rules when delivered? Each rule can then be off, a warning or an error.
User: "Eteints, sauf nouveaux projets (Recommande)": nothing changes for an existing project; a project newly created by `okfreq init` gets them as warnings in its `config.yml`.

Decided by the Chief of Staff:
- Rules: those of the request, each with its own level (`off`, `warning`, `error`) and its own values (word limit, title length, subject names, actors, sections per tier).
- A rule that needs a project's own list (subject names, actors) stays off until the list is given, in new projects too.
- `okfreq init --force` on an existing project does not add them.
- okf-schema's own bundle: turn on as warnings the rules it meets; do not rewrite its requirements in this CR.
- One new warning code for the family, the rule named in the message; W006 is taken by `gardening-audit`.
- `--prose` and W001/W002 keep working.
- Lands after `guideline-form`, whose text the rules mirror.

Destination: running batch batch-03.
Follow the wording rules of `guideline-form`: `../requirements-guideline-form-of-a-require/03-change-spec.md`. A finding whose text starts with `W` is a warning for okfreq: at level `error` the message carries no W code, as in `gardening-audit` (`../okfreq-gardening-skill-audit-checks/03-change-spec.md`).

Specification's questions, settled by the Chief of Staff as recommended, shown to the user with the approval: Q1 60 words and 70 characters; Q2 the StRS title; Q3 no exemption per requirement in this CR. The other choices are accepted. Lands after CR-126 (`guideline-form`) and CR-127 (`gardening-audit`).
Spec critic: none (off for existing projects, warnings only in new ones).

Specification approved by the user (2026-12-26): "Les quatre". The user merges the PRs.
