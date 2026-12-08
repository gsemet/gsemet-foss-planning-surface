## Summary

On a Windows development machine, several real VS Code window suites failed or proved nothing, and some tests of the check tooling timed out when the machine was busy. This change fixes those test and harness faults. No product bug was found and no product code changes.

## Deliverables

| Problem on Windows | Cause | Result |
| --- | --- | --- |
| Scroll sync, standalone export and outside-root link steps fail; two "must remain blocked" checks pass even with the file open | VS Code spells the drive letter in lower case, Node in upper case | Fixed (test fault): paths compare through one helper |
| Scroll sync: the Anchor button can be found enabled | The test did not wait for the preview page to start | Fixed (test fault), shown with an injected slow page start, not seen naturally |
| Real input: "Timed out waiting for the first block to reach the buffer" | A new empty file takes CRLF on Windows; the test expected LF | Fixed (test fault) |
| `EPERM` or `ENOTEMPTY` while removing temporary folders | Windows releases files late | Fixed: removals retry, and a removal error is added to the suite's failure instead of replacing it |
| Reload suite used `/tmp` | Not a Windows path | Fixed: it uses the short temporary root |
| Hang watchdog, run-end and check-runner tests time out under load | The work is correct but late | Fixed for those test files; see "Known gaps" for a whole check under very heavy load |

```ts
// test/shared/pathIdentity.ts: the drive letter and separators do not count on Windows
isSameFilePath(editor.document.uri.fsPath, filePath);
```

## Changes

- `test/shared/pathIdentity.ts`: says whether two paths name the same file on a platform; used wherever a VS Code path is compared with a path built by Node.
- `test/shared/removeFolders.ts`: folder removal with retries, used for launch folders and several suite fixtures.
- Longer limits where only slowness was shown: the Windows process list may take 60 s (was 20 s), the hang dump 3 minutes on Windows (was 60 s), and each command of the check-runner tests 600 s (was 120 s). Without added load one of these commands takes about 4 s; with 64 busy processes on 16 logical CPUs one took 261 s.
- Tests that only need a process list now get a made-up one.

## Impacts

No visual change: only tests and the test harness change. On a Windows machine the integration and acceptance suites run to the end. A hung launch can now take up to 3 minutes to dump on Windows.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1. Test and harness code only.

## Test plan

- [ ] New or changed tests (they fail on the previous code): unit tests of the two new helpers; each reproduced suite step failed before and passes after.
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Known gaps

- A whole `just check` with 64 added busy processes still fails after about 2 hours: other timeouts in the check-runner and visual-scope tests, one watchdog test, three speed budgets and one process that could not start. The three test files that were reproduced under that load pass there.
- The extension's frontmatter name index can walk the top folders of `/tmp`: not addressed here.
- "Extension host unresponsive with the whole temporary folder as workspace folder": not verified, not addressed here.
- Some other suites still remove their folders without retries.
- A killed extension host can leave suite fixture folders under the temporary folder.
