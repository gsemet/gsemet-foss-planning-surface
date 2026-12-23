# CR-665 description pass: NOT VERIFIED

Head: e9e3641ef81ff7c3d1aedbf516cf6eace70febb8
Judged: the body of PR #782 as posted (`gh pr view 782`, draft, base `main`); equal to `work/pr-body.md` but for the final blank line.
Failed: 1 (size of the ordinary document), 2 (identical results, ordinary row)
UNVERIFIED: none. Images: none in the body, so no look was due; no username or home folder in the text.
No test or gate run; nothing changed on the forge.

`<F>` = the CR folder's `work/`.

## Failed 1. "Ordinary document with 300 threads, comment list | 78 kB" is wrong

- Posted: size 78 kB, base 1,720 ms, head 1,714 ms.
- The times are those of `<F>/verifier/evidence/ordinary-300.log`, whose document is `"chars":197710` in all twelve processes: about 198 kB. `ordinary.log` states the same size (`ordinary, 300 threads | 197710`).
- 78 kB is another document: `render-compare.log`, `mixed-large-crlf | 78031` (850 comments, 844 threads; 378 / 364 ms). `verify.md` section 5 states no size.
- Fix: `78 kB` -> `198 kB`.

## Failed 2. "The results of both were identical wherever the base finished" is not proven for the last row

- Proven for the seven hostile rows: `render-compare.log`, same digest, or base out of memory.
- The ordinary 300-thread document was only timed: `<F>/verifier/ordinary.cjs` records `chars`, `read` and `render`, no result or digest. `<F>/timings.log` compares another ordinary document (41,859 characters).
- Fix: "The results of both were identical wherever the base finished." -> "For the seven hostile documents, the results of both were identical wherever the base finished."

## Checked, no fault

- Rendering: headings, Mermaid flowchart, table, lists and the `<details>` fold are well formed. Title is a Conventional Commit subject.
- Figures of the seven hostile rows: `render-compare.log` (sizes and times; 3,000 openings from `render-compare.cjs`). Times of the ordinary row: `verify.md` section 5.
- Claims against `git diff b25bc32e e9e3641`: walk-back trimming (`trimEnds.ts`), `withoutImportant`, shared block reading (`inFileBlockRead.ts`), callers, `copyData`, requirements, changelog line, hostile tests and seeded comparisons are all there. No `package.json` or lock file change.
- Known gaps: image target (`inFileBlockRead.ts` `readTarget` joins the body for each `<target>` line reached; `coder/r1.md`, `inspector-r1.json`), placement (`coder/r2.md`, `inspector-r2.json`), 4.2 to 5 times (`verify.md` section 4), `static` (`verify.md` section 7).
- Test plan: `gates/check-e21c1a0e.log` ends `check: passed`; `gates/unit.log` 8,067 pass, 4 fail; `gates/re-cfmSpec.browser.log` 4 pass; `gates/preflight.log` 10 release tests fail, "Cannot open shim file" (the test copies `node` to `gh.exe`); SHAs from the Driver's notes. Review box: notes of r2 (`committed as e21c1a0e`) and of the move to e9e3641. Verified box: verdict in the log. CI box unchecked: `gh pr checks 782` fails only `static` and `checks`; the other jobs that ran pass.
- No `issue:` line in the CR folder. Decisions match the specification and the Coder's notes.

## Wording (does not change the verdict)

Wording: Summary: "The Studio no longer repeats that work" -> "The Studio now does almost all of that work only once (see Known gaps)"
Wording: Changes: "(blank lines, find and replace, repair, move, placement)" -> "(blank lines, find and replace, repair, move, placement, marker lines, thread-only updates, the source read)"
Wording: Deliverables: "" -> "A thread is stored in the Markdown file either inline (a `<!-- THREAD` comment) or as a thread block (a `<!--COMMENT:…:thread` comment)." (the table uses "Inline thread" and "Thread block" undefined)
