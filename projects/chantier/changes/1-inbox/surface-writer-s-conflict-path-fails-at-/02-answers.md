# Answers

The owner said « Oui » (2026-12-03) to adding this CR to batch-33. Standing: « Stop les questions »; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: this intermittent failure only.
- Q2 Study first, on this machine's git 2.56, in throwaway repositories and a throwaway planning surface only (never the user's): reproduce it, capture git's own error text, and say whether the real writer is affected or only the scenario. Every claim comes from a command that was run.
- Q3 Fix it where the cause is: the writer if it is a product defect, the scenario if only the test is wrong. Never a forced push, never `--no-verify`, never a lost commit or change of the user's, no fallback. A git command the writer does not run today is named in `AGENTS.md`'s list of its commands.
- Q4 If it cannot be reproduced, the specification says so with the runs made, and proposes only to keep git's error text when it happens, so that the next one can be diagnosed.
- Q5 Evidence: repeated runs of the case on Windows with git 2.56, the count of failures before and after.

Destination: running batch batch-33.
Spec critic: yes (the writer publishes every project's planning folder).

Grilled enough: yes.
- Q6 (taken for the owner) No second listing just before the merge: the new guard already ends such a late edit as `unmerged`, with nothing lost and nothing published.
- Q7 (taken for the owner) Checking or repairing published files stays out of this CR. The Chief of Staff ran the read-only check on the real surface on 2026-12-03: no commit of its 5085 (all refs) adds or removes a line starting with `<<<<<<< ` or `>>>>>>> `, no file is unmerged, and the stash list is empty. Nothing to repair.
- Q8 (taken for the owner, critic 1) For a resolved file the writer does not publish (outside its paths), the way out is `git add` then `git restore --staged`, so the resolved edit stays in the working tree for its owner and the writer does not turn `blocked (staged)`. A file in the writer's paths keeps "resolve, then `git add`".
- Q9 (taken for the owner, critic 2) The cycle that makes the stash conflict stays `blocked (git-error)`; the way out shown for it also says to resolve any unmerged file and `git add` it (or Q8's two commands), so the episode's one journal line leads out.

## Spec critic fixes (all accepted, 2026-12-03)

1. See Q8; the test resolves such a file by hand too.
2. See Q9.
3. In the rebase-conflict path the rebase is still aborted when the read of unmerged paths fails.
