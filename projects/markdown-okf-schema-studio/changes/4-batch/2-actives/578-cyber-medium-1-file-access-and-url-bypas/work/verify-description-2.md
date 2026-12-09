# CR-578 description pass 2

Head: 6aa9099c31ad130bdebbd64ecd665c2f8af8681b

Judged: PR #659 body read with `gh pr view 659 --json body,headRefOid` from the worktree; headRefOid
6aa9099c31ad130bdebbd64ecd665c2f8af8681b equals `git rev-parse HEAD`. Compared with work/verify.md (VERIFIED at this head),
`git diff origin/main...HEAD` (29 files) and `.github/pull_request_template.md`. No suite re-run.

## Previous finding

"end-to-end tests" (verify-description.md): the body now says "guarded by page-build tests that also pass on the previous
code". Fixed; matches verify.md sections 1 and 3 (`trustReq.pageBuild.requirements.test.ts` guards pass at the parent).

## The five Wording lines of verify.md

1. JAR semantics, none run against a real JAR, no Java runtime: present, text identical.
2. Deliverables replay paragraph (parse5 8.1.1, 6 vectors + 5 more): present; no "repository history" sentence left.
3. Test plan new tests "except the page-build guards ... which pass there": present, identical.
4. Impacts, dot-folder / home-folder include and bare java/plantuml in the document's folder on Windows: present.
5. Local gates "just check passed at 88b30b7f (15 steps); CI static, static-windows and security pass at 6aa9099c": present,
   identical. The 15 steps are the 15 `check:` lines of `work/check-r4.log` summary (format .. security).

## Claims against the diff and verify.md

- `$` slice and `reuseNonce` callback only (`contentPatch.ts` 2 lines changed, `previewStatus.ts`): verify.md section 3.
- `isScriptUrl`, SMIL to/from/by/values: `exportContent.ts` diff, verify.md section 1.
- Include check list, limits (depth 8 or more, 65th file, 5 MiB, 8 MiB scanned): CHANGELOG diff ("more than 8 deep, more than 64
  files, a file over 5 MiB ... 8 MiB") and verify.md section 1 probes.
- Restricted reads, Windows PATH lookup, spawn probe "hardening, not a reproduced bypass": verify.md section 4.
- Schema `$ref` and the `realpath` port: diff of `src/node-services/schemaFiles.ts`, `src/core/frontmatter/schemaFiles.ts`.
- Requirements list: diff of `requirements/tiers/swrs` shows TRUST-011 S3, LIFE-059 S7, TOOLBAR-136 S4, DIAG-084 S9-S11,
  DIAG-088 note, FMSCHEMA-023 S11, FMSCHEMA-024 known issue line removed.
- Known gaps: `.cmd` shim gives `undefined` (verify.md section 4); JAR unconfirmed (section 5).
- Changelog line present under `## Unreleased` with `PR #659` (diff). Blast radius grade 2: judgment.

## Structure

Summary, Deliverables (Mermaid flowchart), Changes, Impacts, Blast radius with `Grade: 2`, Test plan (the six template boxes
in order, all checked, with the allowed variants), then Known gaps and Internal references (CR id only there, as the template
asks). The body names "the Verifier" in the Changes bullet (the verify.md wording); a role, not an id: not a finding.
No Wording line missed.

VERIFIED
