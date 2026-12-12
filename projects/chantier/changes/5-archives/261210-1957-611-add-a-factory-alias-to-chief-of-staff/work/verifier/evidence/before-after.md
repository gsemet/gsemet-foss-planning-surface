# CR-611 before and after

Before: base `ad127fd` (origin/main), detached worktree `<base>`, removed after use.
After: pushed head `0a5c390`, worktree `<wt>`.
No screenshot: instructions, docs and tests only; no page, diagram or coloured output changes. The
`argument-hint` completion is a host display, not tried (UNVERIFIED in Known gaps).

| Reproduce | Before (`ad127fd`) | After (`0a5c390`) |
|---|---|---|
| `uv run --no-sync --project <tree> chantier help factory` | `error: no topic factory; nothing printed; help lists them all`, exit 2 | topic and `references/topics/factory.md` printed whole, exit 0 |
| `grep -c argument-hint <tree>/skills/chief-of-staff/SKILL.md` | `0` | the frontmatter line `argument-hint: "[foreman\|direct\|factory] [parallel\|series\|stack\|continuous-stack\|final-stack]"` |
| the head's test files run against the tree | 3 failed, 91 passed | all passed |
