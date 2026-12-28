# CR-138 verification: NOT VERIFIED

Head: 927125bc0942b24db3d63480ca5ee149d7600890

Failed:
- Item 5 (`--diff` shows the index and link diffs, exit 0): on Windows with redirected output, `okfkb update --diff` crashes (`UnicodeEncodeError`, `okfkb/cli.py:277`) on a text outside cp1252; base exits 0. Section "Item 5".

UNVERIFIED: none. Not counted, for the Driver: section "Notes" (superseded chain against item 6; a false sentence in `skills/okfreq/references/operations.md`).

## Claims

- Item 1: VERIFIED (`--check`, `--diff`, both, API and `kb update` write nothing).
- Item 2: VERIFIED (index actions and warnings equal those of the real run).
- Item 3: VERIFIED (`Would index:` lines), see the encoding limit under item 5.
- Item 4: VERIFIED (exit 1 for a pending index, link or lint; 0 otherwise).
- Item 5: **FAILED** (redirected Windows output).
- Item 6: VERIFIED except a chain of superseded concepts (Notes).
- Item 7: VERIFIED (real `okfkb update` and `okf-schema index` as at base).
- okfreq: VERIFIED (`W17` in the `missing requirement schema` line).
- Docs, requirements, changelog: VERIFIED as present; one false sentence (Notes).
- Tests to have: VERIFIED (23 new tests fail on base, 2 guards pass).

## Method and proofs owed elsewhere

- Judged SHA of every claim: `927125bc0942b24db3d63480ca5ee149d7600890`. Base: `43f221779cc28768155541f95b814434650b59ca`, a detached worktree (`src/` only) run by the same venv through `PYTHONPATH`. Windows 11, Python 3.12.
- Real CLI executables on disposable knowledge bases under `work/scratch/verifier/` (removed afterwards). Scripts in `work/verifier/`, rerun with `<worktree>/.venv/Scripts/python.exe -B <script>`; outputs in `work/verifier/evidence/`.
- Suite not rerun. Gate log `work/gates/20261228-163201.log`, first line: `gate CR-138 branch chantier/batch-05/cr-138-okfkb-update-check-and-diff-write-nothin head 927125bc0942b24db3d63480ca5ee149d7600890`; `handoff CR-138` shows `[x] long gate passed` at that head (`just preflight`).
- `gh pr checks 124` at the head: preflight 3.12 and 3.13, cross-platform windows and macos pass; publish-requirements-site and tag-release skipped. `gh pr view 124 --json headRefOid` gives the head; `git status --short` in the worktree is empty.

## Item 1: nothing is written

SHA 927125b. `probe_okfkb.py`, 20 knowledge bases: `init_only`, `fresh` (init, one unlisted Finding), `clean`, `missing`, `stale`, `index_only`, `damaged`, `nested`, `nested_intro`, `superseded`, `link_only`, `chain`, `nonutf8_root`, `nonutf8_sub`, `crlf`, `unicode`, `author_links`, three `examples/` bundles. Run with `PYTHONIOENCODING=utf-8`.

Commands: `okfkb update <kb>` and `okf-schema kb update <kb>`, each with `--check`, `--diff`, `--check --diff`, with and without `--no-links`. File and folder list, bytes and mtimes compared before and after.

Output (`okfkb-probe.json`, key `writes`): `dry-writes=0` in all 20 cases, all 12 commands. API, `update_bundle` and `index_bundle` with `check`, `diff`, both: `api=0:0` (exit 0, no write).

Base, same inputs (`base--check`, `base--diff`): `fresh` writes `+findings/index.md`, `~index.md` and `--check` exits 0; `superseded` `--diff` writes `~concepts/index.md`, `~concepts/src.md`. The defect is real at base and gone at head.

## Item 2: same actions and warnings

SHA 927125b. Same matrix, then a real `okfkb update` on the same input. All 20 cases: `idx-eq=True warn-eq=True sup-eq=True would-eq=True` (the `Index:` line, the `Warning:` lines and the `Superseded links` lines of `--check`, `--diff` and the real run are equal; the `Would index:` set equals the index files the real run changed). `nested_intro` covers a parent that takes its summary from a child index that does not exist yet.

