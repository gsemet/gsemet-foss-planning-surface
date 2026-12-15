# CR-109 round 1b: restore generated files

Context: `just preflight` (long gate, passed) regenerated 7 tracked files. The specification says none of these generated changes belong in CR-109, whose only change is `chantier.yaml` (commit e8c167e, approved).

## Checklist

- Restore exactly the 7 tracked paths to HEAD: done
  - `CHANGELOG.md`
  - `examples/okfreq-examples/dist/requirements-report.json`
  - `examples/okfreq-examples/dist/requirements-report.md`
  - `examples/okfreq-examples/requirements/config.yml`
  - `examples/okfreq-examples/requirements/tiers/strs/StRS-CORE-001.md`
  - `examples/okfreq-examples/requirements/tiers/swrs/SwRS-CORE-001.md`
  - `examples/okfreq-examples/requirements/tiers/swrs/SwRS-CORE-002.md`
- Touch no other file, no commit: done
- `git status --porcelain` empty: done (checked after the restore, no output)

Command run: `git -C C:/Users/gaeta/Projets/okf-schema.worktrees/batch-02-CR-109 restore -- <the 7 paths>`

## Gates

No gate re-run this round (nothing but restoring tool output; the long gate passed in round 1).

## Open points

None.
