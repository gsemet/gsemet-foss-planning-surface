# CR-664 verification: VERIFIED

Head: d8243f0282d6eae7536bbd7faa9832f4b2d474cc

open: none

First full pass, PR 708, base `19ec4d0d4c14f5e401eebcbe253d15a7e3a8ef41`. Specification Evidence 1 to 7 are shown below. That a live Chief of Staff really asks and waits is not to be proved (specification), and was not.

Paths: `<wt>` the CR worktree, `<work>` the CR's `work/` folder, `<scratch>` = `<work>/scratch`, `<base-wt>` a detached worktree of the base at `<scratch>/b` (removed at the end).

## 1. The pause prints the new `next:` line and writes no retro (Evidence 1)

Judged at d8243f0, by the real CLI of `<wt>` on scratch git projects under `<scratch>`:

```
python -I <work>/verifier/pause_flow.py <wt> <scratch>/v merged-own merged-chief drop cancel released no-cr
```

All six endings print exactly:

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

Raw logs: `<scratch>/pause_flow.log` and `pause_flow2.log`. The first log's `cancel` and `released` sections failed on my script's ordering (`CR-103 waits for CR-101 working, CR-102 working`), not on the CR; the second log has the corrected runs.

The head's tests against the base's source (head's `test_batch_end.py` and `test_retro_draft.py` copied into `<base-wt>`, `chantier` imported from `<base-wt>`):

```
python -I <work>/verifier/base_tests.py <wt> <base-wt> skills/chantier/scripts/cli/tests/test_batch_end.py skills/chantier/scripts/cli/tests/test_retro_draft.py -k "end_of_the_last_cr or drafted_on_the_users_yes" -rf --tb=no
-> 12 failed, 42 deselected in 21.07s
```

The 7 of `test_batch_end.py` are `merged-chief`, `merged-own`, `released`, `cancel`, `drop`, and `offers_the_retro...[False]` and `[True]`. The reason, from the same run of `cancel` with `--tb=short`: the assert on the new line fails, the base having printed `next: the retro (with its critic), then offer the close (...)`.

## 2. The card test passes at head and fails against the base's cards (Evidence 2)

Judged at d8243f0. The other 5 of the 12 failures above are `test_a_retro_is_drafted_on_the_users_yes_and_only_their_picks_are_filed` for `foreman.md`, `topics/release-end.md`, `release-driver.md`, `topics/factory.md` and `topics/retro-route.md`, each against the base's card. At head they pass, within the run of claim 6.

## 3. Protective rules (Evidence 3)

Judged at d8243f0. `git diff 19ec4d0..d8243f0 -- docs/protective-rules.md` adds one row, R5: "A retro is drafted only on the user's yes, and a point is filed only on the user's pick", with three homes. `test_card_homes.py` passes (claim 6). No test reads the table's quoted homes, so I checked them myself:

```
python -I <work>/verifier/homes.py <wt>
-> quoted homes checked: 246; not found: 10
```

The three R5 homes are found. The 10 not found (A3, N4, P5/A5/D5/D6, N7 twice, P11 twice, C2, B15, C13) are the same 10 the script reported on `<base-wt>` (243 checked), so none is the CR's.

## 4. The topics and briefs read as one flow (Evidence 4)

Judged at d8243f0. `help retro` (with its critic topics), `retro-route`, `batch-pause`, `factory`, `batch-close`, `release-end`, `brief foreman` and `brief chief-of-staff` printed by `<wt>`'s code from a scratch project, all exit 0 (`python -I <work>/verifier/read_flow.py <wt> <scratch>/v/p0 <scratch>/read`; outputs in `<scratch>/read/`).

- `foreman.md`: "Send `final` with no retro, then idle ... Only on `[chief-of-staff→foreman] retro <batch>` (the user's yes) write the retro".
- `chief-of-staff.md`: "offer a retro (`help batch-pause`); on a yes order it, then present the kept points".
- `batch-pause.md`: "No: nothing is written. No answer: nothing is written".
- `retro.md`: "Draft a retro only once the user has said yes"; `retro-route.md`: "File only the user's picks: `$CHANTIER file` runs after the pick".
- `factory.md`, `batch-close.md`, `release-chief-after.md` ("no separate offer"), `concepts.md`, `status-layout.md` and `routing.md` agree.

No place has a retro written unasked or a point filed without a pick.

One wording to know, not a failure: the last bullet of `topics/retro-route.md`, unchanged by this CR, still names "a retro after a release" among the lists proposed "on your own". The new bullet above it, `retro.md` and `release-chief-after.md` settle it (kept points shown, only picks filed, drafted only on a yes), and the specification words it the same way.

## 5. No text says the retro is automatic (Evidence 5)

Judged at d8243f0. I searched "retro" in `skills/`, `docs/`, `README.md`, `evals/` (published results and release notes aside), `CONSTITUTION.md`, `CONTRIBUTING.md`, `scenario/`, both agent folders, and the diagrams' texts. No sentence says it is automatic. A second search:

```
git grep -n -I -i -E "retro.{0,60}(automatic|always|without asking|unasked|by itself|on its own)|(automatic|always|without asking|unasked|by itself).{0,60}retro" d8243f0 -- skills docs README.md evals CONSTITUTION.md CONTRIBUTING.md scenario agents com.github.copilot ":!evals/results" ":!docs/releases"
```

One match, `concepts.md:151` ("a new one runs on its own model"), which is about models, not about a retro being written.

## 6. Byte figures and the covering tests (Evidence 6)

Judged at d8243f0. These tests were run here because the CR changes what they cover (new tests, raised figures, edited cards).

```
uv run --no-sync --project <wt> python -m pytest -p no:cacheprovider --rootdir <wt> -c <wt>/pyproject.toml <tests>/test_batch_end.py <tests>/test_retro_draft.py <tests>/test_card_homes.py <tests>/test_help_topics.py <tests>/test_brief_bytes.py -q
-> 142 passed in 222.22s
```

Sizes measured at head (CRLF counted as LF): `references/topics` 384547, `references` 724662. The figures, 384_600 and 724_700, are those sizes rounded up to the next 100 bytes, the rule the test's comment states.

## 7. Diagrams, before and after (Evidence 7)

Before 19ec4d0, after d8243f0, both captured from git objects into `<work>/verifier/evidence/` (list, captions and command in `before-after.md`). Seven pairs: `batch-flow`, `batch-flow-server`, `batch-lifecycle`, `cr-folder-lifecycle`, `cr-lifecycle`, `cr-lifecycle-simple`, `release-driver`. The three `how-chantier-works*.svg` change only `<desc>`.

The look, each of the 14 images opened: no login name, no home folder, no local path beyond repository-relative ones. Each pair shows the change its caption says, legible, with the new text inside its boxes.

- One wording to know, not a failure: in `batch-lifecycle` after, "keeping, merging or dropping by default" reads as if all three were the default; the base said "keeps, merges or drops it, dropping by default".
- The Coder's captures in the CR's `evidence/diagrams/` were not judged; the pairs above replace them for this pass.
- PR 708's description carried no diagram image when I read it. A full pass does not judge it; the pairs have to be attached before the description's check.

## Gates and checks at d8243f0

`gh pr view 708 --json headRefOid,statusCheckRollup`, head d8243f0282d6eae7536bbd7faa9832f4b2d474cc:

| Check | State when read |
|---|---|
| `just scenario (ubuntu-latest)` | SUCCESS (run 51482145359, job 159097079731) |
| `just eval-dry-run` (ubuntu, windows) | SUCCESS |
| `just check (ubuntu-latest)` | SUCCESS |
| `just check` macos 1/2, windows 1/2 and 2/2 | in progress |
| `just check` macos 2/2 | queued |

- Long gate: the project's long gate is the pipeline's `just scenario (ubuntu-latest)` job, green at this head (above). `handoff CR-664` records no local `gate` pass; I ran none.
- The local Windows `scenario` run was not made for this PR. `AGENTS.md` asks it of the top of a stack, and CRs are still queued to join this one.
- The `check` jobs still running are the Driver's to watch; a red one that is the CR's is a new round.

`git -C <wt> status --short --branch`: clean, on the CR's branch. Scratch projects and `<base-wt>` removed; no board or background task was started.
