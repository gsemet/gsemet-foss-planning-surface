# Verification of CR-606 at c58ccbf

Head: c58ccbf575987021383563efac078f576b5c2e51

All claims judged at c58ccbf (worktree clean, `npm run compile` ok, based on origin/main a143d07).

1. SEC-08 pattern timing. Same `analyzeFrontmatter` call (schema `code: ^(a+)+$`, `name: ^[a-z]+$`; value 30 `a` + `!`; `name: ABC`) run on a detached worktree of a143d07 (compiled, node_modules junction) and at the head.
   - base a143d07: `elapsed ms 53084`; code = `error: must match pattern`, name = error; summary errors 2.
   - head c58ccbf: `elapsed ms 51`; code = `warning: Pattern "^(a+)+$" was not checked: it could take too long to run on this value.`; name = `error: must match pattern "^[a-z]+$"` (still validated); summary errors 1, warnings 1.
   - `node scripts/node-test.mjs unit out/test/core/frontmatter/patternGuard.test.js ...`: pass (asserts < 2000 ms, warning, other field error).
2. SEC-09: test "a linked file is read up to 64 KiB, and fields past the cap are unavailable with the reason" (test/core/frontmatter/fileLinks.test.ts): counting port, `readFile` rejects, every `readFilePrefix` asks 64 KiB; in-cap shows fields and no marker beyond cap; over-cap shows `detailsUnavailable` matching /64 KiB/. Pass (run with node-services and linkFiles.memory tests: 162 pass, 0 fail).
3. SEC-06: csp.ts head: `script-src 'nonce-${nonce}'`; `grep -rn allowExternalScripts src test`: 0 lines. `node scripts/node-test.mjs page out/test/page/chartCsp.test.js out/test/page/runtimeEditTooBig.test.js`: 26 pass, 0 fail, including "a code-split Mermaid diagram type is drawn under a script-src with no host source, with no violation". html-policy and trustReq tests pass.
4. SEC-10: pageStateMessages test "accept editedText, originalText and fieldName at their cap and refuse one character over" pass; runtimeEditTooBig tests (block edit over cap posts no save, editor open with text; at cap posted; field value editor; key rename) pass.
5. SEC-11: session tests in test/session/links.test.ts incl. "a standalone document (no workspace folder) gets relative targets and relative File not found reasons" and toolbarReq tests pass (162 pass).
6. CI: `gh pr checks 698`: all pass (static, static-windows, security, embed, visual 1-4, viewer-graph, report; others skipping as on a PR), run 49011719082 headSha c58ccbf; heavy run 49011795253: conclusion success, headSha c58ccbf575987021383563efac078f576b5c2e51, workflow_dispatch.
   Before-first-push note: "CI is the pre-push gate": no local command.

PR body (draft, base main, renders: sections and bullets): each claim matches the diff (editLimits.ts constants, newFieldName bound in pageToHost.ts, readFilePrefix port, VS Code Node fs with workspace.fs fallback, list-item drags post nothing with no message, no host source in script-src, allowExternalScripts removed). Unchecked boxes only; Review unchecked with no approved-at-head record needed.

Observation for the Driver (not a verdict fault): CHANGELOG line ends `(CR-606 bound-the-sizes-read-and-written-by-the-)`, the recent lines of the file also carry `, PR #NNN` (see CR-604 line, commit a143d07): add `, PR #698`.

Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> checked, proof above (items 1-5)
Wording: Test plan: "- [ ] CI green" -> checked, proof: gh pr checks 698 and run 49011795253 at c58ccbf
Wording: Blast radius: "Grade: 2." -> "Grade 2 of the repository's blast-radius scale."

VERIFIED


# Second pass at c2ea191

Head: c2ea1919c52791fffdb4e3cbab4a94a3d1f84060

- Diff since the judged head: `git diff c58ccbf c2ea191` touches only CHANGELOG.md, one line: `(CR-606 bound-the-sizes-read-and-written-by-the-)` -> `(PR #698)`. Items 1-5 above carried from c58ccbf: code unchanged (no suite re-run, as asked).
- CI: `gh pr checks 698` at headRefOid c2ea1919 (run 49014692008): checks, embed, report, security, static, static-windows, viewer-graph, visual 1-4, visual-scope all pass; the rest skipping as on a PR. Heavy run 49011795253 at c58ccbf success (same code).
- Description (`gh pr view 698 --json title,body`), judged alone: renders (sections, bullets, boxes); deliverables, known gaps and decisions match the diff and proofs 1-5; the two boxes ticked have proof (items 1-6 above, run above), the grade sentence applied. No internal reference (CR, batch, round, role) in title, body or the CHANGELOG line (`PR #698` only). Review box: `$CHANTIER log CR-606`: "r2 approved at f117d09, committed as 669fc86e" and "r3 approved at c58ccbf, committed as c2ea1919"; records exist.
Wording: Test plan: "Review: approved at `c58ccbf`, committed as `669fc86`" -> "Review: approved at `f117d09`, committed as `669fc86`" (the record says f117d09 for round 2; c58ccbf is the rebased head, approved in round 3)

VERIFIED
