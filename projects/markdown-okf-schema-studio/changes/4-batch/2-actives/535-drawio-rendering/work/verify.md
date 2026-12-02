# Verification of CR-535: draw.io diagrams drawn natively in the preview (round 4, the scan exclusions, order O-48)

Head: b7f40827faf2c3804ff8e6a64d5d8c147a5fb962

Judged at b7f4082, the pushed head of PR #570 (draft, base on the forge CR-536's branch 1744f7e8). The previous judgment,
NOT VERIFIED at 5fe4ab77c2d1de5df785f2edc433d55059b13171, failed on AC16 only (the security job). Evidence of this round:
`work/verifier/evidence/head-b7f4082/`; the evidence of 5fe4ab7 stays in `work/verifier/evidence/head5fe4ab7/`.

```text
$ git rev-parse HEAD            -> b7f40827faf2c3804ff8e6a64d5d8c147a5fb962
$ git status --short | wc -l    -> 0       (worktree clean after all my probes; also checked at the end)
$ gh pr view 570 --json headRefOid,baseRefName,isDraft,state
{"baseRefName":"chantier/batch-11/cr-536-charts-and-diagrams-take-the-theme-s-col","headRefOid":"b7f40827faf2c3804ff8e6a64d5d8c147a5fb962","isDraft":true,"state":"OPEN"}
$ git merge-base --is-ancestor origin/main HEAD && echo yes   -> yes   (origin/main is 35b1e0dd, an ancestor of the head)
```

## Scope of the move 5fe4ab7..b7f4082 (judged at b7f4082)

```text
$ git diff --stat 5fe4ab77..b7f40827
 .codexignore                 | 2 ++
 .plugin-scanner-allowed.json | 5 +++++
 .secrets.baseline            | 6 ++++++
 .semgrepignore               | 4 +++-
 test/page/pngPixels.ts       | 2 +-
 5 files changed, 17 insertions(+), 2 deletions(-)
```

Exactly the five files named. I read every hunk (`git diff 5fe4ab77..b7f40827`):

- `.codexignore`: one pattern, `vendor/drawio/`, with a comment giving the reason (unedited third-party, sha256-checked).
- `.semgrepignore`: one pattern, `vendor/drawio/`, with the reason line; the header comment was reworded from "holds no
  pattern" to "each pattern added here needs a comment line", which the new one has.
- `.secrets.baseline`: one detect-secrets filter, `detect_secrets.filters.regex.should_exclude_file` with the single
  pattern `^vendor[/\\]drawio[/\\]` (anchored at the start, followed by a separator).
- `.plugin-scanner-allowed.json`: one entry bound to one file and one rule: `vendor/drawio/viewer-static.min.js`,
  `HARDCODED_SECRET`, with a reason (line 5020 is draw.io's table of AI setting names `gptApiKey`, `geminiApiKey`, `claudeApiKey`).
- `test/page/pngPixels.ts:18`: a trailing comment `// pragma: allowlist secret (...)` on the PNG signature line; the code
  of the line is unchanged, so no behaviour changed.

No file of `src/`, `scripts/`, `requirements/`, `docs/` or any other test changed since 5fe4ab7, so the behaviour
claims AC1 to AC15 judged at 5fe4ab7 are carried (see "Carried claims"). The exclusions are no wider than `vendor/drawio/`
and that one line.

## Scope proof: the filters hide `vendor/drawio/` and nothing else (judged at b7f4082)

I exported the committed head the way the recipe does (`out/security/tree`, from `just security-scan`), added probe files
that must be found, and ran the recipe's own commands in that export (the export is under the ignored `out/`; I removed it
afterwards, and the worktree has no change).

