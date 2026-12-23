# Answers

Not grilled. The owner (2026-12-23) asked the Chief of Staff to take the defaults for every open point; the decisions below are the Chief of Staff's, not the owner's answers, and are reviewed at the PR.

- D1 (default): When the project's instructions declare a planning surface and $CHANTIER has no --project, `open` refuses to create the first batch in an empty in-project planning folder and prints the --project command to use; `preflight` and `brief` warn.
- D2 (default): The refusal keeps a way out: an existing in-project planning folder with history is used as today.

## Open questions of the specification (Chief of Staff, 2026-12-23; not the owner's answers)

Kept as written: "empty" is literal (a folder holding CRs is used as today, with the warnings); preflight and brief warn also when the in-project folder has history; the P2 CR cli-refuses-a-run-without-project-when-a stays as it is, the stricter reading is its subject.

The PR description lists these for the owner.
