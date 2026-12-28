# Verify CR-137: Unreadable files and impossible dates give an error, not a traceback

Result: VERIFIED
Head: 2b14e9edf0cc5e1bb4b04f8e9ddb1e55261c15b2
open: none

## How the claims were proved

- Judged SHA of every claim: `2b14e9edf0cc5e1bb4b04f8e9ddb1e55261c15b2` (PR 121 head, worktree clean). "base" is `a1b286d` (origin/main).
- Real CLIs `okf-schema`, `okfkb`, `okfreq` of the worktree's `.venv`, on disposable bundles with files written by the verifier. Base: the same executables with `PYTHONPATH` set to the `a1b286d` sources.
- Probe scripts: `verifier/probes/` (see its `README.txt`). Before and after: `verifier/evidence/before-after.md`.
- Reading a cell: `x1` exit code, `TB` traceback, `b:` the base, `<bundle>` the disposable folder, `/E1` an E1 was printed.

## Claims

C1: VERIFIED. `okf-schema validate --path kb` (probes/c1c2.py): bad byte on line 3 (fm.md) and line 9 (body.md), `when: 2026-13-45`, one warned concept. Exit 1, no traceback, nothing written; base: traceback.

```
ERROR   [E1] File '<bundle>\kb\body.md' is not valid UTF-8 (line 9, byte 0xe9), so nothing in it was read. Fix: save the file as UTF-8.
ERROR   [E1] File '<bundle>\kb\date.md' has frontmatter that cannot be read: month must be in 1..12. Fix: correct the value.
ERROR   [E1] File '<bundle>\kb\fm.md' is not valid UTF-8 (line 3, byte 0xe9), so nothing in it was read. Fix: save the file as UTF-8.
WARNING [W3] No provenance timestamp in '<bundle>\kb\warned.md'. ...
WARNING [W2] Broken cross-link 'nowhere.md' in '<bundle>\kb\warned.md': ...
Validation failed: 3 error(s), 2 warning(s).
```

C2: VERIFIED. Same command, a UTF-16 file, `2026-01-01T25:00:00`, a quoted `"2026-13-45"`. Exit 1; quoted.md gets only W3; base: traceback.

```
ERROR   [E1] File '<bundle>\kb\time.md' has frontmatter that cannot be read: hour must be in 0..23. Fix: correct the value.
ERROR   [E1] File '<bundle>\kb\utf16.md' is not valid UTF-8 (line 1, byte 0xff), so nothing in it was read. Fix: save the file as UTF-8.
Validation failed: 2 error(s), 2 warning(s).
```

C3: VERIFIED. `validate`, `lint`, `okfkb validate`, `okfkb update` with a root `index.md`, a nested `index.md` and a `log.md` broken (probes/reserved.py, 342 runs, head and base). No head traceback.

```
                        validate      lint          okfkb validate  okfkb update
*-latin1, *-utf16 (6)   x1 E1x1       x0 E1x1       x1 E1x1         x0 E1x1        b: TB
root-index-date         x0 W25 b:x0   x0 W25 b:x0   x1 W25 b:x1     x0 W25 b:x0
sub-index-date          x1 E3  b:x1   x0 E3  b:TB   x1 E3  b:x1     x0 E3  b:TB
log-date                x1 E3  b:x1   x0 E3  b:TB   x1 E3  b:x1     x0 E3  b:TB
```

C4: VERIFIED. Each row of the command table, five faults (bad byte in frontmatter, in body, UTF-16, date, time), clean and invalid YAML, with pending lint work (probes/table.py, table_check.py, nopending.py, vmd.py). No head traceback; new E1 lines on stderr only.

```
command (all five faults)              head                      invalid YAML      base on the five faults
okf-schema validate, validate-md       x1/E1                     x1/E1             TB
lint / --check / --diff (pending)      x0 / x1 / x0, /E1         x0 / x1 / x0      TB
list, index, backlinks                 x0/E1                     x0                x0 on bytes (silent), TB on date
stats                                  x0/E1                     x0                TB
trust, on the file                     bytes x2 one Error: line; date x0 "trust: unverified" /E1        x0      x2; TB
show                                   x0, output equal to base  x0                x0
okfkb validate                         x1/E1                     x1/E1             TB
okfkb update / --check / --diff        x0 / x1 / x0, /E1         x0 / x1 / x0      TB
okfkb search (json, paths), read, query  x0/E1, others' results  x0                x0 on bytes, x1 on date
okfkb get, on the file (path, stem)    x1/E1, stdout empty       x0                x1
okf-schema kb validate / search        x1/E1 / x0/E1             x1/E1 / x0        TB / x0, x0 bytes and date
```

