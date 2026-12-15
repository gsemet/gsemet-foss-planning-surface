## Description

Declares the repository's long gate in a committed root `chantier.yaml`, so every clone knows that the full check run before a pull request is `just preflight`. Until now the file existed only as an untracked copy in one local checkout.

The file holds three lines and nothing else:

```yaml
long_gate:
  commands:
    preflight: just preflight
```

`preflight` is the gate's name and `just preflight` is the existing recipe that `AGENTS.md` already requires before a commit. It is the only path in the diff.

Surfaces reviewed (`AGENTS.md`): none is affected. The file configures how this repository is maintained; no code of `okf-schema`, `okfkb` or `okfreq` reads it, and it is in neither the wheel nor the sdist include lists of `pyproject.toml`. So no documentation, skill, scaffold, requirement, example or test changes.

Decision: the maintainer deletes the untracked copy in the main checkout before the merge, and no one else does. A gate refused between that deletion and the fast-forward (`chantier.yaml names no long gate`) is simply run again afterwards.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update
- [ ] Refactoring

Maintenance: repository configuration (`chore`).

## Blast radius

Grade: 1. Local and isolated: one new 53-byte file that no runtime code reads. A plain `git revert` restores the previous state.

## Known gaps

- Merging needs one manual step: the untracked `chantier.yaml` in the maintainer's main checkout must be deleted before the merge, or git refuses to fast-forward over it.
- The long gate ran on Windows only; Linux and macOS are covered by CI alone.

## Checklist

- [x] I have run `just preflight` and all checks pass (at `e8c167e`, on Windows)
- [ ] I have added tests that prove my fix is effective or my feature works (No behaviour change: no test)
- [ ] I have updated the documentation accordingly (No documentation affected)
- [x] My changes generate no new warnings
- [x] Review: approved, committed as `e8c167e`
- [x] Verified at `e8c167e`
- [x] CI green at `e8c167e`
