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
