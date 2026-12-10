# CR-599: where the release stands

Done: branch rebased on `origin/evals/real-foreman-run11` (8e91a84e), notes filled, `just release
minor` passed. The release commit `075648108c1e593a91d9b3f0e36c0d493fcad852` is local only. The
local long gate `scenario` passed at it (Windows, log `work/gates/20261210-004303.log`). The three
pictures were read, the HTML sources pass `--scan`.

Left, after the user's approval (`release go` refused the push without it):

1. `release go`, then `push CR-599 --lease <n>`.
2. Open the version PR on `main`, ready: description, `---`, release-notes.md, `---`, tweet.md
   (as a draft the user posts), images linked at the head commit (`help release-notes`).
3. `ship`, read the CI jobs at the head (`just scenario (ubuntu-latest)` and `check`).
4. `handback ready <pr link>: waits for the merge`. A moved head means the gate runs again.
