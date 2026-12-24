# CR-664 verification: VERIFIED

Head: e8f7fb052b29a9c9420cf4b196c0e4467937b251

open: none

Delta pass of the restack `d8243f0..e8f7fb0` (base `19ec4d0` -> `8f8f721`), PR 708 (draft). Claim 0 and the parts the move touches are judged at e8f7fb0; the rest is carried from d8243f0. That a live Chief of Staff really asks and waits is not to be proved (specification), and was not.

Paths: `<wt>` the CR worktree, `<work>` the CR's `work/` folder, `<scratch>` = `<work>/scratch`, `<base-wt>` a detached worktree of the old base used by the first pass (removed then).

## 0. The restack keeps both sides

Judged at e8f7fb0.

```
git -C <wt> range-diff 19ec4d0..d8243f0 8f8f721..e8f7fb0
```

One commit on each side (`d8243f02 ! e8f7fb05`). It differs only in these places:

- `docs/how-chantier-works`, `-simple-foreman` (`.svg` `<desc>` and `-texts.md`): the base's "Sonnet 5.6" and the CR's "When you ask for a retro at a batch's pause" are both kept.
- `references/topics/retro.md`: the base's "a correction by the user (except one they declined to keep)" is kept in the problem list, beside the CR's lines.
- `test_brief_bytes.py`: the CR's comment line for the Chief of Staff figure, raised to 12_700.
- `test_help_topics.py`: the totals raised to 384_800 and 726_300 (claim 6).

`git grep -n -E "^(<<<<<<<|>>>>>>>|=======)( |$)" e8f7fb0 -- skills docs` finds no conflict marker (exit 1). `git diff -U0 8f8f721..e8f7fb0 -- "docs/how-chantier-works*.svg"` still changes one `<desc>` line in each of the three files and nothing visible.

## 1. The pause prints the new `next:` line and writes no retro (Evidence 1)

Judged at d8243f0, carried from d8243f0: the new base changes neither `commands/endpause.py` nor `commands/retro.py`; `test_batch_end.py` is in the green ubuntu `check` job at e8f7fb0 (claim 6).

By the real CLI of `<wt>` on scratch git projects:

```
python -I <work>/verifier/pause_flow.py <wt> <scratch>/v merged-own merged-chief drop cancel released no-cr
```

All six endings printed:

```
paused batch-01: every CR is merged or cancelled; cost to date below
next: the retro is offered to the user, drafted only on their yes; then offer the close (`chantier close`, then `close --yes` on the user's yes)
status: paused | retro files: []
```

| Ending | Last command | Result (exit 0) |
|---|---|---|
| merged, Foreman | `order merged CR-102 --epoch 1` | line above, no retro file |
| merged, Chief of Staff | `order merged CR-102` | same |
| drop | `order drop CR-102 --note trash` | same |
| cancel | `cancel CR-102 --epoch 1` | same |
| released | `handback CR-103 ready v1.0.0 --lease 1` | same |
| batch opened with no CR | `open --default-branch main` gives `status at open: paused`, no retro file; then `order add`, take, `order merged CR-101 --epoch 1` | same |

Raw logs: `<scratch>/pause_flow.log` and `pause_flow2.log` (the first log's `cancel` and `released` sections failed on my script's ordering, not on the CR).

The head's tests against the old base's source:

```
python -I <work>/verifier/base_tests.py <wt> <base-wt> skills/chantier/scripts/cli/tests/test_batch_end.py skills/chantier/scripts/cli/tests/test_retro_draft.py -k "end_of_the_last_cr or drafted_on_the_users_yes" -rf --tb=no
-> 12 failed, 42 deselected in 21.07s
```

The 7 of `test_batch_end.py` failed on the old `next:` line (`next: the retro (with its critic), then offer the close (...)`).

## 2. The card test passes at head and fails against the base's cards (Evidence 2)

Judged at d8243f0, carried from d8243f0: the move leaves the five cards' tested lines as they were; the test passes at e8f7fb0 in the green ubuntu `check` job (claim 6).

The other 5 of the 12 failures above are `test_a_retro_is_drafted_on_the_users_yes_and_only_their_picks_are_filed` for `foreman.md`, `topics/release-end.md`, `release-driver.md`, `topics/factory.md` and `topics/retro-route.md`, each against the old base's card.

## 3. Protective rules (Evidence 3)

Judged at e8f7fb0 (the move touched `retro.md`, a home of R5).

```
python -I <work>/verifier/homes.py <wt>
-> quoted homes checked: 246; not found: 10
```

The three R5 homes are found (`foreman.md`, `topics/retro.md`, `topics/retro-route.md`). The 10 not found (A3, N4, P5/A5/D5/D6, N7 twice, P11 twice, C2, B15, C13) are the same 10 the first pass found on its base, so none is the CR's.

## 4. The topics and briefs read as one flow (Evidence 4)

Judged at e8f7fb0 for what the move touches; the rest carried from d8243f0: its cards are unchanged.

