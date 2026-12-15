Head: 2b33e52ad0b58f7344ff77c48bac7d1b57539f6e

Judged at 2b33e52 (worktree HEAD, `git status` clean; PR 81 headRefOid is the same). Host Windows; CLI run as
`uv run --project <worktree> okf-schema` (0.19.0). Probes in `<work>/scratch/p3` (empty folder). Acceptance tests skip on Windows: judged by reading.
The earlier note (VERIFIED at 539bf7b/776896a) is kept at `verifier/verify-539bf7b.md`. The code of init/new did not change since: carried below.

## Gate and CI
- Long gate log `gates/20261215-195126.log`, first line `gate CR-110 branch chantier/batch-02/cr-110-init-and-new-write-okf-0-3-provenance-no head 2b33e52ad0b58f7344ff77c48bac7d1b57539f6e`, last `result: pass at 2b33e52ad0b58f7344ff77c48bac7d1b57539f6e`; `handoff CR-110` shows `[x] long gate passed` at that head. (2b33e52)
- CI: no check at the head (base is the cr-109 branch, ci.yml runs only for PRs on main). Not the CR's fault. (2b33e52)

## Evidence plan, at 2b33e52
1. `okf-schema init demo` -> exit 0, "Created OKF bundle 'demo'."; `demo/bundle/_schema/_base.schema.yaml`: `grep -c timestamp` -> 0; properties `generated` (l.32), `verified` (54), `status` (70, `enum: [draft, stable, deprecated]`), `stale_after` (79), `sources` (84); `index.md` has `okf_version: "0.3"`. VERIFIED.
2. `okf-schema new --path . --name fresh` in that bundle (UTC before 18:55:59Z, after 18:56:00Z): exit 0; stdout `Created concept 'fresh.md'.`; stderr exactly one line `Warning: 'generated.by' is empty in 'fresh.md'. Set it to the author, such as 'human:<id>' or '<producer>/<version>'.`; file has `generated:` `by: ''`, `at: '2026-12-15T18:55:59Z'` (within the window). `okf-schema --quiet new ... --name q`: exit 0, stdout 0 bytes, same warning on stderr. VERIFIED.
3. Other cases: bundle declaring `okf_version: "0.2"`: `new` exit 0, block written, warning on stderr; `validate` of it exit 0, only W1, no W22 (as the specification says). Existing file: `new` again -> exit 1, stdout empty, stderr `Error: 'fresh.md' already exists.`, no warning. 0.3 bundle `validate`: W22 on fresh.md (and no W3), exit 0 "conformant". VERIFIED.
4. `uv run -- pytest tests/test_public_specs.py -q -o addopts=""` -> `211 passed`. `grep -i timestamp` in docs/spec/okf-schema.md and tests/test_public_specs.py for init/scaffold/teach -> no match. Known gaps in the spec: entries numbered 1 to 5 in sequence, five `<!-- gap: ... -->` markers (w7-block-lists, w13-scope-resource, index-old-descriptions, index-drops-sections, attested-computation-unchecked); no `schema-init-timestamp`. `git diff 8fe8ff3..138d14d --stat`: only docs/spec/okf-schema.md and tests/test_public_specs.py. VERIFIED.
5. Points 2 (accept/refuse of the schema), 6-9 carried from 539bf7b: reason, `src/okf_schema/cli.py`, the schema and docs did not move (138d14d touches only the spec and its test; 2b33e52 only CHANGELOG). See verifier/verify-539bf7b.md.

## Description (PR 81 body as posted)
Renders; matches the diff for init/new/schema/docs. Faults, left as wording:
Wording: Checklist: "I have run `just preflight` and all checks pass (at 776896a)" -> "I have run `just preflight` and all checks pass (at 2b33e52)"
Wording: Description: "- Docs, the `okf-schema` skill, the requirement scenarios and the feature map are updated; `validate --strict` after `new` now needs `by` filled first." -> same, plus a bullet "The public specification no longer lists 'init writes a schema that declares timestamp' as a known gap."
The UNVERIFIED line on CI and Windows is stated, so no gap is left out.

VERIFIED
