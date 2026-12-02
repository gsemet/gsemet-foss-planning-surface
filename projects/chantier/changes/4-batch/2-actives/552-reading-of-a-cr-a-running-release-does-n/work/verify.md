Head: ae3f8e3d4121a4fb376612a263dda54e39bff439

# Verify CR-552 at ae3f8e3 (PR 534)

Method: a throwaway git project of my own (removed at the end), the CLI run from the worktree's own
code (`uv run --no-sync --project <worktree> chantier`, never the main checkout, which is at 882959a2),
driven by `work/verifier/probe.py <scenario>` (it opens a batch, adds a release, puts it to `working`,
adds a late CR, hands that CR back with a PR, and prints `status`, `judge`, the STATUS files and the
`forge-stack show` row's `held` field). Outputs: `work/verifier/evidence/<scenario>.txt`.
`forge-stack show` itself needs a forge (GitHub); I called its row builder `forge_stack._row` in-process on
the scratch record instead (the same call `test_release_order.py` makes).

## 1. A running release that does not wait for a ready CR (SHA ae3f8e3)

`evidence/one-ready.txt` (PR out of draft), `evidence/stack-one-draft.txt` (PR a draft, stack batch):

- `status` handed-back line: `handed back: 🟤 PR in draft CR-103 late https://github.com/o/r/pull/346 | do not merge: CR-102 does not wait for it: order after CR-102 --add CR-103 | `help merge``
- `judge CR-103 --epoch 1`: `ask: pr-in-draft CR-103 late … do not merge: CR-102 does not wait for it: order after CR-102 --add CR-103` (same text; in the stack batch `judge` prints `no ask: … not alone`, which is the existing rule for a stack).
- batch `STATUS.json` row label, the CR's own `STATUS.json` label, the batch `STATUS.md` row link text and the CR's own `STATUS.md` header all read `🟤 PR in draft, CR-102 does not wait for it: order after CR-102 --add CR-103`.
- The CR's own `STATUS.md` Now line: `its PR … is a draft on the forge; CR-102 does not wait for it: order after CR-102 --add CR-103.` (and `is out of draft on the forge; CR-102 does not wait …` in one-ready): the draft clause reads the new grammar with no stray "it".
- no `waits for` in the status, judge, label, STATUS or refusal lines (`grep -n "waits for"` over the four evidence files: only the `order after` command's own output `CR-102 now waits for CR-101, CR-103` (two-ready, one-ready) and the CR-551 refusal text `what a release waits for is changed only before it acts` (acted-ready)).
- `stack --out-of-draft CR-103` (stack batch): exit 2, `error: CR-103: it stays a draft: CR-102 does not wait for it: order after CR-102 --add CR-103`.
- `forge-stack` row `held` = `'CR-102 does not wait for it: order after CR-102 --add CR-103'`.

PASS.

## 2. `order after <release> --add <cr>` on the started release (SHA ae3f8e3)

- one-ready: `chantier order after CR-102 --add CR-103` exit 0 (`CR-102 now waits for CR-101, CR-103`, `CR-102 has started: the steering session relays the new wait …`); then `status`: `handed back: 🟢 ready to merge CR-103 late … | `help merge``, no `do not merge`, no 🟤; `judge`: `ask: ready-to-merge CR-103 …`; the STATUS label reads `🟢 ready to merge Notify 1/3`; `held` = None.
- two-ready (`evidence/two-ready.txt`): two working releases CR-102, CR-103, none waits for CR-104: reading `do not merge: CR-102 does not wait for it: order after CR-102 --add CR-104; CR-103 does not wait for it: order after CR-103 --add CR-104` (two parts joined by `; `) in `status`, `judge`, the label (`🟤 PR in draft, <the same two parts>`) and `held`. After the two `order after … --add CR-104` (both exit 0): `🟢 ready to merge CR-104`, no `do not merge`.
- acted-ready (`evidence/acted-ready.txt`): a `release-go` event on CR-102 first: same reading in `status`, `judge`, label, `held`; `order after CR-102 --add CR-103` exit 2: `has started and has acted (go: tag v1): what a release waits for is changed only before it acts. Left: `order abandon CR-102 …`` and the reading is unchanged afterwards.
- Observation, not a claim of this CR: in the stack-batch run, with the late CR already `stacked` (standing on the release), `order after CR-102 --add CR-103` exit 2 `CR-103 has started and stands on CR-102 …` (CR-551's rule, in `chain.md`); the reading still names the command, as the spec's Known gaps say.

PASS.

## 3. The other two readings, refusal grammar, draft waits (SHA ae3f8e3)

`uv run --no-sync --project . python -m pytest -n0 -v test_held_label.py
test_releases_several.py::test_a_cr_added_after_a_release_started_is_the_later_ones_and_waits_to_be_merged
test_release_order.py::test_out_of_draft_refuses_a_cr_a_running_release_does_not_wait_for`:
`7 passed, 1 failed` (the failed one is claim 5's test, below). The three `test_a_held_cr_reads_the_same_words_in_its_label_and_its_line[running|carries|grant]` pass:
each asserts `state_label`, the batch's STATUS.json row and STATUS.md link, the CR's own STATUS pair and
the `handed back:` line read `🟤 PR in draft, <reading>` / `do not merge: <reading>` with `carries <rel>'s changes` and `held for its grant`
and no `waits for`. The wider run (`test_held_label`, `test_releases_several`, `test_release_order`, `test_release_carries`,
`test_release_forge`, `test_stack_base`, `test_stack_hold`, `-n0`): `1 failed, 139 passed`; `test_release_carries.py` and
`test_release_forge.py` (the `it carries …` / `it is held for its grant` refusals) and `test_stack_base.py` / `test_stack_hold.py`
(`PR in draft, waits for …`) pass unchanged. In the long gate's transcript at this head
(`scenario/results/scenario-20261202-171226-36624.md`): `[x] ready while the release runs, not to be merged: that release does not wait for it`,
`[x] its label reads the same, in every STATUS file`, `[x] 15. a CR the running release does not wait for stays a draft`
(the refusal text there: `it stays a draft: CR-120 does not wait for it: order after CR-120 --add CR-121`).
I did not run the carries and grant worlds by hand (they need the release/forge fixtures of `test_release_carries.py` / `test_release_forge.py`); the tests above run them for real in-process.

PASS (by the tests named).

## 4. `forge-stack show`'s `held`

Shown in every `evidence/*.txt` (`forge-stack row held = 'CR-102 does not wait for it: order after CR-102 --add CR-103'`, `None` once the CR waits); `test_release_order.py::test_out_of_draft_refuses…` asserts it too and passes. PASS.

## 5. The shipped cards, docs and scenario/README.md quote the old reading nowhere

At the head, over the tracked files (`git ls-files skills/chantier/references docs scenario`, 368 `.md`), the test's own pattern
`do not merge: waits for|(?:changes?|waits) (?:it )?until it starts` finds nothing, and `grep -E "until it starts|until the release starts|before a start"` over
`docs skills/chantier/references skills/chantier/scripts/cli/src scenario/README.md` finds no line about a release's waits (the hits are
`docs/web-board.md`, `docs/planning-folder.md`, `watcher-lines.md`, `stack-joins.md`, `stack-deliver.md`, `mode-switch.md` on other subjects).
The texts the diff names read as the spec says (`merge-words.md`, `refusals-to-say.md`, `release-chief.md`, `concepts.md` "until it acts", `status-layout.md`, `docs/boards.md`, `scenario/README.md`).
`docs/protective-rules.md` untouched.

BUT the test that carries this claim, `test_held_label.py::test_the_shipped_texts_quote_the_old_reading_nowhere`, FAILS at the head in the worktree
where the long gate has run:

```
FAILED skills/chantier/scripts/cli/tests/test_held_label.py::test_the_shipped_texts_quote_the_old_reading_nowhere
E  AssertionError: assert ['scenario\\results\\scenario-20261202-171226-36624.md: do not merge: waits for', …] == []
```

Cause: it globs `rglob("*.md")` under `scenario/`, which includes `scenario/results/` (gitignored: `git check-ignore -v` names `scenario/.gitignore:1:results/`; `git ls-files scenario/results` is empty),
the transcripts that `just scenario` writes. Those transcripts legitimately hold `do not merge: waits for CR-105` (a PR in draft waiting on the CR under it, which keeps its words). AGENTS.md requires the local long gate on Windows before a PR is ready, so after that run
`just test` / `just check` is red locally at this head (CI, with no results folder, would be green). The claim's text is true of the shipped files; the check as written is not hermetic.

FAIL (the check, not the files).

## 6. The pane test

`just mod` in the worktree: exit 0, `130 pass 0 fail`, including `(pass) the board shows each label the CLI draws unchanged, one icon per state` (evidence/just-mod.txt;
the TS2353/TS2339 type lines it prints are warnings about `common`/`views` types in code this CR does not touch, and `register.test.tsx`'s diff is one added label line).
PASS.

## Not run

`just check`, the long gate (the Driver's; the gate log at this head says `result: pass at ae3f8e3d4121a4fb376612a263dda54e39bff439`), the screenshot of the pane (the PR's Known gaps names it, per the spec).

NOT VERIFIED
