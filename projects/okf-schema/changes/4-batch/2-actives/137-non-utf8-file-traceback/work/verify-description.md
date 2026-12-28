# Description check, CR-137, PR 121

Result: NOT VERIFIED
Head: 2b14e9edf0cc5e1bb4b04f8e9ddb1e55261c15b2
Failed: D1 `okf-schema`/`okfkb` bullet: "both faults give E1" is false for an impossible date in index.md or log.md
Failed: D2 `okfreq` bullet: "exit 1, with nothing changed" is false for move and purge with a log.md that is not UTF-8
Failed: D3 a delivered fix is unmentioned: Base.schema.yaml with a syntax error no longer gives a traceback

## Failed items

Posted body read with `gh pr view 121` (head `2b14e9e`), judged SHA `2b14e9edf0cc5e1bb4b04f8e9ddb1e55261c15b2`.

D1. Posted: "both faults give `E1` on the file". `verify.md` C3 shows otherwise at this head, and the specification (decision 5, "The messages") asks for it:

```
                  validate      lint          okfkb validate  okfkb update
root-index-date   x0 W25        x0 W25        x1 W25          x0 W25
sub-index-date    x1 E3         x0 E3 (b:TB)  x1 E3           x0 E3 (b:TB)
log-date          x1 E3         x0 E3 (b:TB)  x1 E3           x0 E3 (b:TB)
```

D2. Posted: "`okfreq`: the same faults give one `Error:` line with the file and the cause, exit 1, with nothing changed". `verify.md` C8 already says `move --yes` and `purge --yes` run with such a log. Run again, `verifier/probes/desc.py`:

```
log latin1: move --yes       head x0 tb=False written=5
log latin1: move --yes       base x0 tb=False written=5
```

D3. The description speaks of syntax errors only as the existing behaviour to match. At the base, a plain syntax error in `_schema/Base.schema.yaml` (no unreadable file) stopped two commands; the head fixes it (`okfkb/derivations.py`, `supports_derivation_graph`; specification, schema table, row 2). `verifier/probes/desc.py`, base `a1b286d` sources:

```
okfkb validate               head x1 tb=False written=0
      WARNING [W17] schema file 'Base.schema.yaml' cannot be parsed: ...
okfkb validate               base x1 tb=True written=0
okfkb update                 head x0 tb=False written=1
      WARNING [W17] schema file 'Base.schema.yaml' cannot be parsed: ...
okfkb update                 base x1 tb=True written=1
```

## Passed

- Rendering: sections, lists and check boxes are whole; no image, no fold.
- Title and Type of Change agree with the diff.
- Checklist: gate `20261228-064212.log` passes at this head; `tests/test_unreadable_files.py` is in the diff; `sphinx-build -W` is in `verify.md`, "Also asked".
- Known gaps: both are in `verify.md`, "Also asked". No `UNVERIFIED` claim, no uncaptured pair, no `STALE` mark.
- Review: the chantier log holds the approval at dbd3f99 and of the move to 2b14e9e; `git diff --stat dbd3f99 2b14e9e` is `CHANGELOG.md | 1 +`.
- CI: `gh pr checks 121`: preflight 3.12 and 3.13, windows-latest and macos pass; two publish jobs skipped.
- No `issue:` line in the CR folder's own files.

## Wording

Wording: Description: "**`okf-schema` and `okfkb`:** both faults give `E1` on the file" -> "**`okf-schema` and `okfkb`:** on a concept, both faults give `E1` on the file" and, at the end of the bullet, "An `index.md` or `log.md` that is not UTF-8 gives `E1` where the command reads it. An impossible date there keeps `W25` (root `index.md`) or `E3` (the others), and `lint` and `okfkb update` now report `E3` instead of a traceback."

Wording: Description: "**`okfreq`:** the same faults give one `Error:` line with the file and the cause, exit 1, with nothing changed." -> "**`okfreq`:** a requirement with either fault gives one `Error:` line with the file and the cause, exit 1, with nothing changed. So do `validate`, `lint`, `status` and `generate-report` on an `index.md` or `log.md` under `tiers/` that is not UTF-8, and `in-file` and `init --force` on their file. `move` and `purge` still run with such a `log.md` and keep its bytes."

Wording: Description: "" -> "- **`Base.schema.yaml`:** a syntax error in a knowledge base's `_schema/Base.schema.yaml` no longer stops `okfkb validate` and `update` with a traceback; they give `W17`, and `update` leaves `derives_to` as written."

Wording: Blast radius: "One reading rule is now used by every command that reads bundle, schema or configuration files." -> "The reading of bundle, schema and configuration files changed in all three CLIs." (`show` prints the stored bytes and does not use the rule.)
