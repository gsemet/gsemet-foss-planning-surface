# CR-614 verify, first pass

Head: 4a72216e453b44f5b331cc29efd431f258b14b73
Base: ad127fddb9c5d0ccb96f10e82a14fac4d4d45bc3 (one commit above it). PR https://github.com/gsemet/chantier/pull/631.
Paths: `<wt>` is the CR's worktree, `<base>` a detached worktree of the base under `scratch:` (removed at the end).
Every claim below is judged at 4a72216.

## 1. The three test files pass; the new or replaced tests fail on the base's cards: holds

At 4a72216, in `<wt>`:

    uv run --locked --group dev pytest -q -rA -p no:cacheprovider <tests>/test_help_topics.py <tests>/test_brief_bytes.py <tests>/test_help_pages.py
    -> 83 passed in 88.88s

On the base's cards: `git worktree add --detach <base> ad127fdd`, the head's `test_help_topics.py` copied over the base's, run there:

    uv run --locked --group dev pytest -q -p no:cacheprovider skills/chantier/scripts/cli/tests/test_help_topics.py
    -> FAILED test_every_topic_stays_within_its_figure   (extra topics 'inspector-audit', 'verifier-description')
    -> FAILED test_the_verifier_holds_the_look_of_an_image_itself   (phrase "both the login name and ..." not in the base's verifier.md)
    -> FAILED test_the_audit_and_description_pages_are_in_their_cards   (assert 'inspector-audit' not in topics)
    -> 3 failed, 20 passed in 55.17s

These are the one new test, the one replaced test and the figure test.

## 2. Each row of the rules table is in its new home, none weakened: holds

An inline Python search of the shipped files at 4a72216, one phrase per row (output `file:line`):

    I1-I5 pr-body, template, 02-answers, missing blocking, failed item: inspector.md:14
    I6 matrix: inspector.md:15        I7 move: inspector.md:16
    V1 claim: verifier.md:16   V2 render: 17   V3 differs: 18   V4 unproven: 19   V5 gap: 20
    V6 decision/ticket: 21     V7 Review box: 22   V8 image/project rule: 23   V9 wording faults: 25
    V10 only the description: 27   V11 cancel: 27
    L1 username two forms, L2 home folder, L3 image and recapture: verifier.md:29
    S1 cannot run is a stop: floor.md:8   S2 Shell line: verifier.md:52
    S3 Write tool, worker: spec-writer.md:7   S4 Write tool, sessions: topics/session-shell.md:16
    cards with the new ending: 10 of 10

I also compared each old page with its new text (`git diff ad127fdd HEAD -- skills/chantier/references`): the conditions and verdicts are the same. `pr-template.md:102` holds the "Blocking:" line the Inspector's card now names.

Condensed wording, judged not a weakening:
- "a recorded proof with no SHA shown" is now "a proof with no SHA shown"; "(bullet or section missing)" after "a gap is left out" is gone.
- The look drops the definition of a made-up path and "rewrite its paths in the capture or do not keep it"; "capture again with made-up paths, keeping none meanwhile" and floor 8 hold the rule.
- `worker-shell` no longer says "never in a shell variable"; the specification's table gives that row to the `Shell:` line, which says "`$CHANTIER` whole". `session-shell` still says it for sessions.

`references/review-step.md` still ends "rare: `help worker-shell`" (`git grep -c` -> 1); the PR lists it as a known gap.

## 3. Help listings, this worktree's CLI (`uv run --no-sync --project <wt> chantier ...`): holds

    help --for verifier  -> exit 0: commands line, then worker-shell, verifier-scratch, verifier-delta-matrix, verifier-before-after
    help --for inspector -> exit 0: commands line, then worker-shell only
    help inspector-audit -> error: no topic inspector-audit; nothing printed
    help verifier-description -> error: no topic verifier-description
    help pr-images --host claude -> the whole page (title and its six bullets), roles (cr-driver, stack-driver, qa-driver, release-driver)
    git diff --stat ad127fdd HEAD -- skills/chantier/references/topics/pr-images.md -> empty (unchanged)

## 4. The sizes the PR states: holds

| what | at ad127fdd | at 4a72216 | PR |
|---|---|---|---|
| Verifier brief (`test_brief_bytes.py -rA`) | 6545 | 8555 | 6545 / 8555 |
| Inspector brief (same) | 4562 | 5500 | 4562 / 5500 |
| `help worker-shell --host claude`, LF, `wc -c` | 1933 | 1492 | 1933 / 1492 |

## 5. Long gate and CI at the head: holds

`gh api repos/gsemet/chantier/commits/4a72216e.../check-runs`:

    just scenario (ubuntu-latest)  completed success  4a72216  2026-12-10T16:56:18Z

`gh pr checks 631`: all 8 checks `pass` (both macOS, both Windows and ubuntu `just check`, both `eval-dry-run`, `scenario`). An earlier read in this pass still showed macOS 1/2 pending.
`handoff CR-614`: PR head 4a72216, "long gate passed" box unchecked (no local pass). No local Windows gate was run: the Driver's prompt says none is owed (stack batch, CR not the top), and AGENTS.md names the pipeline's job as the long gate.

## 6. PR description as posted: holds, with wording notes

- Posted body equals `work/pr-body.md` (`diff` -> no difference); `body_html` renders the headings, the table, the lists, the Details fold and the checkboxes; no image, so no look to give. Draft, head 4a72216.
- Deliverables, Changes, Impacts match the diff (18 files: 10 cards' `Shell:` ending, the two cards' new text, two pages deleted, three pages and `topics.json`, two tests). No CLI code changed.
- Summary "read the same help pages": `evals/results/cost-real-foreman-2026-12-09-run11.json` `help_topics`: verifier-description 18, pr-images 17, worker-shell 16, inspector-audit 11.
- The saving is marked **UNVERIFIED**; the `review-step.md` gap is listed; the missed 1.5 KB target is in Autonomous decisions. No `issue:` line, so no ticket owed. Human decision matches `02-answers.md`.
- Review box checked: `log CR-614` holds "r1 approved at ad127fdd..., committed as 4a72216e".
- Nothing can be seen (instructions and tests only), so no screenshot is asked.

Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] New or changed tests (they fail on the previous code)"
Wording: Test plan: "- [x] CI green at `4a72216` (one macOS shard, which never fails the run here, still pending when read)" -> "- [x] CI green at `4a72216`"
Wording: Test plan: "- [ ] Verified at: not yet" -> "- [x] Verified at `4a72216`"
Wording: Human decisions: "The scope is the first part of the card recheck's plan, nothing more." -> "The user asked for this cleanup now; its scope is to move the pages every worker reads into their cards, nothing more."

