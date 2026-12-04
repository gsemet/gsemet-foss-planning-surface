Head: 022626fa0dae255a3346b16ed67932465bf08ce6

# Verify CR-552 at 022626f (PR 534, round 2)

The previous judgment (ae3f8e3, NOT VERIFIED) failed one claim only: the old-reading text check globbed the gitignored
`scenario/results` transcripts. The diff `ae3f8e3d..022626fa` is one file, `tests/test_held_label.py` (2 insertions, 1 deletion: the
check now reads `references/`, `docs/` and `scenario/README.md`). Everything below was rerun at 022626f, from the worktree, which still
holds `scenario/results` (the local long gate's transcripts: `20261202-171226-36624`, `20261202-175042-7348`).

Method: the CLI run from the worktree's own code (`uv run --no-sync --project <worktree> chantier`) on throwaway git projects of my own in
the session scratchpad (the project's planning folder never touched), driven by `work/verifier/probe.py <scenario>` (it opens a batch,
adds a release and puts it `working`, adds a late CR, hands it back with a PR, prints `status`, `judge`, the STATUS files and
`forge_stack._row(...)["held"]`), and `work/verifier/worlds_probe.py` (the tests' own fixtures, printing what the CLI says).
Outputs: `work/verifier/evidence/`.

## 1. The failed claim of the previous round: the old-reading check is hermetic (SHA 022626f)

`uv run --no-sync --project . python -m pytest -n0 -q tests/test_held_label.py tests/test_releases_several.py tests/test_release_order.py
tests/test_release_carries.py tests/test_release_forge.py tests/test_stack_base.py tests/test_stack_hold.py` (in `skills/chantier/scripts/cli`),
with `scenario/results/scenario-20261202-171226-36624.md` present on disk: `140 passed in 47.06s`. That includes
`test_the_shipped_texts_quote_the_old_reading_nowhere` (it failed at ae3f8e3 in this same worktree) and the three
`test_a_held_cr_reads_the_same_words_in_its_label_and_its_line[running|carries|grant]`.
Full unit suite, `just test` (evidence/just-test.txt): `3446 passed, 39 skipped in 157.97s`, exit 0, again with the results folder present.
PASS.

## 2. A running release that does not wait for a ready CR reads the fact and the command (SHA 022626f)

Probe `one-ready` (evidence/one-ready.txt; batch mode default, release CR-102 `working`, CR-103 added after, PR recorded):
- `status`: `handed back: 🟤 PR in draft CR-103 late https://github.com/o/r/pull/346 | do not merge: CR-102 does not wait for it: order after CR-102 --add CR-103 | `help merge``
- `judge CR-103 --epoch 1`: `ask: pr-in-draft CR-103 late … do not merge: CR-102 does not wait for it: order after CR-102 --add CR-103`
- batch `STATUS.json` label, CR's own `STATUS.json` label, batch `STATUS.md` link text, own `STATUS.md` header: all
  `🟤 PR in draft, CR-102 does not wait for it: order after CR-102 --add CR-103`.
- own `STATUS.md` Now line: `its PR https://github.com/o/r/pull/346 is out of draft on the forge; CR-102 does not wait for it: order after CR-102 --add CR-103.` (the draft clause, no stray "it").
- `forge_stack._row(...)["held"]` = `'CR-102 does not wait for it: order after CR-102 --add CR-103'`.
- Probe `stack-one-draft` (stack batch, PR a draft; evidence/stack-one-draft.txt): same `do not merge:` line, label and `held`; `stack --out-of-draft CR-103` is refused
  (exit 2) with `CR-103: it stays a draft: CR-102 does not wait for it: order after CR-102 --add CR-103` (rerun now: evidence/stack-one-draft.txt line 54, and `test_out_of_draft_refuses_a_cr_a_running_release_does_not_wait_for`, passing in claim 1's run).
No line of `status`/`judge`/labels reads `waits for` (grep of the evidence files: only `order after`'s own `CR-102 now waits for CR-101, CR-103` output).
PASS.

## 3. `order after <release> --add <cr>` clears it on a started release; several releases; a release that acted (SHA 022626f)

- one-ready: `chantier order after CR-102 --add CR-103` exit 0; then `status`: `handed back: 🟢 ready to merge CR-103 late … | `help merge``, no `do not merge`, no 🟤; the label reads `🟢 ready to merge Notify 1/3`; `held` = `None`.
- two-ready (evidence/two-ready.txt; two `working` releases CR-102, CR-103): reading `do not merge: CR-102 does not wait for it: order after CR-102 --add CR-104; CR-103 does not wait for it: order after CR-103 --add CR-104`
  (two parts joined by `; `) in `status`, `judge` and `held`; after the two `order after … --add CR-104` (both exit 0): `🟢 ready to merge CR-104`, `held` = `None`.
- acted-ready (evidence/acted-ready.txt; a `release-go` event on CR-102): same reading in `status`, `judge`, label and `held`; `order after CR-102 --add CR-103` exits 2 (`… has started and has acted (go: tag v1): what a release waits for is changed only before it acts. Left: `order abandon CR-102 …``) and the reading is unchanged after.
PASS.

## 4. The carries and held-for-grant readings, built by hand (SHA 022626f)

`worlds_probe.py` (run with `PYTHONPATH=. pytest -p conftest -n0 -s` from `tests/`, using the tests' own fixtures `world`+`gone` and `granted`, then the real CLI; evidence/worlds-carries-grant.txt):
- carries (a release dropped to the trash, CR-103 ready above it): `handed back: 🟤 PR in draft CR-103 cee … | do not merge: carries CR-102's changes | `help merge``; batch and own `STATUS.json` label `🟤 PR in draft, carries CR-102's changes`;
  own `STATUS.md` Now `… is out of draft on the forge; it carries CR-102's changes.`; `stack --out-of-draft CR-103` exit 2: `error: CR-103: it stays a draft: it carries CR-102's changes`.
- grant (a release PR its grant keeps a draft): `handed back: 🟤 PR in draft CR-103 release-one … | do not merge: held for its grant`; label `🟤 PR in draft, held for its grant`; own `STATUS.md` Now `the release PR … is a draft on the forge; it is held for its grant.`;
  `stack --out-of-draft CR-103` exit 2: `error: CR-103: it stays a draft: it is held for its grant`.
Words kept as the spec says ("it" kept for these two readings); label and line identical. (The batch `STATUS.md` row print in my probe was empty because it filtered on the CR id, which that file shows as `[103]`; the test `test_a_held_cr_reads_the_same_words_in_its_label_and_its_line` asserts that link text and passes.)
PASS.

## 5. The shipped cards, docs and scenario/README.md quote the old reading nowhere (SHA 022626f)

The check passes (claim 1) on the tracked files it now reads. Files it reads are exactly those the spec names (`skills/chantier/references`, `docs`, `scenario/README.md`); the gitignored `scenario/results` is no longer read. The texts at the head were read in the previous round
(carried from ae3f8e3: the commit under judgment touches no text file; `git diff ae3f8e3d 022626fa --stat` shows only `tests/test_held_label.py`). PASS.

## 6. The pane (hooks) (SHA 022626f)

`just mod`: exit 0, `130 pass 0 fail`, including `(pass) the board shows each label the CLI draws unchanged, one icon per state` (evidence/just-mod.txt). PASS.

## 7. The gate and the PR

- Gate log `work/gates/20261202-175020.log`, first line: `gate CR-552 branch chantier/batch-33/cr-552-a-held-cr-reads-that-its-release-does-no head 022626fa0dae255a3346b16ed67932465bf08ce6`; `$ just scenario  [scenario]`; last: `result: pass at 022626fa0dae255a3346b16ed67932465bf08ce6`.
- `gh pr view 534`: `headRefOid` 022626fa0dae255a3346b16ed67932465bf08ce6, `isDraft` true. The description's Deliverables table matches the readings above; its Known gaps names "no screenshot of the pane from a real session" (the spec's allowed route), the reading-names-the-command-after-an-act gap, and the several-releases gap.
- `handoff` not run by me (a Driver's command, with its lease); `just check` is the Driver's (the brief's notes: pass at ae3f8e3), and its test half is covered by claim 1 (`just test`, 3446 passed); the screenshot is named as a Known gap.

All claims hold at 022626f.

VERIFIED
