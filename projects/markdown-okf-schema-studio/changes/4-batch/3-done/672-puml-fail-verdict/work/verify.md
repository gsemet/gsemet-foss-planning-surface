# Verify CR-672, normal pass

Result: VERIFIED
Head: 2a1908b932e71ab2cf935a71f64a112927e614f7
UNVERIFIED: claim 4b, `just preflight` passes: pending, the Driver's run is in progress (not mine to run)
Failed: none

## 1. The seven cases end in the state error, light and dark (Evidence 1)

Judged at 2a1908b932e71ab2cf935a71f64a112927e614f7. Real preview page (`openPreviewPage`), bundled engine @plantuml/core 1.2026.10, own script
`verifier/redraw.js`, output `verifier/redraw.out.txt`:

    node --import file:///<worktree>/scripts/register-myst-patches.mjs verifier/redraw.js <worktree>
    seven: renders off the expected state: 0 of 14      (state=error in light and in dark)
    extra: renders off the expected state: 0 of 10      (state=error: tooltip in a message and in a note; EBNF legend, header, caption)
    control: renders off the expected state: 0 of 4     (state=rendered: a valid diagram; an EBNF rule that writes the message itself)

The controls show that the probe tells the two states apart. The page logged only refusals of inline styles by its Content Security Policy
(no `pageerror`); the diff touches no code. The extra forms confirm "Among them" (the seven are not the only forms) and the log entry's
"10 renders of 10". The harness read `out/test/page/chartPage.js`, compiled by the running preflight at this head; nothing was built by me.

## 2. The text at the pushed head (Evidence 2, spec "What changes" 1)

Judged at 2a1908b932e71ab2cf935a71f64a112927e614f7. `git diff origin/main...HEAD` (base ea6babe6) and a comparison of the two file versions:

- the verdict known issue is there, names @plantuml/core 1.2026.9 as examined and not repeated, says the instruction "holds an encoding";
- the output-varies known issue is there, with "84 of 2842 renders" and 1.2026.9;
- the former line 150 keeps its whole old text as a prefix and only adds the sentence; its forms are exactly the seven of claim 1, after "Among them:";
- added lines 3 (two new, one replaced), no other line of the file removed or altered: statement, scenarios, frontmatter, other known issues unchanged;
- the two rejected sentences ("exactly those S8 lists", "Any other failing picture") are absent; no `CR-` name in the requirement (grep count 0).

## 3. The facts the two new known issues state

Judged at 2a1908b932e71ab2cf935a71f64a112927e614f7, against the investigation's raw output (1.2026.9, its commit e9223d00),
`changes/6-trash/261206-1615-525-*/work/coder/out/`.

- "1421 cases, one source each", "84 of 2842": `results.json` has 1421 cases, each with one `lines` source, and 2842 renders;
  `repeat-and-export.json` rendersCompared 2842, differentBetweenRuns 84. The sources are not all distinct (1287 distinct texts, 1295 with
  included files), which the wording "cases, one source each" does not claim. The reverse order of the second draw: `signal-investigation.md` line 120.
- "82 banner pictures under a bundled theme ... state stayed error": 82 entries, all `theme_*_fail_banner@light|dark`, state error for all 82;
  the only differing text is "(Assumed diagram type: class)" against "sequence".
- "the two renders of one diagram with a malformed font name, whose title moved": `r3_font_attribute@light` and `@dark`; the SVG pair differs in the
  title's `x` (18.22 against 16.72).
- The twins (`verifier/twins.py <svg folder>`, 5 messages x light and dark): JSON, YAML, EBNF equal but for the `plantuml-src` instruction;
  banner and unsupported kind equal but for the instruction and the words of texts. The instruction's content is encoded, not the source text.

## 4a. `just requirements-lint` passes (Evidence 4, first half)

Judged at 2a1908b932e71ab2cf935a71f64a112927e614f7. `just requirements-lint`: exit 0, log `verifier/requirements-lint.log`
("739 requirements, 0 errors, 43 warnings", none naming DIAG-008; "0 indexes would change", "0 files would change", requirements-log passed).
Run by me as the launching message asked: the change is in what this check covers. Its `--check` forms also show that
`just requirements-update` leaves nothing to commit (spec "What changes" 2). Tree clean afterwards.

## 4b. `just preflight` passes (Evidence 4, second half): UNVERIFIED

Pending at 2a1908b932e71ab2cf935a71f64a112927e614f7. `work/gates/preflight.log` (first line: that SHA) at 19:39:01: 16 `check:` steps passed, the unit
step not finished. No long gate pass is recorded (`handoff CR-672`: "[ ] long gate passed"). Observation, not a verdict: `out/reports/check/unit.log`
was last written at 19:36:58 and `out/bundle` is absent; the Driver's `before first push` note says cfmSpec hung on an unbuilt bundle.

Not preflight, cited as proof of the rest:
- forge, PR 788 (draft, base main, head 2a1908b9): static, static-windows, security, viewer-graph, embed, visual-scope, checks SUCCESS; the heavy,
  visual and release jobs SKIPPED (`gh pr view 788 --json headRefOid,statusCheckRollup`);
- `before first push at 2a1908b: just check`: all steps pass but unit (5 of 8227 fail, outside the diff; those files pass alone after the bundle).

## 5. Scope (Evidence 3, spec "Out of scope")

Judged at 2a1908b932e71ab2cf935a71f64a112927e614f7. `git diff --name-only origin/main...HEAD`:

    requirements/tiers/log.md
    requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-008.md

Only `requirements/`; DIAG-032 untouched; nothing under src/, test/, docs/, skills/; no CHANGELOG line.

## 6. The log entry (spec "What changes" 2)

Judged at 2a1908b932e71ab2cf935a71f64a112927e614f7. Diff of `requirements/tiers/log.md`: its own `###` heading under 2026-12-23; reason (CR-672 following
CR-525); two known issues added and one narrowed; the check of the seven cases with 1.2026.10, at ea6babe6 (the head differs from it only by these two
requirement files), matching claim 1; the sentence that no behaviour, statement, scenario or approved requirement changes (DIAG-008 is `proposed`).

## Screenshots

None: no visible change, the diff is requirement text only.
