# CR-138 verification: VERIFIED

Head: 58d483c3353a811aa1180527cdd85974afc6d475

open: none

The failure at 927125b (item 5, redirected Windows output) is fixed. Not counted, for the Driver: section "Notes" (a new narrow crash of `okfkb validate` on a file name that is not valid Unicode).

## Claims

- Item 1: VERIFIED (nothing is written).
- Item 2: VERIFIED (same index actions and warnings as the real run).
- Item 3: VERIFIED (`Would index:` lines).
- Item 4: VERIFIED (exit 1 when anything would change).
- Item 5: VERIFIED (`--diff` shows the diffs and exits 0, also redirected).
- Item 6: VERIFIED except a chain of superseded concepts (Notes).
- Item 7: VERIFIED (real `okfkb update` and `okf-schema index` as at base).
- okfreq: VERIFIED.
- Docs, requirements, changelog: VERIFIED; the false sentence is corrected.
- Tests to have: VERIFIED.
- `okf-schema` unchanged by the shared-helper move: VERIFIED.

## Method and proofs owed elsewhere

- Delta `git diff 927125b..58d483c`: `use_utf8_output()` moved to `_internal/utils.py` and called by `okfkb/cli.py` too; one sentence of `operations.md`; kb-commands, CHANGELOG, requirement S7, log, markers, three tests. No change to update, index or okfreq logic.
- Base 43f2217 and 927125b: `git archive` copies of `src/` run by the head venv through `PYTHONPATH`. Head: no `PYTHON*` variable, stdout and stderr redirected to files. Windows 11, Python 3.12, default output encoding cp1252.
- Scripts `work/verifier/probe_delta.py` and `probe_delta_edges.py`; outputs `work/verifier/evidence/delta-58d483c.txt` and `delta-edges-58d483c.txt`. Scratch removed.
- Suite not rerun. Gate log `work/gates/20261228-184142.log`, first line: `gate CR-138 branch chantier/batch-05/cr-138-okfkb-update-check-and-diff-write-nothin head 58d483c3353a811aa1180527cdd85974afc6d475`; `handoff CR-138`: `[x] long gate passed`.
- `gh pr checks 124`: preflight 3.12 and 3.13, cross-platform windows and macos pass; publish-requirements-site and tag-release skipped. `gh pr view 124 --json headRefOid` = the head; `git status --short` empty.

## Item 5: `--diff`, redirected output

SHA 58d483c. Five knowledge bases: arrow title, CJK title, CJK folder and file names, superseded link pending, superseded link with CJK file names and text. `okfkb update` and `okf-schema kb update` with `--check`, `--diff`, `--check --diff`, `--check --no-links`, `--diff --no-links`: 50 head runs.

- All 50: `writes=0` (files, bytes and mtimes), no `UnicodeEncodeError`, exit code, stdout and stderr byte-equal to the same run with `PYTHONIOENCODING=utf-8`.
- `--diff` exit 0 with hunks (1 to 5), arrows and CJK present as UTF-8. `--check` exit 1 with an index or link pending.
- `--check --diff` exit 0: `--diff` applies (documented in kb-commands; same precedence as base).
- Before (927125b), same inputs: `--diff` on an arrow title `exit=1 UnicodeEncodeError: 'charmap' codec can't encode character '\u2192'`; with a superseded link, `--check` and `--diff` both crash. Base crashes on the CJK folder and superseded cases too.

```
superseded_cjk prev okfkb update --diff: exit=1 writes=0 out=ascii UnicodeEncodeError: ... '\u65e7'
superseded_cjk head okfkb update --diff: exit=0 writes=0 out=utf-8 same-as-utf8-terminal=True arrow=True cjk=True hunks=5
superseded_cjk head okfkb update --check: exit=1 writes=0 out=utf-8 same-as-utf8-terminal=True would-index=1
```

## `okf-schema` unchanged by the move

SHA 58d483c against 927125b. 16 commands (`--help`, `--version`, `validate`, `index`, `lint --help`, `kb` help, validate, get, search, `update --diff`, `update`, an unknown command with an arrow) on a knowledge base with CJK names, arrows and a broken file: `identical=True` for each (exit, stdout bytes, stderr bytes, files). Also `lint --check`, `lint --diff`, `validate` with `--path`: `identical=True`. kb-commands' new sentence (both entrypoints write UTF-8 when redirected): true by these runs.