`search --format json` and `query` json: "stdout parses, 5 item(s); stderr E1 lines=1" for all five. `list` shows `concepts/broken.md    Broken`; `stats` counts 6 concepts. No pending work: `--check`/`--diff` exit 0 for date/time; for non-UTF-8 `--check` exits 1 because the backlinks recomputed without the file are pending, `--diff` 0.
`validate-md --input=kb/concepts/**/*.md`: clean x0, invalid YAML x1, five faults x1 with E1 (lines 3, 15, 1, none, none); root index not an input: x0, no finding; `index.md`, `log.md`, `sub/index.md` as inputs: x1 E1 (base TB).

C5: VERIFIED. SHA-1 of every file before and after `lint`, `lint --check`, `lint --diff`, `index`, `okfkb update`, `--check`, `--diff` (table.py, reserved.py, then a check on their results).

```
lint          u8-fm written=['kb/concepts/good.md', 'kb/concepts/pending.md', 'kb/concepts/target.md']
lint --check  u8-fm written=[]        lint --diff  u8-fm written=[]
index         u8-fm written=['kb/concepts/index.md']
concepts/broken.md written by none of these commands, five faults
reserved non-UTF-8 file rewritten at head: []
```

C6: VERIFIED. `index` and `lint` with a latin-1 byte added to `broken.md`, then saved as UTF-8 (probes/api_probe.py).

```
start    ['- [Broken](broken.md) — About broken  [Concept]'] ['backlinks: [concepts/broken.md]']
index 0, lint 0, both with E1 (line 4, byte 0xe9)
latin-1  ['- [Broken](broken.md)'] ['backlinks: []']
index 0, lint 0
restored ['- [Broken](broken.md) — About broken café  [Concept]'] ['backlinks: [concepts/broken.md]']
```

C7: VERIFIED. 30 `okfreq` commands, head and base, a requirement document broken as latin-1, UTF-16, date, time (probes/req_probe.py, req_check.py). 28 refuse with one `Error:` line, exit 1, stdout empty, nothing written; the same set as for invalid YAML. `scope` and `init --force` read no requirement.

```
refusals that are not one Error line, exit 1, nothing written: []
doc:latin1|validate head x1 written=0 Error: <bundle>/.../tiers/swrs/SwRS-default-001.md: missing or invalid mapping frontmatter: not valid UTF-8 (line 54, byte 0xe9); save the file as UTF-8. Every .md file under tiers/ is a requirement. ...
doc:latin1|validate base x1 TB written=0 UnicodeDecodeError
```

C8: VERIFIED. Same probe, `tiers/log.md`, `tiers/index.md`, a sub `index.md` not UTF-8: `validate` (also `--json`, `--check-links`), `lint`, `--check`, `--diff`, `status`, `generate-report` (3 forms), and `retire` for the log: one `Error: E1 <path>: ...` line, exit 1, nothing written.

```
log:latin1|validate head x1 written=0 Error: E1 <bundle>/.../tiers/log.md: File '...' is not valid UTF-8 (line 5, byte 0xe9), so nothing in it was read. Fix: save the file as UTF-8.
log:latin1 retire head 1 written=[]
log:latin1 retire base 1 tb written=['.../config.yml', '.../tiers/swrs/SwRS-default-002.md']
```

`move --yes`, `purge --yes` with such a log keep the old bytes and append their entry, the same as base (probes/logbytes.py).

C9: VERIFIED. `okfreq in-file` on latin-1 and UTF-16 files, `okfreq init --force` on a latin-1 installed guideline (probes/src_probe.py, req_probe.py). Nothing written.

```
in-file latin1 head x1 Error: File 'req.md' is not valid UTF-8 (line 54, byte 0xe9), so nothing in it was read. Fix: save the file as UTF-8.     base x1 TB
in-file utf16  head x1 Error: File 'req.md' is not valid UTF-8 (line 1, byte 0xff), ...                                                          base x1 TB
guideline:latin1|init --force head x1 written=0 Error: File '<bundle>/.../requirements.guidelines.md' is not valid UTF-8 (line 430, byte 0xe9), ...   base TB
```

C10: VERIFIED. Each row of the schema and configuration table (probes/schemas.py, schemas_check.py, derive.py, req_probe.py, src_probe.py). Exit codes equal those of a syntax error; no head traceback; no schema file rewritten.

