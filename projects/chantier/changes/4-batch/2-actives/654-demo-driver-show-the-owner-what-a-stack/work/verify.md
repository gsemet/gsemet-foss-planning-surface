# CR-654 verification

Head: 700643966295d3f6c708fd9bbe17b7430185aee9
PR: https://github.com/gsemet/chantier/pull/689 (base: the CR-652 branch, draft)
Verdict: NOT VERIFIED (one claim fails: Evidence 9, the recipe's step 4)

All claims below were judged at the head above (7006439), in the CR's own worktree, with the head's code
(`uv run --no-sync --project <worktree> chantier ...`) in scratch projects of my own under `work/scratch`
(removed at my end). Home paths are written `<home>`. No board key is written here.

## Claims

### Evidence 1 (CI) - not run by me, read from the forge
CI at this head: check ubuntu and windows, eval-dry-run ubuntu and windows, scenario ubuntu green; macOS
pending. The Driver's note: `before first push at 3f45837: just check-changed: pass (conflict-resolver, 4844 passed)`.
I ran no test suite, fast gate, lint, types or `gate`. The Windows long gate `scenario` is the Driver's, running
in the background: UNVERIFIED by me.

### Evidence 2 - the Demo driver's brief: PASS (7006439)
- `brief demo-driver --kind stack --crs CR-101,CR-102 --commit HEAD --record-cr CR-102 --batch batch-01`:
  first line `chantier demo-driver for the Chief of Staff, in the project <root>.`, `agent: chantier:demo-driver`,
  model sonnet, `effort: medium` (same as `cr-driver` in `models`/`playbook`). The brief file holds the card
  ("# Demo Driver"), the floor, the facts (kind, CRs, full SHA commit, record CR, CR folder, output folder
  `.../work/demo`, planning folder, batch) and the host rows.
- No batch, archived record CR: same first line, kind `asked`, output folder under `5-archives/<cr>/work/demo`.
- t3code: `agent: demo-driver`, model `claude-sonnet-5-5` with its next entries, effort medium (= cr-driver).
  copilot: `agent: chantier-demo-driver`, model `claude-sonnet-5.5` (= cr-driver, no effort).
- Refusals, exit 2, one line each: missing `--commit` ("brief: demo-driver needs --commit: --commit not given"),
  no fact at all, `CR-991` and `CR-55` ("... is not found: no CR folder of that number in the planning folder"),
  a bad commit ("--commit <rev> is not a commit of <root>"), and the facts for another role
  ("brief: --kind is for demo-driver only, not verifier"; `--commit`/`--crs` for spec-writer).
- Minor: the spec says the owner's language is a fact "when known"; the brief prints no language line. Not
  counted as a failure.

### Evidence 3 - tools and the stop row: PASS (7006439)
`agents/demo-driver.md` has `tools: Bash, PowerShell, Read, Write, Grep, Glob, TaskStop`; its body is identical
to `com.github.copilot/agents/chantier-demo-driver.agent.md`. The `stop-own-background-task` row is in the
demo-driver brief on claude, copilot and t3code; the three host JSONs list `demo-driver` and `chief-of-staff` in
that row's roles. UNVERIFIED: the row and `TaskStop` used by a real agent on each host (a known gap).

### Evidence 4 - `- demo:` is not a review step: PASS (7006439)
Scratch project with only ``- demo: `docs/demo.md` ``: the cr-driver brief says `Team: the plugin's agents` (no
review step). Adding `- docs-review: check the docs read well`: `Team: the plugin's agents; review step docs-review: ...`.
`rules` on a copy of the head's files lists AGENTS.md (154 lines) and the other linked files, not
`docs/demo/README.md`.

### Evidence 5 - the gone role `demo-explorer`: PASS (7006439)
- `chantier.yaml` with `demo-explorer: model: opus`: `models` and `rules` each print one
  `config warning: chantier.yaml:4: role "demo-explorer" is gone, ignored: set its models under "demo-driver"`;
  demo-driver stays on its default list. `models set demo-driver opus --host claude` writes (the old entry stays);
  `models set demo-explorer ...` -> `error: role "demo-explorer" is gone: set its models under "demo-driver"`, exit 2.
- A different unknown role (`codr`): `models` refuses ("is not one of the plugin's roles"), `models set codr`
  refused; `rules` does not refuse it (same as before the change).
- Board Configuration, on a scratch surface and a board of my own: `config.get` for the project returns
  `gone_warnings: ['config warning: projects/docs-portal/chantier.yaml:4: role "demo-explorer" is gone, ignored: set its models under "demo-driver"']`,
  `problems: []`; `config.put` demo-driver model: 200, the old entry stays; `config.put` demo-explorer: 409
  "role "demo-explorer" is gone: set its models under "demo-driver"".
- UNVERIFIED: the Configuration page's banner as rendered in a browser (I read the API and the code that reads
  `view.gone_warnings`, not the page).

### Evidence 6 - no `demo-explorer` left: PASS (7006439)
`git grep demo-explorer` outside `docs/release-notes/`, `docs/proofs/`, `evals/results/`: only
`skills/chantier/roles.yaml:23` (`gone: demo-explorer: demo-driver`) and `tests/test_demo_driver.py`. The `demo`
trigger of `references/topics.json` names the stack-ready-to-merge offer, the end of the CRs of a batch and "demo".