## The corrected `operations.md` sentence

SHA 58d483c, `okfreq validate` on a copy of `examples/okfreq-examples`, `base.schema.yaml` replaced:

| file | head line | `W17` |
|---|---|---|
| absent, empty, comments only, blank, `---` only | `missing requirement schema` | no |
| a list, a scalar | same | yes |
| `{}` | same | no |

"The same line with no `W17` means the file is absent or holds no schema (empty, or comments only)" is true. `{}` is read as an empty schema, so it falls under "empty".

## Item 1: nothing is written

carried from 927125b: no change to the update or index code; the 50 redirected runs above also give `writes=0` at 58d483c. `probe_okfkb.py`, 20 knowledge bases, 12 commands each and the API: `dry-writes=0`, `api=0:0`. Base: `fresh` writes `+findings/index.md`, `~index.md` and `--check` exits 0.

## Item 2: same actions and warnings

carried from 927125b: logic untouched. 20 of 20: `idx-eq=True warn-eq=True sup-eq=True would-eq=True`; `probe_after.py`: `not-announced=[]`.

## Items 3 and 4: names and exit codes

carried from 927125b: logic untouched. `okfkb update <kb> --check` on `fresh`, exit 1:

```
Index: 1 updated, 1 created, 0 unchanged, 0 skipped
Would index: <kb>\index.md
Would index: <kb>\findings\index.md
```

Index alone exit 1, link alone exit 1 (`evidence/link-alone.txt`), damaged index skipped exit 0, non-UTF-8 index counted skipped.

## Item 6: after a real update, `--check` exits 0

carried from 927125b: 19 of 20, exception `chain`. At 58d483c, redirected: the five cases above give `update exit=0 | --check after: exit=0`.

## Item 7: a real run is as before

carried from 927125b: against base, 20 of 20 same output, exit code and files for `okfkb update` and `kb update`; `okf-schema index` `same-output=True same-files=True`. At 58d483c, redirected: `head files equal to base=True` in the five cases. Where base crashed with `UnicodeEncodeError` (CJK folder, superseded), head exits 0 instead of 1.

## okfreq: unreadable base schema

carried from 927125b: okfreq code untouched. Not UTF-8, syntax error and impossible value: exit 1, `(W17 ...: <cause>)` added; intact and absent same as base; no file written.

## Documentation, skills, requirements, changelog

carried from 927125b: the files listed then are unchanged except as above; "`--diff` exits 0" is now true redirected. SHA 58d483c for the delta: kb-commands sentence, `CHANGELOG.md` `### Fix` line, scenario S7 of `SwRS-OKFSCHEMA-OKFKB-004` with `@implements_req` and `@tests_req`, log entry (`git diff 927125b..58d483c`); requirements lint is part of the passed preflight.

## Tests to have

carried from 927125b: `evidence/new-tests-on-base.txt`, `23 failed, 2 passed` (the two are guards). The three tests added at 58d483c are for S7, outside the spec's list; not run by me (gate and CI run them).

## Notes (not counted as failures)

- New in this delta, narrow: `reconfigure(encoding="utf-8")` sets the error handler to `strict`, and for stderr it was `backslashreplace` (`prev ... surrogateescape backslashreplace`, `head ... strict strict`). `okfkb validate` on a broken file whose name holds a lone surrogate: base and 927125b exit 1 and print it, head exits 1 with a `UnicodeEncodeError` traceback. `okf-schema kb validate` already did so at base; `okfkb update` crashes alike at base and head. A Linux file name that is not UTF-8 would likely do the same (not run). A fix, if wanted: `errors="backslashreplace"` for stderr in `use_utf8_output`.
- Redirected Windows output of `okfkb` with characters cp1252 holds (é, em dash) was cp1252 bytes and is now UTF-8, same text: intended, in the CHANGELOG, S7 and kb-commands.
- Item 6 and a chain: a real run moves a link one step, so `--check` exits 1 once more (documented, PR known gap; out of scope to change what a real update writes).
- Not mine and left in place: `C:/Users/gaeta/Projets/okf-schema.worktrees/cr138_edit.py`, other files in `work/scratch/`.
- No image captured: plain text output and file writes.
