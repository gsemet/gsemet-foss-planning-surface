# Conflicts: restack of CR-650 onto CR-646 f064ee8

- AGENTS.md, "The CLI's scope" bullet: HEAD side (lower CRs) kept the long scope text; CR-650's side is the short pointer to CONSTITUTION.md. Chose CR-650's short bullet.
- The only new text the lower CRs added there (CR-640: `brief` saves `inspector-diff-<n>.patch` and `pr-body.checked-<n>.md` in `work/scratch/`, runs no git write otherwise) was carried into CONSTITUTION.md's `brief` paragraph.

Fast gate: `just check-changed chantier/batch-36/cr-646-batch-kanban-a-soft-shadow-where-a-colum`: 640 passed, release-notes ok.
