# CR-129 verification: okfreq purge

Result: VERIFIED. C1-C29 hold at the pushed head (draft PR 114). No product failure found.
Head: 30db8d203280d7549eb2cb6e03c971f3a1a11e8c
open: none
Stop met and reported: a "Filename too long" error on an optional scratch copy (see Notes).

## How

Every claim below is judged at 30db8d2. Paths are relative to this `work/` folder.
The CLI is the worktree's `okfreq` (Python 3.12) on git-initialized disposable projects.
"Unchanged" means every file of the project compared byte for byte.
Scripts are `verifier/probe_*.py`, `inject.py` and `count_opens.py`; transcripts are in `verifier/evidence/`.
Before and after (base c8af681): `verifier/evidence/before-after.md`, 8 checks, 0 failed.
`okfreq purge` on the base gives `Error: No such command 'purge'.`, exit 2.

Gate: `gates/20261227-135704.log`, first line `gate CR-129 ... head 30db8d203280d7549eb2cb6e03c971f3a1a11e8c`, last line `result: pass at 30db8d2...`.
`chantier handoff CR-129`: long gate passed.
Forge checks at head 30db8d203280d7549eb2cb6e03c971f3a1a11e8c (`gh pr checks 114`, run 52115723759): `preflight (3.12)`, `preflight (3.13)`, `cross-platform (windows-latest)` and `macos` pass; `publish-requirements-site` and `tag-release` skipped.

## Claims

C1: VERIFIED (30db8d2). `okfreq purge --path requirements` prints the exact text of section 5, exit 0, empty stderr, project unchanged. `evidence/demo.log`.

C2: VERIFIED (30db8d2). `okfreq purge --yes` removes exactly the two superseded and one deprecated files; draft, proposed and approved stay. `evidence/demo.log`.

C3: VERIFIED (30db8d2). `--scope export`, `--scope EXPORT` and `--scope Core` each purge that scope only. `evidence/demo.log`.

C4: VERIFIED (30db8d2). Purged IDs are in `retired_ids`, `config.yml` comments and other lines are kept; after purging the highest export number 002, `okfreq new` gives 003. `evidence/demo.log`.

C5: VERIFIED (30db8d2). `tiers/log.md` keeps its former lines byte for byte and gains one entry with the text of section 4, for three purged requirements. `evidence/demo.log`.

C6: VERIFIED (30db8d2). The `trace-compare` mapping reader reads the file; it holds exactly the purged IDs in each of the seven chain cases. `evidence/refusals.log`.

C7: VERIFIED (30db8d2). `requirements/mappings/purge-2026-12-27-1.yml`, then `-2`; `--mapping` writes YAML or JSON there; an existing file gives `Error: taken.yml already exists; choose another name.`, exit 1, unchanged. `evidence/demo.log`.

C8: VERIFIED (30db8d2). Each relation field, two frontmatter texts, and plain, scenario, code-block and link citations in a body each give the exact message, exit 1, unchanged, with and without `--yes`. `evidence/refusals.log`.

C9: VERIFIED (30db8d2). Each marker verb and a verb its folder does not count block (`verifier/matrix-r1.md`, default and custom keywords). A marker on an StRS blocks: `cannot purge StRS-DEMO-CORE-002 (no replacement): markers in src/export.py:4`, `evidence/refusals.log`.

C10: VERIFIED (30db8d2). A citation between purged requirements, `derived_by`, `supersedes`, Links, `external_id`, a web address and a longer ID do not block; the doc is listed with file and line. `external_id` and URL mentions are listed too, as `okfreq move` does. `evidence/refusals.log`, `evidence/c10.log` (4 checks, 0 failed).

C11: VERIFIED (30db8d2). Two blocked requirements: both blocks printed, the free third is not deleted, with and without `--yes`. `evidence/refusals.log`.

C12: VERIFIED (30db8d2). The replacing requirements keep every byte but `supersedes`, `derived_by` and Links; the approved one keeps `approved_by` and `approved_at`; the preview lists it with no mark and the log entry does not name it. `evidence/demo.log`.

C13: VERIFIED (30db8d2). After a purge: `update-coverage`, `lint`, `validate`, `update-coverage --check` and `lint --check` exit 0; finding codes W006 before and after; with a link in the log the only new ones are W2 on `tiers/log.md`. `evidence/demo.log`. Seen: the first `okfreq lint` also prints W2 for the stale links of `index.md`, then regenerates it, and no later command reports them; `okfreq` core lint code is not changed by this CR.

C14: VERIFIED (30db8d2). `okfreq trace-compare before.json after.json --mapping <written file>`: `OK: 9 requirements before, 6 after, 3 mapped`, exit 0. `evidence/demo.log`.

C15: VERIFIED (30db8d2). `superseded_by` absent or naming nothing, cycle, existing mapping file and a junction leaving the project each refused with their message, exit 1, unchanged. `evidence/refusals.log` (63 checks, 0 failed).

C16: VERIFIED (30db8d2). Injected failures at settings, mapping, requirement, log and deletion, a failed trace check, a leftover ID and Ctrl-C: exit 1, `Nothing was changed.`, unchanged, no temporary file left. A file that cannot be put back is named with its copy. `evidence/failures.log` (40 checks, 0 failed).

