# Release branch push and PR, images included, need no go

## Goal

The owner asked twice for a release commit on top of the work, "ready to release", and twice the
Release driver could not finish it on its own:

- markdown-okf-schema-studio batch-13 (stack): the version PR of CR-584 sat on top of a stack whose
  CRs were not merged yet. Its two screenshots needed `release go`, which answered `CR-581 CR-582
  CR-583 not merged: every irreversible step waits for their merge`, so the owner had to merge the
  stack first and the release PR's long CI ran again once the images were in.
- chantier batch-34, CR-599 (v0.17.0): every CR under it was merged, but the release commit holds
  three images; the Driver counted the push of that branch as an image upload, hence irreversible,
  `release go` answered `ask`, and the push waited about six hours for an `order approve`
  (unblocked by O-47, PR 612).

The owner does not hold an image attached to a PR, or a pushed branch holding committed images, to
be irreversible ("Envoyer une image attaché dans une PR n'est pas irréversible ?"), and every other
CR already uploads its PR screenshots without asking (`.agents/guidelines/screenshots.guidelines.md`,
PR 610). Wanted (02-answers Q1, Q2): **pushing the release branch and opening the version PR, with
its images, needs neither the owner's word nor the merge of the CRs under it; the merge, the tag
and the publication still do.**

## Decisions (02-answers.md)

- Q1: the behaviour "pushing the branch and opening the version PR no longer needs your word,
  images included; merge, tag and publication still do" is wanted; it lands in batch-34, after the
  v0.17.0 release (CR-599).
- Q2: both cases are covered: (a) the version PR on top of a stack whose CRs are not merged: its
  images and the push of its draft PR do not wait for their merge; (b) a release commit asked
  "ready to release": no approval is needed to push the branch and open the PR. An image attached
  to a PR is not irreversible. How the gate changes (cards, CLI) is the agents' choice; the choice
  made here is below.

## What changes

The block is in the cards, not in the CLI's refusals: `chantier push`, `ship` and `handback` refuse
nothing on a release CR because the CRs it waits for are open (in a stack it is prepared once they
are ready, `rails.py`), and `release go` is only run because the cards send the Driver to it for an
image. So the change is the definition of what is irreversible in a release, said once in the
release cards and in the CLI's words, with the floor unchanged.

### 1. The release cards (`skills/chantier/references/`)

- `release-driver.md`, first bullet: "Before each irreversible action (a step the procedure names,
  any image upload to the forge included) run `release go`" becomes: before each irreversible
  action (a step the procedure names after the release PR's merge, its tag and its publication
  included) run `release go`; pushing the release branch (`$CHANTIER push`), opening or updating the
  release PR (draft or ready, as the base says) and attaching its images are not irreversible and
  take no `release go`, in every mode, whatever the CRs under it. The look at each image
  (`help pr-images`) still comes before it leaves the machine.
- `topics/release-evidence.md`, last bullet: "Uploading an image (the forge's own CLI) is
  irreversible: `release go` first." becomes: attaching an image to the release PR, or pushing a
  commit that holds one, is no irreversible action: no `release go` (the look first, `help
  pr-images`); an image uploaded as an asset of the published release goes with the publication,
  which keeps its `release go`.
- `release-template.md`: the same wording wherever it names an image upload as irreversible or
  sends it to `release go` (the main checkout holds none today; the implementer checks and aligns
  any it finds).
- `topics/release-ship.md`, first bullet: one sentence that the release PR is pushed, opened and
  given its images as soon as its place allows (in a stack, on top of CRs ready but not merged),
  with no approval and no wait for their merge; only its merge waits.
- `topics/release-chief.md` (the grant bullet) and `topics/release-chief-approve.md`: the steering
  session never asks the user's word for, and never records an `order approve` on, the push, the
  PR's opening or its images: they are no irreversible step. An approval ask that names one is
  answered by sending the Driver back with a take note saying so (no `order approve`).