```
config.yml latin1/utf16/date/time: 25 commands x1, nothing written
  config:date|lint Error: invalid configuration: <bundle>/.../config.yml: month must be in 1..12; correct the value      (base TB)
import, config-merge SOURCE, four faults: x1  Error: invalid configuration: other.yml: <cause>      (syntax x1; base TB)
type schema json/json5/yaml/yml, four faults: validate x0 W17, --strict x1, lint x0, --check x1, index x0, kb validate x1, kb update x0  (= syntax)
$ref'd common.yaml/json: x1 E4 Unresolvable (= syntax)
Base.schema.yaml: W17, validate x1, kb update x0 (= syntax at head); derives_to left as written, recomputed after repair
okfreq type schema: Error: missing requirement schema for type SwRS: ... (W17 ...: not valid UTF-8 (line 52, byte 0xe9))
okfreq base.schema.yaml: Error: missing requirement schema: <path>   (= syntax)
```

C11: VERIFIED. Head compared with base `a1b286d`.

```
show head==base (code,out,err): u8-fm, u8-body, utf16, date, time: True
trust on non-UTF-8: x2, one 'Error: Concept file is not valid UTF-8: ...' line (b:x2)
clean commands with head!=base: []          yaml commands with head!=base: []
BOM in concept, index.md, log.md, sub index, schema x validate, lint, index, list, kb update, kb get: 30 of 30 SAME
same stem in two folders, okfkb get: head == base
```

C12: VERIFIED. Python calls on such a bundle, latin-1, UTF-16, date, time (probes/api_probe.py, api_root.py; imported from the worktree's `src`). `validate_bundle`, `list_bundle`, `index_bundle`, `lint_bundle`, `format_bundle`, `stats_bundle`, `search_bundle`, `update_bundle` (and `validate_markdown_files`, `graph_bundle`, `backlinks_bundle`, `rewrite_superseded_links`): all `ok`, broken bytes kept.

```
validate_bundle   ok errors=['E1', 'E1', 'E1']; wrote 0; broken bytes kept=True      (latin1)
show_bundle       RAISED UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 28
```

C13: VERIFIED. `validate_bundle` at head on the shipped bundles (probes/api_probe.py).

```
requirements/tiers                            E1=0 errors=0
examples/ai-llm-knowledge-base                E1=0 errors=0
examples/okfkb-hw-knowledge-base              E1=0 errors=0
examples/okfreq-examples/requirements/tiers   E1=0 errors=0
every .md under examples/ and requirements/tiers: 93 files, unreadable: []
```

C14: VERIFIED. `git diff a1b286d 2b14e9e -- docs skills requirements/tiers`, read against C4, C7, C10: exit codes, streams and messages match; the `api.md` function list matches C12. `tests/test_public_specs.py` in the gate log:

```
[gw2] PASSED tests/test_public_specs.py::test_an_invalid_example_gives_exactly_the_codes_it_names[schema-invalid-unreadable-frontmatter]
[gw2] PASSED tests/test_public_specs.py::test_an_invalid_example_gives_exactly_the_codes_it_names[schema-invalid-impossible-date]
docs (kb-commands, cli): | `get` on that file | `E1`, no content | 1 |   | `search`, `read`, `query` | `E1`, ... | 0 |
```

Wording note, not a failure: the introduction of the new `okfreq-cli.md` section says nothing is written; `move` and `purge` still run with a non-UTF-8 log, as its table and the specification say.

C15: VERIFIED. Long gate at this head (`work/gates/20261228-064212.log`, not rerun), and the forge's checks.

```
gate CR-137 branch chantier/batch-04/cr-137-unreadable-files-and-impossible-dates-gi head 2b14e9edf0cc5e1bb4b04f8e9ddb1e55261c15b2
$ just preflight  [preflight]
okfreq lint requirements --check --check-links --project-root .     (0 indexes would change)
okfreq update-coverage requirements --check                         (0 files would change)
3377 passed, 20 skipped in 1224.52s
result: pass at 2b14e9edf0cc5e1bb4b04f8e9ddb1e55261c15b2
$ gh pr checks 121   (headRefOid 2b14e9e..., OPEN, MERGEABLE)
preflight (3.12) pass   preflight (3.13) pass   cross-platform (windows-latest) pass   macos pass
publish-requirements-site skipping   tag-release skipping
```

## Also asked

`sphinx-build -W` of `docs/source` at the head: clean. Built from scratch by the verifier (`python -m sphinx -W -E -q -b html`, output in the scratch folder): no output, `exit=0`, worktree still clean. The gate log also has `sphinx-build -W` and `build succeeded.`

Known gaps of `pr-body.md`, both true and the same on the base:

1. `okfkb update --check` and `--diff` write `index.md` files (probes/gap1.py). Invalid YAML: `head x0 written=['kb/concepts/index.md']`, `base x0 written=['kb/concepts/index.md']`. The unreadable file keeps its bytes; on the five new faults the base has a traceback.
2. Unreadable `tiers/_schema/base.schema.yaml`: no `(W17 ...)`. Syntax error: head and base both `Error: missing requirement schema: <path>`; latin-1 and date give the same line at head (base: traceback).
