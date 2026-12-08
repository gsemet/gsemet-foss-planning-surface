# CR-563: acceptance (trust-security) red at f2884bf, run 47952430995

## Verdict

A flake older than this branch. The branch did not cause it.

## Cause

A race in the test (`test/integration/acceptance/trust-security.restricted.acceptance.ts`).
It waits for `!document.isDirty && document.getText() === expected`, then reads the file at once.
In the extension host, the new text of an edit to a clean document arrives while `isDirty` is still
`false`; `isDirty` turns `true` just after. A poll that falls between the two sees "saved" before
any save, and `fs.readFileSync` returns the old file.

The test meets this case: it types with 25 ms between keys, under the 400 ms autosave delay
(`src/page/pageSettings.ts`, `AUTOSAVE_DELAY_MS`), so the whole text reaches the clean document as
one edit.

## Evidence

- Same failure, same message, without this branch: run 47708805986, job 146269424145, head
  0210e91d (CR-550 branch, 2026-12-06). There `test/shared/finallyCleanup.ts` does not exist and
  the test file equals the one of origin/main (blob 4280d5e7).
- Probe (real window, VS Code 1.149.0 as in CI): 100/100 first change events show `isDirty` false;
  99/100 rounds had the test's predicate true while the file was old; 100/100 files new after the
  save. Summary in `evidence/debugger-trust-security-flake.txt`.
- The log: the step failed after 3.3 s with the assertion, so `waitForState` (20 s) had returned.
- The branch's diff of this test changes only how cleanup runs. The body is the same statements in
  the same order; `setEditMode(page, false)` runs after the assertion has already thrown, and the
  old `finally` also rethrew that first error. The log shows the first error unchanged, no
  `cleanup "leave edit mode" failed` line, so the cleanup passed.
- The round 1 commit is identical after the rebase (`git range-diff`: `c2abd723 = 3a507724`); the
  job passed at c2abd72 (run 47770140004).

Limits: the CI window closed at the failure, so that run does not show the later save. The job's
artifact holds no window log or screenshot (manifest, process list, VSIX only). The probe ran on
Windows, CI on Linux. The probe measures VS Code's behaviour, not the acceptance test itself.

## Reproduce

    sh <work>/debugger/isdirty-probe/run.sh "<Code.exe>" "<empty scratch folder>" "<scratch folder>/result.json"

(opens one VS Code window with an isolated profile; the `.vscode-test` archive found in another
worktree was incomplete, so the installed VS Code 1.149.0 was used.)
Past failures: `sh <work>/debugger/past-trust-failures.sh` finds the two jobs; its log line needs
`gh api ... --allow-escape-sequences`.

## Place to fix (not done)

Lines 61-65 of the test: make the wait include the file, for example

    await waitForState("the typed text to be written to the document and saved", () => ({
      dirty: document.isDirty,
      text: document.getText(),
      file: fs.readFileSync(document.uri.fsPath, "utf8"),
    }), (state) => !state.dirty && state.text === expected && state.file === expected);

The assertion after it can stay. A save that never happens still fails, after 20 s, with the last
state seen. Not tried in the acceptance run.

For this PR: re-running the failed job once is a fair way on; the fix can go in this CR or in its
own backlog item (the Driver's or the owner's call).

`just check` not run by the Debugger: no worktree file changed (`git status` clean at f2884bf).
The `viewer-graph` timeout of the same run was not part of this question and was not looked at.