`probe_after.py`: every file the real run changed was named by `--check` (`not-announced=[]`, 20 of 20), and `--check` exits 1 exactly when the real run changes a file.

## Items 3 and 4: names and exit codes

SHA 927125b. `fresh`, `okfkb update <kb> --check`, exit 1:

```
Index: 1 updated, 1 created, 0 unchanged, 0 skipped
Would index: <kb>\index.md
Would index: <kb>\findings\index.md
```

- Index alone (`index_only`): exit 1. Missing index alone (`missing`): exit 1.
- Damaged index (`damaged`): `Index: 0 updated, 0 created, 2 unchanged, 1 skipped`, `All files are properly linted.`, exit 0, warning on stderr.
- Non-UTF-8 `index.md` (`nonutf8_root`): counted skipped, `E1` printed, the other index named, exit 1; after the real run `--check` exits 0.
- Link alone (`probe_link_alone.py`, `evidence/link-alone.txt`; no index and no lint pending):

```
$ okfkb update <kb> --check
Superseded links rewritten: 1
  concepts/src.md: concepts/old.md → concepts/new.md
Index: 0 updated, 0 created, 3 unchanged, 0 skipped
[exit 1; files changed: []]
```

## Item 5: `--diff`

SHA 927125b.

With UTF-8 output it holds: `diff_exit=0` in all 20 cases, a patch for each index the real run changed and a header for each rewritten link (`diff-miss=[][]`). Excerpt of `fresh`:

```
+++ <kb>/findings\index.md
@@ -0,0 +1,13 @@
```

and of the link-alone case: `-See [old](old.md).` / `+See [old](new.md).`, exit 0, no file changed. API: `IndexUpdate.diff` set and `rewrite_diffs` has 1 entry with `diff=True` on `superseded`, none with `check=True`.

**FAILED with the default encoding of redirected output on Windows** (no `PYTHON*` variable; this is how an agent, a CI step or `> file` runs it). `probe_encoding.py`, `evidence/windows-encoding.txt`. Knowledge base with nothing to lint, one index to create, and a concept titled `Cache → store`:

```
$ okfkb update t/kb --diff > repro.out 2> repro.err          # head
exit 1
repro.out: Index: 0 updated, 1 created, 2 unchanged, 0 skipped     (no diff)
repro.err: File "...\src\okf_schema\okfkb\cli.py", line 277, in update
               click.echo(patch)
           UnicodeEncodeError: 'charmap' codec can't encode character '\u2192' in position 1284
$ okfkb update w --diff > base.out 2> base.err                # base, same input
exit 0
```

- A CJK title (`cjk_title`) does the same: base 0, head 1.
- Head with `PYTHONIOENCODING=utf-8`: exit 0, one hunk. `okf-schema kb update --diff` at head: exit 0.
- Cause: line 277 (`click.echo(patch)`, new in this change) prints file text; `src/okf_schema/okfkb/cli.py` does not reconfigure stdout and stderr to UTF-8 as `src/okf_schema/cli.py` lines 62-68 do. The new tests use `CliRunner`, which is UTF-8, so they cannot see it.
- Same cause, already at base: with a superseded link pending, `okfkb update --check` and `--diff` crash on the `→` of the `Superseded links` line, at base and at head, so item 3 and item 5 cannot be reached through `okfkb` in that setting. Fixing the encoding in `okfkb/cli.py` covers both.

## Item 6: after a real update, `--check` exits 0

SHA 927125b. `check_after_real` is exit 0 with `All files are properly linted.` in 19 of 20 cases. The exception is `chain` (Notes).

## Item 7: a real run is as before

SHA 927125b against base 43f2217, same input, output, exit code and resulting files compared.

- `okfkb update` (twice), `okfkb update --no-links`, `okf-schema kb update`: `basehead=0` in all 20 cases.
- `okf-schema index --path <kb>` (twice), `probe_index.py`, `evidence/index-base-head.txt`: `exits base=[0, 0] head=[0, 0] same-output=True same-files=True` in all 20 cases. (The `index` entry of `okfkb-probe.json` passed no `--path`, exit 2 on both sides: disregard it.)
- `okf-schema index --help` shows no `--check` or `--diff`.

