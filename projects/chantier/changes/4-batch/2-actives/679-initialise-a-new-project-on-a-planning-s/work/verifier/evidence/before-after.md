# CR-679: before and after

Before: base `98be76dfa9de3edb50c4f29dc0a5d8285ac656e6` (the main checkout, clean). After: head
`824f590550406153d133657ef2df7251531373c4` (the worktree). Real CLI on throwaway surfaces;
`<scratch>` stands for a temporary folder. No screenshot: `init` prints plain text and no board
page or diagram changes.

## Pair 1: `init` on a project folder that does not exist

`chantier --project <scratch>/base/s/projects/new init`

Before (exit 2):

```text
error: no git repository found (no project folder <scratch>\base\s\projects\new in a planning surface): chantier needs one; run `git init` first
```

After (exit 0): creates `projects/`, the three files and the eight stage folders, then prints two
`propose` lines, three `left:` lines and the `planning sync:` line. Full output:
[probe-claims.txt](../probe-claims.txt), first section.

## Pair 2: preflight's missing-clone line on the `Remote:` line `init` writes

`chantier --project <scratch>/c14/s/projects/Hello-World preflight`

Before:

```text
P8 FAIL no clone of the project at <scratch>/c14/Hello-World (remote octocat/Hello-World](https://github.com/octocat/Hello-World)): clone it there
```

After:

```text
P8 FAIL no clone of the project at <scratch>/c14/Hello-World (remote https://github.com/octocat/Hello-World): clone it there
```

## Unchanged: in-project `init`

Exit codes, output of two runs and the files made are identical at base and head
([probe-claims.txt](../probe-claims.txt), "C10").
