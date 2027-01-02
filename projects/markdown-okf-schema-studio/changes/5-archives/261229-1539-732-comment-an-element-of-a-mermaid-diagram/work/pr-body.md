## Summary

A diagram can be written in a Markdown document or kept in its own `.mmd` file that the document shows. A reviewer can comment one element of a flowchart, sequence, class, state or ER diagram written in the document, but for a diagram kept in a file only the whole diagram could be commented. This change offers the same elements on a `.mmd` diagram. The thread is stored in the Markdown document and the `.mmd` file is never written.

## Deliverables

A click on a diagram drawn from a `.mmd` file, in reading mode:

| Click | On an element without a thread | On an element with a thread | Beside every element |
| --- | --- | --- | --- |
| plain, comments offered | picks it | opens its thread | opens the file |
| Ctrl or Cmd | opens the file | opens the file | opens the file |
| plain, comments hidden or off | opens the file | opens the file | opens the file |
| plain, no comment offered | opens the file | opens its thread | opens the file |

How a thread on a file diagram is listed or saved:

```mermaid
flowchart LR
  page["Preview page: pick an element"] --> job["Comment job (worker or host)"]
  job --> parse["Parse the document, count diagrams and files"]
  job --> read["Read the .mmd under the render's rules"]
  read --> find["Find the element in the file text"]
  job --> md["On save: write markers and thread in the Markdown only"]
```

## Changes

- A diagram file now counts in the rank (the number that says which diagram, among those between a comment's start and end markers, is meant), also when it cannot be read. An empty diagram directive and included content still do not.
- The jobs that list threads, check a new comment and change a target read the `.mmd` file with the render's rules (allowed folders, size, include budget). A refused or missing file gives "Target not found", not an orphaned thread.
- What is kept from a read depends on the text of the file, or on its refusal, so a changed file is re-read.
- An open comment box follows an element that moved in the file. A changed text, id or end is a conflict and nothing is written.
- The page picks, highlights and badges elements of a Mermaid file diagram; the click table above replaces the unconditional file link on those elements.
- Requirements, the CFM 0.2 draft text, the user pages, both agent skills and the glossary say the same.

Test assertions that changed, and why:

- A rank test now expects 3, 2, 4 instead of 2, 1, 3, because a diagram file counts.
- Refused-file HTML expectations carry the new `data-diagram-refused` attribute.
- A test that expected nothing on a `.mmd` sequence diagram now uses a mindmap file, a type that is still not offered.
- The "nothing is offered" page test now uses a pie file and an included document that names another file.
- The browser walk-through and the real VS Code case that clicked the centre of `flow.mmd` now click its margin to open the file: the centre is its arrow, which now offers a comment.
- The count of visual scenarios goes from 585 to 587.

## Impacts

A visible change: highlights, the **Comment** button and badges now appear on diagrams kept in `.mmd` files, with the same look as on a diagram written in the document. Before, a diagram kept in a file showed no highlight or button and a click only opened the file. After, at c9b03f5 (the diagram written in the document above, the same one kept in a file below):

| Light | Dark |
| --- | --- |
| ![light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/bfdfe85639c1a632a4a1b5bfdd2bfb7f0db7152f/after-v67-light.png) | ![dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/bfdfe85639c1a632a4a1b5bfdd2bfb7f0db7152f/after-v68-dark.png) |

## Blast radius

Grade: 2

Shared code of comment threads, the rank of diagrams and the click on file diagrams. A plain `git revert` restores the behaviour. A thread written by an unreleased build around both a diagram file and a diagram of the document can now point to another diagram.

## Test plan

- [x] New or changed tests: session (also in the Node worker, the web worker and without a worker), Chromium page, browser walk-through and real VS Code tests, and two visual scenarios (light and dark)
- [x] Requirements: software requirements and one proposed use case requirement updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` before the last rebase onto `main`, which left this change as it was, passed every step but two unit tests outside this change (a compiled test left over from another branch, and a Chromium width test known to be unstable on Windows)
- [x] Review: diff approved, carried to c9b03f5 over rebases whose only conflicts were in `CHANGELOG.md`
- [x] CI green at c9b03f5
- [x] Full real VS Code run before the rebases onto `main`: the diagram acceptance group and the integration jobs passed, one integration job on its second try; one rendering acceptance path failed for a reason that comes from the base, not from this change

## Known gaps

- The full real VS Code run was not repeated at c9b03f5.

## Internal references

CR-732 comment-an-element-of-a-mermaid-diagram.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
