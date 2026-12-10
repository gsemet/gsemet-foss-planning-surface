# CR-600 verification

Head: 40dbe1b051777cce666bcdbf62626df024e060b8

Verdict: VERIFIED. Claims 1 to 6 (code and cards against the specification) were judged at this head
in the full pass; claim 7 (the PR description) was judged again at this head, alone.

Base for before and after: `e2e8b0857686dbc1e011468892a0803340e922b4` (origin/main, release v0.17.0),
in a detached worktree under `work/scratch`, removed after use. `<worktree>` is the CR's worktree.

## 1. The three `release go` answers carry the clause; decisions unchanged (40dbe1b, before e2e8b08)

Real CLI on two scratch projects of my own (stack batch, one CR and one release CR; record patched to
prepare each state), `work/verifier/release_go_answers.py <worktree> <base> <scratch>`. Output:

```
[base e2e8b08] stacked CR ready, not merged: exit 2
  no: CR-101 not merged: every irreversible step waits for their merge
[base e2e8b08] nothing allows it: exit 2
  no approval for: push the release branch; the user's word comes as `order approve`
[base e2e8b08] release PR recorded, no grant: exit 2
  no: the release PR https://github.com/o/r/pull/346 is the user's to merge
[base e2e8b08] release-go events: ['merge', 'ask', 'merge']
[head 40dbe1b] stacked CR ready, not merged: exit 2
  no: CR-101 not merged: every irreversible step waits for their merge; pushing the branch, opening or updating the release PR and attaching its images are not irreversible: no `release go` for them
[head 40dbe1b] nothing allows it: exit 2
  no approval for: push the release branch; the user's word comes as `order approve`; pushing the branch, opening or updating the release PR and attaching its images are not irreversible: no `release go` for them
[head 40dbe1b] release PR recorded, no grant: exit 2
  no: the release PR https://github.com/o/r/pull/346 is the user's to merge; pushing the branch, opening or updating the release PR and attaching its images are not irreversible: no `release go` for them
[head 40dbe1b] release-go events: ['merge', 'ask', 'merge']
```

Old text is still the prefix; exit codes and logged results are the same on both sides. The diff of
`rails_release.py` and `commands/release.py` only appends the constant `NO_GO_NEEDED`.

## 2. In a stack, a release CR over a ready, unmerged CR needs no `release go` (40dbe1b)

- ship and hand-back: `uv run --locked --group dev pytest -q .../tests/test_release_grant.py -k stacks_release_pr`
  -> `1 passed, 11 deselected` (the test asserts `ship` exit 0 on a draft, `handback ready` exit 0, no
  `release-go` event).
- push (`chantier push`, which the card names): my probe `work/verifier/test_probe_release_push.py`,
  run from a scratch checkout with the head's source (it printed `src: <worktree>\skills\...\chantier\__init__.py`),
  stack batch, CR-102 made a release waiting for a `ready` CR, an image in its commit, bare remote:
  `push exit 0 ['pushed chantier/batch-01/cr-102-cr-rel at 364ab02 (new branch on origin)', ...]`,
  `1 passed`, no `release-go` event. `commands/push.py` holds no release or merge check.

## 3. New or changed tests: before and after

At 40dbe1b, `pytest -v` on test_release_grant, test_release_template_card, test_help_topics,
test_card_homes, test_brief_bytes: `101 passed`.

The head's three changed test files run against e2e8b08's source and cards: `4 failed, 43 passed`.

- fail on the previous code: `test_each_answer_that_turns_a_driver_back_...` (the base message has no
  clause), `test_the_release_branch_its_pr_and_its_images_take_no_go` (both cases),
  `test_no_card_calls_an_upload_or_a_push_irreversible` (`release-driver.md`, `release-evidence.md`).
- pass on the previous code too: `test_a_stacks_release_pr_is_shipped_and_handed_back_over_ready_crs_with_no_go`
  and `test_every_topic_stays_within_its_figure`. Expected: the specification says the CLI refused
  nothing here and asks for the first as missing coverage; the figures are ceilings. So "every new or
  changed test fails on the previous code" is not true, and is not claimed as such by any checked box.

## 4. Replay of both reported cases, by reading at 40dbe1b

