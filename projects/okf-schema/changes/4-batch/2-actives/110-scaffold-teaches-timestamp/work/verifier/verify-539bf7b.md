Head: 776896a9a5afae8c8087eb248bd86107f119eeba

Judged at 539bf7b71b853b967571a7236487a28df86c7c36 (worktree HEAD, `git status` clean; PR 81 headRefOid is the same).
Host: Windows, Python via `uv run --project <worktree> okf-schema` (version 0.19.0). Probes ran in empty scratch folders
under `<work>/scratch/probe1` and `probe2` (paths below shortened to `<scratch>`). Acceptance tests skip on Windows: judged by reading.

## Gate and CI
- Long gate: log `20261215-181146.log`, first line `gate CR-110 branch chantier/batch-02/cr-110-init-and-new-write-okf-0-3-provenance-no head 539bf7b71b853b967571a7236487a28df86c7c36`, last line `result: pass at 539bf7b71b853b967571a7236487a28df86c7c36`; `chantier handoff CR-110` shows `[x] long gate passed`; `chantier log CR-110`: `driver gate result=pass head=539bf7b... command=just preflight`. (539bf7b)
- CI: `gh pr view 81 --json statusCheckRollup` -> `[]`; base is the cr-109 branch, ci.yml runs only for PRs on main. Not a CR fault (539bf7b).
- Targeted run by me: `uv run -- pytest tests/test_integration.py tests/test_cli_core.py tests/test_acceptance_core.py -q -o addopts=""` -> `94 passed, 7 skipped` (skips = acceptance tests, Windows fixture). (539bf7b)

## Evidence points of the specification
1. Scaffold schema (539bf7b): `okf-schema init my-bundle` exit 0; `_base.schema.yaml` has no `timestamp`; has `generated` (properties `by`, `at`, each with description), `verified`, `status` (`enum: [draft, stable, deprecated]`), `stale_after`, `sources` (anyOf array / object, keys resource,id,title,author,usage_count,last_modified,usage_window), each with a `description`; `required: [type]`, `additionalProperties: true`, `links`, `backlinks`, `resource` unchanged. `index.md` = `okf_version: "0.3"`. No key under generated/verified/sources is `required`. VERIFIED.
2. Accept/refuse (539bf7b): type schema `concept.schema.yaml` = `$ref: "_base.schema.yaml"`; `okf-schema validate` on files:
   - no E4: full set of five fields (status stable); `status: draft`; `status: deprecated`; date without time quoted (`at: "2026-12-15"`, `stale_after: "2027-01-01"`); the same unquoted (`at: 2026-12-15`); one mapping for `verified` and `sources`; `generated` without `by` (W22 only); `by: ""` (W22 only).
   - `status: active` -> `ERROR [E4] ... [status] 'active' is not one of ['draft', 'stable', 'deprecated']`.
   - `by: 5` -> `ERROR [E4] ... [generated/by] 5 is not of type 'string'`.
   - `by:` (YAML null) -> `ERROR [E4] [generated/by] None is not of type 'string'` (+ W22).
   - `type: plain` (schema without the $ref) with `status: active` -> no E4 (only W3). VERIFIED.
3. `new` writes the block (539bf7b): `date -u` before `2026-12-15T17:18:52Z`, after `2026-12-15T17:18:53Z`; file:
   ```
   type: concept / title: fresh / description: '' / tags: []
   generated:
     by: ''
     at: '2026-12-15T17:18:53Z'
   ```
   `at` is within the bounds, UTC Z form; `by` is the empty string. VERIFIED.
4. No W3 (539bf7b): `init`, `new`, `validate` (exit 0) on the fresh file: W6 (no schema for the type, none in the folder), W1, W4, **W22**, no W3, no E. With `concept.schema.yaml` referring to the base: fresh.md and q.md give only W22, no E4. `lint` gives the same W22, exit 0, and leaves fresh.md byte-identical (diff same). VERIFIED.
5. Warning (539bf7b):
   - `new`: exit 0; stdout `Created concept 'my-bundle\bundle\concepts\fresh.md'.`; stderr (one line) `Warning: 'generated.by' is empty in 'my-bundle\bundle\concepts\fresh.md'. Set it to the author, such as 'human:<id>' or '<producer>/<version>'.`
   - `--quiet new`: exit 0, stdout empty, stderr = the same warning line.
   - `new` on the existing file: exit 1, stdout empty, stderr `Error: 'my-bundle\bundle\concepts\fresh.md' already exists.`, no warning.
   - bundle declaring `okf_version: "0.2"`: `new` exit 0, stdout Created, stderr warning, block written; `validate` -> only W1, no W22. VERIFIED.
