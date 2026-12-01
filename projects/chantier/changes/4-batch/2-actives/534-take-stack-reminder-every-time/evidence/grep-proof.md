# Grep proof, round 1 (worktree, uncommitted changes on top of 72e905f)

$ grep -rn "no stack made yet\|first \`take stack\`\|batch's first stack" skills scenario tests docs evals
```
skills/chantier/references/topics/mode-switch-p1.md:8:- To a stack: `help stack` before the first `take stack`. With two CRs or more handed back `ready` with a PR, the first `take stack` forms it (the same `status` line names it; the stack driver orders the CRs from the record's order, rebases and pushes each PR on the one below, puts each PR it moves to draft, `forge-stack create`, turns the mergeable part ready). A `working` CR's Driver gets `[foreman→driver <cr>] note rebase: stacked on <cr below>`; the CRs not started join on top as they get their PR.
docs/release-notes/2026-11-18-v0.12.0/release-notes.md:53:- **A stack that holds together.** A stack change is based on the nearest earlier change that has a PR, the final order is set once at the batch's end, and the stack rows show a change's hand-back state apart from its PR's draft flag. `status` prints a trigger line when a stack batch's first stack is due.
evals/results/claims-v0.12.0.md:26:| Print a trigger line when a stack batch's first stack is due | f36277c6 | none: no row for the stack trigger line | no campaign | scenario only | run_scenario.py, the status steps |
```

Left: mode-switch-p1.md (speaks of the first stack itself, which stays true) and the v0.12.0 release notes and claims (history).
