# CR-123 matrix probe r2 (before first push)

Result: every probed cell passes, 0 failures. Probe only: no verdict.
Head: cfd4270c187122b2d277f2aceb880187cbf8ec21
open: none in the probed cells; Linux symbolic link is left to CI
Full output: `matrix-r2.log` (260 lines); script: `matrix-r2-probe.py` (both beside this file).

## How

All claims are judged at cfd4270. Command: `python -I probe.py`, run under `uv run --no-project --python 3.12` (the script itself; each cell uses its own interpreter).

- CLI: the installed `okfreq` console script that `uvx --python <3.12|3.13> --from <git archive of cfd4270> ...` resolves. The "before" side is the same for 5bfe42a.
- Provenance (log 1-4): interpreters 3.12.10 and 3.13.18; installed `okfreq/core.py`, `okfreq/cli.py` and `_internal/utils.py` hash equal to the blobs of each SHA.
- State: a scratch git repository under `work/scratch`, bundle made by `okfreq init requirements`, `new strs`, `new swrs` (one proposed, one draft), `update-coverage`, `lint`: all exit 0. Each command runs on a fresh copy.
- Outside folder (beside the bundle): `notes.md` without frontmatter, `binary.md` (not UTF-8), `SwRS-default-099.md` (a copy of a generated SwRS with a new id and uuid).
- `<S>` = the scratch repository. Removed after the run.

Controls, in both Pythons:

- Without a link, the 14 commands and `validate --json`, `lint --check`, `lint --diff` exit 0 (log 13, 140), so no exit 2 below comes from a wrong command line.
- The outside requirement put inside the bundle is listed by `index`, exit 0 (log 16, 143), so its absence below means something.
- 5bfe42a with the junction: `validate` exits 1 with a traceback ending `UnicodeDecodeError ... byte 0xff`, so it read behind the link (log 18-23, 145-150).

## Cells

Each cell: `validate, lint, index, search, trace, status, graph, update-coverage, generate-report, new strs, new swrs, archive, retire, supersede`, plus `validate --json`, `lint --check`, `lint --diff`.

| Python | Junction `tiers/swrs/ext` | Symbolic link `tiers/swrs/ext` | Junction `tiers/_schema` |
|---|---|---|---|
| 3.12.10 | 17/17 (log 25-53) | 17/17 (log 55-83) | 17/17 (log 85-113) |
| 3.13.18 | 17/17 (log 152-180) | 17/17 (log 182-210) | 17/17 (log 212-240) |

Per command the script asserts: exit 2; standard error exactly the line below; standard output empty (JSON object for `validate --json`); no `Traceback`, no `SwRS-default-099`, no `mapping frontmatter`; snapshot of bundle and outside folder unchanged (file hashes, mtimes, link targets, entry list); no `dist/` anywhere under `<S>`.

```text
$ okfreq validate <S>\c\requirements        (exit 2)
Error: <S>\c\requirements\tiers: Concept path is outside the bundle: swrs/ext (bundle: <S>\c\requirements\tiers). Copy the content into the bundle, or remove the link.
  validate: exit=2 exact-stderr=True stdout-bytes=0 unchanged=True dist=False ok (23 entries compared)
```

## Claims

C1 PASS (cfd4270): 3.12, junction, 14 commands: exit 2, exact message with `PATH` = `swrs/ext`, no frontmatter error, no traceback (log 25-53).

C2 PASS (cfd4270): 3.13, junction, the same (log 152-180).

C3 PASS on Windows (cfd4270): directory symbolic link, 3.12 and 3.13, same message and exit code (log 55-83, 182-210). Linux: not probed, CI's job.

C4 PASS (cfd4270): every link cell prints the refusal alone although `binary.md` would crash a reader (see the 5bfe42a control), and no output names `SwRS-default-099`. This is shown by behaviour; no file-open trace was taken.

C5 PASS (cfd4270): every link cell `unchanged=True dist=False`; `generate-report` with no option included (log 35, 65, 162, 192).

C6 PASS (cfd4270): junction at `tiers/_schema`, 3.12 and 3.13, 14 commands and the 3 variants refused with `PATH` = `_schema`, nothing changed (log 85-113, 212-240).

C7 not in this probe.

C8 PASS (cfd4270 against 5bfe42a): `validate`, `index`, `trace` give identical exit code, standard output, standard error and file changes (none), for a junction and a symbolic link `tiers/alias` to `tiers/swrs` and to an empty `tiers/spare` (log 115-127, 242-254).

```text
  junction alias->swrs validate: base exit=1 head exit=1 identical ... ['Error:', 'duplicate', 'requirement', 'ID:', 'SwRS-default-001']
  junction alias->spare validate: base exit=0 head exit=0 identical ... ['3', 'requirements,', '0', 'errors,', '0', 'warnings']
  symlink alias->swrs validate: base exit=0 head exit=0 identical ... ['3', 'requirements,', '0', 'errors,', '0', 'warnings']
```

C9 PASS (cfd4270): bundle root reached through a junction, and `tiers/` through a junction, 3.12 and 3.13: all 14 commands and the 3 variants exit 0, `validate` and `index` among them (log 129-131, 256-258).

C10 PASS (cfd4270): `validate --json` with each link exits 2; standard output parses to exactly `{"errors": [<the refusal>], "warnings": [], "infos": [], "requirements": 0}`, in all 6 link cells (for example log 41-50).

C11 not in this probe.
C12 not in this probe.
C13 not in this probe.
C14 not in this probe.
C15 not in this probe.
