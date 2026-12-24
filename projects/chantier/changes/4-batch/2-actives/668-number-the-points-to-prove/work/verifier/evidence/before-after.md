# CR-668 before and after

- Before (base): `19ec4d0d4c14f5e401eebcbe253d15a7e3a8ef41`
- After (head): `ecf11ff7b348c0a33902eccfaf01695ac25738b6`
- No screenshot: the change is a command's plain-text refusal; the pair is its text.

## Pair 1: `verdict <cr> VERIFIED` with one point left out

Same prepared CR: the specification numbers C1, C2, C3; `verify.md` names the head and has lines for
C1 and C2.

Before (exit 0, one `verdict` event):

```text
verdict CR-101 VERIFIED at 20f085b
next: `round CR-101 --lease 1` before the round's Coder
```

After (exit 2, no event):

```text
error: CR-101: verdict VERIFIED needs a line in <project>/.agents/changes/4-batch/2-actives/101-note-one/work/verify.md for each point of 03-change-spec.md; none for C3: start a line with the id, then its proof, "carried from <sha7>: <reason>" or "UNVERIFIED: <reason>"
```

## Every case

`verdict-before-after.txt`: for each case, the specification, the note, and both outputs with the
count of `verdict` events added. The fence edge cases (E1a to E2c) run on the head only.

`scenario-verdict.txt`: the scenario's lines on `verdict VERIFIED` and its CI counts.

## Reproduce

The base is an extract, not a worktree (the CR folder's path is long):
`git archive 19ec4d0 skills config .claude-plugin pyproject.toml`, unpacked in an empty `<base>`.
Copy `../tools/run.py` and `cases.py` into an empty scratch folder's `tools/`, then, with the
head's worktree:

```text
uv run --no-sync --project <chantier checkout> python <scratch>/tools/cases.py <worktree> <base> <report>
```
