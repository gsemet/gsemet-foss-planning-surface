# CR-614 verify, after the clean rebase onto CR-611 49775d1

Head: 7c315408e9357dede05339d150109fb84dfd886b
Base: 49775d1cb04f3724ffa648e1b116952b452ce5a2 (`chantier/batch-35/cr-611-add-a-factory-alias-to-chief-of-staff`), one commit above it, 18 files. PR https://github.com/gsemet/chantier/pull/631, draft.
Move judged: 6481eb4 (base 8aab445) to 7c31540 (base 49775d1). The last pass (NOT VERIFIED at 6481eb4) failed on the description only.
`<wt>` is the CR's worktree.

## 0. The move changed nothing: holds (7c31540)

    git rev-parse HEAD origin/<CR branch>            -> 7c315408... twice
    git rev-parse 6481eb4^{tree} HEAD^{tree}         -> 97c4c06293f92aeb667d45d32e87b1455ea19443 twice
    git rev-parse 8aab445^{tree} 49775d1^{tree}      -> 9a8dc3e91def90972b779b00d0487c7020849eb7 twice
    git range-diff 8aab445..6481eb4 49775d1..HEAD    -> 1: 6481eb41 = 1: 7c315408
    git diff --stat 6481eb4 HEAD ; git diff --stat 8aab445 49775d1  -> both empty

Head and base trees are the same as at the last judgment, so claims 1 to 4 are carried.

## 1. The three test files pass; the new or replaced tests fail on the base's cards: holds

carried from 6481eb4: identical head and base trees (claim 0).

    uv run --locked --group dev pytest -q -rA -p no:cacheprovider <tests>/test_help_topics.py <tests>/test_brief_bytes.py <tests>/test_help_pages.py   (in <wt>)
    -> 85 passed in 47.31s

In a detached base worktree, with the head's `test_help_topics.py` copied over its own:

    uv run --locked --group dev pytest -q -p no:cacheprovider <tests>/test_help_topics.py
    -> FAILED test_every_topic_stays_within_its_figure   (extra 'verifier-description', 'inspector-audit')
    -> FAILED test_the_verifier_holds_the_look_of_an_image_itself
    -> FAILED test_the_audit_and_description_pages_are_in_their_cards
    -> 3 failed, 22 passed

## 2. Each row of the rules table is in its new home, none weakened: holds

carried from 4a72216: the files read were unchanged to 6481eb4 (`git diff --stat 4a72216 6481eb4 --` on them -> empty), and 6481eb4 and 7c31540 have the same tree.

I1-I7 `inspector.md:14-16`; V1-V11 `verifier.md:16-27`; L1-L3 `verifier.md:29`; S1 `floor.md:8`; S2 the cards' `Shell:` line; S3 `spec-writer.md:7`; S4 `topics/session-shell.md:16`.

At this head, `git grep -nE "inspector-audit|verifier-description" HEAD -- . ':!evals/results'` -> one hit, the new test (`test_help_topics.py:307`).

## 3. Help listings: holds

carried from 6481eb4: identical tree.

    help --for verifier  -> commands line, worker-shell, verifier-scratch, verifier-delta-matrix, verifier-before-after
    help --for inspector -> commands line, worker-shell only
    help inspector-audit -> error: no topic inspector-audit; exit 2
    help verifier-description -> error: no topic verifier-description; exit 2
    help pr-images --host claude -> the whole page, roles (cr-driver, stack-driver, qa-driver, release-driver)
    git diff --stat 8aab445 6481eb4 -- skills/chantier/references/topics/pr-images.md -> empty
    git diff --stat 8aab445 6481eb4 -- '*.py' ':!skills/chantier/scripts/cli/tests' -> empty (no CLI code)

At this head, `git grep -n 'help worker-shell' HEAD -- skills/chantier/references` -> the ten worker cards with the new "read ... before" ending, and `review-step.md:5` with "rare:", which the PR lists as a known gap.

