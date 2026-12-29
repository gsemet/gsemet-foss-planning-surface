# CR-736 verification (part 2 only, the amendment of 2026-12-29)

Result: VERIFIED
Head: 1c6a6a00f8bbd83d6593676adc912849bf3d4ee0
Base: fe8faaf1a58dd2899e2b72b80afc0b94a6252eab (origin/main at the pass)
PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/908
Failed or UNVERIFIED claims: none
open: none

## How

Judged SHA of every claim below: 1c6a6a00 (before: fe8faaf1a). Nothing is carried.

- Probe: `node --import ./scripts/register-myst-patches.mjs verifier/probe.cjs . <base> scratch/probe` (real preview flow, files on disk; output `verifier/probe.txt`).
- Differential, comments, timing: `verifier/fuzz.cjs . <base>` (`verifier/fuzz.txt`, `verifier/fuzz-seed-*.txt`).
- Gaps: `verifier/gaps.cjs . <base>` (`verifier/gaps.txt`).
- New tests only: `node --import ./scripts/register-myst-patches.mjs --test --test-name-pattern="a closing context tag|a comment in text between context tags|20,000 context tags|tag pairs that are siblings" <the four changed test files, compiled>`.
- CI: run 52560168334, headSha 1c6a6a00, conclusion success (merge of 1c6a6a00 into fe8faaf1a).
- No long gate is defined in `chantier.yaml` (brief facts), so none was run. No suite, lint or type check was run by this pass.

## Specification claims

C1: out of this CR (amendment: part 1 is filed on its own). Not judged.

C2: out of this CR (amendment). Not judged.

C3: out of this CR (amendment). Not judged.

C4: out of this CR (amendment). Not judged. `contextTagDepth.test.ts` keeps its assertions (see C8).

C5: pass. The example and the other shapes, base then head (`probe.txt`):
- example: `Some text. NoteAlerted. </context>` -> `Some text. NoteAlerted.`
- blank lines around the content, CRLF: the same change.
- quote (`C5-quote-blank`, `C5-quote-list`): `Some text. Held. </context>` -> `Some text. Held.`
- list item (`C5-list-item`, `C5-list-blank`): literal tag -> gone.
- nested: `... </inner> </outer>` -> gone, also inside a list item.
- card as content (`C5-card`, `C5-card-blank`): literal tag -> gone, `After.` kept.
- panels=0 on both sides in each.
- The case 2 test fails on the base (`actual: 'Some text. NoteAlerted. </context>'`) and on the specification's adea5c41 (same `actual`, detached worktree, removed; tsc reported errors there in `src/page/modules/mermaidPreview.ts` only, from today's `node_modules`).
- Note: the plain quote shape `> ` + nested alert shows no literal tag on the base either (lazy continuation); the quote rows with blank lines are the ones that tell the two apart.

C6: pass (`probe.txt`, head).
- unpaired: `Held. </context>`; in a sentence: `See here. </context>`; other name: `Some text. </context>`: the same on both sides.
- a later well-formed pair: panels=1 on both sides, also after a hidden closing tag (`C6-later-pair-after-hidden`).
- a second closing tag for one opening line: the first goes, the second stays.

C7: pass, case 2 half (the case 1 half is out). Included document: `Top. Some text. NoteAlerted. </context> Bottom.` -> `Top. Some text. NoteAlerted. Bottom.`; same for blank lines, list item, nested, quote with blank lines. Unpaired, in-sentence and later pair are unchanged when included. An included card stays unresolved (out of scope) and its closing tag is gone.

C8: pass. CI `static-unit` job 162625008890: `check: unit passed (354.8 s)`. `git diff fe8faaf1a HEAD -- test | grep '^-'` gives only the two import lines of `contextTagDepth.test.ts`, replaced by wider imports: no assertion changed.

C9: pass for the second example (the first is out). `verifier/evidence/case2-before.png` and `case2-after.png`, retaken at fe8faaf1a and 1c6a6a00; see `verifier/evidence/before-after.md`.

C10: pass. CI `static` job 162625008502: `check: requirements-lint passed (213.9 s)`. That recipe runs `update-coverage --check` and `requirements_log.py --check`, which fail when `requirements-update` would change a file. `requirements-update` itself was not run here.

C11: pass. CI green at 1c6a6a00: `static`, `static-unit`, `static-windows`, `static-windows-unit`, `security`, visual 1 to 4, equality 1 to 4, `viewer-graph`, `embed`, `checks` success; real VS Code jobs skipped (not run on a pull request).

## Claims of the PR body

- Summary and table of Deliverables: pass (C5 example).
- "The same holds with blank lines, quote, list item, nested tags, card, included document. No panel": pass (C5, C7).
- Any other unpaired closing tag stays visible, a later pair still makes its panel: pass (C6).
- Paired in one reading, many unclosed tags no longer slow the preview: pass. 20,000 unclosed tags: head 313 ms, base 10281 ms (processor time). Five other hostile shapes: head 16 to 671 ms, none slower than base beyond one tick (`fuzz.txt`).
- Tests and the new requirement scenario S10: pass (diff; 5 of 5 new tests pass at the head, 4 of 5 fail on the base; the depth test passes on both, it pins the limit the base already has).
- Impacts, "No other text changes and no panel is added": pass. 6,000 random documents for each of the seeds 736, 908 and 12345: the head page is the base page minus literal closing tag paragraphs; the only other differences (2, 2 and 1) are a `(label)=` anchor moving off a removed tag, the stated known gap.
- Known gap, card, grid, tab set without blank lines: pass. Without a paragraph above, the page is the same on both sides; with the card, `After.` is in a code block on both.
- Known gap, opening tag after a list item or a quote: pass (`gap-list-lazy`, `gap-quote-lazy`: literal tag on both).
- Known gap, line holds something else, or `_` in the name: pass (`gap-line-holds-more`, `gap-underscore`).
- Known gap, comments: pass (`fuzz.txt`, three documents, comment made by the base on the closing tag). At the head: no page element starts at the tag's line; `threads=1 reason=none`; the two markers enclose nothing; `planDelete` gives the source back.
- Known gap, `(label)=` above a removed tag names the next block: pass (`probe.txt` label: the anchor moves from the `</context>` paragraph to `After words.`).

## Images

Each opened once. The six in `verifier/evidence/` show what `before-after.md` says; no user name or home folder.
The two PR images (downloaded to `scratch/pr-images/`) show the text the table claims, no user name or home folder. They are byte-identical to `evidence/case2-before.png` and `case2-after.png` of 06:51, captured on an earlier base and attempt, although the body names fe8faaf and 1c6a6a0. Their content matches the retakes; the canvas size differs (760 px wide, the retakes 640 px).

## For the closing (the description is not judged here)

- Attach the retakes, or say the images come from the earlier capture: a description pass wants images captured at the SHAs they name.
- Unchecked boxes with a proof above: new tests fail on the previous code (the depth test excepted), requirements, changelog, CI green.
