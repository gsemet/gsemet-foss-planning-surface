# CR-613 before and after

Before: 079d1a3ca16e07c5390543a1e5fc58befeac296b (merge base with origin/main).
After: 6ccad22a5bd3da9d1fda97762f2937c92dca3453 (PR 637 head).

All captures are the real CLI on a made-up external planning surface with a `gh` stand-in
(`../w.py`, steps in `../steps/`). No real repository, surface or issue. Paths read `C:/demo`.

| Pair | Before | After | File |
| --- | --- | --- | --- |
| `issues on`, repository with `chantier`, `P1`, `P3` | no `P` label check; "3 of 3" commands to allow; no word about an issue Griller | "labels missing: P2, P4; on the user's yes: chantier issues on --create-label"; "6 of 6"; "on Claude Code chantier only acknowledges (no issue Griller here)" | a-issues-on.txt, first block |
| `issues assign 42 <cr>` | "argument action: invalid choice: 'assign' (choose from 'on', 'off')", exit 2 | "issues: #42 assigned to 1-inbox/issue-42-title" and its `next:` line | b-claims.txt |
| `brief issue-griller <cr>`, `host start-issue-griller` | "error: brief: unknown role 'issue-griller'"; "unknown capability `start-issue-griller`" | the brief with card, floor, facts and start block; the host row | g-brief.txt (last block), h-hosts.txt |

No before pair (new behaviour only, the base has no such command): `claim`, `release`, `budget`,
`sync`, the reminder line, the Griller's watcher, the comment routing.

Reproduce, from `work/verifier/`:

    git -C <checkout> worktree add --detach <cr-folder>/work/scratch/v/b 079d1a3ca16e07c5390543a1e5fc58befeac296b
    python w.py setup
    python w.py run steps/a-issues-on.json    (then b-claims.json, g.json, h.json)

A step with `"build": "base"` runs the base build; a step with `"at"` always runs the head, so the
two are never combined. `w.py setup` rebuilds the made-up world before each group.
