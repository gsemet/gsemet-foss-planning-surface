# CR-567: investigation

Checked in the worktree at `0abd6260` (= `origin/main`). Paths without a prefix are under
`skills/chantier/` (`cli/` = `skills/chantier/scripts/cli/`).

## "The cause, proved", claim by claim

| Claim | Holds? | Seen |
| --- | --- | --- |
| `brief retro-critic` has no way to receive a point and reads none | yes | `cli/src/chantier/declare/brief.py` declares `role`, `unit`, `--lease`, `--cards` (plus batch/epoch) only |
| `roles.yaml`: `unit: none` | yes | role block at line 248 |
| `_facts` ends in its generic branch: CLI line, `Repository:`, `batch:` | yes | `commands/brief.py:306-307`; `batch:` only when a batch is found |
| No code reads `retro.md` or another list; a unit is refused | yes for `brief` | `retro.py --write` and `core/batch_records.py:134` read `retro.md`, never for `brief`. Full refusal: `brief: retro-critic has no unit: give none (got '…')` |
| `retro-critic.md` and `topics/retro-critic.md` quotes | yes | verbatim |
| Since `b1961880` the starter may not add points to the prompt; before, the topic had it write the prompt | yes | diff read: before, "agent, model and first line copied from playbook" |
| Run 7 times 01:29:59, 01:30:04, :07, :12, :33, :40, :52 | yes | Foreman transcript `c879d433`. It also ran `brief retro-critic` once earlier, at 01:29:48 |
| First critic: `kept 0, dropped 0` | yes | delegate result ends so |
| **Second critic: `kept 0, dropped 0`** | **no** | transcript `ff1bf6b4` and its delegate result: it asked for the points and gave no count line. The run report's "twice" is wrong too. The defect is the same; do not repeat "twice" in the PR |
| `retro.md` became `retro not checked`; `retro-dropped.md` holds three points | yes | Write calls 01:30:52 / :55 |
| batch-33's `none-retro-critic.md` (checkout's CLI) has no point | yes | file of 2026-12-03 07:49: card, floor, facts, `t3code` rows |
| Every host: no host branch for these facts; three `start-retro-critic` rows use the same command | yes | `claude-code.json:232`, `copilot.json:230`, `t3code.json:228` |

## "What changes": files and lines named

- `declare/brief.py`, `commands/brief.py`: exist as described. **Not in the spec: `commands/brief.py` is
  395 lines and `cli/tests/test_brief.py` exactly 400; `test_code_targets.py` caps files at 400 and
  functions at 50 (tests included).** `_facts` is also at ruff's `max-returns = 6`.
- `_read_text` (`brief.py:310`) neither strips a BOM nor catches `UnicodeDecodeError` (a traceback):
  the points reader needs `utf-8-sig` and both exceptions.
- `topics/retro-critic.md`, `retro.md`, `retro-route.md`: as described. `retro.md:4` says "Append to
  `4-batch/retro.md`" with no mention of the critic's order: to reword.
- Host rows: three, as above. The `t3code` row is marked `proved`; the spec keeps the mark.
- `test_card_homes.py:331-351`: holds (`brief[^.]*unchanged`, both topics listed).
- `references/retro-critic.md:7`: becomes true; untouched.
- `close` deletes `retro-points.md` without code: holds (`close_archive.py:89-92`).
- `AGENTS.md:279-282`: the `brief` paragraph says "reads the record and the planning folder only"; reword,
  since a relative `--points` may be read in the working folder.
- Draft block (`retro_draft.py:177-188`) fits the spec's grammar. Eight archived release
  `work/retro.md` files checked: no non-conforming line.
- `test_brief_bytes.py`: figure 2,800 holds; **measured today 2,762**. Added: facts line 40 bytes
  (`planning folder: ./proj/.agents/changes`), section 13 bytes + the points' text. A one-line short
  point gives about 2,825, so the figure goes to 2,900 (next 100). Its docstring lists each raise.
- `evals/kit/dry_run.py:1068` (`audit-cos-prompt`): the only eval-kit call. `batch.brief` runs with
  `cwd=ws`: pass an absolute file under `run.tmp` (the `clean` world is cached and shared).

