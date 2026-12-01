## Summary

On Windows, a folder junction (or on any system a symlink) inside a change request's folder in the planning surface made `chantier serve` exit at start with `error: path must be inside the planning folder: …`. The case seen: a junction to a project's `node_modules`, made under a finished change request's `work/scratch/`. The board stayed down until someone deleted the junction by hand, and every other scan of the planning folder (board state, file tree, file counts, the Griller's folder scan) could die the same way.

Now every read and scan of the planning folder skips a link that leaves the folder, silently, and a scan never walks into a link. Writes keep their refusal. When a change request is moved to done, its links are removed, never their targets.

## Deliverables

What changes in how the planning folder's store treats a link:

| Operation | A link that leaves the folder, before | After |
| --- | --- | --- |
| `exists`, `is_file`, `is_dir`, `stat` | raised `path must be inside the planning folder` | `False`, `False`, `False`, `None` |
| `read_text`, `read_bytes`, `listdir` | raised the refusal | `FileNotFoundError`, as for a missing path |
| `glob`, `walk` | raised the refusal, or entered a junction | nothing, as for a missing folder |
| `listdir`, `glob`, `walk` of a folder that holds the link | raised the refusal, or listed it | the link is left out |
| `write_*`, `move`, `remove`, `make_folder`, `published`, the lock | refusal | the same refusal |

```mermaid
flowchart LR
  A[board state / fingerprint / file tree] --> S[FolderStore reads]
  G[Griller folder scan] --> L[core.files link helpers]
  S --> L
  M[order merged / release record / order abandon] --> D[done_cr / abandoned_cr]
  D --> R[relocate to 3-done]
  R --> K[drop_links]
  K --> RL[PlanStore.links, remove_link]
  RL --> L
```

The move to done, on a change request with a link `work/scratch/b/node_modules` to a folder with files:

```mermaid
sequenceDiagram
  participant C as order merged
  participant S as stages.done_cr
  participant F as FolderStore
  C->>S: done_cr
  S->>F: relocate to 3-done
  S->>F: links(new folder)
  F-->>S: work/scratch/b/node_modules
  S->>F: remove_link(that entry)
  Note over F: rmdir or unlink of the entry only; the target and its files stay
  S-->>C: one line per link the OS refused, if any
```

Choices that matter:

- A link is a symlink, or on Windows a junction or any reparse point that names another path. A reparse point that names none (a cloud or deduplicated file) is a plain file and is never removed.
- A scan never enters a link, whether it leaves the folder or not, so a `node_modules` is never walked.
- A link that stays inside the folder is listed and read as before.
- A removal the OS refuses (a held junction) never blocks the merge record: one line names the link and the error.
- Only the call that records the move removes links; a link made after the move is kept (the reads keep the board up anyway).

## Blast radius

Grade: 2

The store's reads are shared by the board, the CLI and the Griller, and the move to done now removes entries. A plain path costs no extra call, and a link only costs one resolve. Revert with `git revert`; a link removed at a move is not restored.

## Autonomous decisions

- `glob` through a link that leaves the folder gives an empty list, not `FileNotFoundError`: the store already gives `[]` for `glob` of a missing folder, and one rule for "absent" is what the change asks.
- The new link tests sit in a new test file with a small helper module, not in the existing files: adding them there pushed three test files past the repository's 400-line cap, and `just check` failed on it. The cases are the specified ones.

## Known gaps

- No real board was started on this branch: the start failure is proved by the fingerprint and board-state tests with a link out and a dangling link under a finished change request's `work/scratch/`, not by `chantier serve`. The board must be restarted on the merged build to confirm it starts on the junction that stopped it.
- A link removed at the move is not put back if a later refusal rolls the batch's write back; the links stay gone.
- Links of dropped change requests and of the archive step are not removed (only the move to done and the abandoned release are).
- No visual change, so no screenshot.

<details>
<summary>Details</summary>

## Changes

- `core/files.py`: `is_link`, `entry_is_link`, `link_leaves` and `remove_link` (one place for "is this entry a link", used by the store, the Griller and the move); docstring of `inside` fixed.
- `store/folder.py`: `_r` answers "absent" for plain names through a link that leaves the folder; `listdir`, `glob` and `walk` leave such links out, and `walk` enters no link; new `links(rel)` and `remove_link(rel)` (a write: refuses a regular file or folder and a path outside the folder).
- `store/base.py`: `PlanStore` gains `links` and `remove_link`; its docstrings and `guard`'s are corrected.
- `board/griller_files.py`: the folder listing and its empty-folder cleanup enter no link and list no link out.
- `lifecycle/stages.py`: `done_cr` and `abandoned_cr` remove the folder's links after the move and return one line per refused removal; the three callers (`order merged`, the release record, `order abandon`) print it.
- Tests: link cases for both stores (reads, writes, the reading pass, `walk` and `listdir`, a dangling link, a thousand-name target never walked, a file symlink on its own), the board's fingerprint and state, the Griller's scan, and the move on the three paths. Junctions are made with `mklink /J` on Windows.

## Human decisions

- A junction or link in a change request's work folder never stops the board from starting.
- A scan ignores a link that leaves the folder; writes keep their refusal.
- The move to done cleans links: the link itself, never its target; every link in the folder; one line when the OS refuses a removal, on all three paths that reach the move; a link made after the move is kept.

## Impacts

The board and every command that reads the planning folder keep working when a link sits in a change request's folder; a finished change request leaves no link behind. No visual change.

## Test plan

- [x] New or changed tests: link cases for both stores, the board's state and fingerprint, the Griller's scan and the move to done (symlinks and `mklink /J` junctions on Windows)
- [x] Local gates at `9e738ec`: `just check` pass (3047 passed, 39 skipped); `just eval-dry-run` pass (26 of 26) before the first push, and green in CI at `9e738ec`
- [x] Evidence: the tests above at `9e738ec`; no before/after screenshot, no visual change
- [x] Review: approved at `9e738ec` (the round-1 pass carried over a clean rebase and one test-only edit, reviewed in round 2)
- [x] Verified at `9e738ec`
- [x] CI green at `9e738ec`: `just check` on macOS, Ubuntu and Windows, `just eval-dry-run`, `just scenario` all pass

## Internal references

CR-531 a-link-in-a-cr-folder-never-stops-the-board-done-removes-links (batch-33; long gate waived, validated by CR-544). Work files: `work/coder/r1.md`.

</details>
