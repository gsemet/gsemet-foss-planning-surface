# CR-129 matrix probe, round 1: C19 and C20 (Windows)

Head: 30db8d203280d7549eb2cb6e03c971f3a1a11e8c

Result: every cell of the matrix holds on this Windows host. Open: none here. The Linux half of C20 is CI's and was not judged.
No verdict, no gate and no test suite run (matrix probe, before the first push).

## How

- Command, from the worktree at the head, once per argument: `uv run --python 3.12 python -B <work>/verifier/matrix_r1.py c19-default|c19-custom|c20`
- The script runs the real `.venv/Scripts/okfreq.exe` (Python 3.12.10) on git-initialized scratch projects under `<CR folder>/work/scratch/`.
- Base project, made by `okfreq init`, `new strs`, four `new swrs`, `supersede 001 002 --yes`, `archive 003 --yes`: 001 superseded, 002 draft, 003 deprecated. 004 is set to `archived` by hand (no command writes a project's own value), with `archived` added to the schema enum and its status projection.
- Custom variant: `lifecycle.field: req_state` (schema renamed to match), keywords `@realises_need`, `@checks_need`, `@accepts_need`.
- Then `update-coverage`, `lint`, `validate`: exit 0 in all three bases.
- Each cell is a copy of its base. "Byte-identical" compares every file (hash, read-only bit) and every folder of the project.
- Full transcripts: `matrix-r1-c19-default.log` (98 checks, 0 failed), `matrix-r1-c19-custom.log` (99, 0), `matrix-r1-c20.log` (24, 0).
- The worktree is unchanged (`git status --porcelain` empty, head as above).

C19 holds at 30db8d2: default and custom settings give the same results, and `archived` is never purged.
C20 holds at 30db8d2 on Windows: a held file makes the purge fail with the project unchanged. Linux: not judged here.

## C19 without marker, and `archived` (30db8d2, both variants)

`okfreq purge --path <project>` then `okfreq purge --yes --path <project>`, cell `p`:

```text
To purge: 2 requirements (1 superseded, 1 deprecated), all scopes
  SwRS-default-001 (superseded, now SwRS-default-002): .agents/requirements/tiers/swrs/SwRS-default-001.md
  SwRS-default-003 (deprecated, no replacement): .agents/requirements/tiers/swrs/SwRS-default-003.md
Purged 2 requirements. Trace check: OK: 5 requirements before, 3 after, 2 mapped; files, marker counts and scenario fragments are the same.
```

| Cell | c19-default | c19-custom |
|---|---|---|
| preview: exit 0, byte-identical | yes | yes |
| superseded without marker: purged by `--yes` | 001 gone, mapped to 002 | same |
| deprecated without marker: purged by `--yes` | 003 gone, mapped to `null` | same |
| `archived` (004): kept, byte-identical | yes | yes |
| `retired_ids: [SwRS-default-001, SwRS-default-003]` | yes | yes |
| after it: `update-coverage`, `lint`, `validate` exit 0 | yes | yes |

## C19 markers (30db8d2, both variants)

Each cell: `okfreq purge` and `okfreq purge --yes`, both exit 1, stderr as below, project byte-identical (48 entries).
The marker is on line 3 of `src/m.py` or `tests/test_m.py`. `okfreq trace --json` counts 1 for the counted cells and 0 for the others, so "not counted" is real.

- Superseded: `Error: cannot purge SwRS-default-001 (now SwRS-default-002): markers in <file>:3`
- Deprecated: `Error: cannot purge SwRS-default-003 (no replacement): markers in <file>:3`

| Verb (default / custom keyword) | Folder | Counted | superseded: default, custom | deprecated: default, custom |
|---|---|---|---|---|
| implements (`@implements_req` / `@realises_need`) | src | yes | refused, refused | refused, refused |
| tests (`@tests_req` / `@checks_need`) | tests | yes | refused, refused | refused, refused |
| accepts (`@accepts_req` / `@accepts_need`) | tests | yes | refused, refused | refused, refused |
| implements | tests | no | refused, refused | refused, refused |
| tests | src | no | refused, refused | refused, refused |
| accepts | src | no | refused, refused | refused, refused |

Control, `c19-custom/old-kw` (30db8d2): with custom keywords, a `# @implements_req SwRS-default-001` line is not a marker. `purge --yes` exits 0 and lists it:

```text
Cited elsewhere, not changed: 1
  src/m.py:3: SwRS-default-001
```

## C20 Windows (30db8d2)

`okfreq purge --yes --path <project>` with TEMP and TMP set to the empty folder `c20-windows/tmp` (the transcript writes it `<project>`).
001 is deleted before 003, so cells h3 and r3 also prove the restore of a file already deleted: the file ID of 001 changed, its bytes did not.

| Cell | File | State during the run | Result | 001 deleted and put back |
|---|---|---|---|---|
| h1 | 001 | held by `open(file, 'rb')` in another process | exit 1, `[WinError 32]` (file in use), `Nothing was changed.` | no (nothing deleted yet) |
| h3 | 003 | held, same way | exit 1, `[WinError 32]`, `Nothing was changed.` | yes |
| r1 | 001 | read-only (`stat.S_IREAD`) | exit 1, `[WinError 5]` (access denied), `Nothing was changed.` | no (nothing deleted yet) |
| r3 | 003 | read-only | exit 1, `[WinError 5]`, `Nothing was changed.` | yes |

In all four: same bytes, files, folders and read-only bits (48 entries; no `mappings/` folder left); no `okfreq-purge-*` in the run's temporary folder, and none new in the system one. The read-only file stays read-only.
Control: once the file is closed, or writable again, the same command exits 0 and deletes it.

The read-only case, recorded as asked: the purge does not delete a read-only requirement file on Windows. It fails as a whole and changes nothing.
