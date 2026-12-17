## Summary

The requirement texts of the `workspace`, `embed` and `delivery` scopes now follow the requirements guidelines: a short third-person title, one statement with one SHALL and "Markdown OKF Studio" as its subject, a third-person user need, the refusals, boundaries and failures as typed scenarios, and the implementation details (message names, API names, pixels, milliseconds, code) in the verification notes. Nothing the extension does changes.

Once the bundle reads that way, the two wording checks `one-shall` and `description-length` of `just requirements-lint` stop being advisory: the recipe runs the script with `--strict`, in every scope. The three other checks stay warnings. The wording check gets its own requirement and a committed exception list, empty at the start.

## Deliverables

The old and new statement of each requirement is in the diff of its file.

- Every in-force requirement of the three scopes reworded; ten SwRS split in two where one description held two behaviours (new ids by `okfreq new`, markers moved with the code and tests). No StRS is split.
- New SwRS `SwRS-MDOKFSTUDIO-DELIV-037` (parent `StRS-MDOKFSTUDIO-DELIV-002`, the check that gates a release, next to the marker check and `just check`): the requirements lint refuses a statement of the wrong form, unless the exception list names it.
- `scripts/requirement-wording-exceptions.txt`: one `<id> <rule> <reason>` line per exception, empty today. The script reads it by default (`--exceptions PATH` for another list); an entry hides its warning in both runs; a line that cannot stand (bad shape, unknown or out-of-force id, another rule, a requirement that already passes) exits 1 with `<file>:<line>: <detail>`.
- `justfile`: `requirements-lint` passes `--strict`; the summary line says which two rules block and which three warn.
- Two `editing` SwRS (`EDIT-020`, `EDIT-138`) shortened to 60 words, the only other blocking failures at the base.

Warnings of the wording script on the whole bundle:

| Rule | Base | Head |
| --- | --- | --- |
| `one-shall` | 59 | 0 |
| `description-length` | 38 | 0 |
| `implementation-detail` | 7 | 0 |
| `title-imperative` | 1 | 0 |
| `title-length` | 44 | 2 (two `editing` titles, advisory) |

## Changes

- Requirement files under `requirements/tiers/{strs,swrs}/{workspace,embed,delivery}/`, the ten split SwRS and `DELIV-037`.
- `scripts/check_requirement_wording.py`, its test `test/build/test_check_requirement_wording.py`, `justfile`, `docs/how-we-test.md`, `requirements/guidelines/project.guidelines.md`.
- Marker, comment and test-title lines in `src/`, `test/` and `scripts/` that cite a split id; no product code changes.
- `requirements/tiers/log.md` and the generated Links blocks and indexes (`just requirements-update`).

## Impacts

No visual or behaviour change. A requirement that breaks the two blocking rules now fails `just requirements-lint` (so `just check` and the `static` job) unless the exception list names it.

## Blast radius

Grade: 1. Requirement texts, one lint recipe and its script. A plain `git revert` restores the advisory check.

## Test plan