## Not the CR's claims, for the Driver

- The Coder's stray script `chantier.worktrees/.cr614_edit.py`, outside every `writes:` folder, is still there (`ls -la`: 1390 bytes). I did not touch it.
- PR 631's base is `main`; if it later joins the stack as its top, AGENTS.md then asks a local long gate of the top.

VERIFIED

## Description pass (posted body, head unchanged)

Judged at 4a72216e453b44f5b331cc29efd431f258b14b73 (`git rev-parse HEAD`, clean status; `gh pr view 631` headRefOid the same, base `main`, 1 commit, 18 files).

- `gh api repos/gsemet/chantier/pulls/631 --jq .body` against `work/pr-body.md`: only a trailing newline differs.
- `body_html`: headings, table, lists, Details fold and checkboxes render; no image.
- The 4 Wording lines of section 6 are applied as written. "The user asked for this cleanup now" matches `02-answers.md` cards-pages-Q1.
- Boxes: new tests (section 1); Review at 4a72216 (`log CR-614`: "r1 approved at ad127fdd..., committed as 4a72216e"); Verified at 4a72216 (`log CR-614`: verdict VERIFIED, 17:22:33Z); CI green (`gh pr checks 631`: all 8 checks `pass`, both macOS shards included, exit 0). Local gates and Evidence stay unchecked, each saying none.
- No new wording fault. Verdict: the description holds.

VERIFIED
