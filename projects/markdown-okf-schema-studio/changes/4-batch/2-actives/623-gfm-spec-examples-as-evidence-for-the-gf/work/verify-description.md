# CR-623 description pass

Head: 5c7ea8f3171df4879309e3d6120d828a6953c864

Posted body of PR 732 (gh pr view 732 --json body, headRefOid 5c7ea8f3...) is identical to work/pr-body.md (diff: no difference but a trailing newline).
- Renders: sections, details fold, no images. PASS.
- Diff at head (git diff origin/main...HEAD --stat): 13 files, none under src/ (grade 1 claim holds); examples.json, deviations.json, gfmSpecExamples.test.ts, gfmSpecTree.ts, gfmEvidence.test.ts, pages.ts link for gfm only, scopes.ts, guidelines note, SwRS notes, log. PASS.
- Facts: 18 examples (5 sections), 18 + 1 guard = 19 tests (grep of test( lines); 4 site tests; verify.md claims 1-9 carry the runs; tree of 5c7ea8f == tree of 5ead340 (07dcc668...). CI at 5c7ea8f: gh pr checks 732 static, static-windows, security, viewer-graph, embed, checks, visual-scope pass. Link uses blobUrl(model.sha). PASS.
- Gaps: no UNVERIFIED claim; Known gaps names the preflight collision. PASS.
- Review: d6d48aa approved, committed as 5ead340 (notes). PASS. No issue: line needed.
Wording: none.
