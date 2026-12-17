# Description pass: CR-648, PR 680

Head: ac7b6fe7e4b62edfdd5804c196cc1e42b25324b2
Judged: `gh pr view 680 -R gsemet/chantier` body (same as work/pr-body.md, apart from line endings) against `git diff origin/main HEAD --stat` and work/verify.md.

- Render: sections, fold (`<details>`), lists in order. The five images resolve (HTTP 200, image/png); their bytes are identical (sha256) to
  verifier/evidence before/batches-pc.png, after/batches-pc-loaded.png, after/r4-batches-180.png, r4-batches-124.png, r4-batch-closed-dashed.png,
  each opened once in the earlier passes: no username or home folder (the sidebar's `/home/demo/...` is the demo's fictional path). PASS.
- Diff: every deliverable and change matches verify.md (bands, alignment, centring and follow, Recentre, widths, dashed met arrows, narrow cards, closed batch,
  phone layout). The legend shows in the committed docs pictures. PASS.
- Facts and boxes: checked boxes have proof (verify.md claims, gate log 20261217-020858 pass at ac7b6fe, `gh pr checks`; Verified box with this VERIFIED).
  Review box: log "r3 approved at 351c21c, committed as c5688835", "r4 approved at c5688835, committed as ac7b6fe7". PASS.
- Gaps: all four UNVERIFIED items of verify.md are in Known gaps (refused column, one-project ladder over 2200 px, column place after a width change, Gantt before picture).
  The fourth old item (committed docs/chantier-web/*.png not opened) is closed now: batches-pc.png, batch-graph-pc.png and batches-phone.png opened, loaded data, no username or home folder.
- Wording: none.

Verdict: VERIFIED
