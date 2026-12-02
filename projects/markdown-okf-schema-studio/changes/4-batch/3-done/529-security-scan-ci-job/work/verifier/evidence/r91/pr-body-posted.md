## Summary

The HOL plugin registry grades this plugin "Caution": two high findings that are false positives, no `SECURITY.md`, no Dependabot configuration, no `.codexignore`, incomplete Codex interface metadata, and "Continuous scanner CI not detected". This pull request fixes every finding of that scan without weakening a test, and adds a security scan that runs offline, is pinned by the lock file, runs locally with `just security-scan` and in CI as a `security` job. The scan fails on a high or critical finding and reports the rest, the way `just audit` does.

Fixes #556

## Deliverables

What the scan reads and how it decides (one run, three tools, one verdict; every tool runs even when an earlier one failed):

```mermaid
flowchart LR
  HEAD["git archive HEAD<br/>(LFS filter off)"] --> TREE["out/security/tree/"]
  TREE --> DS["detect-secrets<br/>+ .secrets.baseline"]
  TREE --> SG["semgrep<br/>+ .semgrep/ rules"]
  TREE --> PS["plugin-scanner<br/>+ .plugin-scanner-allowed.json"]
  MAN["test_plugin_manifests.py"] --> SUM
  DS --> SUM["scripts/security_scan_summary.py"]
  SG --> SUM
  PS --> SUM
  SUM --> V["ci-security: passed | FAILED"]
```

