## Summary

A PlantUML diagram kept in its own file (`{uml} diagrams/flow.puml`), or written in a Markdown
document pulled in with `{include}`, could not use `!include`. With the built-in engine (the
default), the preview showed `PlantUML file ... could not be read.` instead of the diagram. The
preview now draws it, reading each top-level include from the folder of the file that holds the
diagram.

Part of #557.

## Deliverables

The preview host now learns, from the render itself, which files a diagram may include from:

```mermaid
sequenceDiagram
  participant R as Render
  participant H as Preview host
  participant P as Preview page
  R->>H: HTML and the list of include bases (plantUmlBases)
  H->>H: rememberRenderBases: accept them as "from"
  H->>P: HTML (data-plantuml-base on the diagram)
  P->>H: previewPlantUmlInclude(path, from = base)
  H->>P: text of the file next to the base
```

Before this change the second and third steps did not exist: the host only accepted a `from` it had
given in an earlier include answer, so the first include of such a diagram was refused.

## Changes

- The render returns every include base it writes into the HTML as data (`plantUmlBases`). The host
  never reads the HTML back, so a `data-plantuml-base` typed as raw HTML in a document is not
  accepted.
- When the preview applies a render, the host accepts its bases as the `from` of an include request,
  next to the file ids it gave itself. It does so after its last wait and before the page gets the
  content.
- The file read rules are unchanged: the workspace and Restricted Mode limits still decide which
  file is read, and any other `from` is refused as before.
- `docs/user/plantuml.md` and the requirements of the built-in engine's includes say the same.

## Impacts

A visible change, with the built-in engine:

| Engine and trust | Before | After |
| --- | --- | --- |
| Built-in engine (default), trusted workspace | top-level `!include` of a `{uml}` file or an included document refused | read from the folder of that file, inside the workspace |
| Built-in engine, Restricted Mode | refused | read only in the document's folder and below |
| Java engine (`useJar`), trusted workspace | the JAR reads the includes | unchanged |
| Editor host that cannot run processes | always the built-in engine, refused | as the first row |

## Blast radius

Grade: 1

One list collected by the render and one call in the preview host; a plain `git revert` restores the
previous refusal. The host accepts more `from` values than before, limited to files the render of
the shown document named, and the read rules still apply to each file.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS DIAG-053 and DIAG-068 updated, markers in code and tests,
      `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just preflight` on Windows (static stage) at ced2f57: pass; 5581 unit tests
      pass and 8 are skipped, 56 and 116 more tests pass. At 1ea4cd7, where only the changelog line
      changed, `just release-notes-check`: pass
- [x] Review: approved, committed as 1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39
- [ ] CI green

## Autonomous decisions

- The host accepts the bases of any render of the current document that the preview applied, not only
  the latest one, because it already answers a page that is a few renders behind.
- The bases share the memory of the file ids the host gives: at most 1024 entries, the oldest
  dropped first, emptied when the preview follows another document.
- The bases come from the render's data, not from the HTML.
- They are remembered only for a render the preview shows, after the last check that it is still the
  one to show.

## Known gaps

- A render that writes more than 1024 distinct include bases keeps only the last 1024: the top-level
  includes of the first ones are refused.
- In the side-by-side comparison with the last commit, a diagram of the old text whose including file
  the current render no longer names (for example a removed `{include}`) still has its includes
  refused, as before this change.

## Internal references

- CR-526 `include-fix`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