- [x] New or changed tests (they fail on the previous code): the test that reads the `justfile` and the cases for no SHALL, 60 words, an exception entry and a malformed exception line
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` passed at d6d48aa; `just preflight` (static and security stages, Windows) passed at 5a9c030, before a one-requirement wording fix
- [x] Review: inspector approved the last round at 5a9c030 (committed as d6d48aa); Verifier VERIFIED at d6d48aa
- [x] CI green: every job that ran passed at d6d48aa

## Approved requirements changed

None.

## Wording exceptions

None: the exception list has no entry.

<details>
<summary>Details</summary>

### Per-scope old and new titles (changed only)


### strs workspace

- StRS-MDOKFSTUDIO-WORK-001: "A writer opens previews beside the editor or as tabs, beside the built-in" -> "A writer opens previews beside the editor or as tabs"
- StRS-MDOKFSTUDIO-WORK-002: "The side preview follows the active file and refreshes on demand" -> "A writer follows the active file in the side preview and refreshes it"
- StRS-MDOKFSTUDIO-WORK-003: "The preview updates in place as the text and its dependencies change" -> "A writer sees the preview update in place as the text changes"
- StRS-MDOKFSTUDIO-WORK-004: "The reader knows the render state and why a preview has no source" -> "A reader knows the render state and why a preview has no source"
- StRS-MDOKFSTUDIO-WORK-005: "The panes scroll together and the reading position survives updates" -> "A writer sees both panes scroll together and keep the reading place"
- StRS-MDOKFSTUDIO-WORK-006: "Previews come back after a reload, and each document keeps its reading place" -> "A reader finds previews and view choices again after a reload"
- StRS-MDOKFSTUDIO-WORK-007: "The settings editor lists the Studio settings in clear groups" -> "A reader finds the Studio settings in clear groups"
- StRS-MDOKFSTUDIO-WORK-008: "Closing a preview or a folder leaves nothing behind" -> "A reader closes a preview or a folder and nothing lingers"
- StRS-MDOKFSTUDIO-WORK-009: "A reader sees the line of a jump marked in the side preview, opens Studio" -> "A reader sees a jump marked and opens Studio at a line or the raw text"
- StRS-MDOKFSTUDIO-WORK-010: "A writer splits a Studio tab into source and Studio, and both panes" -> "A writer splits a Studio tab into source and Studio panes"

### strs embed

- StRS-MDOKFSTUDIO-EMBED-001: "Embed the Studio in a web application" -> "A web application embeds the Studio and owns its text, mode and theme"

### strs delivery

- StRS-MDOKFSTUDIO-DELIV-002: "A maintainer ships a version only after green checks and reviewed release" -> "A maintainer ships a version after green checks and reviewed notes"

### swrs workspace

- SwRS-MDOKFSTUDIO-WORK-001: "The extension activates only on its own entry points" -> "Markdown OKF Studio activates only on its own entry points"
- SwRS-MDOKFSTUDIO-WORK-002: "A background failure is logged to the extension output channel" -> "A background failure is logged to the output channel"
- SwRS-MDOKFSTUDIO-WORK-003: "Open Preview to Side opens or reveals a side preview" -> "A reader opens or reveals a side preview of a saved Markdown file"
- SwRS-MDOKFSTUDIO-WORK-004: "A long render never blocks the text editor, and a render that a newer" -> "A long render never blocks the text editor"
- SwRS-MDOKFSTUDIO-WORK-005: "The Open With editor shows its own Markdown file" -> "A reader opens a Markdown file in its own tab with Open With"
- SwRS-MDOKFSTUDIO-WORK-008: "Refresh Preview renders the shown document again" -> "A reader refreshes the shown document from its buffer"
- SwRS-MDOKFSTUDIO-WORK-009: "Each preview has its own state and only the newest follows" -> "Each preview has its own session and state"
- SwRS-MDOKFSTUDIO-WORK-010: "Typing renders the new text after a short pause, without writing files" -> "Typing queues a render after a short pause and writes no file"
- SwRS-MDOKFSTUDIO-WORK-011: "Changes to files and settings the render depends on render again" -> "A change to a file or setting the render depends on renders again"
- SwRS-MDOKFSTUDIO-WORK-012: "The status names the render state and shows pending, failed and recovered" -> "The status names the render state and shows pending notices"
- SwRS-MDOKFSTUDIO-WORK-021: "The reading state of recent documents is saved within bounds" -> "A burst of reading-state reports reaches the host as few states"
- SwRS-MDOKFSTUDIO-WORK-024: "The Studio runs beside the built-in Markdown preview" -> "Markdown OKF Studio runs beside the built-in Markdown preview"
- SwRS-MDOKFSTUDIO-WORK-028: "A new page starts each view choice from the panel, stored or default" -> "A new page starts each view choice from its saved or default value"
- SwRS-MDOKFSTUDIO-WORK-029: "A document opens in preview mode and E switches to edit mode" -> "A document opens in preview mode unless it was left in edit mode"
- SwRS-MDOKFSTUDIO-WORK-030: "Save key saves the previewed document" -> "The save key saves the previewed document"
- SwRS-MDOKFSTUDIO-WORK-031: "Feature introductions show once and can be shown again" -> "A feature introduction shows once and can be shown again"
- SwRS-MDOKFSTUDIO-WORK-032: "Open as Text replaces a Studio tab by the text editor of the same file" -> "Open as Text replaces a Studio tab by the text editor of the file"
- SwRS-MDOKFSTUDIO-WORK-033: "The page marks a requested line with an arrow and a band at the line's" -> "The page marks a requested line with an arrow and a band"
- SwRS-MDOKFSTUDIO-WORK-034: "The line marker stays through scrolls and layout changes and goes on a" -> "The line marker stays through scrolls and layout changes"
- SwRS-MDOKFSTUDIO-WORK-035: "The line marker in edit mode covers no handle or action and opens no" -> "The line marker in edit mode covers no handle or action"
- SwRS-MDOKFSTUDIO-WORK-036: "A requested line reaches the page once it is ready and wins over the" -> "A requested line reaches the page once and beats the restored place"
- SwRS-MDOKFSTUDIO-WORK-039: "The side preview's scroll on a jump follows the anchor setting" -> "The scroll of the side preview on a jump follows the anchor setting"
- SwRS-MDOKFSTUDIO-WORK-040: "The line marker of the side preview goes on an edit of the document or a" -> "The line marker goes on an edit of the document or a switch of file"
- SwRS-MDOKFSTUDIO-WORK-042: "Links and Back and Next followed in the side preview mark their target" -> "A link, Back or Next followed in the side preview marks its line"
- SwRS-MDOKFSTUDIO-WORK-044: "The line marker shows the hidden tabs that hold the line and marks its" -> "The line marker shows the hidden tabs that hold the line"
- SwRS-MDOKFSTUDIO-WORK-046: "The editor association of Markdown files is restored once from the" -> "A retired Studio setting is turned into the editor association"
- SwRS-MDOKFSTUDIO-WORK-047: "A link, Back or Next from a Studio tab opens the target at its line or" -> "A link, Back or Next from a Studio tab opens the target at its line"
- SwRS-MDOKFSTUDIO-WORK-048: "The history of a link followed from a Studio tab" -> "A link followed from a Studio tab records its navigation history"
- SwRS-MDOKFSTUDIO-WORK-049: "Open in Studio at This Line opens a Studio tab at the caret's line and" -> "Open in Studio at This Line opens a Studio tab at the caret's line"
- SwRS-MDOKFSTUDIO-WORK-051: "The linked pair follows any Markdown document that becomes active in" -> "The linked pair follows any Markdown document opened in either pane"
- SwRS-MDOKFSTUDIO-WORK-052: "The Anchor button of the Studio pane links scrolling and document" -> "The Anchor button of the Studio pane links scrolling and following"
- SwRS-MDOKFSTUDIO-WORK-054: "The source and Studio pair ends when a group closes or a pane loses its" -> "The pair ends when a group closes or a pane loses its role"
- SwRS-MDOKFSTUDIO-WORK-055: "A preview watches the folders of what its render reads, never a whole" -> "A preview watches the folders its render reads, never a whole tree"
- SwRS-MDOKFSTUDIO-WORK-056: (new) Markdown OKF Studio declares support for the Agents window
- SwRS-MDOKFSTUDIO-WORK-057: (new) Markdown OKF Studio stops a render that a newer edit supersedes
- SwRS-MDOKFSTUDIO-WORK-058: (new) Markdown OKF Studio lets the newest restored panel follow the editor
- SwRS-MDOKFSTUDIO-WORK-059: (new) Markdown OKF Studio shares one render between previews of a document
- SwRS-MDOKFSTUDIO-WORK-060: (new) Markdown OKF Studio restores the reading state of recent documents
- SwRS-MDOKFSTUDIO-WORK-061: (new) Markdown OKF Studio reads an unset setting as its default
- SwRS-MDOKFSTUDIO-WORK-062: (new) Markdown OKF Studio switches to edit mode when E is pressed

### swrs embed

- SwRS-MDOKFSTUDIO-EMBED-001: "An image address comes from the application and is asked again once after" -> "The host asks the application for image addresses"
- SwRS-MDOKFSTUDIO-EMBED-002: "Without a find function, an include pattern searches only the folder of" -> "The host searches only the document folder without a find function"
- SwRS-MDOKFSTUDIO-EMBED-003: "Copy and paste go through the application's clipboard, and a refusal is" -> "The host copies and pastes through the browser clipboard"
- SwRS-MDOKFSTUDIO-EMBED-004: "The host names the controls the page hides" -> "The page hides the controls the host names"
- SwRS-MDOKFSTUDIO-EMBED-006: "The session flushes the typed text of its own page and reports whether it" -> "Markdown OKF Studio flushes one session and reports the outcome"
- SwRS-MDOKFSTUDIO-EMBED-007: "Document undo and redo in the web host, one step per autosave" -> "Markdown OKF Studio records one undo step per edit batch"
- SwRS-MDOKFSTUDIO-EMBED-008: "The web host never reads review threads and names the comment author" -> "The host reads no review thread and names the comment author"
- SwRS-MDOKFSTUDIO-EMBED-009: "createStudio shows the given text, loads nothing before the call and" -> "Markdown OKF Studio shows the document an application gives it"
- SwRS-MDOKFSTUDIO-EMBED-010: "setText replaces the text, or asks first when an open edit would be lost" -> "Markdown OKF Studio replaces a set text, or asks before losing an edit"
- SwRS-MDOKFSTUDIO-EMBED-011: "refresh, theme and mode changes of a running Studio reach the page" -> "Markdown OKF Studio applies new files, theme and mode in place"
- SwRS-MDOKFSTUDIO-EMBED-012: "dispose reports the last text and ends, or fails and keeps the Studio" -> "Markdown OKF Studio ends on request or stays usable on failure"
- SwRS-MDOKFSTUDIO-EMBED-013: "A file or URL the page opens is handed to the application" -> "Markdown OKF Studio hands the targets of followed links over"
- SwRS-MDOKFSTUDIO-EMBED-014: "Preferences are kept in the browser storage, or in memory when it refuses" -> "Markdown OKF Studio keeps preferences in browser storage or memory"
- SwRS-MDOKFSTUDIO-EMBED-015: "A key the Studio does not handle is handed back, and the save key writes" -> "Markdown OKF Studio hands back unhandled keys and writes on save"
- SwRS-MDOKFSTUDIO-EMBED-016: "One render worker is shared by every Studio of the window" -> "The host shares one render worker between Studios"
- SwRS-MDOKFSTUDIO-EMBED-017: "The package loads only a thin entry before the first createStudio" -> "Markdown OKF Studio loads only a thin entry until first use"
- SwRS-MDOKFSTUDIO-EMBED-018: "Each engine is a chunk of its own, loaded on need and shared by instances" -> "Markdown OKF Studio loads each engine as its own chunk on need"
- SwRS-MDOKFSTUDIO-EMBED-019: "The package loads no file by URL" -> "Markdown OKF Studio loads no file by URL"
- SwRS-MDOKFSTUDIO-EMBED-020: "The package works under the desktop application's content policy with no" -> "Markdown OKF Studio works under a strict content policy with no CORS"
- SwRS-MDOKFSTUDIO-EMBED-021: "The session refuses, per mode, the page messages that would change the" -> "Markdown OKF Studio refuses document-changing messages by mode"
- SwRS-MDOKFSTUDIO-EMBED-022: "Notices, confirmations, pickers, keys and image failures travel as" -> "The page and host exchange notices and pickers as checked messages"
- SwRS-MDOKFSTUDIO-EMBED-023: "The web host asks the application only for files under its root, and" -> "The host asks the application only for files under its root"
- SwRS-MDOKFSTUDIO-EMBED-024: "The embedded page is a sandboxed frame whose policy lists the image" -> "The host loads the page in a sandboxed frame with an image policy"
- SwRS-MDOKFSTUDIO-EMBED-025: (new) Markdown OKF Studio fails its build on an unlisted string evaluation

### swrs delivery

- SwRS-MDOKFSTUDIO-DELIV-001: "The site Requirements home shows the requirements chain and the report" -> "The site Requirements home shows the chain and the report figures"
- SwRS-MDOKFSTUDIO-DELIV-005: "CI tags a version change only after a green heavy run of the commit" -> "CI tags a version change only after a green heavy run"
- SwRS-MDOKFSTUDIO-DELIV-007: "The site requirements viewer has an area page and a use case list" -> "The site viewer has an area page and a use case list"
- SwRS-MDOKFSTUDIO-DELIV-008: "The site requirements viewer draws the map of a use case from its Main" -> "The site viewer draws the map of a use case from its Main paths"
- SwRS-MDOKFSTUDIO-DELIV-022: "The marker check refuses a marker that names no declared scenario or sits" -> "The marker check refuses a marker naming no scenario or a wrong bench"
- SwRS-MDOKFSTUDIO-DELIV-024: "`just check` runs its independent steps at the same time and names each step's" -> "The repository check runs its steps in parallel and names each result"
- SwRS-MDOKFSTUDIO-DELIV-028: "A changed API snapshot needs an Embedding API section in the notes of an" -> "A changed API snapshot needs an Embedding API section in the notes"
- SwRS-MDOKFSTUDIO-DELIV-029: "The package declares its 256 pixel PNG icon" -> "The package declares its PNG icon"
- SwRS-MDOKFSTUDIO-DELIV-033: "The security scan runs the pinned gitleaks on the committed files and the" -> "The security scan runs the pinned gitleaks on the files and the VSIX"
- SwRS-MDOKFSTUDIO-DELIV-035: (new) Markdown OKF Studio runs its heavy CI jobs in shards and parts
- SwRS-MDOKFSTUDIO-DELIV-036: (new) The site viewer lists the paths of a use case with their tests
- SwRS-MDOKFSTUDIO-DELIV-037: (new) The requirements lint refuses a statement of the wrong form

### Splits (section 3): every SwRS read

Split (10, scenarios moved, ids by `okfreq new`):
- WORK-001 -> WORK-056 (S4, S5): the Agents window declaration is a manifest fact, apart from the activation behaviour; declarative, exempt.
- WORK-004 -> WORK-057 (S2): stopping a superseded render is a second observable behaviour next to the render itself.
- WORK-009 -> WORK-058 (S3, S4): following the editor is another behaviour than restoring panels.
- WORK-010 -> WORK-059 (S5): sharing one render between previews is distinct from the build queue.
- WORK-021 -> WORK-060 (S5, S6): restoring the reading state of recent documents is distinct from bounding the state.
- WORK-026 -> WORK-061 (S5): the unset-setting default is distinct from reading the setting.
- WORK-029 -> WORK-062 (S4, S5): the E key is its own behaviour.
- EMBED-020 -> EMBED-025 (S4): the build refusing an unlisted string evaluation is distinct from the package contents.
- DELIV-005 -> DELIV-035 (S7-S9, S11-S14): sharding and parts of the heavy CI jobs are apart from the version rule.
- DELIV-007 -> DELIV-036 (S3, S4): the viewer's use-case path list is distinct from the viewer pages.

One behaviour: clauses made scenarios: all other SwRS of the three scopes with several clauses (their refusals, boundaries and second sides are scenarios of one behaviour, and the details are Verification notes bullets).

### Uncovered scenarios

New scenarios (a scenario id or title that did not exist in the base file, or a file made by a split) with no `@tests_req <id>#S<n>` marker, from `okfreq trace --json` (`scenario_markers`) against the scenarios of the files:

