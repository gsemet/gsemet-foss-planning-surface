# Verify CR-635 at b1b1b899: NOT VERIFIED (1 failed claim, 1 unverified)
Head: b1b1b8998de14523b1956dc36b2af4330e7906d0
Result: every behaviour of the specification is proved in the rendered page and the editor; one SwRS sentence is not true as worded.
Failed: GFM-013 S7 time limit: the SwRS row says "rendering completes in under 1 s" for 100 000 characters of a, @ or a@; rendering takes 0.5 to 2.7 s here, and the test times only the scanner.
UNVERIFIED: evidence 12, "CI green on a head that contains origin/main": origin/main is now aefe9a05 (docs only), the head is based on ed97ce35.
Wording: 4, in this file (section "Wording").
open: the two items above. Everything else proved below, with images in `verifier/evidence/`.
Images (PNG, page only, no username or home folder, each opened once): see "Screenshots" for the caption of each.
CI at b1b1b89 (`gh pr checks 736`): all checks pass; heavy dispatch 50146179886 at b1b1b89: integration (1)(2)(3), acceptance, stress (1)(2), perf, visual 1-4, static, static-windows, security, embed, viewer-graph, report success; only gallery still running when read.
Long gate: none in chantier.yaml (facts line), not run.

## Claims

### C1 Addresses become links (spec section 1) - judged at b1b1b899
Command: `node --import ./scripts/register-myst-patches.mjs verifier/probe/render.mjs <worktree> verifier/probe/out`, then `check.py` (final sanitized page in Chromium), output `verifier/probe/check-output.txt`.
Output: links (text -> target): `ana@example.com -> mailto:ana@example.com`; `mailto:bob@example.com -> mailto:bob@example.com`; `xmpp:carol@example.com/room -> xmpp:carol@example.com/room`; `www.example.org/guide -> http://www.example.org/guide`; `https://user@example.com/path` stays one link; `[ana@example.com](https://example.org)` keeps its own target. `lodash@4.17.21`, `name@host-`, `a@b_` are plain text; the code span `ana@example.com in code` is not linked. PASS.
Also the real visual scenario `gfm/v16-closed-gaps-light-900` (command `uv run --no-sync --group docs python test/visual/capture.py --scenario gfm/v16-closed-gaps-light-900 ...`, output `passed:`): four links `mailto:ada@example.com mailto:ada@example.com xmpp:ada@example.com http://www.example.com`, lodash plain.
Click path: `src/host-vscode/vscodeHost.ts:318` `EXTERNAL_URI_SCHEMES = new Set(["http","https","mailto","xmpp"])`, line 349 refuses any other scheme; `xmpp` also in `previewNavigation.ts`, `navigation.ts`, `resource-policy.ts`, `linkNavigation.ts`, `cellInlineMarkdown.ts` (`grep -rn xmpp src`). Reading only; a real application click was not run (the spec says no test opens one).

### C2 Strikethrough (section 2) - b1b1b899
Command: `node --import ... verifier/probe/tildes.mjs <worktree>`, output `verifier/probe/tildes-output.txt`.
Output: `~x~ and ~~y~~` -> two `<del>`; `a ~~~z~~~ b` -> plain text; `~x~~ here` -> plain; `~~x~ here` -> plain; with `{sub}` elsewhere (the other parser path) the same sentences give the same result; `~~~\ncode\n~~~` is still a code fence; `H{sub}`2`O` still gives `<sub>`. PASS. (A mixed sentence `~x~~ and ~~y~` strikes `x~~ and ~~y` on both paths: the one-tilde run at each end pairs, as GFM does.)

### C3 Nine disallowed tags shown as text, never run (section 3) - b1b1b899
Commands: `check.py` (final sanitized page in Chromium, `verifier/probe/check-output.txt`) and `tags.mjs` (`verifier/probe/tags-output.txt`).
Output: in the final page no `title`, `textarea`, `style`, `xmp`, `iframe`, `noembed`, `noframes`, `script` or `plaintext` element exists in the content, no `object`/`embed`, no `on*` attribute (`onerror` of the `<img>` removed); the text of all nine tags, and `<ScRiPt>Z</ScRiPt>` in mixed case, is present as text. For each of the nine, alone, uppercase with attributes, in a raw table cell and in `<details>`: no live element (`live elements: []` on all 36 lines); nested tags: no live element; 100 000 characters of unclosed `<script ` render in 606 ms. A raw table cell gives `<td>&#x3C;SCRIPT a=b>hi&#x3C;/SCRIPT></td>`. An HTML comment holding a tag stays a hidden comment (`c-output.txt`); an `<svg>` `<title>` is unchanged (spec question 4). PASS. Not run by me: included file, HTML export, incremental update (covered by the unit tests CI ran; reading only).

