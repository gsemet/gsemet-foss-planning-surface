# Test guideline: fake secrets the security scan accepts

## Goal

Someone who writes a test that needs a fake secret (a canary) finds one short written rule with an
example, and the committed test passes `just security-scan` the first time, with no allow-list entry.

Today the rule exists only as a comment in some tests. In batch 14, canaries first written as plain
literals were flagged by the scan and needed a second commit (`49070b6d`).

## Where the section goes

The project has no test guideline: there is none in `.agents/guidelines/`, and `docs/how-we-test.md`
describes the test levels and the requirement each proves, not how to write a test.

The section goes in `CONTRIBUTING.md`, as `### Fake secrets in tests`, directly after
`### Security scan environments`. That section already describes the scan, its reports and its
allow-lists.

## What changes

Two files: `CONTRIBUTING.md` and `AGENTS.md`. `AGENTS.md` gets one line in its "Guidelines" list, "When a test needs a fake secret", linking to the new section of `CONTRIBUTING.md`. The new section says, briefly:

1. **The rule.** A test builds a fake secret at run time, from pieces or from a generated value. No
   committed line holds the whole value as one literal that matches a scanner's pattern. No
   allowance is added for it: no entry in `.secrets.baseline` or `.gitleaks.toml`, no `nosemgrep`
   or `pragma: allowlist secret` comment.
2. **The example**, taken from `test/core/render/plantUmlEnvironment.test.ts`, which the section
   links to:

   ```ts
   // Built at run time so that no scanner reads a literal as a credential.
   GITHUB_TOKEN: ["ghp", "fake"].join("_"),
   AWS_SECRET_ACCESS_KEY: ["aws", "fake"].join("-"),
   HTTPS_PROXY: ["http://", ["user", "pass"].join(":"), "@proxy"].join(""),
   ```

3. **When the value must have a real key's format** (for example to test a scanner): a function
   returns it, made of a split prefix and a fixed hash. The section links to `google_key()` in
   `test/build/test_gitleaks_binary.py` and does not copy it.
4. **The trap.** detect-secrets also reads the variable's name. After a name such as `password` or
   `api_key`, a value that starts with a quoted string is flagged, even when `+` follows. Use
   `[...].join()` or a function call there.
5. **Documentation is scanned too.** A forbidden literal shown as a counter-example in a Markdown
   file is flagged like one in a test, so describe it in words.
6. **The proof.** Commit, then run `just security-scan`: it reads the tracked files of the
   checked-out commit, not uncommitted changes. A flagged literal gives a line
   `BLOCKING detect-secrets: <file>:<line>: <type> (not allowed)` or
   `BLOCKING gitleaks (committed files): <file>:<line>: <rule>, secret redacted`. The fix is to
   build the value at run time. The last line must read `security-scan: passed`.

About semgrep, the section says only that its rules (`.semgrep/`) look for dangerous code, not for
secrets: a canary needs nothing special for it.

### Constraints on the text

- The section holds no counter-example literal (point 5 applies to itself).
- `test/build/test_guideline_isolation.py` reads `CONTRIBUTING.md`: no name of a process role and no
  link to the process guideline.

## What was checked while specifying

Run on sample files on 2026-12-15 with the project's pinned detect-secrets and gitleaks, the
project's gitleaks configuration and its semgrep rules:

| Form | Result |
| --- | --- |
| The literals that `49070b6d` replaced | detect-secrets flags the AWS value and the proxy address |
| The AWS value and the proxy address in a Markdown file | flagged by detect-secrets |
| A full-length GitHub token literal | flagged by detect-secrets and gitleaks |
| Two strings joined with `+`, assigned to `password` | flagged by detect-secrets |
| The `google_key()` expression assigned directly to `api_key` | flagged by detect-secrets |
| The same expression assigned to `key` | accepted |
| `[...].join()` assigned to `password`, `apiKey`, `AWS_SECRET_ACCESS_KEY`, in TypeScript and in a Markdown code block | accepted by detect-secrets and gitleaks |
| semgrep on the first samples, flagged literals included | no finding |

These are sample runs, not a `just security-scan` of the change.

## Decisions applied

- Where: no test guideline exists; `CONTRIBUTING.md` takes the section.
- What: building the canary at run time, one tested example, and how `just security-scan` proves it.
- Documents only. The example test already exists and runs in `just unit`, so no test is added.
- No allow-list entry is added.
- Destination: running batch batch-15. No spec critic.

## Out of scope

- Any change to the scanners, their rules, their allow-lists or the `security-scan` recipe.
- Rewriting existing tests, or removing entries already in `.secrets.baseline`.
- A new check that enforces the rule: the scan already does.
- A new test guideline file.
- Requirements and `CHANGELOG.md`: no product behaviour changes, and a changelog line is for `feat`
  and `fix` pull requests.

## Evidence

At the pushed head:

1. `git diff --stat origin/main...HEAD` lists `CONTRIBUTING.md` and `AGENTS.md` only, so `.secrets.baseline`,
   `.gitleaks.toml`, `.semgrep/` and `.plugin-scanner-allowed.json` are unchanged.
2. `just security-scan`, run on the committed head, ends with `security-scan: passed for commit
   <head>`, and its detect-secrets line says `new 0`. This covers the section and the example test.
3. Each line of the section's example is in `test/core/render/plantUmlEnvironment.test.ts` at that
   head, and that test passes in `just unit`.
4. The section's two links to test files lead to existing files, and `google_key()` is in the second.
5. `just release-tests` passes (it includes the guideline isolation test).
6. `just preflight` passes, as the constitution requires.

## Questions for the Chief of Staff

None. Decided by the Chief of Staff (2026-12-15): `AGENTS.md` gets the one line, as recommended.
