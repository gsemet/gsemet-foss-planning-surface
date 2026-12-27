"""Write verify.md for 63b7f56: the claims judged here, and the carried ones with their old proof."""

import re
from pathlib import Path

work = Path(__file__).resolve().parents[1]
old = (work / "verifier/verify-c0b1cf7.md").read_text(encoding="utf-8")
claims = {}
for block in re.split(r"\n(?=C\d+ |## )", old):
    match = re.match(r"C(\d+) PASS \(c0b1cf7\)\. ", block)
    if match:
        claims[int(match[1])] = block[match.end():].strip()

same = ("the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests "
        "and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure")


def carried(number, why=same):
    return f"C{number} PASS, carried from c0b1cf7: {why}.\n{claims[number]}"


new = {}
new[13] = """C13 PASS (63b7f56). A failing write leaves the project unchanged, says so, and leaves no temporary file.
RO2: `verifier/probe_ro2.py <worktree> <scratch>` -> `verifier/evidence/probe_ro2.log`, real `okfreq` CLI on disposable git projects, files locked with `attrib +R`, TEMP redirected. Result line: `21 cases, 0 bad: []`.
- `okfreq move SwRS-DEMO-CORE-001 --scope export --path requirements --yes`, read-only source file, test file, `requirements/config.yml`, moved requirement, citing requirement, parent StRS, log, every file at once; and `--from bulk.yml` with the second removal refused after the first: each `exit 1`, `Error: ... Permission denied` (or `WinError 5`), `Nothing was changed.`, `changed: []`, `attributes changed on remaining files: []`, temporary folder empty.
- Success (nothing read-only; unrelated files read-only; bulk): `exit 0`, temporary folder empty.
- Old file held open: `exit 1`, `WinError 32`, `Nothing was changed.`, unchanged, temporary folder empty.
- Real SIGINT after settings, new file, requirement, source, removal, log, mapping, projection: each `exit 1`, `Error: Interrupted.\\nNothing was changed.`, `changed []`, `temp []`.
CI at 63b7f56 (`verifier/evidence/ci-63b7f56.log` and the job logs), Linux and Windows: `test_a_failed_write_leaves_the_project_unchanged` (8 steps), failed trace check, old ID still a requirement, interrupted move, and the four read-only tests: PASSED.
On Linux a read-only moved requirement does not refuse the removal, so the move succeeds (`test_a_read_only_moved_requirement`, success branch, PASSED): no write fails there."""

new[14] = """C14 PASS (63b7f56). The delta changes the rollback (`_delete`, `_put_back`). CI at 63b7f56, `preflight (3.12)` and `cross-platform (windows-latest)` logs: `PASSED ...::test_a_file_that_cannot_be_put_back_is_named_with_its_copy`, `PASSED ...::test_a_created_file_that_cannot_be_deleted_is_named`."""

new[15] = """C15 PASS (63b7f56). `gh pr checks 108 -R gsemet/okf-schema`: `preflight (3.12)`, `preflight (3.13)`, `cross-platform (windows-latest)`, `macos` pass. Job logs (`HEAD is now at fa29e83 Merge 63b7f56... into b40352d...`), extract in `verifier/evidence/ci-63b7f56.log`:
- Linux (3.12 and 3.13): `test_a_source_file_keeps_its_bytes[lf|crlf|mixed|bom|not_utf8]`, `test_requirement_files_keep_their_line_endings`, `test_a_source_file_keeps_its_mode` (executable bit), `test_a_linked_source_file_stays_a_link`: all PASSED; 151 move tests passed, none skipped; `2818 passed, 77 skipped`.
- Windows: the same byte, line ending and link cases PASSED; only `test_a_source_file_keeps_its_mode` skipped (`Windows has no executable bit`); `2878 passed, 17 skipped`."""

new[16] = """C16 PASS (63b7f56). `verifier/c16c.py` -> `verifier/evidence/c16c.log`, prepared project: baseline `validate` exit 0, 3 warnings (W006, two W007); after `move --yes`, `update-coverage`, `lint`: `validate` exit 0, 0 errors, the same three (W007 now under the new ID) plus `W2 tiers/log.md`; `update-coverage --check` `0 files would change` exit 0; `lint --check` `0 indexes would change` exit 0.
Note, outside this claim's proof: on the repository copy of C17 (`verifier/evidence/c16b.log`, baseline 0 warnings), the same commands exit 0 and add the five `W2 tiers/log.md` and one `W008`: the moved `SwRS-OKFSCHEMA-CORE-010` has a `known_deviation` and scope `okfreq` follows no standard. The move keeps the field, as section 2 asks, and W008 (a check that came with the base, not in the specification) is right about the result; the preview does not announce it."""

