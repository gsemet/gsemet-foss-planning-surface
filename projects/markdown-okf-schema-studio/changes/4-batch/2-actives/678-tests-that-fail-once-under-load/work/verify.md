# Verify CR-678
NOT VERIFIED
Head: e3d708022bb55df592626bc5cb10e48bd771d5a3
open: C14 / GFM-007 S12 (heading R4): a Ruby `HAML` heredoc with a non-ASCII name keeps 3,000, and a line takes 72 s.
open: R3 shape search (heading R3): a C# line of 140 characters takes about 1 minute. Same on base, so not counted against the CR; no length bound fixes it.
Note (R2): `x~~~...` in Markdown at 1,000 takes about twice the slowest time the notes give. Same on base.
The owner's line is fixed (22 to 29 s before, plain in under 0.2 s now). CI at this head: 18 pass, 10 skipped.

## Claims

C1: met, judged at e3d70802: with the clock moved 60 s per reading, the head keeps 5 of 5 spans, cached too; base 24afb542 keeps 0. See R5.
C2: met, judged at e3d70802: the edges hold for all 74 fence labels (R2); the S11 and S12 tests pass (R5). The figures are in `evidence/r2-timings.txt`.
C3: met. carried from f3664a6: tests 1 and 2 keep their assertions (the interdiff only adds tests); the 20 load passes are the Coder's logs. Each passed once here at e3d70802 (R5).
C4: met. carried from f3664a6: the interdiff does not touch tests 3 to 5 or what they run.
C5: met. carried from f3664a6: same reason.
C6: met. carried from f3664a6: the interdiff does not touch the abort test or the worker.
C7: met, by the "not reproduced" branch. carried from f3664a6: untouched.
C8: met. carried from f3664a6: untouched.
C9: met. carried from f3664a6: untouched.
C10: met. carried from f3664a6: untouched.
C11: met. carried from f3664a6: the interdiff adds two tests in `highlight.test.ts` and changes the S11 lengths; no test is removed or skipped.
C12: met, judged at e3d70802: `work/gates/check-r2.log` ends "check: passed" (unit 738.5 s, requirements-lint passed), Driver's note "before push at e3d70802: just check: pass"; `gh pr checks 801` at e3d70802: 18 pass, 10 skipping, none pending.
C13: met by count only. carried from f3664a6: the description is not judged by this pass.
C14: NOT MET, judged at e3d70802: CHANGELOG, GFM-007 S11/S12, the writing skill and the constants give the same numbers (3,000; 1,000; 20,000), but the code does not apply 1,000 to every Ruby `HAML` heredoc. See R4.

Look: no image captured, none added by the change.

## Delta proof (at e3d70802, base 24afb542, earlier head 31f60ba)

Method: `scratch/v678r2/build.mjs` builds, for base 24afb542 (a), 31f60ba (b) and e3d70802 (c), the shipped render worker and lazy highlighter with the extension's bundle options. `git diff 24afb542 e3d70802 -- src` changes only `highlight.ts`. Logs are copied in `work/verifier/evidence/`.
Machine: 16 logical processors, Windows 11. Other sessions ran all along: CPU 82 to 100 %, 31 to 87 python processes. Times are higher than on a quiet machine.

### R1 The owner's line (`probe-time.cjs 5 markdown "*a " 20000 a b c`, worker render, new worker each reading; `time-owner.log`)

CPU 100 %, 83 to 87 python processes. 0 fallback renders; the line's text is whole (20,000) in all three.

| Revision | 5 readings, ms | Coloured characters |
| --- | --- | --- |
| base 24afb542 | 21669 27356 22776 22944 23138 | 0 |
| 31f60ba | 24685 23466 23261 28675 24859 | 0 |
| e3d70802 | 123 23 77 5 76 | 0 (plain) |

### R2 Bounds and labels (`probe-edges.cjs`, `probe-rest.cjs`, `probe-haml.cjs`; `edges.log`, `haml.log`)

