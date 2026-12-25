## Summary

Stacked on #725: review and merge that one first.

Starting a project on a planning surface meant making `project.md`, `checkout.yml`, `chantier.yaml`, the clone, the `- planning:` line and the README row by hand, so a project was easily left half set up. `chantier init --project <surface>/projects/<name> [--remote <url>]` now creates what the CLI may create and says what is still missing.

## Deliverables

- `init` accepts a project folder that does not exist yet, when it is `<git root>/projects/<name>`.
- It creates, only when absent, `project.md`, `checkout.yml`, `chantier.yaml` (comments only) and the stage folders. Running it again completes a half-initialised project and overwrites nothing.
- It prints `differs` for a file that says something else than what is found, `propose` for the two files it never writes (the code repository's `- planning:` line, the surface README's row), and one `left:` line per missing thing, or `left: nothing`.
- With the planning sync off or stopped, `init` writes on this machine and says it is not published.
- A remote URL that holds a password, or an http(s) URL that holds a user name, is refused: nothing is written and the URL is not printed. `git@host:path` and `ssh://git@host/path` are accepted.

No screenshot: `init` prints plain text and no board page or diagram changes.

## Blast radius

`init` without a planning surface keeps its behaviour and output. In a surface it now writes three new files and runs two reads that use the network. A plain `git revert` restores the previous command; files it created stay in the surface.

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.
- **2**: several features or shared code; revert is possible but needs checks or follow-ups.
- **3**: wide impact (data, formats, CI, release, public API); rollback is complex or partial.

Grade: 2

## Autonomous decisions

- `init` is in the commands whose output is printed whole: the ten-line cut hid the `left:` lines.
- In a surface, the `<git root>/projects/<name>` form and the refusal of a root that holds `.agents/changes/` apply to an existing folder too, not only to a new one, so no file is written into a code repository.
- A password in the surface's `origin`, and the user name of an http(s) one, are removed from the proposed `- planning:` line, which goes into the code repository.

## Known gaps

- **UNVERIFIED:** the `glab auth status` form was not run against a real `glab`.
- **UNVERIFIED:** that no credential window can open during the default-branch read.
- **UNVERIFIED:** publication of the new files by a real planning sync (the real run had none).
- Some contrived invalid URLs are still not handled: a password holding a space can pass the check on credentials. With no scheme (`user:pa ss@host:path`) it is then written to `project.md`; on a bare `Remote:` line the part before the space is printed, and an unusual `Remote:` line or prose with a port can be shortened wrongly.
- CI's `just check` on ubuntu and on Windows shard 1 stops at lint, on two errors from #725: the tests of those two jobs did not run at this head.

<details>
<summary>Details</summary>

## Changes

- New `commands/surface_init.py` (the checks, the four paths, `differs`, `propose` and `left:`) and `commands/surface_remote.py` (the remote and its two network reads).
- One reader of the `Remote:` line, shared with preflight's missing-clone line, which now prints the URL of a link.
- The default branch comes from one `git ls-remote --symref`, bounded in time and never prompting.
- `init.md`, the other texts about writes with no planning sync and `CONSTITUTION.md` describe the files and network reads.

## Human decisions

- No repository creation and no migration from `.agents/changes/` in this change.
- The agent runs the printed `git clone` on the user's yes; the CLI does not clone.
- `init` proposes no gate command; it only reports that the long gate is missing.
- A later `init` leaves `project.md` as it is and prints the lines to put.
- The user commits the surface README's row.

## Impacts

- A new project on a surface starts with one command.
- `init` on a surface no longer needs a running planning sync.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `78921b1`: the local Windows `scenario` passed; lint fails on two errors and a related-tests run on three tests, all from the change below (#725)
- [x] Evidence: before the change, `init` refused a missing project folder; after, at `78921b1`, a real run with a public GitHub remote and the real `gh`: `init`, the printed `git clone`, `init` again
- [x] Review: approved at `78921b1`
- [x] Verified at `78921b1`
- [ ] CI green at `78921b1`: not green; `scenario`, both `eval-dry-run` and Windows shard 2 pass, the two other `check` jobs fail at lint on errors from #725

</details>

## Internal references

CR-679, "Initialise a new project on a planning surface".
