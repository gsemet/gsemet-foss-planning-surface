# CR-598 verification

Head: f16d169bb5909d852ff684b1faae442fece9d778

`<worktree>` is the CR's worktree; `<scratch>` is `work/scratch/` of this CR. Every claim below is judged at
`f16d169` (the pushed head: `git ls-remote origin` gives f16d169 for the branch, 170f3d3d for `main`;
`git status --porcelain` is empty).

## Real flow probes

Chromium on the real preview page, built with the project's page test tooling (`buildPage`, `openPage`
of `out/test/page/chromiumPage`, `npm run compile` at f16d169). Highlight: page selection, Comment
button, Save, the host's `planNewThread`, the written text shown with its threads, the `mark` texts
read. Copy: `previewSourceText`, page selection, Control+C, `text/plain` read from the copy event.

Command, for each `verifier-probe{,2,3,4}.cjs`:
`node --import <worktree>/scripts/register-myst-patches.mjs <scratch>/verifier-probeN.cjs <worktree>`
(outputs: `<scratch>/verifier-probeN.log`; every run: pass 1, fail 0). Each source is wrapped in
`Before words.` / `After words.` paragraphs, which are never highlighted in the lines below.
`D` stands for two dollar signs.

Two parts of the logs prove nothing and are not used: in probe 2, the shape labelled "math at column 0"
holds single dollars (a script fault: no display math); in probe 3, a highlight of "words" selected the
word in `Before words.`.

### C1. Tight list item under a heading: "the highlight can take the whole list or quote around it" - TRUE

`review-comments.md`, REVIEW-226 S2 (probe 1), selecting `plain`:

```
top level  "- one\n- ## Title\n  plain words\n- next"            marks ["one","Title","plain words","next"] badges 0
in a quote "> intro words\n>\n> - one\n> - ## Title\n>   plain words\n> - next"
                                                                  marks ["intro words","one","Title","plain words","next"] badges 0
nested     "- top\n  - other\n  - ## Title\n    plain words"     marks ["top","other","Title","plain words"] badges 0
```

### C2. Definition list before display math: the highlight "can take the whole top-level block" - TRUE

REVIEW-226 S2 (probes 3 and 4):

```
"Term\n: First words here\n  D\n  x = 1\n  D"             select First / here  marks ["Term","First words here"]
"Term\n: First words here\nD\nx = 1\nD"                   select First / here  marks ["Term","First words here"]
"Other\n: Other def\n\nTerm\n: First words here\nD..D"     select def / Term    marks ["Other","Other def","Term","First words here"]
"> intro words\n>\n> Term\n> : First paragraph here\n>   D.." select here        marks ["intro words","Term","First paragraph here"]
```

The last one is the whole top-level quote. "Can", not "does": with more content after the math (a later
paragraph, a nested item, another term), selecting `first` or `paragraph` highlighted that word only
(probes 1 and 2).

### C3. Tab item with display math inside a note: the highlight takes the whole note - TRUE

`review-comments.md`, REVIEW-226 S2, writing skill `examples.md` (probes 1 and 4). A note with an
opening line and a two-tab set, `first words` and display math in tab Alpha, selecting `first`:

```
math after the words (blank line)    marks ["Opening line.","Alpha","Beta","first words","other tab"]
math under the paragraph, no blank   marks ["Opening line.","Alpha","Beta","first words","other tab"]
math before the words                marks ["Opening line.","Alpha","Beta","first words","other tab"]
words, math, more words              marks ["Opening line.","Alpha","Beta","first words","more after","other tab"]
one tab alone in the note            marks ["Alpha","first words"]   (that is the whole note)
control, same note without math      marks ["Alpha","Beta","first"]  (not the opening line)
```

In every math case the written start marker is before `:::::{note}` and the end marker after its fence.

### C4. Definition list before display math, copy: "a selection in that list can copy the whole list" - TRUE

`settings.md`, BLOCK-273 S2. Probes 1 and 3, same results with `rawCopy.balanceEdges` off and on:

