# CR-614 verify, after the restack

Head: 6481eb412a7358cba5f3f695e53d367146d1cfd7
Base: 8aab445b25174454bc9459087df92beaf264a971 (`chantier/batch-35/cr-611-add-a-factory-alias-to-chief-of-staff`), one commit above it, 18 files. PR https://github.com/gsemet/chantier/pull/631, draft.
Move judged: 4a72216 (base ad127fdd) to 6481eb4 (base 8aab445), restack with a resolved conflict. The previous full pass was VERIFIED at 4a72216.
Paths: `<wt>` is the CR's worktree, `<base>` a detached worktree of 8aab445 under `scratch:` (removed at the end).

`git range-diff ad127fdd..4a72216 8aab445..6481eb4`: the CR's patch changed only in `test_brief_bytes.py` (docstring and context figures) and `test_help_topics.py` (`_FIGURES`: `lease=3269`, `conflicts=5073`, `factory=5137` from the base), plus context.

## 1. The three test files pass; the new or replaced tests fail on the new base's cards: holds (judged again, 6481eb4)

In `<wt>`:

    uv run --locked --group dev pytest -q -rA -p no:cacheprovider <tests>/test_help_topics.py <tests>/test_brief_bytes.py <tests>/test_help_pages.py
    -> 85 passed in 47.31s

In `<base>`, with the head's `test_help_topics.py` copied over its own (restored after):

    uv run --locked --group dev pytest -q -p no:cacheprovider <tests>/test_help_topics.py
    -> FAILED test_every_topic_stays_within_its_figure   (extra 'verifier-description', 'inspector-audit')
    -> FAILED test_the_verifier_holds_the_look_of_an_image_itself
    -> FAILED test_the_audit_and_description_pages_are_in_their_cards
    -> 3 failed, 22 passed

## 2. Each row of the rules table is in its new home, none weakened: holds

carried from 4a72216: the move changed none of the files read. `git diff --stat 4a72216 6481eb4 --` on `inspector.md`, `verifier.md`, `floor.md`, `spec-writer.md`, `topics/session-shell.md`, `topics/worker-shell.md`, `topics/pr-images.md`, `review-step.md` and the other worker cards -> empty.

I1-I7 `inspector.md:14-16`; V1-V11 `verifier.md:16-27`; L1-L3 `verifier.md:29`; S1 `floor.md:8`; S2 the cards' `Shell:` line; S3 `spec-writer.md:7`; S4 `topics/session-shell.md:16`.

Judged again at 6481eb4, since the base brought new pages: `git grep -nE "inspector-audit|verifier-description" HEAD -- . ':!evals/results'` -> one hit, the new test (`test_help_topics.py:307`). No doc row or new page names a removed page.

## 3. Help listings (judged again, 6481eb4)

`uv run --no-sync --project <wt> chantier ...`:

    help --for verifier  -> commands line, worker-shell, verifier-scratch, verifier-delta-matrix, verifier-before-after
    help --for inspector -> commands line, worker-shell only
    help inspector-audit -> error: no topic inspector-audit; exit 2
    help verifier-description -> error: no topic verifier-description; exit 2
    help pr-images --host claude -> the whole page, roles (cr-driver, stack-driver, qa-driver, release-driver)
    git diff --stat 8aab445 HEAD -- skills/chantier/references/topics/pr-images.md -> empty

`git grep -n 'rare: `help worker-shell`' HEAD` -> `references/review-step.md:5` only, which the PR lists as a known gap.
`git diff --stat 8aab445 HEAD -- '*.py' ':!skills/chantier/scripts/cli/tests'` -> empty: no CLI code.

## 4. The sizes the PR states: holds (judged again, 6481eb4)

| what | at 8aab445 | at 6481eb4 | PR |
|---|---|---|---|
| Verifier brief (`test_brief_bytes.py -rA`) | 6545 | 8555 | 6545 / 8555 |
| Inspector brief (same) | 4562 | 5500 | 4562 / 5500 |
| `help worker-shell --host claude`, CR stripped, `wc -c` | 1933 | 1492 | 1933 / 1492 |

## 5. Long gate and CI at the head: holds (6481eb4)

`gh api repos/gsemet/chantier/commits/6481eb41.../check-runs`:

    just scenario (ubuntu-latest)          success  2026-12-10T17:35:17Z
    just check (ubuntu-latest)             success  17:37:52Z
    just check (windows-latest, 1/2)       success  17:37:25Z
    just check (windows-latest, 2/2)       success  17:40:30Z
    just eval-dry-run (ubuntu-latest)      success  17:29:54Z
    just eval-dry-run (windows-latest)     success  17:33:58Z
    just check (macos-latest, 1/2 and 2/2) in_progress when read (macOS never fails the run)

`status`: "long gate owed: none"; CR-614 is not the top of the mergeable part (CR-611 is). No local gate run.

## 6. PR description as posted: FAILS (judged again, 6481eb4)

`gh api repos/gsemet/chantier/pulls/631 --jq .body` against `work/pr-body.md`: only a trailing newline differs. It was last posted at 4a72216. `gh pr view 631`: head 6481eb4, base the CR-611 branch, draft, 18 files, 1 commit.

`grep -n 4a72216 work/pr-body.md`:

    53:- [ ] Local gates at `4a72216`: None: the PR's CI is the pre-push gate
    55:- [x] Review: approved at `4a72216`
    56:- [x] Verified at `4a72216`
    57:- [x] CI green at `4a72216`

The restack moved the head past all four: 4a72216 is not in 6481eb4's history (`ship` at 17:27:18Z says the same, `off:`). Three are checked boxes whose proof the head moved past, and the card makes that `NOT VERIFIED`. The patch changed (conflict resolved), so no carry applies. `log CR-614` holds no inspector pass at 6481eb4.

The rest holds: the body renders (`body_html`: headings, table, Details fold, checkboxes; no image, so no look to give); Summary, Deliverables, sizes, Known gaps, `UNVERIFIED` saving, Autonomous and Human decisions match the diff and claims 1-4; no `issue:` line.

To fix (description only; no code change, no round), then a short description pass:

    - [ ] Local gates at `6481eb4`: None: the PR's CI is the pre-push gate
    - [ ] Review: not yet at `6481eb4`          (checked and "approved at" only with a note of a pass on the move)
    - [ ] Verified at: not yet                  (checked at 6481eb4 once a pass says VERIFIED)
    - [x] CI green at `6481eb4`

## For the Driver, not the CR's claims

- The Coder's stray script `C:/Users/gaeta/Projets/chantier.worktrees/.cr614_edit.py`, outside every `writes:` folder, is still there (1390 bytes). I did not touch it.
- My background task `gh pr checks 631 --watch` (bg0lmvhpl) was stopped with `TaskStop` ("Successfully stopped").

NOT VERIFIED
