# CR-708 verification: VERIFIED

Head: 25d84be925288df10ceeee1fc4cfae79ef09de83

open: none failed

UNVERIFIED: C15, C30, C40, C41, C44, C45, C48 (quiz criteria, never graded); C17, C18, C19, C27 (after the merge, D23).

Not read as passed at this head: the PR's CI (C16, C21 carried) and the local long gate; both were running, the Driver reads them.

One defect outside the claims: the surface watch's "board did not start" line prints a literal `{cli}` (see below).

## How it was judged

Second pass, delta only. Head 25d84be, base 479e526 (origin/main); first pass head 13d32ca, base f4767f4.
`<WT>` the CR's worktree, `<V>` `work/verifier`, `<S>` `work/scratch`.

- `git range-diff f4767f4..13d32ca 479e526..25d84be`: the four earlier commits are identical (`=`), one added: `25d84be9 fix(cli): link an item with an issue and no pull request to its issue`.
- `git diff --stat 13d32ca 25d84be -- hooks types docs/multi-project.svg "docs/*.png" docs/multi-project-texts.md skills/chantier/references skills/chantier/roles.yaml agents com.github.copilot`: one file, `docs/chantier-web/batch-phone.png`, which comes from the new base. The CR's cards, hooks and images are the same blobs.
- Real flow: `uv run --no-sync --project <WT> python -B <V>/c42_probe.py <S>/c42`, a made-up surface (projects harbor and orchard, fictional data), the head's CLI and Board on 127.0.0.1, then the base's Board on the same records. Output: `<V>/probes-25d84be.txt`. `<V>/c42_merge_probe.py` adds the merge line: `<V>/probes-25d84be-merge.txt`.
- The probe's one `FAIL` line (`watch, CR-2`) is a fixture fact, not a fault: CR-2 did not read ready to merge in that batch (base and head alike list no merge entry), so the watch had nothing to tell. The merge line is judged by the second probe.
- Forge at 25d84be, last read: `just eval-dry-run (ubuntu-latest)` pass, the five other checks pending. The new tests in `test_surface_marks.py`, the suite, the fast gate and `just mod` were not run here.

## Claims

C42 VERIFIED at 25d84be. `surface read`, with no Board: `CR-12 "Name the piers" [queued]: https://github.com/acme/orchard/issues/12` (the failed case of the first pass), and the issue's link too for a blocked CR (CR-1), a question whose `issue:` line is a Jira address in the specification (CR-5), an approval (CR-6), a release's own amount (CR-7), a working CR (CR-11), an ask on a queued CR (CR-3) and an inbox item. The PR wins over the issue (CR-2; CR-10 with its PR in draft, row and ask). An `issue:` line that is no web address (a local path, CR-8; `#13`, CR-13) and a CR with none (CR-9) fall to the folder with no Board and to the batch page with one. The watch prints the same links for what it tells, the merge line the PR (`CR-14 "Add a logout page" is ready to merge (1 of 1 in the merge order): https://example.com/orchard/pull/14`). No line holds a key. Titles are in `surface read`; the seat line per project is unchanged by the fix (carried from 13d32ca).

C26 VERIFIED at 25d84be. With harbor's batch ended and over budget and asks open, the base's Board (479e526) and the head's give the same `needs_you`, entry by entry and in order, 7 entries, once the new field `forge_page` is set aside; the base has neither `forge_page` nor `surface_events`, and `surface_events` is the only field the head adds to a project's line. The fix changes no file of the web client. `forge_page` is a new field of each entry, documented in `docs/server-api.md`; with the read key every `forge_page` is a web address (7), no event holds a text and the local path of CR-8's `issue:` line is nowhere in `board.get`.

C10 VERIFIED at 25d84be. One `watch --surface` run told, each with project, CR or batch and link: blocked, question, approval, end of a batch, batch budget, release amount and ask (first probe), merge (second probe).

