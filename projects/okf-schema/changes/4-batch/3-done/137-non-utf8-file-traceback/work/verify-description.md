# Description check, CR-137, PR 121

Result: VERIFIED
Head: 2b14e9edf0cc5e1bb4b04f8e9ddb1e55261c15b2
open: none

## How it was checked

Judged SHA of every item: `2b14e9edf0cc5e1bb4b04f8e9ddb1e55261c15b2`. Only D1, D2, D3 and the text changed since `scratch/pr-body.checked-1.md`. "base" is the sources of `a1b286d`.

- `gh pr view 121 --json headRefOid,body`, diffed with `work/pr-body.md`: same head, same text; the only difference is the attribution line at the end.
- `python verifier/probes/desc.py <worktree> scratch/desc-base.tar scratch/desc` (head and base imports checked by the script).
- `python verifier/probes/desc2.py <worktree> scratch/desc/base/src scratch/desc2`, exit 0.

## Items

D1: VERIFIED. `okf-schema`/`okfkb` bullet. `desc2.py`, root `index.md`, `sub/index.md`, `log.md`; not UTF-8 or `when: 2026-13-45`; every file kept its bytes.

```
                    okf-schema validate   okf-schema lint    okfkb validate    okfkb update
3 files, latin-1    x1 E1  b: TB          x0 E1  b: TB       x1 E1  b: TB      x0 E1  b: TB
index.md, date      x0 W25 b: x0 W25      x0 W25 b: x0 W25   x1 W25 b: x1 W25  x0 W25 b: x0 W25
sub/index.md, date  x1 E3  b: x1 E3       x0 E3  b: TB       x1 E3  b: x1 E3   x0 E3  b: TB
log.md, date        x1 E3  b: x1 E3       x0 E3  b: TB       x1 E3  b: x1 E3   x0 E3  b: TB
```

The concept sentence of the bullet: carried from 2b14e9e: `verify.md` C1 to C4, same head, sentence only narrowed to concepts.

D2: VERIFIED. `okfreq` bullet. `desc2.py`, head.

```
requirement, latin-1 and date: validate, lint, status, generate-report   x1 tb=False lines=1 Error=1 written=0
tiers/log.md, tiers/index.md, tiers/swrs/index.md, latin-1, same four    x1 tb=False lines=1 Error=1 written=0 names-file=True
log latin1 move    x0 tb=False written=5 log-changed=True old-lines-kept=True bad-byte-kept=True
log latin1 purge   x0 tb=False written=4 log-changed=True old-lines-kept=True bad-byte-kept=True
in-file latin1     x1 tb=False lines=1 Error=1 written=0
init --force latin1 x1 tb=False lines=1 Error=1 written=0 names-file=True
```

`move` and `purge` append their entry and keep the old bytes. "`retire` now reads `log.md` before it deletes anything": carried from 2b14e9e: `verify.md` C8.

D3: VERIFIED. The `Base.schema.yaml` bullet is there. `desc.py`, a syntax error in `_schema/Base.schema.yaml`:

```
okfkb validate   head x1 tb=False written=0   WARNING [W17] schema file 'Base.schema.yaml' cannot be parsed: ...
okfkb validate   base x1 tb=True  written=0
okfkb update     head x0 tb=False written=1   WARNING [W17] schema file 'Base.schema.yaml' cannot be parsed: ...
okfkb update     base x1 tb=True  written=1
```

"`update` leaves `derives_to` as written": carried from 2b14e9e: `verify.md` C10, syntax fault included.

## Changed text outside D1 to D3

- Blast radius, "The reading of bundle, schema and configuration files changed in all three CLIs": carried from 2b14e9e: `verify.md` C4, C7, C10 show the three CLIs.

## Carried

Rendering, title, Type of Change, Checklist, Known gaps, Review, CI and the missing `issue:` line: carried from 2b14e9e: that text and the head are unchanged since the first check.