- 1,000 coloured, 1,001 plain: `haml markdown md myst`. 20,000 / 20,001: `json jsonc`. 3,000 / 3,001: the 66 others plus `console` and `shellsession`. Over the length the line's text is whole and the lines around keep their colours. No failure.
- Markdown written 12 other ways (`Markdown`, `MARKDOWN`, `~~~md`, `{code-block}`, `{code}`, `{sourcecode}`, attributes, `md,title`, in a note, a quote, a list): 1,000 coloured, 1,001 plain, all 12.
- Routes into Markdown (`probe-reach.mjs`, `reach.log`): only through Haml, so from `haml`, `ruby`, `latex` and Markdown itself. `<<~HAML`, `<<-'X_HAML'`, `<<~"HAML"`, LaTeX with Ruby: bound at 1,000 holds, except R4.
- Times at the bound, not the slowest the notes state (`time-tilde.log`, `time-calib.log`, `time-shapes.log`): Markdown line of 1,000, `[` or `x` or `# ` then `~` or backticks repeated: 2.3 to 3.3 s. In the same session `~~<**` took 1.3 to 1.8 s and html `<script>{[` 1.5 to 2.0 s. Base takes the same (2.5 to 3.0 s), so no regression. Cost grows fast: 500 characters 1.0 s, 1,000 2.8 s, 2,000 20 s (base). I judge this about twice 1 s, not far above it.
- Also 2.1 to 2.4 s: `shellsession` `(` then `)http://url(sub`, and `cpp` with a backtick, `${`, then `enum ` repeated, both at 3,000.

### R3 Other shapes (`fuzz.cjs`, `md-sweep.cjs`, `grow.cjs`; `csharp.log`)

- About 350,000 random shapes over the 39 loaded grammars at their length, and every 1 and 2 character piece after three prefixes in Markdown. Not a proof. Outside C# nothing seen above about 3.3 s under load.
- C#: two of six search processes hung (more than 19 minutes of CPU each, stopped). Shapes `f(` then `var .` repeated, and `(` then `.end ` repeated. Time grows about 4 times per 10 characters; one regex step, so no line length above about 100 avoids it:

| Characters | 100 | 120 | 130 | 140 |
| --- | --- | --- | --- | --- |
| `f(var .var .`, base, ms | 1478 | 3546 | 13781 | 47745 |
| same, e3d70802, ms | 1776 | 3830 | 15722 | 60330 |
| `(.end .end`, base, ms | 133 | 2204 | 10175 | 53295 |

- Base 24afb542 takes the same time (its clock is read only between steps), so this CR neither causes nor worsens it in kind. It is for the owner: a separate item (the C# grammar, or a way to stop a render that hangs). The comment in `highlight.ts` ("the slowest one found ... takes about 1 s") does not cover it.

### R4 The heredoc that keeps 3,000 (`probe-unicode.cjs`; `unicode.log`, `unicode-base.log`)

Input: a `ruby` block holding `a = <<~é_HAML`, `:markdown`, then `x` and `~` repeated, then `é_HAML`.

| Markdown line | `<<~HAML` | `<<~é_HAML` |
| --- | --- | --- |
| 1,001 | 30 ms, plain | 2714 ms |
| 2,000 | 25 ms | 19846 ms |
| 3,000 | 26 ms | 74551 ms |

- The Ruby grammar takes Unicode letters in the heredoc name (a `**b**` line of 1,001 is still coloured there), and `HAML_HEREDOC` uses `\w`, which is ASCII only. So the block gets 3,000.
- Base takes 71923 ms at 3,000. Not a regression, but GFM-007 S12 and the CHANGELOG say 1,000 for a Ruby `HAML` heredoc.
- The input is contrived. A fix is one line, for example `/<<[-~]?["'`]?[^\s"'`]*HAML\b/u`, with its case in the S12 test.

### R5 Highlighting tests and earlier proofs

- `node --import ./scripts/register-myst-patches.mjs --test` on `highlight.test.js`, `browserRenderWorker.test.js`, `writingSkill.test.js` of `out/` (built by the 19:29 gate): 30 pass, 0 fail. Run here because the CR adds to what they cover.
- S10 (`probe-clock.cjs`, `clock.log`): a: unhurried 5 spans, hurried 0; c: 5 and 5, same markup, cached same.
- `git diff --check 24afb542 e3d70802`: exit 0. `git status --porcelain`: empty.

## Carried proof

C3 to C11 and C13: the proof is the one of f3664a6, kept in the pass at 31f60ba (`Look` and P1 to P10 of that pass: waits of tests 3 to 5 with a slower render, abort that waits, four gitleaks messages, byte order mark cause, runner tests, CI junit comparison of test names). The interdiff touches `CHANGELOG.md`, `log.md`, GFM-007, the writing skill, `highlight.ts` and `highlight.test.ts` only.
