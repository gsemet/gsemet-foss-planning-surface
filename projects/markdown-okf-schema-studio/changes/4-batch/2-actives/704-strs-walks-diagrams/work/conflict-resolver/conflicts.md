# CR-704 rebase on origin/main (f341e193): done, 8 commits, head dc467904, tree clean, not pushed
Gate: the rules name no fast gate; `just check` not run. CI of b1ebb33d is stale for this head.
Ran at dc467904: `fnm exec -- npm run compile`, `node --test out/test/site/howWeTest.test.js`: 13 pass, 0 fail.
Also: no merge commit (`git log --merges`), authors and commit messages identical to b1ebb33d's.
Unproven: main's `code-blocks` and `gfm` walks have not run on this branch's bench and support code.
open: none

## Fix after b1ebb33d (CI: `How we test lists the groups of the acceptance job`)
The group list of docs/how-we-test.md, wrapped by the earlier resolution, is back on one line. Amended into
12832c93 (now be529610) by an `edit` stop and `git rebase --continue`; only that file differs from b1ebb33d.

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
