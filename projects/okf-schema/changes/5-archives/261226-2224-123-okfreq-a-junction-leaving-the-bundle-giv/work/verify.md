# CR-123 verification, full pass

Result: VERIFIED. C1 to C15 hold; the claims of `pr-body.md` hold.
Head: c3f2234d94c20c545a8cb41a676c1ed05e808a7a
open: none

Paths are relative to this folder. `<S>` is a scratch repository, removed after each run.

## Proof sources

- Own probe at c3f2234: `uv run --no-project --python 3.12 python -I verifier/c7-c11-c12-probe.py`, output `verifier/c7-c11-c12.log`, `FAILS: 0`. It runs the package exported from the head; installed `core.py`, `cli.py` and `utils.py` equal the head's blobs, Python 3.12.10 and 3.13.18 (log 1, 99).
- Matrix probe at cfd4270: `verifier/matrix-r2.log`, script `verifier/matrix-r2-probe.py`, `FAILS: 0`, 102 cells `ok`. `git diff --stat cfd4270..c3f2234`: `CHANGELOG.md | 6 ++++++`, 1 file.
- CI at c3f2234: `gh pr checks 101`: preflight (3.12), preflight (3.13), cross-platform (windows-latest), macos all `pass`. Job log extract: `verifier/evidence/ci-boundary-tests.txt`.
- Long gate at c3f2234: `gates/20261226-195257.log`, line 1 `gate CR-123 ... head c3f2234d94c20c545a8cb41a676c1ed05e808a7a`, last line `result: pass at c3f2234d...`. `handoff CR-123`: `[x] long gate passed`.

## Claims

C1 PASS, carried from cfd4270: only CHANGELOG.md changed since. 3.12, junction `tiers/swrs/ext`, 14 commands: exit 2, exact message with `swrs/ext`, no frontmatter error, no traceback (`matrix-r2.log` 25-53).

C2 PASS, carried from cfd4270: same reason. 3.13, junction, the same (`matrix-r2.log` 152-180).

C3 PASS. Windows, carried from cfd4270: directory symbolic link, 3.12 and 3.13, same message and code (`matrix-r2.log` 55-83, 182-210). Linux, judged at c3f2234: the CI preflight jobs (merge of c3f2234 into 5bfe42a, Python 3.12 and 3.13) ran the tests; each shows 70 boundary tests `PASSED` with a symbolic link and 0 skipped, the 14 `[symlink-...]` commands among them. The 70 junction cases are skipped there, as the host matrix expects. Windows CI: 70 junction and 70 symlink `PASSED`, none skipped.

C4 PASS, carried from cfd4270: same reason as C1. Every link cell prints the refusal alone with a non-UTF-8 file behind the link, which makes 5bfe42a crash (`UnicodeDecodeError`, log 18-23); no output names `SwRS-default-099`. Shown by behaviour, no file-open trace.

C5 PASS, carried from cfd4270: same reason. Every link cell `unchanged=True dist=False`, `generate-report` with no option included (`matrix-r2.log` 35, 65, 162, 192).

C6 PASS, carried from cfd4270: same reason. Junction at `tiers/_schema`, 3.12 and 3.13, refused with `_schema`, nothing changed (`matrix-r2.log` 85-113, 212-240).

C7 PASS (c3f2234): `c7-c11-c12.log` 9-38, 107-136. A SwRS with its `id:` line removed, with a junction and with a symbolic link, 3.12 and 3.13, for `validate`, `validate --json`, `lint`, `lint --check`, `lint --diff`:
- with the link: exit 2, standard error is the refusal line only, no "requirement ID", nothing changed;
- link removed: exit 1, `SwRS-default-002.md: missing or invalid requirement ID. ...`.

C8 PASS, carried from cfd4270: same reason as C1. Junction and symbolic link `tiers/alias` to `tiers/swrs` and to an empty `tiers/spare`: `validate`, `index`, `trace` identical to 5bfe42a in exit code, output and file changes (`matrix-r2.log` 115-127, 242-254).

C9 PASS, carried from cfd4270: same reason. Root or `tiers/` reached through a junction: all commands exit 0, `validate` and `index` among them (`matrix-r2.log` 129-131, 256-258).

