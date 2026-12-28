# CR-704 rebase on origin/main (f341e193): done, 8 commits, head b1ebb33d, tree clean, nothing pushed
Gate: `just check` and tests not run (the launch message forbids them); CI of ddf2177 is stale for this head.
Ran: `fnm exec -- npm run check-types` passed; `requirements_log.py --check requirements/tiers/log.md` passed.
Also: no conflict marker (`git grep`), no merge commit (`git log --merges`), commit messages identical to ddf2177's.
Unproven: main's `code-blocks` and `gfm` walks have not run on this branch's bench and support code.
open: none

## Hunks

### c2c8cfd9, requirements/guidelines/project.guidelines.md
Acceptance shards listed as the union, in the order of `e2eGroups.ts`: `rendering-core`, `code-blocks`, `gfm`,
`diagrams`, `lifecycle-sync`, `trust-security`.

### f1e90213, .github/workflows/ci.yml (acceptance matrix)
Same union of six groups. The `diagrams` conditions and limits merged without a marker (final: 12 and 7 minutes,
5 and 3 for the others; `code-blocks` and `gfm` take the set-up without PlantUML).

### f1e90213, docs/how-we-test.md
Both paragraphs kept (main's `code-blocks` and `gfm`, then our `diagrams`); the six groups listed.

CHANGELOG.md, requirements/tiers/log.md and the other shared files merged without a marker.

## Earlier rebase (onto 1b846272, head 0bf3978f)

- CHANGELOG.md: both Unreleased lines kept, CR-704 above CR-703.
- test/walks/bench.ts: main's `openPageServer` reused, our `withheld` is a rejecting `read` (404); our workspace removal kept.
- project.guidelines.md, how-we-test.md: both sides' text kept.
- ci.yml: main's 5 and 3 minute limits for the other shards, ours for `diagrams`; `test_workflows.py` reads them per shard;
  `ci.guidelines.md` rule 11 and CONTRIBUTING.md give both sets of figures.
