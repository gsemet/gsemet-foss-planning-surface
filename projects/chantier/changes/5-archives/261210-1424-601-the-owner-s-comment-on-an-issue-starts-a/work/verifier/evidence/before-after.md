# CR-601 before and after (a command's plain output, no screenshot)

## `chantier issues`

Before, base 511b6e3 (detached worktree, scratch project, removed after):
`uv run --locked --project <base worktree> chantier --project <scratch> issues`, exit 2:

    chantier: error: argument <command>: invalid choice: 'issues' (choose from 'preflight', 'init', ...)

After, bed81cb (carried to 6f71e75: same patch by `git range-diff`): verify.md C1 and C3 to C8, the command flow in a scratch project with a stand-in `gh`.
