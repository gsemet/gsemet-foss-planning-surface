# CR-108 investigation (round 0)

Base read: worktree at 25fb912 (branch of CR-107, which holds CR-106 / okf-03 as 69ac145 and the HTML reports bdf7de3). `pyproject.toml` version is 0.19.0 (version_provider uv, no bump at this base).

## What exists, what does not
- `docs/spec/` does NOT exist. `docs/source/specifications/` does NOT exist. Both are new. `docs/` holds only `source/` (explanation, how-to, reference, tutorials, `_static`, `index.md`, `conf.py`).
- Existing material to reuse: `docs/source/reference/validation-codes.md` (E0-E11, W0-W24, I1, retired E2/E5/E6/E7/E9, exit codes, "A link that leaves the bundle"), `okf-schema-vs-spec.md`, `okfreq-frontmatter.md`, `okfreq-configuration.md`, `okfreq-acceptance-paths.md`, `kb-commands.md`, `explanation/project-feature-coverage.md` (72 lines, to get one row), `docs/source/index.md` (grid cards + hidden toctree).
- Skill `humanizer` is installed at `C:/Users/gaeta/.claude/skills/humanizer` (listed; content not read).

## Spec expectations checked at this base
okf-03 behaviour already holds here (checked by reading code and running the CLI on a scratch bundle):
- Retired codes E2, E5, E6, E7, E9 are documented as retired; W19 (not a concept), W20, W21, W22, W23, W24 (unknown version) exist. Nested list `x: [[1, 2], [3, 4]]`: `validate` gives no finding, `lint --diff` leaves that line (it only adds `links: []`/`backlinks: []`). So no nested-list gap; the `valid` example idea works.
- Symlink refusal: `_internal/utils.py` `_walk_bundle`, `BundleBoundaryError`, message `Concept path is outside the bundle: PATH (bundle: BUNDLE)`, exit 2. `okfkb` commands that catch it: `update`, `validate`, `search`, `get`, `read`, `query` (`okfkb/cli.py`); `init` and `new-finding` do not walk. `okfreq/cli.py` ~253-320 maps it to exit 2, other errors 1. Not run on a real symlink yet (needs Windows symlink right; tests must skip).
- `okfreq`: JSON `format_version` 3 (`core.py` 3431, schema const 3), `superseded_by` path + `replaced_by` list (`core.py` ~1896-1961, 2486-2776, 3385); `supersede OLD NEW...` takes the first NEW as `superseded_by`. `execution_evidence.status = not_collected`. Markers default `@implements_req`, `@tests_req`, `@accepts_req` (`core.py` 85-87, 990-1011). W003/W004 at `core.py` ~2420-2441. Modes: `linked-swrs`, `linked-swrs-and-validation-test`, `linked-swrs-and-acceptance-paths`.
- `okfkb`: nine schemas in `src/okf_schema/data/kb/_schema/` (plus `Base`); `Reference` folder is `reference/`. Finding schema requires `[type, confidence, context]`; guideline (`knowledge-base.guidelines.md` line 73) also lists `generated.at`: the example the spec gives is real. `replaced_by` appears in Experiment, Finding, Playbook, Principle schemas (check the other types in round 1).

## Known gaps still holding (expected list)
- Holds, shown by running `validate`: W7 on block-list `sources` and `verified` (message says `lint` leaves them); W13 on `sources[].resource: dashboards/exec-revenue` (scope with a `/`).
- Holds, by code: `okf-schema init` schema still declares `timestamp` (`cli.py` ~202) -> `scaffold-teaches-timestamp`.
- Not run: index entry keeps old description (`api.py` ~1389 "preserved descriptions") -> `index-stale-descriptions`; to run in round 1. Also `index` rewrites authored sections.
- `Attested Computation` fields: no check seen; left to another CR.
- Closed by okf-03, so NOT gaps: nested lists, `replaced_by` in OKF-REC, missing `generated.by` (W22), symlink reach, `lint` output, unknown version (W24), `format_version` 3.
- Found while writing: `W4` fires on every subfolder without `index.md` in a bare bundle (not a gap, just for examples: add `index.md` to valid examples to get zero warnings). Valid examples must also have a schema in `_schema/` (else W6), `generated.at`+`by` (else W3), a `by` that is a valid actor (else W10), and `description` (W1).

## Smallest change
New files: `docs/spec/{okf-schema,okf-kb,okf-rec}.md`; `docs/source/specifications/{index,okf-schema,okf-kb,okf-rec}.md`; `tests/test_public_specs.py`. Edits: `docs/source/index.md` (card + toctree), `README.md` (links), `reference/okf-schema-vs-spec.md` (link), `explanation/project-feature-coverage.md` (row), `documentation_files` in SwRS CORE-009, OKFKB-003, OKFREQ-008 (they already list docs files; then `okfreq lint requirements` to refresh), `requirements/tiers/log.md` (entry on top, newest first, dated heading `## 2026-12-15` exists). No runtime, schema or packaged file changes; wheel must not ship `docs/` (check `test_shipped_files.py`/`test_package.py`).

## Risks
- The bundled `skills/okf-schema/references/okf-v0.3.md` line 1 names the commit as `527e81a` (7 chars). The spec's test 6 wants the full 40 characters "the one the bundled copy names". Full SHA exists only in the spec: `527e81aff55992be21507e97004286789126f88c`. Test must check the full SHA starts with the 7-char one, not read the full one from the bundled file. Adding the full SHA to the bundled copy would change a packaged file (out of scope).
- Environment: `uv run` with default Python 3.15 fails (mypy's `librt` needs MSVC). `uv run --no-dev --python 3.12 -- okf-schema ...` works. Running `just docs` (sphinx) needs the dev/docs group; may not install here. I created `.venv` in the worktree by running uv (untracked? `git status` was clean, so it is ignored). Fixture bundles are in the CR `work/scratch/` (b1, b2).
- Symlink tests: Windows may lack the right; skip with message, as the spec says. Windows junctions also count.
- Test examples must compare POSIX paths, UTF-8. Messages include absolute paths (long); invalid examples should match on code and stable text only.
- Version in header: 0.19.0 at base; a later bump changes `pyproject.toml` (test must not tie to later releases).
- Doc build is `-W`: no relative link out of `docs/source`; links to `docs/spec` use the GitHub URL on main (will 404 until merged; hand check).
- Scale: three technical specs plus four human pages plus 9 KB types of examples is large; the codes list in `okf-schema.md` must equal validation-codes.md set minus retired (mechanical).
- Humanizer pass and agent-plugins.org read depend on network/skill; if the site cannot be read the hand-back says so.

## Questions only the user can answer
None blocking. One to confirm: OK to leave the 7-char vs 40-char SHA handled in the test as a prefix check (above)?

## Evidence plan
Kind: documentation plus tests, no UI. Before/after: `docs/spec/*` and `docs/source/specifications/*` files exist (before: absent); `uv run pytest tests/test_public_specs.py` output (fails before, passes after); `sphinx-build -W -b html docs/source docs/_build/html` log and the three pages reachable from the home page (rendered page check, a screenshot only if the project's screenshot guideline asks: none found in AGENTS.md); `just preflight` log and generated diffs. Cannot be shown: Linux/macOS CI runs, the live GitHub rendering and links to `main` before merge, the manual "self-contained" read and the 40-char link opened by hand, the humanizer before/after diff beyond a text comparison.