- Version PR over an unmerged stack, with images: `release-driver.md` first bullet ("`release go` before
  each step the procedure names irreversible ... The release branch's push, its PR (opening, update) and
  images take none") and its "publish a branch except by `$CHANTIER push`"; `topics/release-ship.md`
  first bullet ("in a stack, on top of CRs ready but not merged), with no approval and no wait for their
  merge"); `topics/release-evidence.md` last bullet. Push, ship and hand-back also run (claim 2). The
  base answer for this state is the refusal of claim 1, first line.
- Release commit with images, everything merged: same card lines; `topics/release-take.md` (an approval
  ask naming the push, PR or images is answered by a `take`, no `order approve`);
  `release-chief.md` and `release-chief-approve.md` (never ask for it). The reported wait is in the
  batch record: CR-599 `release-go` `ask` 2026-12-09T23:42:40Z, blocked 23:56:12Z, order O-47
  2026-12-10T06:17:33Z (6 h 21 later), then merged as PR 612.
- chantier's own procedure (CONTRIBUTING.md "Release" step 3, docs/release-process.md) names the push
  and the images as no irreversible step; tag and publication stay (`release-merged.md`, unchanged).
- No card calls an upload or a push irreversible: `git grep -i irreversib` at the head over skills,
  docs, agents, evals, scenario: the only line pairing it with a push or an image is the new "none is
  irreversible" (`release-evidence.md`). `release-notes.md` and `pr-images.md` call a push an "upload"
  for the look at the image only. `release-template.md` names no upload.
- Left for `release go`: the procedure's irreversible steps only.

Observation, not a failure: the card still says "Exit 2/5: hand back as printed" while the new clause
says "no `release go` for them"; a Driver that runs it for a push anyway must read the clause (the
specification chose this).

## 5. Other points of the specification (40dbe1b)

- `release-driver.md` does not grow: blob 4881 bytes at e2e8b08, 4871 at 40dbe1b; `test_brief_bytes.py`
  passes with `release-driver` 7_750 unchanged.
- Floor 6 unchanged: `floor.md` not in the diff; `test_the_floor_reads_word_for_word` passed.
- `docs/protective-rules.md` row A25 rewritten; its four quotes read in `release-driver.md`,
  `release-evidence.md` and the refusal. P5, P6 not in the diff. `docs/use-cases-foreman.md` half sentence.
- Scenario `release go` actions (`run_scenario.py` ~9785-9881): tag, publish, merge a fix, merge the
  release PR; no image or push.
- `git diff e2e8b085 HEAD | git apply -R --check`: `reverse applies cleanly` (the "plain revert" claim).
- Commit 40dbe1b: `release-evidence.md`, `release-ship.md`, `release-take.md` shortened and the five
  figures, the changes `work/coder/r3.md` lists.

## 6. Gate and CI at 40dbe1b

- `work/gates/20261210-091021.log`, first line `gate CR-600 ... head 40dbe1b051777cce666bcdbf62626df024e060b8`,
  last `result: pass at 40dbe1b...`; `chantier handoff CR-600` shows `[x] long gate passed`.
- `gh pr checks 613`: `just check` (ubuntu, macOS 1/2 and 2/2, Windows 1/2 and 2/2), `just eval-dry-run`
  (ubuntu, Windows), `just scenario (ubuntu-latest)`: all `pass`, headRefOid 40dbe1b.

## 7. PR description (as posted, judged again at 40dbe1b): VERIFIED

`git rev-parse HEAD` and `gh pr view 613 --json headRefOid,body`: both
`40dbe1b051777cce666bcdbf62626df024e060b8`; `git status --short` empty.

- Renders: sections, two-row table, fold with a blank line after its summary; no image; no section
  left empty.
- Against the diff (`git diff e2e8b085 40dbe1b`, 13 files): six release cards and topics
  (release-driver, release-evidence, release-ship, release-take, release-chief,
  release-chief-approve), the clause on three refusals (`rails_release.py`, `commands/release.py`),
  `docs/protective-rules.md` A25, half a sentence in `docs/use-cases-foreman.md`, five topic figures
  raised, the new tests: all stated, nothing claimed that is not there.
- Decisions: Q1, Q2 and the decision on finding 1 of `03-change-spec.md` are all there, none added.
  No `issue:` line in the CR folder (`grep -rn "^issue:"`: no match).
- Test plan: New tests (claim 3); long gate `work/gates/20261210-091021.log`, first line at head
  40dbe1b, `chantier handoff CR-600`: `[x] long gate passed`; before and after (claims 1 and 3);
  Review: `chantier log CR-600` now holds `r3 approved at 643b9c081611456153a75e455d17e4d2ed904a23,
  committed as 40dbe1b` (the failure of the earlier pass is lifted); CI: `gh pr checks 613`, eight
  jobs `pass`.
- No gap to declare: no `UNVERIFIED` claim, no accepted failure.

Wording (this pass is the proof of the one unchecked box):

Wording: Test plan: "Verified at `40dbe1b`" -> same text, checked

VERIFIED