- Unchanged on purpose: the floor (`floor.md` 6, "An irreversible release action waits for the
  user."), `topics/pr-images.md` (an upload, a push of an image included, still passes the look:
  floor 8), the tag step (the steering session's, `topics/release-merged.md`), the publication and
  the merge rules.

### 2. The CLI's words (`rails_release.py`, `commands/release.py`)

No new refusal and no new gate; two lines name the exception so a Driver that runs `release go`
for a push or an image anyway is turned back at once rather than handed back blocked:

- `_unmerged` (`rails_release.py`): `<crs> not merged: every irreversible step waits for their
  merge` keeps that text and gains `; pushing the branch, opening the release PR and attaching its
  images are not irreversible: no \`release go\` for them`.
- the `ask` answer of `_answer` (`commands/release.py`): `no approval for: <action>; the user's word
  comes as \`order approve\`` gains the same clause.
- The existing texts stay as prefixes, so `test_release_grant.py`'s `startswith("no approval for:
  tag v1")` and the protective-rules quote "every irreversible step waits for their merge" still
  hold.

`release_go`'s decisions (budget, fix, merge, ask, go) and what it spends do not change.

### 3. The rules page (`docs/protective-rules.md`)

Row A25 ("An image upload in a release is irreversible: `release go` first.") is rewritten to the
new rule: pushing the release branch, opening its PR and attaching its images are not irreversible:
no `release go`; the merge, the tag and the publication wait for the user. Its homes quote the new
card texts (`release-driver.md`, `topics/release-evidence.md`) and the new refusal clause. Rows P5
and P6 keep their quotes. `docs/use-cases-foreman.md` (the Release driver paragraph, "stops before
each irreversible action") gains a half sentence that it pushes and opens the release PR, images
included, without stopping.

## Out of scope

- The merge of the release PR, `just tag`, the publication (`gh release create`) and the
  announcement: they keep waiting for the owner's word or the grant, as today.
- `--wait approval` refused on a CR with no recorded PR, and the Chief of Staff reading an
  overnight request as an approval: with the push no longer needing a word, neither arises for this
  case; any other change to them is not this CR's.
- The order in which a stack is merged, `forge-stack`, and the release's waits (`waited_open`,
  `order after`).
- The look at images (floor 8, `pr-images.md`) and the screenshots guideline.

## Evidence

- A test (in `skills/chantier/scripts/cli/tests/`, beside `test_release_template_card.py`, reading
  the shipped files at the head under test) that:
  - `release-driver.md` and `topics/release-evidence.md` no longer call an image upload
    irreversible nor send it to `release go`, and each says that pushing the branch, opening the
    release PR and attaching its images take no `release go`;
  - no file under `skills/chantier/references/` names an image upload, an attachment or a push as
    irreversible (one regex over the cards);
  - `floor.md` 6 is unchanged (already pinned by `test_card_homes.py`).
- `test_release_grant.py` (or the nearest release test): `release go` on a release whose stacked
  CRs are ready but not merged answers exit 2 with `every irreversible step waits for their merge`
  followed by the new clause; the `ask` answer ends with the same clause.
- `test_card_homes.py` and `just check` green; the CR changes cards, so the long gate `just
  scenario` passes before its PR, as AGENTS.md says.
- Replay of both cases by reading (in the PR's Deliverables): for batch-13's CR-584 and batch-34's
  CR-599, the cards at the head send the Driver to `chantier push` and the PR's opening with its
  images, with no `release go`, and the only `release go` left is for the steps after the merge.

## Questions for the Chief of Staff

1. Should the steering session's cards also say that, when the owner asks for a release commit
   "ready to release" while the merge or the tag will come later, it asks right then for the word on
   the steps after the merge (`release-chief-approve.md`), rather than at the ready hand-back? The
   intake offers it as the alternative to the change above; with this change it is no longer needed
   for the push, so this specification leaves it out unless the owner wants it too.
