# Command output (head 76eab682b, VS Code 1.151.0, Windows 11, isolated profile)

## Finding 1: scripts/repro-frontmatter-yaml.mjs on fixtures/fm.md

```text
title typed "Fix for bug #12" | - ["title: Release notes"] + ["title: Fix for bug"]
summary typed "Step 1: install" | - ["summary: Short text"] + ["summary:","  Step 1: install"]
owner typed "[draft] Ann" | - ["owner: Bob"] + ["owner: |","  [draft] Ann"]
version typed "2.0" | - ["version: \"1.0\""] + ["version: 2"]
```

With a schema (fixtures/bundle), the same kind of text is kept:
`title: Typed note` became `title: "Fix bug #12: now"`.

## Finding 2: scripts/repro-stale-tab.mjs

```text
6s after return: {"text":["Bravo paragraph."],"editor":[]} dirty true
clicked the block: {"text":["Bravo paragraph."],"editor":[]} dirty true
status: "The preview is stale. Refresh it before editing this block."
after Refresh: [ 'Bravo paragraph. TYPED' ]
```

## Finding 3: scripts/repro-maximum.mjs

```text
typed          count: 2  | status: ["Preview ready"]
after Enter    count: 2  | status: ["Preview ready","Schema validation failed: must be <= 10"]
after Ctrl+S   count: 99 | status: ["Preview ready"]
```

## Finding 4: scripts/repro-external.mjs, FILE=ext4.md MODE=append

```text
typed          disk: ["Bravo paragraph."]                             dirty: false
appended +4s   disk: ["Bravo paragraph.","Appended by another tool."] dirty: false
Done +3s       disk: ["Bravo paragraph.","Appended by another tool."] dirty: false
editor message: "The preview is stale. Reopen the block before saving."
```

## Lossless editing checks (no defect): CR LF file with a byte order mark

Checkbox, radio, paragraph, table cell, list item and admonition body edits each changed only
their own line; the byte order mark and CR LF endings were kept.