new[17] = """C17 PASS (63b7f56). `verifier/c17b.py <worktree> <scratch>` -> `verifier/evidence/c17b.log`, copy of the head made with `git archive` and `git init` (without `skills-evals/results`, `.github/changes`: paths too long; `git grep` finds no marker of the old ID there). `old-ID markers before: 28`; `okfreq move SwRS-OKFSCHEMA-CORE-010 --scope okfreq --path requirements --yes` -> `SwRS-OKFSCHEMA-OKFREQ-025`, `Trace check: OK: 45 requirements before, 45 after, 1 mapped`; `old-ID markers after: 0; new-ID ... 28`; `same files, verbs, fragments and numbers: True`; `docs/source/explanation/project-feature-coverage.md:49` listed; `worktree status after: b''`."""

new[18] = """C18 PASS (63b7f56). `git grep -i -E "(never|not|cannot|must not)...(renumber|change ... ID|rename ... ID)"` over `skills`, `src/okf_schema/data`, `docs`, `README.md`, guideline copies and example: hits on requirement IDs name `okfreq move`; the others are scenario IDs (`SKILL.md:314`, `okf-rec.md:710`, guideline line 339/341), the settings line `operations.md:221` and the notes at `okfreq-cli.md:543`, `examples/okfreq-examples/README.md:153`. `git grep -c "An id is never reused and is not renumbered when a path is reordered or removed"`: 1 in each of the three guideline copies, at HEAD and at b40352d. CI logs: `test_public_specs` 216, `test_skill_resources` 28, `test_shipped_files` 24 PASSED."""

new[22] = """C22 PASS (63b7f56). `work/gates/20261227-104534.log`, first line `gate CR-128 ... head 63b7f566fc1fc1b72d0d83131e5111d4d1b36ed4`, `$ just preflight`, `2878 passed, 17 skipped`, `0 files would change`, `0 indexes would change`, last `result: pass at 63b7f56...`; `chantier handoff CR-128`: `[x] long gate passed`. `git status --short` after it: empty, so preflight's generated files (`cz changelog`, examples, guideline) equal the committed ones: the two new `CHANGELOG.md` lines are the generator's output, not a hand edit (specification section 6). `SwRS-OKFSCHEMA-OKFREQ-022` links: as at c0b1cf7 (`cli.py`, `move.py`; `tests/test_okfreq_move.py`)."""

why = {
    20: "the gate at 63b7f56 ran `just refresh-okfreq-examples` once and left no diff; "
        "`test_okfreq_showcase_runs_in_an_empty_project` (19 outcomes, `move_requirement` among them) PASSED; "
        "the second run is carried, the delta does not touch the example",
    19: "the delta touches no skill file; `test_skill_resources` PASSED at 63b7f56",
    21: "`git diff --stat b40352d..63b7f56 -- tests` still leaves `test_okfreq.py` untouched; the delta touches neither allocation, `retired_ids` nor the log entry",
    27: "the delta touches no document of the layouts",
}

parts = ["""# Verification of CR-128

Result: VERIFIED
Head: 63b7f566fc1fc1b72d0d83131e5111d4d1b36ed4
open: none

## Judged at 63b7f56

Windows, Python 3.12, plus the CI logs of PR 108 for Linux. No test suite, lint or type check run here.
"""]
for number in (13, 14, 15, 16, 17, 18, 22):
    parts.append(new[number] + "\n")
parts.append("## Carried claims\n")
for number in [*range(1, 13), 19, 20, 21, *range(23, 28)]:
    parts.append(carried(number, why.get(number, same)) + "\n")
start = old.index("## Proof used below")
end = old.index("## C13")
proof = old[start:end].replace("## Proof used below", "## Proof names used by the carried claims (files and logs of c0b1cf7)")
proof = proof.replace("All claims are judged at", "These ran at")
parts.append(proof.strip() + "\n")
(work / "verify.md").write_text("\n".join(parts), encoding="utf-8", newline="\n")