detect-secrets (`detect-secrets scan --all-files --no-verify --baseline .secrets.baseline`, exit 0), probe
`zz_probe_secret.js` holding an AWS-key-shaped string and a `password = "..."` literal, put in six folders; the baseline's
results afterwards (`evidence/head-b7f4082/probe-scan-stdout.log`, the listing below is my script's output):

```text
src\vendor\drawio\zz_probe_secret.js ['AWS Access Key', 'Secret Keyword']     reported
src\zz_probe_secret.js               ['AWS Access Key', 'Secret Keyword']     reported
test\zz_probe_secret.js              ['AWS Access Key', 'Secret Keyword']     reported
vendor\drawio2\zz_probe_secret.js    ['AWS Access Key', 'Secret Keyword']     reported
vendor\other\zz_probe_secret.js      ['AWS Access Key', 'Secret Keyword']     reported
vendor/drawio/ entries in the baseline: []                                    (the probe in vendor/drawio/ is hidden, as are the real files)
```

semgrep (the recipe's flags: `--config .semgrep/ --project-root . --semgrepignore-v2 --no-git-ignore`), probes
`zz_probe_semgrep.{js,ts}` holding `eval(v)`, put in `vendor/drawio/`, `vendor/drawio2/`, `src/vendor/drawio/`, `test/`
(`evidence/head-b7f4082/probe-semgrep-result.txt`):

```text
findings at: src\vendor\drawio\zz_probe_semgrep.{js,ts}, test\zz_probe_semgrep.{js,ts}, vendor\drawio2\zz_probe_semgrep.{js,ts}
scanned files: src\vendor\drawio\*, test\*, vendor\drawio2\*       (nothing under vendor/drawio/: probes and the real files are skipped)
Findings: 6 (6 blocking)
```

So both pattern filters stop at `vendor/drawio/` (a sibling `vendor/drawio2/`, a nested `src/vendor/drawio/`, `src/` and `test/`
are still scanned and reported). `.codexignore` is the Codex ignore list (not a scan whose findings I can probe); its one
pattern is the same path. The plugin-scanner entry is bound to one file and one rule. PASS.

## AC16: the security scan at the head (judged at b7f4082)

The spec (`03-change-spec.md`, "Security scans", and AC16) puts `just security-scan` passing at the head among the gates.

1. Forge. `gh pr checks 570` (`evidence/head-b7f4082/pr-checks.txt`), run 46817069731, `headSha` b7f40827faf2c3804ff8e6a64d5d8c147a5fb962, conclusion success:

```text
security pass 1m51s; checks pass 4s; static pass 7m16s; static-windows pass 12m39s; visual pass 8m4s; visual-2 pass 7m56s;
viewer-graph pass 2m31s; report pass 55s; integration, acceptance, stress, gallery, perf-547, toc-loop, release-check, pages,
release, tag-release: skipping (the PR path)
```

   The job log of `security` (job 143241253995, `evidence/head-b7f4082/ci-security-summary.log`, only the summary lines kept):

```text
detect-secrets 1.5.0: 11 high (new 0, allowed 11, stale allowances 0)
semgrep 1.187.0: 0 ERROR, 14 WARNING, 0 INFO; 1433 files scanned, scan warnings: 2
plugin-scanner 3.61.0: 0 critical, 5 high, 0 medium, 0 low, 0 info (new 0, allowed 5, stale allowances 0)
plugin manifest check: passed
security-scan: passed for commit 449149fc4a3c00e2fd40745257cbbd29cec8e753 (blocking findings 0, failures 0)
```

   (449149fc is the pull request's merge ref that CI checks out, as `004de501` was in the red run at 5fe4ab7; the run's `headSha` is the head.)

2. Local, by me, in the worktree at the head (`evidence/head-b7f4082/just-security-scan.log`, first line the head, last line `exit=0`):

```text
$ (git rev-parse HEAD; just security-scan; echo exit=$?)
b7f40827faf2c3804ff8e6a64d5d8c147a5fb962
detect-secrets 1.5.0: 11 high (new 0, allowed 11, stale allowances 0)
semgrep 1.187.0: 0 ERROR, 14 WARNING, 0 INFO; 1433 files scanned, scan warnings: 2
plugin-scanner 3.61.0: 0 critical, 5 high, 0 medium, 0 low, 0 info (new 0, allowed 5, stale allowances 0)
plugin manifest check: passed       (43 passed)
security-scan: passed for commit b7f40827faf2c3804ff8e6a64d5d8c147a5fb962 (blocking findings 0, failures 0)
exit=0
```

   The 214 findings of 5fe4ab7 (205 + 3 + 4 detect-secrets in `vendor/drawio/`, 1 plugin-scanner `HARDCODED_SECRET`, 1 detect-secrets
   at `test/page/pngPixels.ts:18`) are gone; the totals "allowed 11 / allowed 5" are the base's own allowed findings (as at 5fe4ab7
   the base had "allowed 11" and "allowed 4"; the 5th plugin-scanner allowance is the new `viewer-static.min.js` entry).
   The Driver's log `work/gates/security-scan-b7f40827.log` gives the same summary. PASS.

## The sha256 guard (judged at b7f4082)

`evidence/head-b7f4082/sha256-guard.log`. Clean worktree, `node ... --test out/test/build/drawioBundle.test.js`: tests 4, pass 4,
fail 0. Then one byte appended to `vendor/drawio/viewer-static.min.js` (in the worktree, restored at once with
`git checkout -- <file>`):

```text
 M vendor/drawio/viewer-static.min.js        sha256 07f27d80... (was b17e28a0...)
ℹ tests 4  ℹ pass 1  ℹ fail 3                exit=1
Error: vendor/drawio/viewer-static.min.js does not match SOURCE.json (expected 5320668 bytes, sha256 b17e28a0...; found 5320669 bytes, sha256 07f27d80...). The vendored files are never edited: restore them, or run `just update-drawio TAG`.
# restored   git status --short: 0 lines   sha256 b17e28a0... (the recorded sum)
```

The guard fails on any edit of a listed vendored file; it runs in `just check` (`unit`). Known gap, written in the PR body's
"Known gaps" and confirmed by reading `readDrawioVendor`/the test: a file added to `vendor/drawio/` and `SOURCE.json` itself are
unguarded (and the scans skip the folder); the PR body names a follow-up test (the folder holds exactly `SOURCE.json` and its
listed files). Not part of this round's scope (O-48). PASS for what the order asked ("a test or script that fails if a vendored file changes").

## The PR description (judged at b7f4082, read from the forge)

`gh pr view 570 --json body,updatedAt` (updated `2026-12-02T05:26:34Z`; `evidence/head-b7f4082/pr-body.md`):

- Known gaps: the first bullet says the sha256 guard does not check `SOURCE.json` or a file added to the folder, "while the
  secret scans skip the folder", left to a follow-up. The old gap "exclusions are not in the PR because the scans are not on
  its base" is gone. Matches what I proved above.
- "Tools that read `vendor/`": the semgrep / detect-secrets / plugin-scanner / Codex row says "an exclusion each (done)", with
  the same paths I read in the diff, the one `HARDCODED_SECRET` entry, the pragma in `pngPixels.ts` and the guard test. Accurate.
- Test plan: boxes checked for the tests, requirements, changelog, local gates ("`just check` passed at `b7f4082`; `just preflight`
  ... passed at `b7f4082`"), and review ("all four rounds approved"); the CI box is unchecked ("pending at `b7f4082`").
  Backed by the chantier log of CR-535 (`log CR-535`): r1 FIX-REQUIRED then r2 approved at 7140d14f, r3 approved at f8d8cf32,
  r4 inspector approved at 5fe4ab7, committed as b7f4082; the Driver's `just preflight` log
  `work/gates/preflight-b7f40827.log`: first line `head b7f40827faf2c3804ff8e6a64d5d8c147a5fb962`, line 6481 `security-scan:
  passed for commit b7f40827...`, last line `exit=0` (static stage on Windows). `just check` log `work/gates/check-b7f40827.log` exists.
- No sha7 in the body names a commit outside this head's history (the Driver's `ship` warnings about 43a29b4 were fixed in the
  body now on the forge).
- Follow-up (not a failure): the "CI green" box can be checked now: the non-heavy CI is green at the head (run 46817069731).

PASS.

## Carried claims (AC1 to AC15)

`carried from 5fe4ab7: only 5 scan-config files and a pragma changed since`. The diff above shows no file of `src/`, `scripts/`,
`vendor/`, `docs/`, `requirements/` or any other test changed. Carried, with their SHA:

- AC0, AC11 (vendored bytes, the bundle, the sha256 build stop), AC1 to AC4 (forms, kinds, `:page:`, refusals), AC8 (script only with a
  draw.io figure), AC14 (writing skill): judged at 5fe4ab77; 74 unit tests, `drawioBundle` tests also re-run clean at b7f4082 above (4 of 4).
- AC5, AC6, AC7, AC9, AC10, AC12 (page behaviour on top of CR-536): judged at 5fe4ab77 (drawioCsp 4, drawioPage 15, drawioExport 2,
  drawioClick 4, excalidrawCsp 2, chartCsp 19, all passing; theme pixels 388 / 6038, margin 8 px, 924 window names).
- AC12, AC13 (`just check`): judged at 5fe4ab77 (exit 0); the Driver's `just check` at b7f4082 passed (`work/gates/check-b7f40827.log`),
  and CI `static` and `static-windows` pass at the head.
- AC15 (visual scenarios v31 to v34): judged at 5fe4ab77 (four images checked, no username or home folder); CI `visual` and `visual-2` pass at the head.
- The PR description's figures (bundle 9,241,861 bytes, 921 to 924 names, 388 / 6038, margin 8 px, VSIX about 4.17 MB): carried from 5fe4ab7 and 43a29b4.

## Not shown

- A real VS Code window click scenario for a draw.io drawing (AC10): proved on the simulated host only.
- The heavy CI (`heavy=true`: integration, acceptance, stress) has no run at this head: the last is 46799080438 at 43a29b4; the
  round touched scan configuration only.
- `just preflight` was not run by me: I cite the Driver's gate log (head line, `exit=0`) and ran `just security-scan` myself.
- The three upstream files were not downloaded again this round (carried from 43a29b4).

VERIFIED