```
"Term\n: first paragraph\n  D\n  x = 1\n  D\n\n  later paragraph\n\n  - nested item\n\nOther term\n: second definition"
  select Term, Other term -> the whole definition list
"Term\n: First words here\n  D\n  x = 1\n  D"                select Term, First, here -> the whole list
"Other\n: Other def\n\nTerm\n: First words here\nD\nx\nD"  select Other, def (another definition), Term -> the whole list
"Term\n: First words here\n  D..D\n\nOther\n: Other def"    select Term, Other, def -> the whole list
control: the first source without math                      every selection -> the selected word only
```

The balanceEdges "on" pages carry the key in the page's boot context, and it takes effect: in probe 2,
selecting `definition` copies "definition" off and "Other term\n: definition" on (the `**world**` control
of probe 1 copied `rld` both times and shows nothing).

### C5. PR claim: "a selection in some other parts of that list copies only itself" - TRUE

Probe 1, first source of C4, off and on: `later` -> "later", `nested` -> "nested", `second` -> "second",
`first` -> "first".

## Evidence plan of the specification

### E1 - holds

`git -C <worktree> grep -n -i -e "highlighted alone" -e "item above it" -e "highlight starts at the heading" -e "item from its heading" -e "term or in the first paragraph" -e "term or in that paragraph" -- docs requirements skills`
prints nothing, exit 1.

### E2 - holds

`git -C <worktree> diff origin/main --stat`: `docs/user/review-comments.md`, `docs/user/settings.md`,
`requirements/tiers/log.md`, `SwRS-MDOKFSTUDIO-BLOCK-273.md`, `SwRS-MDOKFSTUDIO-REVIEW-226.md`,
`skills/writing-for-markdown-okf-schema-studio/references/examples.md`; 6 files, 16 insertions, 9
deletions. No code, no test, no CHANGELOG, no `.agents/changes/` path. One commit,
`docs: say how far a comment highlight or a copy can widen`.

### E3 - holds

`git -C <worktree> diff origin/main...HEAD` read whole: the five files change only the sentences named in
the specification (sections 1 to 3), the log gets one dated entry. Each new sentence names the whole
block, list, quote or note, with no shape list. Departure on purpose: "can copy" for "copies" (C5 shows
why "copies" would be false).

### E4 - holds

`work/gates/preflight-f16d169.log` (Driver's note "before first push at f16d169: just preflight: pass"):
line 28 `check: requirements-lint passed 406.4 s`, lines 25 to 39 every `check` step passed, line 72
`ci-static: passed`, line 320 `security-scan: passed for commit f16d169bb5909d852ff684b1faae442fece9d778`.
`gh pr checks 679` at head f16d169: static, static-windows, security, viewer-graph, visual-scope, checks
pass; the others skipped. No long gate is configured; none run.

## PR #679, as posted: description pass (`gh pr view 679`, draft, head f16d169)

All lines below are judged at `f16d169` (`git rev-parse HEAD` and `git ls-remote origin` agree; `main` is
170f3d3d). The three Wording lines of the first pass are applied in the posted body, which is identical to
`work/pr-body.md`. Headings, table, list and checkboxes are well formed; no image; title matches the commit.

| Claim of the body | Proof |
| --- | --- |
| Summary, Deliverables, Changes | `git diff origin/main...HEAD`: the three "Before" cells are the removed sentences, the "After" cells the added ones and C1, C3, C4; two SwRS, the log entry, the writing skill; no code or test |
| Impacts, Blast radius | same diff: six Markdown files, text only |
| Autonomous decisions | `02-answers.md` (general wording settled by the Chief of Staff, not the user); "can copy": log note r1, probe C5. `01-intent.md` holds no `issue:` line |
| `just requirements-update` passed | run by this pass: exit 0, "requirements-log: unchanged", "0 files updated", "0 indexes updated", "0 requirement OKF projections updated"; `git status --porcelain` empty after it |
| `just requirements-lint`, `just preflight` passed | E4: `work/gates/preflight-f16d169.log` |
| Review approved, committed as f16d169 | `chantier log CR-598`: "r2 inspector approved at 170f3d3d...", "r2 approved at 170f3d3d, committed as f16d169" |
| Verified at f16d169 | this file; `chantier log`: verdict VERIFIED at f16d169 |
| CI green at f16d169 | `gh pr view 679` statusCheckRollup: static, static-windows, security, visual-scope, viewer-graph, checks SUCCESS; the others SKIPPED |

No internal reference, no gap left out (no UNVERIFIED claim, no before and after due).

VERIFIED