C11 VERIFIED at 25d84be. In the same run nothing was told of the working CR-11, the queued CR-12 or harbor's merged CR-4 as such. The rest (progress, heartbeat, planning sync line, empty paused batch, told once) carried from 13d32ca: the fix touches no key, no subscription and no "told" code.

C12 VERIFIED, carried from 13d32ca: the fix adds reads only (the `issue:` line), no write.

C25 VERIFIED, carried from 13d32ca: the fix changes which link is chosen, not how a Board starts or is taken over; the Board-page link was seen again at 25d84be.

C28 VERIFIED, carried from 13d32ca: no event key and no "told" code changed.

C29 VERIFIED, carried from 13d32ca: end and wake code untouched.

C35 VERIFIED, carried from 13d32ca: the ask marks and their texts are untouched; asks were told with their text at 25d84be.

C36 VERIFIED, carried from 13d32ca: the wake figures do not depend on the link.

C13 VERIFIED, carried from 13d32ca: brief and role data untouched.

C37 VERIFIED, carried from 13d32ca: brief untouched.

C38 VERIFIED, carried from 13d32ca: seat and brief untouched.

C14 VERIFIED, carried from 13d32ca: role data untouched.

C15 UNVERIFIED: quiz criterion, never graded.

C44 UNVERIFIED: quiz criterion, never graded.

C30 UNVERIFIED: quiz criterion, never graded.

C40 UNVERIFIED: quiz criterion, never graded.

C41 UNVERIFIED: quiz criterion, never graded.

C45 UNVERIFIED: quiz criterion, never graded.

C48 UNVERIFIED: quiz criterion, never graded.

C16 VERIFIED, carried from 13d32ca: local long gate and `just scenario (ubuntu-latest)` passed there. At 25d84be both are running and are the Driver's to read.

C31 VERIFIED, carried from 13d32ca: role data, skills and installers untouched.

C39 VERIFIED, carried from 13d32ca: host rows untouched.

C43 VERIFIED, carried from 13d32ca: the release note is unchanged by the fix (the PR's description is not judged in this pass).

C20 VERIFIED, carried from 13d32ca: same image blobs, not reopened.

C8 VERIFIED, carried from 13d32ca: `hooks/` is the same at both heads, and the new base changes nothing there.

C21 VERIFIED, carried from 13d32ca: the six checks passed there. At 25d84be they are running (one pass so far) and are the Driver's to read.

C22 VERIFIED, carried from 13d32ca: no card changed.

C17 UNVERIFIED: after the merge (D23), holds back neither PR nor merge.

C18 UNVERIFIED: after the merge (D23).

C19 UNVERIFIED: after the merge (D23).

C27 UNVERIFIED: after the merge (D23).

C46 VERIFIED, carried from 13d32ca: cards and topics untouched.

C47 VERIFIED, carried from 13d32ca: cards and topics untouched.

## Outside the claims

Both are in the CR's first commit (present at 13d32ca, missed by the first pass); neither is a claim of the specification.

- When the Board that `watch --surface --start-board` starts does not answer within 20 s, the line ends `answer from the recorded files ({cli} surface read)`: `{cli}` is never filled. Seen at 25d84be (exit 1; the trigger was an invalid `board.host` in my scratch `chantier.yaml`). `forge/watch_surface.py:103` returns `SURFACE_NOT_STARTED` as is, and `forge/watch_confirm.py:52` raises it unformatted; the seat's watcher formats its own (`forge/watch_seat.py:64`).
- A watch line about an ask on a queued CR, or on a ready CR with its PR in draft, names the CR with no title (`batch-04 has a new ask for you on CR-3 (A-3): ...`): `forge/surface_told.py` takes titles from the `to_review`, `working` and `blocked` rows. `surface read` lists both CRs with their titles.

## Cleanup

The three scratch Boards of this pass (PIDs 40936, 42524, 23380) were stopped by their stop call and no longer answer; the one background task ended by itself (the Board refused the scratch configuration). Both scratch surfaces were removed.
