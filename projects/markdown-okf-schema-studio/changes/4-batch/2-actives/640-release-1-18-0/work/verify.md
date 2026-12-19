# Verify CR-640 (pass 1)
Result: NOT VERIFIED
Head: 0e2dd35fe8ed524b16f7d9484c430496a599eca6
Failed: sub count: notes say "84 changes since 1.17.0", spec 5.2 command at the version commit gives 85.
open: sub count only; everything else below verified at 0e2dd35.

## Claims (judged at 0e2dd35)
- FAIL sub count. `git rev-list --no-merges --grep='^chore: version' --invert-grep --count v1.17.0..HEAD^` -> `85`; release-notes.md line 5 says `84 changes`. (84 is the count at da431c1, before docs commit 4c287420.) `release-notes-check` does not catch it.
- Version 1.18.0: grep shows package.json, plugin.json, .claude-plugin/plugin.json, .codex-plugin/plugin.json, marketplace.json (plugin entry), package-lock.json (2 places) all 1.18.0. pass.
- CHANGELOG: `## Unreleased` empty, `## 1.18.0 - 2026-12-18` over the lines. pass.
- Commit `git log -1 --format=%B`: `chore: version 1.18.0`, `grep -ci signed` -> 0. pass.
- PR diff: `git log da431c1..HEAD` = 0e2dd35 version + 4c287420 `docs: add the changelog lines the release is missing` (changelog only, part of release); no file under test/visual or docs/demo-video/clips; no .mp4 in folder. pass. `git merge-base --is-ancestor origin/main da431c1` ok.
- `just release-notes-check` -> `release-notes: docs/releases-notes/2026-12-18-v1.18.0/release-notes.md ok`. pass.
- Performance highlight: 867->114, 1605->369, 890->90, 5102->305, 420->487, load 12-37, 3 launches, 2-3 reloads, commit 77a1f1ea all found in docs/performance/2026-12-19-performance-analysis.md. 191/310.3 and 36/58 found in PR 709 body; 0/1 parses PR 735; 113 vs 1698/4473 PR 739. pass.
- Tweet: 3 posts, hero-cfm.png (existing CFM card style capture), thread present. pass.
- Images (opened once each): hero-cfm.png, cfm-specification.png, comment-edge-grips.png, comment-on-whole-code-block.png: no username or home folder (only fixture names Marie Dubois, Ada, Bob). pass.
- PR 752: draft, headRefOid 0e2dd35, base cr-646 branch. pass.
- Heavy run 50446100597: per brief green at 0e2dd35, not re-run.
- Not judged: PR description (not given). pr-body.md names 19f3293 in places (Driver corrects at closing).
- Minor wording (not a verdict item): heading "The Markdown Studio renders has a specification" is ungrammatical ("that Studio renders has").

# Pass 2 at 568e63a55c248e332be900c6f7d65cbef2dfde60

Head: 568e63a55c248e332be900c6f7d65cbef2dfde60
Result: VERIFIED; open: none (the two pass-1 findings fixed, rest carried from 0e2dd35).

- Count: `git rev-list --no-merges --grep='^chore: version' --invert-grep --count v1.17.0..HEAD^` = 85; release-notes line 5 `<sub>85 changes since 1.17.0` (judged 568e63a).
- Heading: "## 📐 The Markdown that Studio renders has a specification" (568e63a).
- Delta `git diff 0e2dd35 568e63a5 --stat`: one file, 2 lines (these two), nothing else.
- `just release-notes-check`: "release-notes: ... ok" (568e63a).
- Version 1.18.0 in package.json and package-lock.json (3 places); CHANGELOG has `## 1.18.0 - 2026-12-18`; commit message "chore: version 1.18.0", signature N (unsigned); PR 752 isDraft true, headRefOid 568e63a5.
- Heavy CI 50449095297 green after one re-run, cited from brief notes (work/ci-50449095297.log).
- Other claims: carried from 0e2dd35: unchanged by the delta.