## okfreq: unreadable base schema

SHA 927125b against base. `probe_okfreq.py`, `evidence/okfreq-base-schema.txt`, a copy of `examples/okfreq-examples`, `okfreq validate` and `okfreq lint`:

| `tiers/_schema/base.schema.yaml` | base | head |
|---|---|---|
| intact | exit 0 | exit 0, same output |
| not UTF-8 | exit 1, path only | exit 1, adds `(W17 ...: not valid UTF-8 (line 1, byte 0xe9))` |
| syntax error | exit 1, path only | exit 1, adds `(W17 ...: while parsing a flow sequence ...)` |
| impossible value | exit 1, path only | exit 1, adds `(W17 ...: month must be in 1..12)` |
| absent | exit 1, path only | exit 1, same line |

No file written in any run.

## Documentation, skills, requirements, changelog

SHA 927125b, `git diff 43f2217..927125b`: `kb-commands.md` (both options, output example, chain), `api.md`, `okfreq-cli.md`, `docs/spec/okf-kb.md`, docstrings of `update`, `update_bundle`, `index_bundle` with `versionchanged`, `skills/okfkb` (`SKILL.md` and reference), `skills/okfreq/references/operations.md`, scenario S6 of `SwRS-OKFSCHEMA-OKFKB-004` and text of `-OKFREQ-014` S6 with `@implements_req` and `@tests_req` markers, `requirements/tiers/log.md`, coverage map row, `CHANGELOG.md` `### Fix` under Unreleased and a `v0.23.0` heading (tag `v0.23.0` is 43f2217). `validation-codes.md` unchanged, its row stays true. The statement "`--diff` ... exits 0" in `kb-commands.md`, `SKILL.md` and S6 is false in the item 5 setting.

## Tests to have

SHA 927125b tests on 43f2217 sources. `probe_tests_on_base.py`, `evidence/new-tests-on-base.txt`: `23 failed, 2 passed`; the two passing are the guards (skipped index not counted, absent base schema). `tests/test_kb_update_dry_run.py` covers missing, stale, damaged, nested, superseded, non-UTF-8 index, both options together and apart, exit 1 for index alone and link alone.

## Claims of `work/pr-body.md`

A full pass does not judge the PR description; these are its claims as checked.

- Writes nothing, same for the API and `kb update`: true (item 1).
- `--check` one line per index, exit 1: true (items 3, 4).
- `--diff` shows index and link diffs and "still exits 0": false in the item 5 setting.
- `okfreq` `W17` cause: true.
- Real `okfkb update` and `okf-schema index` as before: true (item 7).
- Known gap, superseded chain: true (`chain`: after one real run `--check` exits 1, `concepts/b.md → concepts/c.md`).
- Known gap, `okfkb init` then `--check` exits 1, was 0: true (`init_only`: base exit 0, head exit 1, 0 after the first update).
- Known gap, `Would lint:` can list fewer than the real run lints: true (`link-alone.txt`: no `Would lint:` line, the real run prints `Linted 3 file(s).`; `--check` exit 1).

## Notes (not counted as failures)

- Item 6 and a chain: a real run moves a link one step, so `--check` still exits 1 once more. Meeting item 6 there needs either a change of what a real update writes (out of scope) or an exit 0 with a pending rewrite (against item 4). Documented in `kb-commands.md`, S6 and the PR's known gaps.
- False sentence, `skills/okfreq/references/operations.md` (added by this change): "The same line with no `W17` means the file is absent." An empty or comment-only `base.schema.yaml` that is present gives the line with no `W17`, at base and head (`evidence/okfreq-base-schema-not-a-schema.txt`). Worth correcting with the item 5 fix.
- Not mine and left in place: `C:/Users/gaeta/Projets/okf-schema.worktrees/cr138_edit.py` (handoff note), other files in `work/scratch/`.
- No image captured: the change is plain text output and file writes.
