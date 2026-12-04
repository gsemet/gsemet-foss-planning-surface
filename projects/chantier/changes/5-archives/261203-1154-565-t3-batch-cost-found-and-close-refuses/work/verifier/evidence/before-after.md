# CR-565, before and after

- Before: base `0abd6260`. After: head `7831e8856656a8a9e3ee93d8c6b48410f4e1f9c4`.
- The before is the base's source exported with `git archive 0abd6260` into a throwaway folder
  (not a detached worktree), run with `PYTHONPATH` on that copy. The after is the worktree at the
  head. Both run `python -m chantier` with the worktree's `.venv`.
- Every batch is made up, in its own scratch git repository, with its own
  `CHANTIER_CLAUDE_PROJECTS`, `CHANTIER_T3CODE_DATA`, `CHANTIER_CONFIG_HOME`, home folder and
  skill folder. No real planning surface or batch was used.
- No screenshot: the change has no visual part.

| File | What it shows (before against after) | Rig |
| --- | --- | --- |
| [1-lookup.txt](1-lookup.txt) | A bare recorded id against a stored `mcp:` thread: not found, then priced; non-matches and precedence | `rig/e1.py` |
| [2-3-refusal-flag.txt](2-3-refusal-flag.txt) | T3 Code unreadable steering thread: closed with a null cost, then refused; `--unpriced` | `rig/e23.py` |
| [3-flag-limits.txt](3-flag-limits.txt) | Head only: where `--unpriced` is refused and what it does not pass | `rig/e3b.py` |
| [4-claude-copilot.txt](4-claude-copilot.txt) | Claude Code and Copilot: refused with no way, then refused with the way; no path or id kept | `rig/e4.py` |
| [5-pages-gaps.txt](5-pages-gaps.txt) | Archived pages; a priced close unchanged; the Known gaps | `rig/e5.py` |
| [5b-t3-privacy.txt](5b-t3-privacy.txt) | Head only: corrupt T3 Code transcripts leave no path or id in the record | `rig/e5b.py` |
| [6-real-store.txt](6-real-store.txt) | This machine's T3 Code store, read-only: run 7's bare id, base against head | `rig/real.py` |
| [7-real-pause-then-close.txt](7-real-pause-then-close.txt) | Batch paused by the CLI itself, then closed: nothing private archived | `rig/e8.py` |
| [8-pause-keeps-error-text.txt](8-pause-keeps-error-text.txt) | `pause` records the error's own text, base and head alike | `rig/e9.py` |
| [11-pause-files-are-local.txt](11-pause-files-are-local.txt) | Head only: the files holding that text are git-ignored, never published | `rig/e11.py` |
| [9-tests.txt](9-tests.txt) | The changed test files: head all pass, base fails | pytest, command in the file |
| [10-base-reads-head-records.txt](10-base-reads-head-records.txt) | The base code reads a folder the head closed with `--unpriced` | `rig/e10.py` |

Reproduce: copy `rig/` into an empty folder, `git -C <repo> archive 0abd6260 | tar -x -C <folder>/vb`,
set `CR_HEAD` to the worktree at the head, then run a script with the worktree's `.venv` Python
from that folder (`PYTHONUTF8=1`). `rig/w.py` is the shared setup.

Two labels in `4-claude-copilot.txt` say less than they seem: `direct-gone` and
`direct-recorded-gone` both end as "no steering transcript recorded" (a direct batch refuses
`foreman transcript`). The direct batch whose recorded transcript is gone is in `5-pages-gaps.txt`;
the Claude Code current Foreman whose file is gone is in `3-flag-limits.txt` (after) and in the
`gone` lines of `7-real-pause-then-close.txt` (before and after).
