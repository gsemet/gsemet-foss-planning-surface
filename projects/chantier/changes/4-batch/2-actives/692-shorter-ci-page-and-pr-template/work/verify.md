# CR-692 verification

Result: VERIFIED (C1 to C10, and the `elsewhere:` line added beyond the specification)
Head: 129930463329c37f593bb51de5f1b95b2da1904e
open: none

Base of the comparisons: f3b8c6815ef99757d4789b82dffe4d8b63f0abc6. All claims judged at 1299304. Proof files are in `verifier/evidence/` (scripts in `verifier/`). "wt CLI" is `uv run --no-sync --project <worktree> chantier`, run inside a scratch project of its own.

## Forge, gates, what was run

- `gh pr view 750 --json headRefOid`: 129930463329c37f593bb51de5f1b95b2da1904e.
- `gh pr checks 750` at that head, all `pass`: `just check (ubuntu-latest)` 21m37s, `just check (windows-latest, 1/2)` 20m59s, `(2/2)` 32m33s, `just eval-dry-run` ubuntu 4m29s and windows 10m38s, `just scenario (ubuntu-latest)` 9m8s (run 51886735019).
- Long gate: the project's rules make it that `just scenario (ubuntu-latest)` job; `handoff CR-692` still shows no local pass at this head. The local Windows `scenario` run a stack's top owes is not a claim here and I did not run it.
- One narrow test run, under the way out (the CR changes that check's figures): `test_brief_bytes.py -k brief_starts`, at head and at base, 22 passed each. No suite, fast gate, lint or types.
- `hooks/` and `types/` are not in the diff.

## Claims

C1 (1299304): VERIFIED. `help ci --host <h>` (`help-bytes.txt`): claude 2,686 bytes (limit 2,900), copilot 2,686 and byte-identical (`cmp`), t3code 3,317 (limit 3,550); base 5,004 / 5,004 / 6,044. Readings are the host's wait page then `ci.md`. Read on claude and t3code: the pipeline-job bullet; "No CI" with two looks, a minute after the push, one bounded wait, never a loop, and the note's form; no `ci: beside the long gate` text. T3 has the bounded poll and says a command's end does not wake the thread.

C2 (1299304): VERIFIED. `help ci-beside-gate` exit 0: 1,683 / 1,683 / 2,092 bytes; `help ci-no-check` exit 0: 1,206 on each (`help-bytes.txt`). The rule's sentence is in `references/topics/ci.md` only; it equals the base bullet but for "read CI as this page says"; both `ci-beside-gate*.md` equal base minus that bullet; `ci-no-check.md` unchanged (`static-checks.txt`).

C3 (1299304): VERIFIED. Scratch batches (`ci-line.txt`): with `ci.beside_gate: true`, `take`, `handoff` and `playbook` print `ci: beside the long gate (repository): ... (`help ci-beside-gate`)`; with `false`, none of the three prints a `ci:` line; with the key absent, `handoff` and `playbook` print none (and `take` printed none, `c10-real-run.txt`).

C4 (1299304): VERIFIED. `handoff` over real layouts (`template-lines.txt`): none gives `template: shipped (help pr-template pr-template-body)`; `.github/PULL_REQUEST_TEMPLATE.md` in upper, lower and mixed case, the root, `docs/`, the order between them; the folder with one file (the file), two (the folder), no Markdown (shipped); GitLab `Default.md` among several, several without it (the folder), one. External surface (the path in the clone): not probed by me; its test `test_an_external_surface_names_the_template_of_the_projects_clone` is in the `just check` jobs green at this head.

C5 (1299304): VERIFIED. `round`, `handoff` and the Driver's brief file print the same line; the Coder's brief file has none (`round-handoff-briefs.txt`). By CR kind (`template-lines.txt`): change, fix, pruning print it; release, study, handed back with no PR print none.

C6 (1299304): VERIFIED. `help pr-template` 2,559 bytes, base 5,281 (2,722 shorter; asked: 2,500), headings "Scope and precedence" and "The rules" only; "The rules" unchanged. `help pr-template pr-template-body` gives both; the `markdown` block (2,077 bytes) and the section "The template" equal the base's. `help own-pr-template` gives "A customised version". `pr-audit.md` unchanged (`help-bytes.txt`, `static-checks.txt`).

C7 (1299304): VERIFIED. The card's last line names `retake`, `restart`, `trouble-git`, `trouble-remote`, `pr-extras` only (319 bytes). The eleven, one by one; card (`cr-driver.md` line): `session-shell` 22, `ci` 13, `handback-other` 14, `trouble-gate` 22, `refused-push` 19, `steering-messages` 12. `cr-path.md`: `conflicts` 13 and 51, `trouble-worker` 13, `pr-template` 50, `pr-audit` 50. CLI: `lease` in `commands/push.py:56`, `core/leases.py:253`. All keep the `cr-driver` role. The base list had 17 (1,053 bytes), not the specification's 16: `remote-driver` joined after it was written; it is the twelfth dropped, named by the line below.

C8 (1299304): VERIFIED. `probe_static.py`: 584 `help` pointers read in the cards and the CLI, none without a topic; no topic file without a topic, no reading without a file (`static-checks.txt`). The `just check` jobs are green too.

C9 (1299304): VERIFIED. CR Driver's brief 8,297 -> 7,617. The only briefs that change among all roles: cr-driver -680, chief-of-staff 12,553 -> 12,515, pruning-driver 11,191 -> 11,245 (`brief-bytes.txt`). The byte table of `work/pr-body.md` (seven rows: `help ci` on three hosts, `help pr-template`, three briefs) equals my measures, row for row.

C10 (1299304): VERIFIED. Real run in a new scratch repository, the worktree's chantier (`c10-real-run.txt`): `take CR-101` with no template prints `template: shipped (...)`; `help pr-template pr-template-body` prints both pages; after adding `.github/PULL_REQUEST_TEMPLATE.md`, `handoff` prints `template: <scratch>/.github/PULL_REQUEST_TEMPLATE.md`.

## Beyond the specification

`elsewhere:` (1299304): VERIFIED (`elsewhere-line.txt`). After `take --environment Mac`: `take`, `handoff` and the Driver's brief sent to that machine print `elsewhere: its Driver runs on Mac (help remote-driver)`; the Coder's brief sent there has none. On the main machine's CR no such line (`round-handoff-briefs.txt`). The remote call was stood in as the Board does it (environment and reply channel patched), with no second machine. The Inspector's minor (a main-machine `handoff` still says it after the lease ended) is stated in the PR draft's Known gaps.
