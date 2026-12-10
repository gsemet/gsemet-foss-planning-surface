# Leave the eval dry run to the Driver's pre-push run and to CI

Entry 1 of the program of CR-580's study, experiments/04-program.md (read it with experiments/02-gates.md), validated by the user on 2026-12-08 for batch-34. The Coder, Inspector and Verifier no longer run the eval dry run; it still runs before the push and in CI.