### C4 Palette and `/` menu (section 4) - b1b1b899
Command: `uv run --no-sync --group docs python -I verifier/probe/slash.py <worktree> verifier/probe`, output `verifier/probe/slash-output.txt`, in the rendered page in edit mode.
Output: palette order `... bold, italic, strikethrough, inlineCode, color ... codeFence, bulletList, numberedList, quote ...`; inline code title `Inline code (Ctrl+E)`; `/h6` lists exactly `heading:6` "Heading 6"; `/inline` lists `inlineCode` "Inline code ... Ctrl+E"; `/code` lists `codeFence` first, then `inlineCode`. The Heading list ends with Heading 6 (image palette-buttons-h6). Inline code icon differs from the two code block icons (image palette-icon-crop). Alert icons: Note (circle i), Tip (bulb), Important (star), Warning (triangle), Caution (circle !) in image slash-alert-icons; the generic "Alert" entry uses the same icon as Caution (pre-existing entry, not in the spec). PASS.
Ctrl+E in a real window: `scenarioShortcuts` (`test/integration/realInput/textEditing.ts:452`, asserts the backticks, one undo, Quick Open and find closed) is in the heavy run 50146179886 at b1b1b899: integration (2) success, its artifact `e2e-integration-2-attempt-1` holds the captured `palette-slash/r03-shortcuts-bold-todo` of that run (`work/scratch/heavy/int2/...`). The PR body still says UNVERIFIED for it: the Driver can now cite this.

### C5 Round 4 item 3, GFM-013 "under 1 s" vs the 1000 ms test - FAILED at b1b1b899
Command: `node --import ... verifier/probe/timing.mjs <worktree>`, output `verifier/probe/timing-output.txt` (main build: `timing-main-output.txt`, an old build of the clone, only an order of magnitude).
Output: `test/core/render/bareAddresses.test.ts:83` asserts `< 1000` ms and the number matches the SwRS. But the test times `bareAddresses(text)`, the scanner (1 to 3 ms), while `requirements/tiers/swrs/gfm/SwRS-MDOKFSTUDIO-GFM-013.md` S7 (line 111) and its Criteria (line 135) say "rendering completes in under 1 s" for "100 000 characters of a, of @ or of a@". Measured rendering at HEAD: a 474 ms, @ 2698 ms, a@ 1858 ms, xmpp:a@ 2045 ms, a@b. 1009 ms (long URL 4 ms). The slow part is the third-party citation rule, as the PR body says (the old build shows the same order, 1.8 to 3.7 s). So the SwRS states something that is false here and the evidence does not test it.
Fix (one of): reword S7 row and the Criteria line to "the address scan completes in under 1 s" and keep the test; or time the render too and make it pass. Do not loosen the number silently.
Also stale wording in the same Criteria line (not judged): "none in ... e-mail addresses" no longer holds, e-mail addresses are now linked.

### C6 Screenshots (evidence 11) - b1b1b899
Each image opened once, no username, no home folder, no window title or path (page content only): PASS for all seven.

### C7 Evidence 12, head contains origin/main - UNVERIFIED
`git -C <worktree> merge-base HEAD origin/main` = ed97ce35; `git log HEAD..origin/main` = `aefe9a05 docs: write the rules of a test pruning campaign`. The head lacks it. CI is green at b1b1b89 only. Rebase (force-with-lease on the CR branch) and wait for CI.

## Screenshots (for the PR; caption each)
In `work/verifier/evidence/`:
- `gfm-rendering.png`: "Addresses, tildes and disallowed tags in the Studio page: e-mail, mailto:, xmpp: and www. are links, lodash@4.17.21 is plain text, ~x~ and ~~y~~ are struck, ~~~z~~~ is not, and the script and style tags are shown as text." (real scenario page, GFM gaps fixture)
- `gfm-probe-rendering.png`: "The same rules on the final sanitized page, more cases: www. opens as http://, an @ inside an https address stays one link, the nine disallowed tags and a mixed-case one shown as text, other refused HTML still removed, code and link text not relinked."
- `palette-buttons-h6.png`: "Edit palette with Inline code after Strikethrough, the Bulleted list and Numbered list buttons after Code block, and Heading 6 at the end of the Heading list."
- `palette-icon-crop.png`: "Close-up of the Inline code icon, distinct from the code block icon."
- `slash-h6.png`: "The / menu filtered on /h6: Heading 6."
- `slash-inline-code.png`: "The / menu filtered on /inline: Inline code with its Ctrl+E shortcut."
- `slash-alert-icons.png`: "The / menu filtered on /alert: one icon per GitHub alert type (Note, Tip, Important, Warning, Caution)."

## Wording (PR body as posted in work/pr-body.md; not a full judgment)
Wording: Summary: "No screenshot yet: see Known gaps." -> "" (remove once the images above are attached)
Wording: Known gaps: "- **UNVERIFIED:** the Ctrl+E real-window test (Quick Open and find stay closed, one undo) was written but not run locally; it runs in the heavy CI dispatch." -> "" (heavy run 50146179886 passed integration (2) at b1b1b89)
Wording: Known gaps: "- No screenshots are attached yet." -> ""
Wording: Autonomous decisions: "The address scan test asserts the 1 s that SwRS GFM-013 states" -> "The address scan test asserts 1 s; SwRS GFM-013 states it for rendering, which takes up to 2.7 s on very long runs of @ (MyST's citation rule): say which one the requirement means" (after the fix of C5)
Test-plan boxes "Evidence", "Verified", "CI green" stay unchecked until their proof exists.

## Notes
- Probe files kept in `verifier/probe/` (scripts and outputs, no personal path). Heavy-run artifacts in `work/scratch/heavy/` (not published).
- No background task, server or probe app was started by me; nothing left running.
- Nothing in the worktree was edited (`git status` clean; `out/` is ignored).