C10 PASS, carried from cfd4270: same reason. `validate --json` exits 2; standard output is `{"errors": [<refusal>], "warnings": [], "infos": [], "requirements": 0}` (`matrix-r2.log` 41-50).

C11 PASS (c3f2234): `c7-c11-c12.log` 39-76, 137-174. Symbolic link `tiers/swrs/SwRS-default-099.md` to a file outside, target a valid requirement and then a non-UTF-8 file, 3.12 and 3.13: `validate`, `trace`, `index`, the 11 other commands and `validate --json` exit 2 with `Error: <S>\c\requirements\tiers: Concept path is outside the bundle: swrs/SwRS-default-099.md (bundle: ...). Copy the content into the bundle, or remove the link.`, nothing written, no traceback. 60 cells true, 0 false. Linux: CI `test_okfreq_a_requirement_file_that_is_a_link_to_the_outside_is_refused` PASSED.

C12 PASS (c3f2234): `c7-c11-c12.log` 77-90, 175-188. Junction and directory symbolic link, 3.12 and 3.13: `load_requirements raised BundleBoundaryError Concept path is outside the bundle: swrs/ext`, `validate_requirements raised BundleBoundaryError ...`. Without a link: they return 3 requirements and 0 findings.

C13 PASS (c3f2234): `git rev-parse origin/main:src/okf_schema/_internal/utils.py HEAD:...` gives `1947b279...` twice (unchanged). `git grep "ensure_self_contained("` in `okfreq/*.py`: one call, `core.py:1717`, before the glob. No `is_junction`, `is_symlink`, `islink` or `realpath` in `okfreq`; the only `is_relative_to` calls (`navigation.py` 77-99) check configured tier folders and the diff changes only a docstring there.

C14 PASS (c3f2234): searched the section 4 files for "still work", "still load", "exit status unchanged", "count(ed) it/as", "exit(s) with 0", "hides the refusal", "beside another", "as before", "reported as one of". No hit states the old behaviour (the two `cli.py` hits are `versionchanged` notes saying what it replaced; the others are unrelated). `okf-rec.md` has one table row, the 14 commands, exit 2. `test_the_okfreq_boundary_rows_of_the_specification_hold` reads that table and PASSED in the gate and in the three CI jobs listed.

C15 PASS (c3f2234): long gate `just preflight` pass (log above, `2468 passed, 16 skipped`). Same log: `okfreq lint requirements --check --check-links --project-root .`: `0 indexes would change`, `0 requirement OKF projections would change`; `okfreq update-coverage requirements --check`: `0 files would change`. Not rerun.

## Claims of pr-body.md (c3f2234)

- Check reused and called before listing: C13. 14 commands, nothing read or written: C1 to C6.
- "used to work" with a symbolic link: `verifier/base-symlink-probe.py` at 5bfe42a, `verifier/base-symlink.log`: `index`, `search`, `trace`, `status`, `graph`, `update-coverage`, `generate-report`, `new strs`, `new swrs`, `archive`, `retire`, `supersede` all `exit=0 refusal=False`.
- File link refused: C11. Refusal alone and JSON: C7, C10. Raises, not a `RequirementError`: C12 (`is RequirementError subclass: False`). Inside link unchanged: C8.
- `is_boundary_finding` removed: `git grep` finds no use at the head; at origin/main only `core.py` and `cli.py` held it.
- `generate-report` with no option still creates `dist/` on success: exit 0, three files (`c7-c11-c12.log` 92, 190). None on a refusal: C5.
- Dot-name limit: a junction at `tiers/swrs/.ext` or `tiers/.hidden/ext` still gives exit 1 with the frontmatter error (log 93-94, 191-192); `okf-rec.md` and `okfreq-cli.md` state the limit.
- Command-line errors keep their code with the link (log 95-98, 193-196).
- Version: `cz bump --get-next --yes` at the head: `0.21.1`. `pyproject.toml`: `major_version_zero = false`, bump map `^.+!` = MAJOR, so a marker gives 1.0.0 (read from the config, not run). The commit `cfd4270` has no `!` and no `BREAKING CHANGE:`; the commit guideline (lines 32-33) asks for both.
- `just preflight` at c3f2234 and docs built with `-W`: the gate log (`build succeeded`).
- Human decisions match `../02-answers.md`.
