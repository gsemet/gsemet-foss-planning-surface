# Surface init: create the repository, migrate from .agents/changes

# Surface init: create the repository, and migrate a project from .agents/changes/

Two parts cut from CR-679 (initialise a new project on a planning surface) by the owner on 2026-12-24, to be a CR of their own. User words (French): "met ca dans une CR directement dans le batch en cours, que le CoS va griller tout de suite".

1. `init --create-repo`: for a project with no repository at all, create it on the forge (`gh repo create`, private by default, public only on the user's word) and clone it, on the user's yes. The owner's first answers (Q5, Q9, Q10 of CR-679's grill) wanted the CLI to run `gh repo create` and `git clone` itself, as a named exception in `CONSTITUTION.md`; the clone was later given to the agent (CR-679's Q14), so whether `--create-repo` creates only, or creates and prints the clone command, is to be grilled again.
2. Migration of a project already tracked in `.agents/changes/` to the surface's `projects/<name>/changes/`: the CRs are moved (not copied); a running batch blocks it (CR-679's Q7).

Both build on CR-679 (`679-initialise-a-new-project-on-a-planning-s`, its `03-change-spec.md` and `02-answers.md`), so it goes above it. Not grilled again yet; destination: the running batch batch-37, to be grilled by the Chief of Staff now.