What the HOL scan said, and what it says now (plugin-scanner 3.61.0, run on the repository before and after; the HOL registry's own scan reported two findings that 3.61.0 does not, marked below):

| Finding | Before | After |
| --- | --- | --- |
| `HARDCODED_SECRET` (test constants) | 3 | 0 |
| `DANGEROUS_DYNAMIC_EXECUTION` in a comment or a script | `vegaPreview.ts`; `qa.mjs` (reported by the HOL scan, not by 3.61.0 on the base) | 0 |
| `DANGEROUS_DYNAMIC_EXECUTION`, deliberate (build step and tests) | 4 | 4, each allowed with a reason |
| `SECURITY_MD_MISSING`, `DEPENDABOT_MISSING`, `CODEXIGNORE_MISSING` | the files were missing (3.61.0 on the base reports the first two; the Codex target was not scanned, so not the third) | present, none reported |
| Codex interface fields (`PLUGIN_JSON_INTERFACE_*`) | not scanned by 3.61.0 on the base: no Codex manifest | scanned, none reported |
| Grade | C (79) | A (94) |

The scan commands, from the repository root:

```sh
just dev            # also fills .venv/security/ and .venv/plugin-scanner/
just security-scan  # reports in out/reports/security/, non-zero on a blocking finding
just ci-security    # security-scan, then "ci-security: passed" or "ci-security: FAILED"
```

## Changes

- **Scan.** `just security-scan` and `just ci-security`; `just preflight` runs `ci-security` right after `ci-static`, and `just dev-ci security` installs only what the scan uses. The `security` job in `ci.yml` runs on every pull request and every push to `main`, uploads the reports of `out/reports/security/`, and is needed by the `checks` aggregate. `scripts/security_scan_summary.py` (standard library only, 58 unit tests) judges the three reports and the manifest check, and fails on a missing report, zero files scanned by semgrep, or a malformed allowance file.
- **Tools, from PyPI, exact versions, in `uv.lock`**: detect-secrets 1.5.0 (secrets, `--no-verify`), semgrep 1.187.0 (repository's own rules in `.semgrep/`, metrics off, no registry), plugin-scanner 3.61.0 (HOL's own scanner, offline). plugin-scanner and semgrep cannot share one environment (plugin-scanner needs `mcp>=1.30` and `jsonschema>=4.26`, semgrep pins `mcp==1.29.0` and `jsonschema<4.26`), so each lives in its own environment nested in `.venv/` and the main `.venv` holds neither; `pyproject.toml` declares the two groups exclusive. A guard test keeps any recipe from syncing or running them in the main environment.
- **What is scanned**: the committed tree of `HEAD`, exported with the LFS filter off, so a local run and CI give the same result.
- **Allowances are explicit**: `.secrets.baseline` (11 reviewed false positives, each with its type and hashed secret), `.plugin-scanner-allowed.json` (4 entries, each with a reason; file and rule, not line), and `nosemgrep` comments with a reason on 5 deliberate lines. No ignore glob, no disabled plugin or rule.
- **Manifest check** (`test/build/test_plugin_manifests.py`) is part of the scan and covers the new Codex manifest.
- **HOL findings**: `SECURITY.md` (reporting through GitHub private vulnerability reporting, supported versions, a "Privacy" section), `.github/dependabot.yml` (npm, uv, github-actions; weekly, minor and patch grouped), `.codexignore`, and `.codex-plugin/plugin.json` with the complete `interface` object. `scripts/version.py` writes the new manifest at each release; `.vscodeignore` keeps it and the scan files out of the VSIX.
- **False positives reworded, tests unchanged in effect**: `vscode-ui.test.mjs` (8 tests before and after), `readOnlyRoot.requirements.test.ts` (10) and `readOnlyImages.test.ts` (7) (a constant renamed and revalued), `qa.mjs` (`page.$$eval` to `page.locator(...).evaluateAll`), and a comment in `vegaPreview.ts` (no code change).
- Docs: `docs/how-we-test.md` and its diagram, `AGENTS.md`, `CONTRIBUTING.md`.

## Impacts

No visual change and no change to what the extension does. The VSIX gains one file, `SECURITY.md`; none of the other new files (manifest, scan rules, baselines, `out/security/`) is packaged (`just package` after a scan, file list checked). Developers get one more local target, one more job, and two more environments under `.venv/` after `just dev`.

## Blast radius

Grade: **3**. CI, the lock file and the release version commit (a sixth manifest) change; the extension's code does not. A `git revert` of the whole pull request restores the previous behaviour; the new job is isolated from the others and gates `checks` only through its own result, so a red scan can also be fixed forward by an allowance entry.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_security_scan_summary.py` (58), `test_plugin_manifests.py` (Codex manifest and its refusals; 27 guard removals each caught), `test_workflows.py` (job, environment split, preflight order), `test_release.py` (six manifests)
- [x] Requirements: SwRS-MDOKFSTUDIO-CORE-074 (Codex manifest) and SwRS-MDOKFSTUDIO-CORE-075 (six manifests, one version) updated in `test/build/test_plugin_manifests.py` and `test/build/test_release.py`; `just requirements-update` run
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` and `just preflight` (with `ci-security`) pass at the pushed head (91dfe7dd, which contains `origin/main`)
- [x] Review
- [x] CI green: `security` (82 s of its 15-minute limit), `static`, `static-windows`, `visual`, `visual-2`, `viewer-graph`, `report` and `checks` at 91dfe7dd; the real VS Code jobs run on `main` only

## Autonomous decisions

- **Offline proof is limited**: plugin-scanner ran with `HTTP_PROXY`, `HTTPS_PROXY` and `ALL_PROXY` pointing to a dead port and gave the same findings as without; this proves only that clients honouring proxy variables do not reach the network. It never runs `submit`, `--online` or the `cisco` extra.
- **Codex `capabilities`**: `["Read", "Write"]` (the skill is documentation an agent reads while it writes Markdown files); no closed list is published, OpenAI's own manifests use `Interactive`, `Read` and `Write`, and the manifest test allows only these three. Screenshots: `showcase-hero.png`, `showcase-diagrams-cream.png`, `showcase-schema-cream.png` (no user name or home path in them). Asset paths start with `./`, which plugin-scanner 3.61.0 requires.
- **semgrep rules** (`ERROR` blocks): `js-eval`, `js-new-function`, `js-string-timer`, `js-shell-command`, `python-eval`, `python-subprocess-shell`, `python-unsafe-yaml-load`, `shell-download-piped-to-shell`; `js-page-html-write` (`WARNING`, `src/page/`, 14 matches, reported only). A `.semgrepignore` replaces semgrep's default list, so `test/` and `tests/` are scanned.
- **`nosemgrep` lines**: `esbuild.mjs` (build-time `new Function` that runs the page assets module just bundled; never shipped), `test/build/test_workflows.py` (`eval` of a workflow condition in the test's own evaluator), `test/page/chartCsp.test.ts` and `test/page/excalidrawCsp.test.ts:121` (each the control that proves the page's Content Security Policy refuses a string timer, so eval), `test/page/modules/vegaChart.test.ts` (checks the guard refuses `new Function`).
- **`.plugin-scanner-allowed.json`**, all `DANGEROUS_DYNAMIC_EXECUTION`: `esbuild.mjs` (build-time, never shipped), `test/build/test_workflows.py` (test evaluator), `test/page/modules/vegaChart.test.ts` (checks the guard refuses it), `test/visual/capture_final_checks.py` (a `new Function` in a script the visual check runs in the page). The allowance is per file and rule; semgrep still blocks a new `eval(` at line level.
- **`.secrets.baseline`** (all `is_secret: false`): three base64-looking `previous-campaigns` folder paths in `.agents/skills/markdown-studio-exploratory-qa-claude/SKILL.md:8`; two hashes in `guidelines.lock.json` (16, 23); three expected SHA-256 values in `test/build/perf547ThreadIndex.test.ts` (24, 26, 27); one pinned stylesheet hash in `test/core/preview/commentStyles.test.ts:17`; two made-up revisions in `test/site/poGallery.test.ts:37` and `test/site/reviewIndexText.test.ts:6`.
- **Beyond the specification, same intent**: the summary script also fails on a tool's non-zero exit status and on a semgrep scan error, and counts identical plugin-scanner findings once; the report folder is emptied at each run; `PYTHONUTF8=1` for semgrep on Windows; a private `_security-envs` recipe holds the two sync lines used by `dev`, `update` and `dev-ci security`; `test_plugin_manifests.py` skips the top-level `out/` when counting skill copies, because the scan's export holds a copy.
- **Reworded texts**: `FIXTURE_OWNER` constant in `vscode-ui.test.mjs`; `HOME_MARKER = "home-folder-marker-text"` in the two test files; "no string-to-code evaluation (see `vegaChart.ts`)" in `vegaPreview.ts`.
- **"Privacy" section of `SECURITY.md`**, checked against `src/` and `skills/` (no network call, remote resources blocked by a strict CSP, links opened only on click, external PlantUML opt-in and off by default):

  > The extension and the writing skill collect no data and send none: no telemetry, no account and no network call of their own. The preview loads no remote resource that a document names: no remote image, media file, font, style sheet, chart data or PlantUML `!include`. An HTML export embeds the local images and leaves the others out. A web or mail link opens in your browser or mail program only when you click it. External PlantUML is off by default. When you turn it on in a trusted workspace, the extension runs the PlantUML installed on your machine under PlantUML's `ALLOWLIST` security profile and allows it no address; what that program reads is then decided by PlantUML. VS Code, your other extensions and the agent that reads the writing skill have their own privacy terms.

## Known gaps

- **Private vulnerability reporting is not enabled on this repository yet**, so the report link in `SECURITY.md` does not work until the owner turns it on (owner action below).
- **A red `security` job on a planted finding is not proved in CI**: it is proved locally (an `eval(` under `scripts/` and under `test/`, a credential-shaped string; each run ends `ci-security: FAILED`), but no throwaway branch was pushed to the forge. The reviewer may push one.
- **The `security` job on the push to `main`** is read after the merge.
- **How Dependabot's `uv` updates handle the conflicting groups** shows only at its first weekly run; a grouped update moves both version sets of the seven forked packages (`click`, `jsonschema`, `mcp`, `pyee`, `rich`, `sphinx`, `wrapt`), and the reviewer checks that both sets moved in `uv.lock`.
- **The HOL registry's new grade** and its "Continuous scanner CI" signal depend on its own rescan schedule.

## Owner actions in the repository settings

- Enable GitHub private vulnerability reporting (`SECURITY.md` points to it), Dependabot security updates, and secret scanning with push protection (it covers the git history and the pushes, which the job does not read; the history was checked once with gitleaks 8.30.1 and no leak was found).
- Add `security` to branch protection only if jobs are protected by name; the `checks` aggregate already needs it.

## Internal references

- Planning: batch-11, CR-529 (issue #556).

---

🤖 Generated with [Claude Code](https://claude.com/claude-code)