| Requirement | Scenario | Title |
| --- | --- | --- |
| SwRS-MDOKFSTUDIO-WORK-056 | S2 | What VS Code reads |
| SwRS-MDOKFSTUDIO-WORK-058 | S2 | One restored panel |
| SwRS-MDOKFSTUDIO-DELIV-030 | S3 | Exact engine version |
| SwRS-MDOKFSTUDIO-DELIV-030 | S4 | Contract broken |

Checked: every other scenario of the seven workspace splits, EMBED-025 and DELIV-035, 036 and 037 has a scenario marker. WORK-056 is exempt from annotations (a manifest declaration), so S2 has no test marker by design; WORK-058 S2 and DELIV-030 S3 and S4 are the gaps. Besides these, 70 other scenarios of the three scopes have no scenario marker, and none had one at the base: their tests carry a marker without `#S<n>`. The list is `work/scratch/uncovered.txt` (script `scratch/uncovered.py`).

### Meaning corrected

None found.

### Known issues

None added, none removed.

### Requirements in the wrong scope (listed, not moved)

- To `editing`: WORK-029 and WORK-062 (the E key; derive from StRS EDIT-002), WORK-027 and WORK-028 (the view choice of the page; derive from StRS EDIT-002 and WORK-006), WORK-030 (the save key; derives from StRS EDIT-005).
- To `preview`: the line marker, WORK-033, 034, 035, 036, 037, 038, 039, 040, 041, 042, 044 and 047 to 049 (navigation to a line from a jump, a link or the caret); WORK-017 (the glow of blocks changed by another tool; derives from StRS PREVIEW-001); WORK-013 (the polite live region of the status).
- To `tables`: WORK-043 (the line marker on a table row). To `frontmatter`: WORK-045 (the line marker on a front matter property row).
- WORK-031 (a feature introduction shown once): no better scope seems to exist; a feature, not a workspace behaviour (`preview` by its toolbar if one is wanted).

### Reworded outside the three scopes

- EDIT-020 and EDIT-138 (`editing`): descriptions shortened to 60 words or less, detail in Verification notes.
- Generated churn: link titles in the Links blocks of other scopes (preview, trust, review, frontmatter, editing) changed by `just requirements-update`.


</details>
