## Summary

On a Windows development machine, several real VS Code window suites failed or proved nothing, and some tests of the check tooling timed out when the machine was busy. This change fixes those test and harness faults. No product bug was found and no product code changes.

## Deliverables

| Problem on Windows | Cause | Result |
| --- | --- | --- |
| Scroll sync, standalone export and outside-root link steps fail; two "must remain blocked" checks pass even with the file open | VS Code spells the drive letter in lower case, Node in upper case | Fixed (test fault): paths compare through one helper |
| Scroll sync: the Anchor button can be found enabled | The test did not wait for the preview page to start | Fixed (test fault), shown with an injected slow page start, not seen naturally |
| Real input: "Timed out waiting for the first block to reach the buffer" | A new empty file takes CRLF on Windows; the test expected LF | Fixed (test fault) |
| `EPERM` while removing the folders of a timed-out launch | Windows releases files late | Fixed: removals retry, and a removal error is added to the suite's failure instead of replacing it |
| Intermittent `ENOTEMPTY` while removing suite fixtures | Seen before, not reproduced here | Same retries added; not proven fixed |
| Reload suite used `/tmp` | Not a Windows path | Fixed: it uses the short temporary root |
| Hang watchdog, run-end and check-runner tests time out under load | The work is correct but late | Fixed for those test files; see "Known gaps" for a whole check under very heavy load |

```ts
// test/shared/pathIdentity.ts: on Windows, drive letter case and separator style do not count
isSameFilePath(editor.document.uri.fsPath, filePath);
```

## Changes

- `test/shared/pathIdentity.ts`: says whether two paths name the same file on a platform; used wherever a VS Code path is compared with a path built by Node.
- `test/shared/removeFolders.ts`: folder removal with retries, used for launch folders and several suite fixtures.
- Longer limits where only slowness was shown, measured with 64 busy processes added on 16 logical CPUs, on the working tree before the commit:
  - Windows process list: 60 s (was 20 s). Without added load the test that reads it takes 2.5 s; under load it was cut at the 20 s limit, and with the new limit it passed in 16.6 s.
  - Whole hang dump on Windows: 3 minutes (was 60 s), so that the steps of a dump, the longer process list included, fit in it. This limit follows from the steps of a dump; no measurement shows how long a whole dump needs.
  - Each command of the check-runner tests: 600 s (was 120 s). Without added load the longest test of that file takes 15 s; under added load one command took 261 s (the number of busy processes was not recorded for that measurement).
- Tests that only need a process list now get a made-up one.

## Impacts

No visual change: only tests and the test harness change. The reproduced Windows failures of the integration suites no longer occur; one other intermittent failure remains (see "Known gaps"). A hung launch can now take up to 3 minutes to dump on Windows.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1. Test and harness code only.

## Test plan

- [x] New or changed tests (they fail on the previous code): unit tests of the two new helpers; each reproduced suite step failed before and passes after.
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
- [x] Local gates: `just preflight` passes on Windows at dc066d7 (static and security stages)
- [x] Review: approved, the conflict resolution of the last rebase included, at dc066d7
- [x] CI green: checks of the pull request and a heavy run pass at dc066d7

## Autonomous decisions

Taken by agents, not by the project owner:

- Added to the scope: diagnosing the Anchor button failure, retrying the fixture removals, and adding a removal error to the suite's failure instead of replacing it, so that no Windows failure hides another.
- Raising the three limits above instead of changing how these tests run processes: only slowness was shown.
- Not raising further limits to make a whole `just check` pass under 64 added busy processes: that load is far above normal use, and some of the remaining failures are speed budgets.
- Accepting, as a known gap and without a further round of work, that a whole `just check` does not pass under that load: only tests change, and the failure was seen only under an artificial load or with two checks run at once. The project owner has not decided this and judges it before the merge.

## Known gaps

- A whole `just check` with 64 added busy processes still fails after about 2 hours: 6 check-runner tests past the new 600 s limit, 3 visual-scope tests past their own limit, one watchdog test, three speed budgets and one process that could not start. The three reproduced test files passed under that load only when run on their own. These runs were made on the working tree before the commit.
- Two `just check` runs started together on Windows, with no added load (before the last rebase): one passed, the other failed on one speed budget of the render worker tests (an aborted render settled in 60 ms, budget 50 ms), which this change does not touch. Every watchdog, run-end, process-list and check-runner test passed in both.
- A Windows integration run can stop in the review comments suite with `EBUSY` while rewriting its fixture file just after a save: seen in one of two runs before the last rebase and again in one of two after it; the other run passed each time. This change does not touch that test, and it was not run on the base branch.
- The extension's frontmatter name index can walk the top folders of `/tmp`: not addressed here.
- "Extension host unresponsive with the whole temporary folder as workspace folder": not verified, not addressed here.
- The intermittent `ENOTEMPTY` removal failure was not reproduced, so its retries are not proven to fix it.
- Some other suites still remove their folders without retries.
- A killed extension host can leave suite fixture folders under the temporary folder.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