`uv run --no-sync --project <wt> chantier help retro retro-route batch-pause`, exit 0: "send ... `final` ... with no retro"; "Draft a retro only once the user has said yes"; "No: nothing is written. No answer: nothing is written"; "File only the user's picks: `$CHANTIER file` runs after the pick".

The new base adds one rule on a user's correction (`chief-of-staff.md` line 24, `griller-skill.md`). It writes no retro and files nothing from one: a correction becomes a project rule on the user's yes; one about chantier is noted on a CR (`note <cr> "correction: ..."`), which a retro reads if the user asks for one (`retro.md`, the problem list). No place has a retro written unasked or a point filed without a pick.

Carried from d8243f0: `factory`, `batch-close`, `release-end`, `brief foreman` and `brief chief-of-staff` were read from `<wt>`'s code (`python -I <work>/verifier/read_flow.py ...`, outputs in `<scratch>/read/`); `foreman.md`, `release-chief-after.md`, `concepts.md`, `status-layout.md` and `routing.md` agree.

Two wordings to know, not failures:

- The last bullet of `topics/retro-route.md`, unchanged by this CR, still names "a retro after a release" among the lists proposed "on your own". The bullet above it, `retro.md` and `release-chief-after.md` settle it, and the specification words it the same way.
- The base's `chief-of-staff.md` says a correction about chantier "goes to the retro instead". With this CR there is a retro only on a yes; the note on the CR is what remains otherwise.

## 5. No text says the retro is automatic (Evidence 5)

Judged at e8f7fb0.

```
git grep -n -I -i -E "retro.{0,60}(automatic|always|without asking|unasked|by itself|on its own)|(automatic|always|without asking|unasked|by itself).{0,60}retro" e8f7fb0 -- skills docs README.md evals CONSTITUTION.md CONTRIBUTING.md scenario agents com.github.copilot ":!evals/results" ":!docs/releases"
```

One match, `concepts.md:151`, about models, not about a retro being written. The "retro" lines the new base adds (`git diff 19ec4d0..8f8f721`: the model defaults, the diagrams' texts, the correction rule) say nothing automatic.

## 6. Byte figures and the covering tests (Evidence 6)

Judged at e8f7fb0.

- Sizes, CRLF counted as LF: `references/topics` 384761 (figure 384_800), `references` 726297 (figure 726_300): each figure is the size rounded up to the next 100 bytes.
- Forge: `just check (ubuntu-latest)` at e8f7fb0 (run 51499519606, job 159154434606): `4896 passed, 71 skipped in 803.66s`. `just check (windows-latest, 1/2 and 2/2)` pass. These cover `test_batch_end.py`, `test_retro_draft.py`, `test_card_homes.py`, `test_help_topics.py` and `test_brief_bytes.py`; I ran no test in this pass.

Carried from d8243f0: the first pass ran those five files there (142 passed).

## 7. Diagrams, before and after (Evidence 7)

Judged at d8243f0, carried from d8243f0: the 7 pictured `.svg` files are the same before and after the move. `git diff --stat d8243f0 e8f7fb0 -- "docs/*.svg"` and `git diff --stat 19ec4d0 8f8f721 -- "docs/*.svg"` list only `how-chantier-works*.svg`, whose changes are `<desc>` text. So the 7 pairs in `<work>/verifier/evidence/` (`before-after.md`: `batch-flow`, `batch-flow-server`, `batch-lifecycle`, `cr-folder-lifecycle`, `cr-lifecycle`, `cr-lifecycle-simple`, `release-driver`) still show the head. No image is new or changed, so none was reopened.

The first look, each of the 14 images opened: no login name, no home folder, no local path beyond repository-relative ones; each pair shows the change its caption says, legible, with the new text inside its boxes. One wording to know: in `batch-lifecycle` after, "keeping, merging or dropping by default" reads as if all three were the default.

## Gates and checks at e8f7fb0

`gh pr checks 708`, PR head e8f7fb052b29a9c9420cf4b196c0e4467937b251:

| Check | State when read |
|---|---|
| `just scenario (ubuntu-latest)` | pass (run 51499519606, job 159154434496) |
| `just eval-dry-run` (ubuntu, windows) | pass |
| `just check (ubuntu-latest)` | pass |
| `just check` windows 1/2 and 2/2 | pass |
| `just check` macos 1/2 and 2/2 | pending |

- Long gate: the pipeline's `just scenario (ubuntu-latest)` job, green at this head. `handoff CR-664` records no local `gate` pass; I ran none.
- The local Windows `scenario` run was not made for this PR: `AGENTS.md` asks it of the top of a stack, and CR-664 has other CRs above it (`status`: CR-665 and later).
- The macOS jobs still pending are the Driver's to watch.
- For the closing, not judged here: `log CR-664` shows `pr-body.md` still naming d8243f0 in its proofs.

`git -C <wt> status --short --branch`: clean, on the CR's branch. No scratch project, board or background task was started in this pass.