C17: VERIFIED (30db8d2). `retired_ids` and the mapping file are on disk before the first deletion; a second `okfreq purge --yes` finishes a project left half done and adds no ID twice. `evidence/failures.log`.

C18: VERIFIED (30db8d2). Nothing to purge: the exact line, exit 0, unchanged, with and without `--yes` (`evidence/demo.log`). On this repository, `okfreq purge --path requirements`, then with `--yes`: `No superseded or deprecated requirement to purge.`, exit 0, `git status` clean (`evidence/c18-repository.log`).

C19: VERIFIED (30db8d2). Default and custom lifecycle field and keywords: purged, and blocked by a marker; `archived` never purged. `verifier/matrix-r1.md`, logs `verifier/matrix-r1-c19-default.log` (98 checks, 0 failed) and `verifier/matrix-r1-c19-custom.log` (99, 0).

C20: VERIFIED (30db8d2). Windows: a held or read-only file gives exit 1, `[WinError 32]` or `[WinError 5]`, `Nothing was changed.`, unchanged (`verifier/matrix-r1.md`, 24 checks, 0 failed); CI `cross-platform (windows-latest)` passed `test_an_open_requirement_file_changes_nothing`. Linux: CI `preflight` 3.12 and 3.13 passed `test_a_folder_that_refuses_deletion_changes_nothing`. `evidence/c20-ci.log`.

C21: VERIFIED (30db8d2). 1336 requirements with 672 retired: preview and `--yes` succeed (`1336 requirements before, 664 after, 672 mapped`); each kind of project file is opened as often as with one retired. `evidence/c21-scale.log` (8 checks, 0 failed).

C22: VERIFIED (30db8d2). 18 shipped and section 8 files searched: no stale text; the guideline, `okfreq-cli.md` and `operations.md` name `retire`, `move` and `purge`; the last two say `archived` is not purged (`evidence/c22-docs.log`, 11 checks, 0 failed). CI 3.12 job: the three shipped-file test files, 268 passed, 0 failed or skipped.

C23: VERIFIED (30db8d2). `okfreq install-skills <disposable folder>`: the procedure, the seven refusals and the recovery are in `operations.md`, reached from `SKILL.md`; 16 relative links resolve inside; none points to `docs/` or `src/`. `evidence/c23-skills.log` (20 checks, 0 failed).

C24: VERIFIED (30db8d2). `just refresh-okfreq-examples` on the clean committed head: exit 0, showcase prints `"purge_retired": "refused while a marker cites one; then purged with a mapping; no number is reused"`, 4 example tests pass, then `git status --short` and `git diff --stat` are empty: this run after the committed one leaves no diff. `evidence/c24-refresh.log`.

C25: VERIFIED (30db8d2). `git diff c8af681..30db8d2 -- tests/test_okfreq.py tests/test_okfreq_move.py` is empty; CI 3.12 job: move tests 151 passed, retire tests 17 passed, none failed or skipped.

C26: VERIFIED (30db8d2). The gate log above passes `just preflight` (3011 passed, 19 skipped). SwRS-OKFSCHEMA-OKFREQ-025 is linked to `cli.py` and `purge.py` (implemented) and `tests/test_okfreq_purge.py`, `tests/test_examples.py` (tested); `okfreq trace . --json` shows no warning for it. The generated requirement diffs were read.

C27: VERIFIED (30db8d2). `--scope core` with a citing `export` requirement blocks, then `export` first or every scope succeeds; `archived` citer blocks; with `replaced_by`, the mapping holds the chain end or `null`, others in preview and YAML comment, valid `.json`. `evidence/refusals.log`, `evidence/demo.log`.

C28: VERIFIED (30db8d2). Chain A, B, C left by a really killed run: preview shows A `(superseded, no replacement in force)`; the second `--yes` exits 0, its mapping holds only A `null`, the first is unchanged; without B in `retired_ids` the run is refused with the message of section 6. `evidence/failures.log`.

C29: VERIFIED (30db8d2). `--scope legacy` purges its retired requirements; an unknown scope is refused with both lists, or the first alone. `evidence/refusals.log`.

## Also checked

LF, CRLF and CRLF with a byte order mark: the purge keeps line endings and marks of the files it rewrites. `evidence/bytes.log` (33 checks, 0 failed).

## Notes

A long path, met while preparing an optional copy of the whole tree under `scratch/c24/` (`git add -A`), reported to the Driver as the scratch topic asks:

```text
error: open("skills-evals/results/iteration-30.06.26-20.12/bootstrap-knowledge-base/with_skill/workspace/cells/cell-aging.md"): Filename too long
error: unable to index file 'skills-evals/results/iteration-30.06.26-20.12/bootstrap-knowledge-base/with_skill/workspace/cells/cell-aging.md'
fatal: adding files failed
```

The copy was removed and no shorter folder was tried. C24 is proved by the recipe run in the worktree, which is inside `writes:`.

One cleanup command was refused by the host: `Dangerous rm operation on possibly-empty variable path: "$S"/*-stdout.txt`. It did not run; the same items were then removed by literal path, as the refusal allows. `scratch/` keeps only the two inspector patches.

The worktree has no changed or untracked file.
