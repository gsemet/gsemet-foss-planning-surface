# CR-615: before and after

Before: `2e70693` (base). After: `c981152` (pushed head). Text output only, so no screenshot.
Carried to before `4dbf79f`, after `14b78cd`: `git rev-parse <sha>^{tree}` gives the same tree for each pair.
Reproduce: `uv run --locked --project <checkout> chantier help <name>` in a checkout of each.

| what | before `2e70693` | after `c981152` |
|---|---|---|
| `help pr-template` | `error: no topic pr-template (did you mean pr-images?)`, exit 2 | the file whole, exit 0, 5,133 bytes printed |
| `help pr-audit` | `error: no topic pr-audit`, exit 2 | the file whole, exit 0, 1,247 bytes printed |
| `help --for inspector` | neither listed | `pr-audit` |
| `help --for cr-driver` | neither listed | `pr-template`, `pr-audit` |
| `references/pr-template.md` (LF bytes) | 5,996, holds "## The audit" | 5,005, no audit section |
| `references/pr-audit.md` | none | 1,155 |
