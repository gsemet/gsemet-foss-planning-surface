## Description

Some `okfreq` commands ended with a Python traceback or counted an error as a warning.

- **Warnings are told by their code** (`W` and digits, then a space), not by a first letter `W`. One function serves `validate`, `lint`, `status` and the report.
- **No `config.yml`:** each command that needs it prints one line naming the folder given and the places searched, and exits 1. `load_config` raises `RequirementError` instead of `FileNotFoundError`. `index`, `search` and `graph` are unchanged.
- **Empty `scopes:`:** `move` answers `unknown scope: NAME; config.yml has: none`; `scope` and the JSON report give `{}`.
- **Folder of copies** that cannot be removed after `move` or `purge`: the result and exit code are kept, and one warning names the folder.
- **`config-merge` and `import`** check the merged configuration with every check of `load_config` and write nothing when one fails.

Blast radius: low. Only `okfreq` is touched, and no exit code changes for a case that worked before; the one change below is the fault being fixed.

**For the release notes:** an error under a folder whose name starts with `W`, or on drive `W:`, is no longer counted as a warning, so such a project now fails.

### Requirements and pages

- Requirements amended: `SwRS-OKFSCHEMA-OKFREQ-005` (S8), `006` (S3), `022` (S4, S5) and `025` (S4).
- Pages: `okfreq-cli.md`, `okfreq-configuration.md`, the feature coverage map and the `okfreq` skill's `operations.md`.
- Example, in a folder without a bundle:

  ```text
  $ okfreq validate PROJECT
  Error: no config.yml in PROJECT, nor in its requirements, .agents/requirements or .github/requirements folder
  ```

- `CHANGELOG.md` lists the fix.

### Product surfaces left unchanged

- Scaffold guidance (`src/okf_schema/data/`): no setting, default or authoring step changes.
- Examples: the changes are refusals and a warning that needs a failing removal; the showcase's `config-merge` still succeeds.
- `justfile`, packaging and CI: no new file, dependency or command.

### Verification

At 083969f, the `okfreq` command line was run on disposable projects and compared with `origin/main` (6b640df): each behaviour above holds. `just preflight` passed on Windows, and CI `preflight` (3.12, 3.13) and `cross-platform (windows-latest)` passed.

### Existing tests

No expected text of an existing test changed. One purge test now patches the removal in `move`, which both commands share.

## Type of Change

- [x] Bug fix
- [ ] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (at 083969f, on Windows)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings

## Known gaps

- The long gate ran on Windows only. Linux, with the folder-permission tests of the folder of copies, is covered by the CI `preflight` jobs at 083969f.
- macOS is not covered at 083969f: GitHub never gave the non-blocking job a runner.
- The feature coverage map's row "Requirements moved to another scope" lost an "and" before "each failure point"; the sentence is left as is.

## Internal references

CR-135, batch-04.
