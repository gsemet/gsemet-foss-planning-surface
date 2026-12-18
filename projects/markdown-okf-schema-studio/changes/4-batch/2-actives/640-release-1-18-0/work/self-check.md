# Self-check CR-640, notes of 1.18.0 (round 2)

Folder: `docs/releases-notes/2026-12-18-v1.18.0/` in the CR-640 worktree.

1. Subtitle names the kind first: yes. "A feature release: a Markdown specification, movable comment edges, less work per edit." (14 words).
2. Title carries the full version: yes. `<h1 align="center">Markdown OKF-Schema Studio 1.18.0</h1>`.
3. Every highlight and line keeps the feature tone (the one fix highlight starts "Fixed:"): yes.
4. Every fix starts "Fixed:" and says what works now: yes. Five lines under "All fixes" and the highlight "Fixed: a comment on a whole code block shows on the block".
5. Every restore owns the earlier release: yes, not applicable (no restore).
6. Removals, behaviour changes, known issues on a labelled line in the visible part: yes. Three `Changed:` lines (`www.example.com` now opens as `http://www.example.com`; a written `<style>` or `<script>` now shows as text; `git@github.com` in `git@github.com:org/repo.git` is now an e-mail link). One `Known issue:` line: installing the canvas from the Copilot marketplace needs a catalog follow-up that is not done, and its first publication has not happened. No removal.
7. One sentence per smaller change and folded line, budgets kept: yes. Visible part 246 words (budget 250), subtitle 14 (16), every bullet and folded line at most 20 words (checked by script), each highlight text under 40 words with its heading.
8. Consequence for the user, no banned construction: yes. No "Before:"/"Now:", no praise word, no closing line, no sentence about a missing picture, no ticket/CR/PR/requirement number.
9. Pictures: yes. `cfm-specification.png` 920x430, `comment-edge-grips.png` 1000x495, `comment-on-whole-code-block.png` 1172x185 (before | after, same region, same scale), alt texts say what each shows. `hero-cfm.png` 1200x600 is post 1's image. None shows a user name or a home folder (each opened and looked at; the only name is the fixture author "Marie Dubois" in a test document, and "Bob", "Ada").
10. The version matches the kind: yes. 1.18.0 is minor, new behaviour, no break (no `BREAKING`, no `!:` subject per the investigation, section 7).

## Figures of the notes

Every figure comes from a PR body (`gh pr view <n> --json body`), read again on 2026-12-18.

| Figure in the notes | Source | Verbatim text of the PR body |
| --- | --- | --- |
| creating a comment takes 191 ms instead of 310.3 ms, in the CI performance job | PR 709 | "Performance gate, heavy run at `d1e5b13`: the `perf` job is within its maximums. `comment-create` median 191 ms (the base, run 49086722846: 310.3 ms)" |
| restyles 36 elements instead of 58 | PR 709 | "elements restyled at comment creation 36 (median of 44, 36, 36; base 58)" |
| a keystroke parses the page 0 times instead of once (in tests) | PR 735 | table row "\| Page parses per keystroke \| 1 \| 0 \|" under "\| Counter \| Before \| After \|", with "(red outputs on the previous code are in the evidence folder; no measured campaign)" |
| the page walks 113 nodes, not 1,698 (250 blocks) or 4,473 (1,000 blocks) | PR 739 | table "\| Counter \| Before, 250 / 1,000 blocks \| After, 250 / 1,000 blocks \|", row "\| Nodes the page walks under the content \| 1,698 / 4,473 \| 113 / 113 \|"; "The \"before\" column is the same test run on the base." |

The notes say "In the CI performance job" for the first two and "In its tests" / "In a Chromium test" for the counters, and the Details fold says the figures are not from a large-document campaign. No figure of PR 706 is used. No figure is estimated or computed.

## Changelog lines placed (16 lines of 1.18.0), once each

canvas (two lines, the source-built canvas and the published-with-canvas-built line): bullet "Canvas in GitHub Copilot App", the `Known issue:` line, three Details lines (features, refresh, reinstall or `copilot plugin update`). Whole-code-block thread: highlight. Comment grips: highlight + one Details line. GFM gaps: three `Changed:` lines, bullet "Closer to GitHub Markdown", four Details lines. Palette: bullet + one Details line (alert icons). CFM docs: highlight. CR-633: All fixes line + Details lines + the 113-node figure. CR-632: perf highlight (0 parses) + All fixes (stale line number) + Details line. Radio aria: All fixes + Details. CR-619 handles: Details. Comment actions in place: Details. CR-613 large documents: perf highlight (191 ms) + Details lines. CR-616 review watcher: All fixes + contributors. Embed validation: contributors (two lines). CR-618 undo: All fixes. CR-614 section render: Details.
