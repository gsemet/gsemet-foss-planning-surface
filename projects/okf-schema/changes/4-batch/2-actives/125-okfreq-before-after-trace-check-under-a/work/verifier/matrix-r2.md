# CR-125 matrix probe, round 2 (C9, host matrix)

Head: ff623f86268e68402b1b68987ad0575ed4a57e1c

Result: H1 to H8 pass at this head. H2, H3, H4 and H7 are proven on written bytes, not by their shell.
Open: none. No verdict, no verify.md, no gate (matrix probe).

`<worktree>` = the CR worktree. `<scratch>` = `work/scratch/matrix-r2` of the CR folder.
`okfreq` = `uv run --python 3.12 --frozen --project <worktree> okfreq` (Python 3.12.10).
`git status --short` of the worktree after the probe: empty; `rev-parse HEAD`: the head above.
Windows 11, Git Bash, Windows PowerShell 5.1.26100.10068 started with `-NoProfile` (0 entries in
`$PSDefaultParameterValues`). No `pwsh`; `wsl -l -q` answers that WSL is not installed.
No background task started.

## The real state compared

Built with `okfreq init`, `new`, `retire` and marker lines (`<scratch>/setup.sh`, `change.sh`, `lose.sh`).

- before: 6 requirements. `SwRS-default-001` has `implements` 2 in `src/export.py` and `tests` 3
  (`test_a.py` 2, `test_b.py` 1; `S1` 2). 002 and 003 have their own markers (003 also `accepts`
  `#S2`), 004 has none, 005 has some.
- after: 001 renamed 006, 002 and 003 merged into 007, 004 purged, 005 kept; 001 to 004 retired.
- lost: as after, with one of the two identical `tests_req SwRS-default-006#S1` lines of `test_a.py` removed.

Mapping (`map.yml`, first line a comment with a non-ASCII letter; `map.json` the same entries):

```yaml
# exigences fusionnées
SwRS-default-001: SwRS-default-006
SwRS-default-002: SwRS-default-007
SwRS-default-003: SwRS-default-007
SwRS-default-004: null
```

## How each file was saved, and what its bytes are

| Cell | Command that saved `before.json`, `after.json`, `lost.json` | Real shell | Bytes read back (`bytes.py`) |
|---|---|---|---|
| H1 | Git Bash: `okfreq trace proj --json > F` | yes | `7b 0d 0a`, UTF-8, no mark, CRLF |
| H2 | H1 output re-encoded (`make_bytes.py`) | no | `7b 0a 20`, UTF-8, no mark, LF |
| H3 | same bytes as H2 (same sha256) | no | `7b 0a 20`, UTF-8, no mark, LF |
| H4 | H1 output re-encoded | no | `7b 0d 0a`, UTF-8, no mark, CRLF |
| H5 | PowerShell 5.1: `okfreq trace proj --json \| Set-Content -Encoding utf8 F` | yes | `ef bb bf 7b`, UTF-8 with mark, CRLF |
| H6 | PowerShell 5.1: `okfreq trace proj --json > F` | yes | `ff fe 7b 00`, UTF-16 LE with mark, CRLF |
| H7 | H1 output re-encoded | no | `fe ff 00 7b`, UTF-16 BE with mark, CRLF |

Mappings, both `.yml` and `.json`: H1 written by Git Bash `>` (UTF-8, no mark, LF); H5 by
`Set-Content -Encoding utf8` (`ef bb bf`, CRLF); H6 by PowerShell 5.1 `>` (`ff fe`, UTF-16 LE, CRLF).
H2, H3, H4 and H7 used H1's `map.yml`.

## Claims H1 to H7

Command (`<scratch>/compare.sh`, from Git Bash), for `state` in `after`, `lost`:

```
okfreq trace-compare <cell>/before.json <cell>/<state>.json --mapping <map>
```

The two outputs, identical in every run listed below, each with 0 bytes on standard error:

`OK` (state `after`, exit 0):

```
OK: 6 requirements before, 4 after, 4 mapped; files, marker counts and scenario fragments are the same.
```

`DIFF` (state `lost`, exit 1):

```
SwRS-default-006 (from SwRS-default-001): tests: 3 markers before, 2 after
SwRS-default-006 (from SwRS-default-001): tests #S1: 2 markers before, 1 after
2 differences in 1 requirement.
```

- H1 pass, ff623f8: `map.yml` and `map.json`: `after` gives OK exit 0, `lost` gives DIFF exit 1.
- H2 pass, ff623f8: `map.yml`: OK exit 0, DIFF exit 1.
- H3 pass, ff623f8: `map.yml`: OK exit 0, DIFF exit 1.
- H4 pass, ff623f8: `map.yml`: OK exit 0, DIFF exit 1.
- H5 pass, ff623f8: `map.yml` and `map.json`: OK exit 0, DIFF exit 1.
  Run a second time from PowerShell 5.1 (`compare.ps1`): same four results.
- H6 pass, ff623f8: `map.yml` and `map.json`: OK exit 0, DIFF exit 1.
  Run a second time from PowerShell 5.1 (`compare.ps1`): same four results.
- H7 pass, ff623f8: `map.yml`: OK exit 0, DIFF exit 1.

## Claim H8: redirected output, a path outside cp1252

- H8 pass, ff623f8: differences printed, exit 1, no traceback, in Git Bash and PowerShell 5.1.

State (`h8_setup.sh`): a second scratch project, marker in `src/a→b.py` (U+2192), traced; the file
renamed `src/c→d.py`, traced again; mapping `{}`. The traces hold `"src/a\u2192b.py"`.

`PYTHONIOENCODING` and `PYTHONUTF8` unset in both shells. A redirected standard output is then
`3.12.10 stdout cp1252 utf8_mode 0` in both. Control, same setting,
`python -c "print(chr(0x2192))" > F`: exit 1,
`UnicodeEncodeError: 'charmap' codec can't encode character '\u2192' in position 0`.

```
okfreq trace-compare out8/before.json out8/after.json --mapping out8/map.yml > F
```

Output, the same in the five runs below:

```
SwRS-default-001: implements: file lost: src/a\u2192b.py
SwRS-default-001: implements: file added: src/c\u2192d.py
2 differences in 1 requirement.
```

| Shell | Redirection | Exit | Standard error |
|---|---|---|---|
| Git Bash (`h8_bash.sh`) | `> F 2> E` | 1 | 0 bytes, no `Traceback` |
| Git Bash | `\| cat` | 1 | 0 bytes |
| PowerShell 5.1, code page 850 (`h8.ps1`) | `> F` | 1 | nothing shown |
| PowerShell 5.1 | captured in a variable | 1 | nothing shown |
| PowerShell 5.1 | `> F 2> E` | 1 | 0 bytes |

Beside the cell (`h8_extra.sh`): an unknown old ID `X→`, both streams redirected, gives exit 2,
0 bytes on standard output and the one line
`Error: <scratch>/out8/unknown.yml: X\u2192 is not in the before file.`