## Callers of `brief retro-critic`

All need a points file; in `cli/tests/test_brief.py`:
- `_run` (l.109): feeds `test_every_role_gets_a_stable_brief…` (parallel), `test_a_wrappers_refusal_paragraph…[retro-critic]`,
  and `test_brief_bytes.py[retro-critic]`;
- **direct calls not through `_run`:** l.249 `test_a_role_with_no_unit_gets_a_role_only_brief[retro-critic]`,
  l.340 and l.343 `test_cards_reads_the_card_and_the_floor_from_its_folder` (l.340 ignores the exit code,
  so it would fail with an IndexError).
- `test_every_role…` snapshots the planning folder: the helper's points file must sit outside it.
- No call in `scenario/`, `hooks/`, `scripts/`; `evals/kit/audit.py` reads only the short prompt, unchanged.
  `evals/kit/quiz.py:392` runs `brief <role>` for any role, but no quiz case names `retro-critic`.

## Smallest change, by file

1. New `cli/src/chantier/commands/brief_points.py`: the two state-free refusals, path lookup (absolute;
   else planning folder, then cwd), reading, parsing, numbering. Raises its own `brief: …`
   `ChantierError(EXIT_PRECONDITION)`; it must not import `brief.py` (cycle test).
2. `commands/brief.py`: one check call after `_check_words`; the `planning folder:` line inside the final
   branch (no new return, retro-critic only: `demo-explorer` shares it); the section between facts and
   host rows, built before `write_file`; module docstring. Keep to 400 lines.
3. `declare/brief.py`: `--points` with `metavar="FILE"`; `HELP` says the file is read.
4. `references/topics/retro-critic.md`, `retro.md`, `retro-route.md`.
5. `references/hosts/claude-code.json`, `copilot.json`, `t3code.json`: `--points <file>`.
6. `AGENTS.md`: the `brief` paragraph.
7. `cli/tests/batch_helpers.py`: `points_for(role)`; `cli/tests/test_brief.py`: use it with **no added line**;
   new `cli/tests/test_brief_points.py`: the parametrized behaviour and refusals;
   `cli/tests/test_brief_bytes.py`: figure and docstring.
8. `evals/kit/dry_run.py`: the one call.

Optional, not in the spec: `docs/planning-folder.md:16` lists `4-batch/` files and would lack `retro-points.md`.

## Risks

- Split on `\n` after CRLF replacement, not `str.splitlines()` (it also splits on U+2028, form feed…),
  or "kept as written" breaks.
- Parsing choices to fix in code: a heading ends the current point; comments are recognised in the first
  column (an indented one belongs to its point); `--points ""` is "cannot read", not "no --points".
- Through a profile, `brief` is forwarded and the file is read on the server (spec: out of scope).
- `brief.py` already branches on role names; one more for `retro-critic` follows that, though AGENTS.md
  names only two exceptions to "roles as data".
- Once merged and the main checkout moves, a running steering session that still calls `brief
  retro-critic` bare is refused (batch-33's own retro included): it re-reads `help retro-critic`.

## Questions for the user

None. The spec's two questions to the Chief of Staff have defaults.

## Evidence plan

Kind: CLI behaviour; text output, no screenshot.
- Before: run 7 and batch-33's `none-retro-critic.md` hold no `=== points`.
- After, from the pushed head with the worktree's own CLI (`uv run --project <worktree>`, check the build:
  `--help` of `brief` shows `--points`), on a temporary project, not this surface (it would overwrite
  batch-33's brief): the `=== points` section for a two-point file, the new facts line, and the refusal
  with no `--points`. Replace home-folder paths before quoting (floor 8).
- Tests: `test_brief*.py`, `test_card_homes.py`, `test_code_targets.py`; then `just check`,
  `just eval-dry-run`, the `just scenario (ubuntu-latest)` job, and the local long gate as the stack
  batch's rule asks. No `just mod`.
- Cannot be shown: a real critic judging the points (no real eval; out of scope).

## Checks run for this note

`pytest -k "retro or every_starter"` on `test_brief_bytes.py`, `test_brief.py`, `test_card_homes.py`:
12 passed, with a venv in the session scratchpad. Nothing else was run; the worktree is unchanged.
