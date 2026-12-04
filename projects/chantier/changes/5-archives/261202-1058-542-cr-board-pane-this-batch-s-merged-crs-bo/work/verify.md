# Verify CR-542 (PR 520)

Head: 95d4d2b33259f6150198820e1a306637022bb87d

Base (detached worktree for the before): 55f9b45176bdfaa83d7bc95dbd5dfec4adccbab8 (CR-540's head, `git rev-parse` of the base branch).
Method: `uv run --no-sync --project <worktree> chantier --project <planning project> status --batch batch-33`, once at the base worktree and once at the head worktree, against the real batch-33, plain `status` (no `--refresh`, no write). Evidence files are in `verifier/evidence/`, redacted: the home folder is `<home>`, the LAN address `<lan-ip>`, the read-only key `<read-key>`; no private key anywhere.

PR 520 at the pushed head: draft, `headRefOid` 95d4d2b33259f6150198820e1a306637022bb87d (`gh pr view 520`). Long gate: waived (O-11, stack), none run. CI: the brief's notes cite all 5 jobs green at this head; not re-run here.

## Claim 1: `status` prints the figures line, the merged block, the server line and the watcher line; the old lines are unchanged

SHA: 95d4d2b3. Command: `status --batch batch-33` at the head and at the base; `diff` of the two (`verifier/evidence/status-diff.txt`; outputs `status-before-55f9b45.txt`, `status-after-95d4d2b.txt`).

Added by the head, in the order after `watch:` lines and before the CR rows (lines 11 to 20 of the output):

```
figures: 29 CRs: 6 merged, 14 ready, 4 working, 5 queued; started 9 h 6 min ago; spent unknown; no merged CR priced yet
merged in this batch (6 of 29):
  CR-530 ... | https://github.com/gsemet/chantier/pull/503 | - | 2026-12-01T23:16:18Z
  CR-531 ... | .../pull/502 | - | 2026-12-01T23:16:12Z
  CR-517 ... | .../pull/499 | - | 2026-12-01T23:15:52Z
  CR-516 ... | .../pull/496 | - | 2026-12-01T23:15:48Z
  CR-528 ... | .../pull/498 | - | 2026-12-01T21:48:03Z
  CR-527 ... | .../pull/497 | - | 2026-12-01T21:48:00Z
server: running, PID 15260, chantier 0.15.1, server runs another build of chantier 0.15.1 (<home>/.../src/chantier), read-only: http://<lan-ip>:8765/?k=<read-key> (it shows the board and acts on nothing; it can be shared)
watcher: another session's runs (cb74b05b-7c7d-4397-b59b-4a0745847cf1, mcplaunch5e1303f6c...)
```

- figures: counts in the order merged, ready, working, queued (none blocked or cancelled here, so none printed); `started 9 h 6 min ago`; `spent unknown` (the batch's first line says `spent unknown`, the record has no measure); `no merged CR priced yet` (no merged CR has a cost). Holds.
- merged block: heading `(6 of 29)`, newest first (23:16:18, 23:16:12, 23:15:52, 23:15:48, 21:48:03, 21:48:00), PR link, cost `-`, merge time. Holds.
- server line: PID 15260 (the same PID as the existing `forge hub:` line), version, build (`server runs another build ...`, the existing `build_note`), the read-only link only. Watcher line names the other session's watcher. Holds.
- The diff of the head output against the base output has only these other hunks: the `batch:` line's `rules:` path and the `watch: not running` line's command (both name the worktree the CLI runs from: `...CR-542-base` against `...CR-542`), the `writer:` line (`pending` at the base's run, `synced` at the head's run, a live state minutes apart) and the `forge hub:` line's last-read time. The `last closed:`, `other batches`, `foreman watch:`, `watch:` session lines, `board runs another build` line and every CR row (lines 21 to 66) are identical: the existing lines are unchanged. Holds.

## Claim 2: the output holds neither the private key nor the private link

SHA: 95d4d2b3. Command: a script read the server's record (`<git folder>/chantier/server.json`), took its `key` and `read_key`, and searched the whole output `status-after-95d4d2b.txt` (unredacted run; keys never printed):

```
key fields: {'/key': ('str', 43), '/read_key': ('str', 43)}
/key present in output: False | count 0
/read_key present in output: True | count 1
urls in output: ['http://<lan-ip>:8765/?k=<redacted>']
private key, first 10 chars in output: False; any 12-char window of it in output: False
'private' in output: False
```

The one link with `k=` in the whole output is the read-only link (one `read_key` occurrence). The private key string and any 12-character window of it are absent. The saved evidence files hold `k=<read-key>` only (`grep` for the user name and the key prefix over `verifier/evidence/`: no match). Holds.

## Claim 3: `status --since` is unchanged

SHA: 95d4d2b3. Command: `status --batch batch-33 --since 170` at the base and at the head; `diff` in `verifier/evidence/status-since-diff.txt`. Both 49 lines; the only two differing lines are the `batch:` line's `rules:` path and the `watch: not running ...` line's command, which name the worktree the CLI runs from. None of `figures:`, `merged in this batch`, `server:`, `watcher:` is in the head's `--since` output (`grep -c` = 0). Holds.

## Claim 4: the pane shows `spent unknown`, the same figures wording, and a folded batch's counters

SHA: 95d4d2b3. Command: `just mod` in the worktree (`verifier/evidence/just-mod-95d4d2b.txt`): `123 pass, 0 fail`. The new tests in `hooks/register.test.tsx` at this head, from the log:

```
(pass) a batch with {"spent_usd":null} says spent unknown in its title and its figures, as status does
(pass) a batch with {"spent_usd":1.5,"unpriced":{"m-x":3}} says spent at least $1.50 in its title and its figures, as status does
(pass) a batch with {"spent_usd":0} says spent $0.00 in its title and its figures, as status does   (line 199 of the log)
(pass) a folded (paused) batch carries its counters on its title; an open one does not
```

I read them: the figures assertion is `6 CRs: 2 merged, 1 ready, 1 working, 1 queued, 1 cancelled; started 3 h 20 min ago; spent <word>; $1.00 per merged CR`, the same words and `; ` separators as `status`'s `figures:` content; the folded test expects `2 merged of 6` in a paused batch's title and not in a running one's. The pane's spent text for a null spend is `unknown` in the title and in the figures. Holds as tests. The folded title `15 merged of 18` form is the test's `N merged of M`. I did not render the pane against batch-33's index.

The Python side: `pytest tests/test_status_index_services.py` at the head, 12 passed: the figures with null, `at least $1.50` and `$0.00` spend, the merged order and `-` cost, `none yet`, the public link with the private key absent from the whole output, the no-read-key text, `server: not running`, the three watcher states. Holds.

The real-session screenshot of the pane: UNVERIFIED. I cannot take one; the PR's Known gaps names it ("UNVERIFIED: no screenshot of the pane from a real session at this head"), as `AGENTS.md` asks until it is there. This alone does not change the verdict.

## Claim 5: the pane's index and `status` read one function

SHA: 95d4d2b3. Code: `status/views.py` `batch_figures` returns `crs_total`, `merged`, `created`, `counts`; `dashboard_view` (the index) spreads it, and `status/figures.py` `status_block` calls it. The test `test_status_figures_equal_the_index_s` passes (above). On the real batch: the live `changes/STATUS.json` entry for batch-33 (`counts` {merged 6, ready 14, queued 5, working 4}, `created` 2026-12-01T18:41:33Z, `crs_total` 29, `merged` CR-530, 531, 517, 516, 528, 527) fed to `figures_text` / `merged_lines` gives, in the same minute as a second `status` run:

```
status figures : figures: 29 CRs: 6 merged, 14 ready, 4 working, 5 queued; started 9 h 7 min ago; spent unknown; no merged CR priced yet
from index     : figures: 29 CRs: 6 merged, 14 ready, 4 working, 5 queued; started 9 h 7 min ago; spent unknown; no merged CR priced yet
equal: True
merged block equal: True
```

(A first run a minute earlier differed only in `started 9 h 6 min` against `9 h 7 min`, the clock.) Holds.

## Not checked

- The pane drawn from a real Claude Code session (screenshot): UNVERIFIED, named in the PR's Known gaps.
- The long gate: waived (O-11), none run. `just check` and `just eval-dry-run` at this head: cited from the brief's notes and CI, not re-run here.

VERIFIED
