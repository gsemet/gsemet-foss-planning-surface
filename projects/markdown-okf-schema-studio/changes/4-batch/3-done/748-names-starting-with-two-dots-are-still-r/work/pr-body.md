## Summary

A file or folder whose name starts with two dots, such as `..drafts` or `..top.md`, is inside the folder that holds it, but several checks took it as outside. Its images and includes were refused, links to it were blocked, frontmatter links to it were errors and a `conf.py` above it was not found.

## Deliverables

One containment test, `src/core/path/isWithin.ts`, replaces the separate copies. Only `..` itself, `..` followed by the separator, or another drive leaves a folder:

```ts
const relative = path.relative(root, candidate);
return relative !== ".." && !relative.startsWith(`..${path.sep}`) && !path.isAbsolute(relative);
```

| For a name that starts with two dots | Before | After |
| --- | --- | --- |
| Image or include, trusted workspace | refused | shown |
| Same, preview with restricted reads | refused (`resource-outside-root`) | still refused (`hidden-path` below a folder the preview may read, as for any name that starts with a dot; an include outside the document folder stays `resource-outside-root`) |
| Link or wikilink to a note | blocked | opens |
| Frontmatter link, configured or default root | error or ignored | as for any other folder |
| Filename stem of a file `..top.md` | error | found (a folder `..drafts` is still not indexed) |
| `conf.py` for a document in such a folder | not found | found |
| File change in a workspace stored below a folder such as `tmp` | ignored | rendered again |
| A home folder of such a name, restricted reads | the folder containing it was not seen as too broad | too broad |

`../outside.md`, another drive and a symbolic link that leaves the folder are refused as before.

## Changes

- `src/core/path/isWithin.ts`: the shared test, used by resource reads, link navigation, frontmatter links and stems, `conf.py` lookup, file watching, the KaTeX fonts of HTML export, and the two checks that were already right.
- One new test per case, with the refusals that must stay as controls.
- A search of `src/` for `startsWith("..")` finds no line.
- Requirements rows and scenarios for these cases, a requirements log entry and a changelog line.

## Autonomous decisions

- One shared containment test replaces the separate copies, the two that were already right included.
- The KaTeX font check of HTML export is changed too, for the same rule everywhere, although its fonts cannot meet the fault.
- A preview with restricted reads keeps refusing names that start with two dots, as it refuses any name that starts with a dot.

## Impacts

No visual change: files and folders of such a name now behave like any other. A preview with restricted reads keeps refusing them, with a different refusal code. The table above was checked before and after on real files on Windows with the built code, at a740de4.

## Blast radius

Grade: 2. The check guards file reads and navigation in several features. It only widens what counts as inside for names that start with two dots; a plain `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at a740de4
- [x] Review: approved, at a740de4 (carried from 4a6f848: clean rebase, same patch)
- [x] CI green at a740de4 (the real VS Code jobs do not run on a pull request)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