6. Filling `by` (539bf7b): `by: 'human:example'`, `description: A fresh concept.`, `okf-schema index`, then `validate --strict` -> `Bundle is conformant (0 errors, 0 warnings).` exit 0. Right after `new` (getting-started probe) `validate --strict` exit 1. VERIFIED.
7. Formatting (539bf7b): there is no `format` CLI command (`okf-schema --help`); `lint` leaves the new file byte-identical (point 4); `tests/test_integration.py` (in my pytest run above, passed) asserts `format_bundle` changes nothing and `concept.read_bytes() == written` after `new`. VERIFIED.
8. Installed package: `tests/test_acceptance_core.py` diff read: after `init`+`new` from the installed wheel it asserts the warning in stderr and not in stdout, the `generated:\n  by: ''\n  at: '<ts>'` block with `at` within 5 min of now (UTC), no `timestamp:` in `_base.schema.yaml`, and each of generated/verified/status/stale_after/sources as a property line. Consistent with what I observed by CLI at the same head. Not run here (Windows skip); CI has no run on this base. Judged by reading: matches spec.
9. Documentation: the commands of `docs/source/tutorials/getting-started.md` run in order in an empty folder (`probe2`): `init my-knowledge-base`; `new ... --type "API Endpoint" --title "Health Check"` prints `Created concept ...` then the Warning line (paths use `\` on this Windows host, `/` as shown on POSIX); file content matches the page except `at` (time differs, as the page says); `list` -> `api/health-check.md  API Endpoint  Health Check`; `show` prints the stored file; `index` -> `1 updated, 1 created, 0 unchanged, 0 skipped`; `validate` before the type schema -> W6 (as the page says); after the `printf '$ref: _base.schema.yaml\n' > ".../API Endpoint.schema.yaml"` step, `validate` -> `Bundle is conformant (0 errors, 0 warnings).`; `lint` -> `Linted 2 file(s).`; `validate --strict` exit 0; with `by` and `description` unfilled `validate` -> W1 + W22, exit 0 (as the page says). `knowledge-graph.md` run too: Runbook `new` + schema step + lint + backlinks (`api/health-check.md <- runbooks/service-unavailable.md`) + index + `validate --strict` -> 0 errors, 0 warnings, exit 0. VERIFIED.
10. `just preflight` pass at the head: gate log above. `refresh-all-examples`: the Driver's note says CRLF-only example diffs were left uncommitted; the PR diff touches nothing in `examples/` (`git diff --stat origin/main..HEAD` lists none). I did not re-run it (long gate). Accepted from the gate.

## Surfaces named by the specification (539bf7b)
- cli.py: init schema text and docstring, `new` block + stderr warning + docstring `.. versionchanged:: 0.20.0` (package is 0.19.0: next version, as the spec allows). VERIFIED by diff and probes.
- docs: `reference/cli.md`, `tutorials/getting-started.md`, `tutorials/knowledge-graph.md`, `how-to/write-custom-schema.md`, `how-to/migrate-existing-docs.md`, `reference/validation-codes.md` (W22 names `new`), all in the diff; their statements match the probes.
- Skill: `skills/okf-schema/SKILL.md` quickstart, "Create a Bundle" (fill `by` before `--strict`), `init` and `new` rows, W22 row: in the diff.
- Requirements: `SwRS-OKFSCHEMA-CORE-002.md` gains S4 and S5 (ID/UUID untouched in the diff), entry in `requirements/tiers/log.md`; tests carry `@tests_req SwRS-OKFSCHEMA-CORE-002#S5` (and S4 variants) markers. Feature map row added.
- README, scaffold `data/`, `examples/`, CHANGELOG untouched: as the specification expects.

## PR description (as posted on the forge, draft, base cr-109 branch)
- Renders (sections, bullets, checkboxes); no internal reference; no image.
- Claims vs diff: schema fields, `new` block/UTC/`by: ''`, one stderr warning, exit 0, `--quiet`, docs/skill/requirements/feature map, strict needs `by`: all proven above. Tests list (schema, block, warning, `--quiet`, 0.2 bundle, existing file, format round trip, acceptance) matches the test diff.
- `just preflight` box checked "(at 539bf7b)": gate log. OK.
- The `**UNVERIFIED:**` line (CI not run, acceptance skipped on Windows) is an honest gap and is kept. No `STALE` mark. Head did not move past a proof.
- No Review box in the description.

Wording: Known gaps: "**UNVERIFIED:** CI and an independent verification of this head are not done yet; the installed-package acceptance tests are skipped on Windows and rely on CI." -> "**UNVERIFIED:** CI did not run on this head (the base is not `main`); the installed-package acceptance tests are skipped on Windows and were judged by reading."
Wording: Related Issues: "None." -> "" (remove the empty section)
Wording: docs/source/explanation/project-feature-coverage.md (feature map row): "the warning on stdout and stderr" -> "the warning on stderr and not on stdout"

## Delta pass at 776896a9a5afae8c8087eb248bd86107f119eeba
All claims above are carried from 539bf7b: the only change since is one phrase.
- `git diff 539bf7b 776896a --stat` -> one file, `docs/source/explanation/project-feature-coverage.md`, 1 insertion, 1 deletion; the line changes "the warning on stdout and stderr" to "the warning on stderr and not on stdout" (my earlier Wording line). Worktree `git status` clean; `git rev-parse HEAD` = 776896a9a5afae8c8087eb248bd86107f119eeba = PR headRefOid. (776896a)
- The phrase is true: `tests/test_cli_core.py` line 582/590 `test_new_warns_once_on_stderr_with_the_path` asserts `"Warning" not in result.stdout`. (776896a)
- Long gate: `work/gates/20261215-182129.log`, first line `gate CR-110 branch ... head 776896a9a5afae8c8087eb248bd86107f119eeba`, last line `result: pass at 776896a9a5afae8c8087eb248bd86107f119eeba`; `handoff CR-110` shows `[x] long gate passed` at 776896a. (776896a)
- CI: none on this base (carried from 539bf7b: ci.yml runs only for PRs on main), stated in the description's UNVERIFIED line.
- PR body read from the forge (`gh pr view 81 --json body`) at 776896a: renders; "Related Issues: None" section gone and the UNVERIFIED line reworded as my Wording lines asked; preflight box says "(at 776896a)", proven by the gate log above; no internal reference, no image, no Review box, no STALE mark; claims match the diff; the gap stays listed. (776896a)
- Wording lines above are applied (feature map phrase in the diff, both description lines in the posted body). Wording: 0 new.

VERIFIED
