# Spec critic, round 2 (2026-12-01)

Q8 settled A by the owner (02-answers.md, series 3). The comment posted on #556
(work/issue-comment.md) is a promise: the spec delivers every line of it (section 8 maps them).

Blocking
B1. `uv run --no-sync` from inside out/security/tree/ fails: the export holds its own
pyproject.toml/uv.lock, so uv creates a new .venv there and "Failed to spawn". Fix: `uv run --no-sync
--project <repo root absolute> <tool> ...` with the working folder in the export, written in 4.5 and
4.6; the justfile recipe computes the absolute root (Windows via Git for Windows sh). No .venv may
appear inside the scanned tree.
B2. Specify Q8 option A fully: allowance file `.plugin-scanner-allowed.json` (fixed name), format
(keys: file with `/` separators, rule id, reason); in the summary script's inputs; unit tests for an
allowed high finding, a not-allowed high finding (blocks), a `\` path matched by a `/` entry, a finding
without line number, a stale allowance (reported). 4.2 rewords `src/page/modules/vegaPreview.ts:4`
comment and the two `PRIVATE-KEY-MATERIAL` constants (`readOnlyRoot.requirements.test.ts:16`,
`readOnlyImages.test.ts:17`), tests unchanged in effect. detect-secrets false positives 13 → 11 (the
Driver confirms). `.vscodeignore` and proof 7 name the allowance file, no longer conditional. Proof 4
states the end state: plugin-scanner's high findings at head are exactly the four allowed file+rule
pairs (esbuild.mjs and the three test files) and the summary says passed.
B3. plugin-scanner is in, no "not offline" branch: pin `plugin-scanner==3.61.0` in the dependency group
(and in 4.5's example); 4.1 checks it resolves with `semgrep==1.187.0` and detect-secrets; if the pinned
version fails the 4.1 check or does not resolve, the Driver stops and reports to the steering session
(no fallback).

Should fix
S1. Quote plugin-scanner 3.61.0's HARDCODED_SECRET pattern list, or require a rerun after the
rewording showing no HARDCODED_SECRET left; both if cheap.
S2. Planted-eval proof: the summary names the planted file under both semgrep and plugin-scanner
lines; add a check that an allowed plugin-scanner finding leaves the verdict passed.
S3. Section 6: commit types for the two rewritten constants (test:), the vegaPreview comment, and the
allowance file (build:, like .secrets.baseline), with the repo's allowed scopes.
S4. Name the source for the allowed `capabilities` values of the Codex plugin manifest; say so if none.

## Applied (spec-writer, 2026-12-01)

- B1: checked (`uv run --no-sync okfreq` inside an export: "Failed to spawn", a `.venv` created there;
  with `--project <root>`: runs, cwd stays the export, no `.venv`; `C:/...` and `/c/...` both work from
  Git for Windows bash). Section 3 states it; 4.4 computes `root` as
  `{{ replace(justfile_directory(), '\', '/') }}` (precedent: `check-no-merge-commits`); 4.5 and 4.6
  give every command in that form; the summary fails if `out/security/tree/.venv` exists.
- B2: 4.6 item 3 (file, format, matching, four entries), 4.7 (inputs, table, unit tests, plus
  `critical`, same-file-other-rule and missing-reason cases), 4.2 item 5 (three rewordings),
  4.2 item 4 `.vscodeignore`, proofs 4 and 7. 13 → 11 checked on a reworded export (11 in 6 files).
- B3: pin and 4.1 stop rule written. See "Contradiction" below for the resolution result.
- S1: both. Pattern list quoted from `checks/security_secret_patterns.py` of the 3.61.0 wheel; rerun
  done on a reworded export: 4 high, all `DANGEROUS_DYNAMIC_EXECUTION` on the four allowed files, no
  `HARDCODED_SECRET`. The rerun is also required of the Driver (4.2 item 5, proof 4).
- S2: proof 2 (both lines; allowance removed turns red; stale entry stays passed) and proof 1 (the
  head run with four allowed findings is passed).
- S3: section 6. The vegaPreview comment: `docs:` (comment only). No scope anywhere (scopes only on
  `fix`/`feat`).
- S4: no closed list exists. plugin-scanner 3.61.0 checks only a non-empty list of strings; Codex reads
  `Vec<String>`. Source named: OpenAI's `plugin-creator` reference (openai/skills @49f948fa,
  `references/plugin-json-spec.md`, example `["Interactive", "Write"]`) and the 64 manifests of
  openai/plugins @981b02c0, which use only `Interactive`, `Read`, `Write`. The spec restricts to those
  three, tested in 4.3 and CORE-074.

## Contradiction found (for the steering session)

`plugin-scanner==3.61.0` and `semgrep==1.187.0` do not resolve into one environment: semgrep 1.187.0
pins `mcp==1.29.0`, plugin-scanner 3.61.0 needs `mcp>=1.30.0,<2` (and `jsonschema>=4.26`, semgrep wants
`<4.26`). `uv pip compile` fails on Windows and Linux (Python 3.12). Newest compatible: semgrep 1.85.0
with plugin-scanner 3.61.0, or plugin-scanner 2.2.126 with semgrep 1.187.0. Read literally, B3 would
make the Driver stop at step 1.

They do resolve in one lock: two groups declared in `[tool.uv] conflicts`, checked on a copy of the
repository's pyproject/uv.lock: `uv lock` succeeds; the main `.venv` holds security (+ docs, release,
requirements); `UV_PROJECT_ENVIRONMENT=<root>/.venv/plugin-scanner uv sync --only-group plugin-scanner`
holds plugin-scanner; a later main `uv sync` leaves it; both run via `uv run --no-sync --project`.
The spec is written that way (sections 3, 4.4, 4.5); the stop rule now applies to `uv lock`, install
or offline failure. Also fixed: round 1's "two groups in conflicts, each synced by dev" was wrong (one
environment cannot hold both). The steering session confirms or refuses this two-environment design.

Also found: `.vscodeignore` ships `out/` except `out/reports/**`, `out/site/**` and a few others, so
the export under `out/security/tree/` would ship in a VSIX built after a scan; `out/security/**` is
added (4.2 item 4, proof 7).