### Evidence 7 - the record survives the CR's moves: PASS (7006439)
Scratch CR-101, ready, with `work/demo/<date>-demo.md` and `record.md` (`demo: first visit`): after 12 batch notes
it is still `ready to merge`, the record intact, `brief` prints the output folder under `2-actives`; after
`order merged` the folder is in `3-done`, `brief` prints the `3-done` folder, a second line appended; after
`close --unpriced --yes` (scratch batch only) the files are in `5-archives/<cr>/work/demo/` with both lines, one
copy of the dated file, `1-pending`, `2-actives`, `3-done` empty, and `brief` (no batch) prints the archive folder.

### Evidence 8 - the quiz cases: PASS (7006439)
24 cases present (chief-of-staff 16, demo-driver 4 in place of the demo-explorer's, foreman 2, release-driver 1)
covering each clause of Evidence 8: the offers (complete stack, release to come, CR to come), the restack after
the yes with the merge ask suspended, the Foreman's ask again versus silent, red restack, a joined CR offered
for the new CRs only, declined at the end named (the next batch too), parallel end offer, factory summary and
close but not a wake, asked mid-batch, the Release driver starting none, owner at the machine or away, guide
waits for the click, address down, port still answering (chief and demo-driver), folder moved, link with key,
capture with the username. I read the cases; I did not run the eval (UNVERIFIED as a run).
I read the topics: `topics/demo` (new rules), the Chief of Staff's pause and close lines and the stack ask's
"restacked for the demo" line match those cases.

### Evidence 9 - the recipe "A live demo" of `docs/demo/README.md`: FAIL at step 4 (7006439)
Judged with made-up data (`d`: a copy of `docs/demo` as a git repo with a local bare origin, projects
docs-portal, mobile-app, shop-api), the board as a host background task, stopped by `TaskStop` with its id.
- Step 1 (`git worktree add --detach`): NOT run. My card forbids creating a worktree, so I used the CR's own
  worktree, already at the head. UNVERIFIED.
- Steps 2 and 3, the board started as the recipe writes it, with `--clock 2026-06-18T10:30:00Z`
  (task `bqg4gwqwg`, port 64454, listener PID 36396): the board answers, the link page is read-only and 200.
- Step 4, `chantier web` against that board:
  `error: web: the Chantier Board did not start within 20 s: run uvx ... board and read its error`.
  Cause: `board.json` records `started` from the fixed clock (2026-06-18), earlier than the process's creation
  time, so `procs.alive_since` treats the entry as not live and `web` tries a second board.
- Same sequence WITHOUT `--clock` (task `bsmh809az`, port 59137, PID 34984): `chantier web` prints
  "board already running at ...". So the documented step 4 fails as written; the fix is in the recipe (drop
  `--clock`, or have `web`/`live_board` not compare a fixed clock).
- Each board I started was stopped before the verdict and confirmed: PID gone and port refused (36396/64454,
  34984/59137, and the two Configuration boards on 59394 and 59455, PID 34288).
- The owner's state is unchanged: the live board (PID 39508, 0.0.0.0:8765) still answers 401; the clone's HEAD
  `f3b9b2b81f7e` on `main` and its status hash, the 78 worktrees and the key hashes are the same before and
  after (`work/verifier/evidence/live-before.json`, `live-after.json`; the keys are hashes truncated). Only the
  planning surface's HEAD moved, by the live planning sync (see the note at the end).
  The CR's worktree is clean at the head.

### Evidence 10 - the Driver's: not run by me
Left to the Driver (the final check list, the Windows long gate).

## Known gaps: UNVERIFIED, left as they are in the PR body
- No real demo with the owner on any host (the whole guide, the owner's clicks, a link with a key opened from a phone).
- The background server outliving the agent's turn, and `TaskStop`/`stop-own-background-task` used by a real
  agent on each host.
- Recipe step 1 (the detached worktree), the Configuration page rendered in a browser, the Windows `scenario`
  gate (the Driver's, in the background), macOS CI (pending).

## PR description (as posted, head 7006439)
The body names the three known gaps and the Configuration warning is backed above. I did not diff the claim that
the size caps of the cards and topics "were raised to the measured totals"; and `grep` finds no demo-driver or
demo-explorer in `docs/release-notes`, so "the release notes do not yet name the rename" holds.

Wording: Test plan / Local gates: "[ ] Local gates at 3f45837 ... (4844 passed)" -> "[x] Local gates at 3f45837 ... (4844 passed)" (the Driver's note proves the run)
Wording: Review: "round 2 at 0290b09, the rebase move at 3f45837" -> "approved at 3f45837, the diff then as committed at 7006439" (a round number and a chantier step name a reader of the PR cannot follow)
Wording: Summary: "The two parallel coders' work ..." -> "The change was written in two parts, ..." (names the chantier role as the doer)

## Notes
- Failed claim, with the fix to the recipe or to `web`: Evidence 9 step 4.
- The planning surface's sync committed my `work/verifier/evidence/live-before.json` at surface commit
  `aea7e461f` before I had redacted two `<home>` paths in it (`source`, `served`); the file is redacted now and I
  cannot rewrite that history. No key or token was in it.
- The scratch projects (`p`, `q`, `r`, `d`, `origin.git`) are removed; the Driver's own scratch files are kept.
