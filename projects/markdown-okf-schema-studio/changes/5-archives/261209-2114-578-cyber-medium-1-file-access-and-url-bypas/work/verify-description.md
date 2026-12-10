# CR-578 description pass

Head: 6aa9099c31ad130bdebbd64ecd665c2f8af8681b

Judged: PR #659 body read with `gh pr view 659 --json body` (headRefOid 6aa9099c31ad130bdebbd64ecd665c2f8af8681b, equal to
`git rev-parse HEAD` of the worktree). Compared with work/verify.md (VERIFIED), `git diff origin/main...HEAD` and
`.github/PULL_REQUEST_TEMPLATE.md`. No test suite re-run.

## The five Wording lines of verify.md

1. Changes, restricted reads bullet (JAR semantics, none run against a real JAR, no Java runtime): applied, text identical.
2. Deliverables replay paragraph (parse5 8.1.1, 6 vectors + 5 more): applied. The sentence "The full per-vector table is in the
   repository history" is gone.
3. Test plan, new tests "(they fail on the previous code, except the page-build guards for the splices, which pass there)":
   applied, text identical.
4. Impacts, dot-folder / home-folder include and bare java/plantuml in the document's folder on Windows: applied (same
   content, slightly reordered with the first list; nothing dropped).
5. Local gates "just check passed at 88b30b7f (15 steps); CI static, static-windows and security pass at 6aa9099c":
   applied, text identical.

## Claims against the diff and verify.md

True: the `$` slice and the `reuseNonce` callback (diff: `contentPatch.ts` only change, verify.md section 3); `isScriptUrl`
and SMIL checks (section 1); include check list, limits (CHANGELOG diff names 8 deep, 64 files, 5 MiB, 8 MiB); restricted
reads and the Windows PATH lookup, the spawn probe (section 4); schema `$ref` and the `realpath` port (diff:
`src/node-services/schemaFiles.ts`, `schemaFiles.ts`); the requirements list (diff of `requirements/`: TRUST-011 S3, LIFE-059
S7, TOOLBAR-136 S4, DIAG-084 S9 to S11, DIAG-088, FMSCHEMA-023 S11, FMSCHEMA-024 known issue removed); Known gaps (section 4/5);
Blast radius grade 2 (judgment). Changelog line present under `## Unreleased` with `PR #659`.

Structure: Summary, Deliverables (a Mermaid flowchart), Changes, Impacts, Blast radius with Grade, Test plan (6 boxes,
template order), plus Known gaps and Internal references (CR ids only there, as the template asks). Matches the template.

## Not true to verify.md

- Deliverables: "guarded by end-to-end tests that also pass on the previous code". verify.md section 1 and 3 judged them as
  the page-build guard tests of `test/security/trustReq.pageBuild.requirements.test.ts`, a requirement test file running
  `renderPreviewDocument` and `buildPreviewWebviewHtml` on the simulated host. The project glossary reserves "end-to-end
  test" for the acceptance tests (`test/integration/`); this file is not one.
  Wording: `None reaches the page, so the four splices are unchanged and guarded by page-build tests that also pass on the previous code.`

NOT VERIFIED
