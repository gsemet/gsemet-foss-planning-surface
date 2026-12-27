# CR-125 before and after

Text transcripts only, no screenshot (command-line change). Paths are replaced by
`<scratch>`, `<worktree>`, `<home>`.

- Before: `5bfe42a1139e2614884ab79c1f08ed1ea72773e1` (0.21.0), run with
  `uvx --python 3.12 --from "git+file:///<clone>@5bfe42a" okfreq`
- After: `10f314113f0677e591540a6b0be225ee848d0c22` (the CR on its new base), the worktree's `okfreq`
- New base, for `v7-merged-result.log`: `661a0850e0ade3556f2902298d289934e0a196eb`

## Pairs

| What it shows | Before | After | Transcript |
|---|---|---|---|
| The command | `No such command 'trace-compare'.`, exit 2 | help, exit 0 | `v1-before-after.log` |
| `trace --json` keys | 9 keys | the same 9 in the same order, then `marker_counts` | `v1-before-after.log` |
| `trace --json` content, `trace` summary line, report `format_version` | reference | identical once `marker_counts` is removed | `v2-counts-and-compatibility.log` |
| A trace made before, given to the new command | written by 5bfe42a | refused, exit 2, message naming the file | `v2-counts-and-compatibility.log` |
| `trace --json` beside the base's new warnings | 661a085 | identical once `marker_counts` is removed | `v7-merged-result.log` |

## After only (nothing comparable before)

| Transcript | What it shows |
|---|---|
| `v4-results.log` | OK results and each difference line, on traces of real projects |
| `v5-unusable-input.log` | each unusable input: one `Error:` line, exit 2, files unchanged |
| `hostile-input.log` | malformed and hostile mappings and traces |
| `host-git-bash.log`, `host-powershell-5.log` | traces saved by a real shell, then compared; output redirected |
| `host-bytes.log` | the encodings of shells not available here, written byte for byte |
| `host-cmd.log` | traces saved by `cmd.exe`, then compared |
| `v6-this-repository.log` | this repository's own 42 requirements |
| `v7-merged-result.log` | `W006`, `missing_markers: error` and a folder outside the project beside `marker_counts` |

## Reproduce

Run from the work folder, with `PY` = `<worktree>/.venv/Scripts/python.exe`, `OKFREQ` =
`<worktree>/.venv/Scripts/okfreq.exe` and `MX` = `scratch/v3/mx` of the work folder. The drivers
build under `scratch/v3`, which must not exist yet (`merged2` for the last one):

- v1, v2, v4, v5, hostile, v6: `PY verifier/drive.py <worktree> <clone>`
- v7: `PY verifier/probe_merged.py <worktree> <clone>`
- host states: `PY verifier/mx_setup.py OKFREQ`
- Git Bash: `bash verifier/mx_h1.sh OKFREQ MX PY`
- PowerShell 5.1: `powershell.exe -NoProfile -File verifier/mx_ps.ps1 OKFREQ MX`, with
  `PYTHONIOENCODING` unset (a value of `utf-8` hides the cp1252 case)
- bytes: `PY verifier/mx_bytes.py OKFREQ`
- cmd.exe (after the host states): `cmd.exe /d /c verifier\mx_cmd.cmd OKFREQ MX`

## Not shown

Linux, macOS and PowerShell 7 shells saving the file: not available on this host. Their
encoding is exercised on written bytes only, as the specification (C9) asks.
