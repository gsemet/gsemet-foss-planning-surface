# Verifier: real `help` runs at c034d631b551bf403a11d47415406e31061f6fe0

`<worktree>` is the CR's checkout (a `.git` file), `<plugin copy>` a `git archive` of the head
with no `.git`, `<scratch>` throwaway folders under the CR folder. Script: `work/verifier/run_cells.py`.

## Served source

uv run --project <worktree>: exit 0: <worktree>\skills\chantier\scripts\cli\src\chantier\__init__.py
uvx --from <worktree>: exit 0: <worktree>\skills\chantier\scripts\cli\src\chantier\__init__.py
uvx --from <plugin copy>: exit 0: <home>\scoop\persist\uv\cache\archive-v0\I1FgxJKqPjDpCj0A\Lib\site-packages\chantier\__init__.py

## `help sync` by mode

| cell | plugin root | session's project | exit | stdout = expected from shipped files | sync-checkout.md | bytes (CRLF) | bytes (LF) |
|---|---|---|---|---|---|---|---|
| 1a | checkout | chantier (the live surface project) | 0 | yes | whole | 7259 | 7228 |
| 1b | checkout | chantier (worktree as cwd, launcher) | 0 | yes | whole | 7259 | 7228 |
| 1c | checkout | chantier (scratch repository, launcher) | 0 | yes | whole | 7259 | 7228 |
| 2a | checkout | another (launcher: uvx) | 0 | yes | one line | 3298 | 3284 |
| 2b | checkout | another (dev form) | 0 | yes | one line | 3298 | 3284 |
| 3 | plugin copy | chantier (launcher: uvx) | 0 | yes | one line | 3298 | 3284 |
| 3b | plugin copy | chantier (the live surface project) | 0 | yes | one line | 3298 | 3284 |
| 4 | plugin copy | another (launcher: uvx) | 0 | yes | one line | 3298 | 3284 |
| 5a | checkout | none found (launcher: uvx) | 0 | yes | one line | 3298 | 3284 |
| 5b | checkout | none found (dev form) | 0 | yes | one line | 3298 | 3284 |
| 5c | checkout | ambiguous surface (several projects, none named) | 0 | yes | one line | 3298 | 3284 |
| 5d | checkout | --project names no folder | 0 | yes | one line | 3298 | 3284 |
| 5e | checkout | CHANTIER_ROOT names no folder | 0 | yes | one line | 3298 | 3284 |
| 5f | plugin copy | none found (launcher: uvx) | 0 | yes | one line | 3298 | 3284 |

## Project lookups (GIT_TRACE)

help lease | other repository | exit 0 | git calls 0
help lease | ambiguous surface | exit 0 | git calls 0
help lease | --project the live surface project | exit 0 | git calls 0
help sync | other repository | exit 0 | git calls 1: git rev-parse --path-format=absolute --git-common-dir
help sync | ambiguous surface | exit 0 | git calls 1: git rev-parse --path-format=absolute --git-common-dir
help sync | --project the live surface project | exit 0 | git calls 2: git rev-parse --show-toplevel; git rev-parse --path-format=absolute --git-common-dir
help sync lease sync | other repository | exit 0 | git calls 1: git rev-parse --path-format=absolute --git-common-dir
help sync lease sync | ambiguous surface | exit 0 | git calls 1: git rev-parse --path-format=absolute --git-common-dir
help sync lease sync | --project the live surface project | exit 0 | git calls 2: git rev-parse --show-toplevel; git rev-parse --path-format=absolute --git-common-dir
help topics | other repository | exit 0 | git calls 0
help topics | ambiguous surface | exit 0 | git calls 0
help topics | --project the live surface project | exit 0 | git calls 0
help --for foreman | other repository | exit 0 | git calls 0
help --for foreman | ambiguous surface | exit 0 | git calls 0
help --for foreman | --project the live surface project | exit 0 | git calls 0
git status of the 'other' repository after all runs: ''

## Prepared topics.json

dev file missing {"dev": "gone.md"} | exit 2 | error: topics.json: topic sync: reading gone.md: no file gone.md
dev section empty {"dev": "v.md#Void"} | exit 2 | error: topics.json: topic sync: reading v.md#Void: an empty section
dev heading missing {"dev": "v.md#Nope"} | exit 2 | error: topics.json: topic sync: reading v.md#Nope: v.md: no level-2 heading `## Nope`
unknown key alone {"devel": "sync-checkout.md"} | exit 2 | error: topics.json: topic sync: a map reading is a host map with exactly ('claude', 'copilot', 't3code'), or a dev-only reading with exactly 'dev', not {'devel': 'sync-checkout.md'}
dev plus another key {"dev": "sync-checkout.md", "devel": "sync-checkout.md"} | exit 2 | error: topics.json: topic sync: a map reading is a host map with exactly ('claude', 'copilot', 't3code'), or a dev-only reading with exactly 'dev', not {'dev': 'sync-checkout.md', 'devel': 'sync-checkout.md'}
dev plus a host key {"dev": "sync-checkout.md", "claude": "sync-checkout.md"} | exit 2 | error: topics.json: topic sync: a map reading is a host map with exactly ('claude', 'copilot', 't3code'), or a dev-only reading with exactly 'dev', not {'dev': 'sync-checkout.md', 'claude': 'sync-checkout.md'}
dev value empty {"dev": ""} | exit 2 | error: topics.json: topic sync: a map reading is a host map with exactly ('claude', 'copilot', 't3code'), or a dev-only reading with exactly 'dev', not {'dev': ''}
dev value not a string {"dev": ["sync-checkout.md"]} | exit 2 | error: topics.json: topic sync: a map reading is a host map with exactly ('claude', 'copilot', 't3code'), or a dev-only reading with exactly 'dev', not {'dev': ['sync-checkout.md']}
control: dev#heading valid {"dev": "v.md#Full"} | exit 0 | --- references/v.md: only for chantier's own dev mode, not printed ---
same dev#heading reading, the copy made a checkout, chantier project | exit 0 | last three lines: ['## Full', '', 'text']
