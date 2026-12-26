# CR-691 description pass on PR 749: NOT VERIFIED

Head: 23f9cc21da76c5cc7cd030ad853ad09a92fc9771
Failed: D1, the brief-size table is stale (cr-driver "After 8055" cannot be true at this head).
Failed: D2, "new ones pass" is false for a new command.
Failed: D3, the box "they fail on the previous code" is contradicted for the command-shape test and recorded for none.

## Checked

The body as posted on the forge (`gh pr view 749 --json headRefOid,body`): head 23f9cc21, body equal to
`work/pr-body.md` but for the last newline (`diff -w`). Sections, fold and table are well formed; no image.

## Failed

D1: the table "Driver brief (bytes)". Its figures are those of `work/coder/r1.md`, measured on the base of
round 1 (72474399), before main shortened the CR Driver's card.
`git cat-file -s <sha>:skills/chantier/references/cr-driver.md`: 72474399 -> 5080, a7b5f42 (base) -> 4346,
23f9cc2 -> 4104. `test_brief_bytes.py` holds cr-driver at 8_300 at 72474399 and 7_700 at a7b5f42 and
23f9cc2, and CI is green at 23f9cc2, so the brief cannot be 8055 bytes there.
My full pass missed this: `verify.md` C9 put the gap down to "another scratch state".
Fix: the figures recorded in `verify.md` C9 (a7b5f42 -> 23f9cc2, one scratch batch, run paths counted as one):
cr-driver 7639 -> 7397; pruning-driver 11243 -> 11281; release-driver 8167 -> 8047;
stack-driver 8358 -> 8225; qa-driver 3459 -> 3369.
These are not the method of `test_brief_bytes.py` (stack-driver reads above its ceiling here): say so under
the table, or measure both SHAs with the test's method, record the output and post that.

D2: Deliverables, "A test freezes the command shapes: ...; new ones pass." A new command with no line in
the table fails the test: `tests/test_cli_shape.py` at 23f9cc2, `differences()` appends
"`<path>` has no line in TABLE", `test_the_parser_keeps_every_shape_of_the_table` asserts `== []`, and
`test_a_command_without_a_line_prints_the_line_to_add` pins it.
Fix: "A test freezes the command shapes: a removed, renamed, reordered or newly required command, argument,
choice or option fails it, and so does a new command with no line in its table; a new option or choice passes."

D3: Test plan, "[x] New or changed tests (they fail on the previous code)". `verify.md` C8: the head's table
against origin/main's parser gives `[]`, so `test_cli_shape.py` passes on the previous code. No run of the
other new or changed tests on a7b5f42 is recorded in `verify.md`, the gate logs or evidence.
Fix: "- [x] New or changed tests (pass in CI at `23f9cc2`; the command-shape test also passes at `a7b5f42`,
as it freezes today's shapes)".

## Holds

- Review box: `log CR-691`: "r4 approved at 1547ac8, committed as 23f9cc2". Verified box: verdict VERIFIED at 23f9cc2.
- Local gate box: `gates/20261226-134806.log`, "result: pass at 23f9cc21..."; the first run's failure is in Known gaps.
- CI box: `statusCheckRollup` at 23f9cc21, six jobs SUCCESS.
- Evidence box: base a7b5f42 against head 23f9cc2 in `verify.md` C1, C3 to C6, C9.
- Gaps: C4 `UNVERIFIED` is carried; no claim failed; no `STALE` mark; no `issue:` line in the CR.
- Driver on another machine: `verifier/sent.py` at 23f9cc2 (records in memory), `uv run --no-sync --project <wt>
  python verifier/sent.py`: on `t3code` and `copilot`, a sent size of 500000 prints
  "maximum reached: hand back now: `note CR-7 ...`" with lease 2.
- Screenshots: none asked. The change is plain text lines an agent reads, not a page, diagram or coloured output.

## Wording

Wording: Autonomous decisions: "A Driver running on another machine sends its measured size" -> "An agent running on another machine sends its measured size"
Wording: Deliverables: "`stack` (its writing forms) and `release start|go|published` end with one `next:` line" -> "`stack` (its writing forms) and `release start|go|published` end with one `next:` line (none when `release go` answers no)"
Wording: Autonomous decisions: "and the path page stays one page" -> "and the `help cr-path` page stays one page"
Wording: Human decisions: "" -> "- The user kept this item for this batch in its reduced form."
