# CR-736 description pass, short (D1 and two wordings, reposted body of PR #908)

Result: VERIFIED
Head: 1c6a6a00f8bbd83d6593676adc912849bf3d4ee0
Base: fe8faaf1a58dd2899e2b72b80afc0b94a6252eab
Failed: open: none
Wording: 0

## Judged, at 1c6a6a00

D1: pass. `gh api repos/gsemet/markdown-okf-schema-studio/pulls/908` (html media type): under "Impacts", the sentence "A closing context tag written under a paragraph no longer shows. ...", then "The preview in headless Chromium, light theme:" and the Before (fe8faaf) / After (1c6a6a0) table with both images. Deliverables no longer holds the table.

W1: pass. Test plan reads "`just requirements-update` run before the rebase; `just requirements-lint` at 1c6a6a0 finds nothing for it to change". `gh pr checks 908`: `static` pass (run 52560168334), whose steps include `requirements-lint` (justfile 278-286, `update-coverage --check` and `requirements_log.py --check`).

W2: pass. Test plan reads "(jobs that run only on `main` or on request are skipped)". `gh pr checks 908`: every job that ran passes; integration, acceptance, perf, stress, gallery, toc-loop, pages, release, release-check and tag-release show `skipping`.

Change: `git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md` holds only the moved table (its image links now user-attachments) and the two wordings.

Posted text: `diff` of `gh pr view 908 --json body` and `work/pr-body.md` (line ends ignored): one trailing blank line only. `work/pr-body.md` equals `work/scratch/pr-body.checked-2.md`.

Render: the html above has every section, the code block, both tables, both images and six checked boxes. No `STALE` mark.

Images: `curl -sL` of both user-attachment links piped to `sha256sum`: b0dd45ee and 9817aec8, equal to `verifier/evidence/case2-before.png` and `case2-after.png`. Unchanged since the last pass, so its look is carried from 1c6a6a0 (same images, same head): text, note and literal closing tag before; text and note after; no user name, no home folder.

Head: `git rev-parse HEAD`, `git ls-remote origin refs/pull/908/head` give 1c6a6a00; `refs/heads/main` is fe8faaf1a. `gh run view 52560168334`: headSha 1c6a6a00, conclusion success.

Carried from 1c6a6a0 (text and head unchanged since the last pass): the other claims against the diff, the Changelog, Local gates and Review boxes, gaps and decisions.