## 4. The sizes the PR states: holds

carried from 6481eb4: identical head and base trees.

| what | at base | at head | PR |
|---|---|---|---|
| Verifier brief (`test_brief_bytes.py -rA`) | 6545 | 8555 | 6545 / 8555 |
| Inspector brief (same) | 4562 | 5500 | 4562 / 5500 |
| `help worker-shell --host claude`, CR stripped, `wc -c` | 1933 | 1492 | 1933 / 1492 |

## 5. Long gate and CI: holds (7c31540)

Gate log `work/gates/20261210-184213.log`, first line: `gate CR-614 branch chantier/batch-35/cr-614-put-the-pages-every-worker-reads-into-it head 6481eb412a7358cba5f3f695e53d367146d1cfd7`; last line: `result: pass at 6481eb412a7358cba5f3f695e53d367146d1cfd7` (`$ just scenario`; WARN budgets only).
`chantier handoff CR-614`: `[x] long gate passed carried from 6481eb4 (clean rebase onto chantier/batch-35/cr-611-add-a-factory-alias-to-chief-of-staff), across CR-610, CR-611`. No gate run by me.

`gh api repos/gsemet/chantier/commits/7c315408.../check-runs`, and `gh pr checks 631`:

    just scenario (ubuntu-latest)          success  2026-12-10T18:22:54Z
    just check (ubuntu-latest)             success  18:20:06Z
    just check (windows-latest, 1/2)       success  18:21:49Z
    just check (windows-latest, 2/2)       success  18:13:30Z
    just eval-dry-run (ubuntu-latest)      success  18:14:22Z
    just eval-dry-run (windows-latest)     success  18:11:35Z
    just check (macos-latest, 1/2 and 2/2) pending when read (macOS never fails the run)

## 6. PR description as posted: holds (7c31540)

`gh api repos/gsemet/chantier/pulls/631 --jq .body` against `work/pr-body.md`: only a trailing newline differs. `gh pr view 631`: head 7c31540, base the CR-611 branch, draft, one commit, 18 files.

- Renders (`body_html`): headings, list, table, Details fold, checkboxes. No image, so no look to give.
- Matches the diff (`git diff HEAD^ HEAD`): the Inspector and Verifier card sections, the two pages deleted, `worker-shell` trimmed, the ten cards, the two Verifier pages, `topics.json`, the two test files.
- Proof of the checked boxes: tests, claim 1. Local gates, claim 5 (carried from 6481eb4). Review: `chantier log CR-614` 17:42:07Z `move 4a72216..6481eb4 (restack) inspector approved at 6481eb4`, then 18:05:11Z `carry head=7c315408... gate_from=6481eb41...` and 18:05:39Z `restack: judged at 7c31540`; patch unchanged (claim 0). CI, claim 5. `Verified at` is unchecked, as it should be before this verdict.
- Gaps: `review-step.md` (claim 3) and the `UNVERIFIED:` saving are both listed.
- Decisions: the Autonomous one matches claim 4 (8555 - 6545 = 2010 bytes); the Human one matches `02-answers.md` cards-pages-Q1. No `issue:` ticket.

Wording faults (they leave the verdict): the two carried lines name no earlier SHA.

Wording: Test plan: "Local gates at `7c31540`: `just scenario` on Windows: pass (carried: clean rebase, the patch unchanged)" -> "Local gates at `7c31540`: `just scenario` on Windows: pass (carried from `6481eb4`: clean rebase, the patch unchanged)"
Wording: Test plan: "Review: approved at `7c31540` (carried: clean rebase, the patch unchanged)" -> "Review: approved at `7c31540` (carried from `6481eb4`: clean rebase, the patch unchanged)"

Once this verdict is recorded, `Verified at `7c31540`` can be checked.

## For the Driver, not the CR's claims

- I started no background task.

VERIFIED
