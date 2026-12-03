# Verification of CR-559 (PR 544)

Section 8 (the last) re-judges the restack onto CR-558 at 23187bd; sections 1-7 keep their SHA and are carried in section 8. Earlier: re-judged at 55215b4 after one move since the judgment at 4e8ff0d: `git diff 4e8ff0d..55215b4 --stat` is `release-driver.md | 2 +-` and `stack-driver.md | 2 +-` only (the long-wait bullet of each). Claims 1 to 5 below, dated 4e8ff0d, were redone at 55215b4: see section 7, which supersedes their SHA. Origin/main is still 55ae4bba (the merge-base).

Head: 23187bd33976af8d51900b3f944de87b2e977e46

Method: the worktree's own CLI (`uv run --no-sync --project <worktree>/skills/chantier/scripts/cli chantier ...`). The base is origin/main at 55ae4bba (also the merge-base); its plugin files were extracted with `git archive origin/main skills/chantier` and read through `--skill`, so the same CLI code printed the "before" text. `git diff origin/main...HEAD --stat -- skills/chantier/scripts/cli/src` is empty: no CLI code changed. Outputs are in `work/verifier/evidence/` (`t3code/`, `claude/`, `copilot/` at the head; `main-<host>/` at origin/main).

## 1. `help <topic> --host t3code` prints the bounded poll, none of the old words (judged at 4e8ff0d)

Command, for each of `ci`, `ci-beside-gate`, `stack-gate`, `stack-make`, `trouble-gate`: `chantier help <topic> --host t3code` (all exit 0).
`grep -n -i -E "wakes you|end your turn|end the turn|in its own background shell" evidence/t3code/*.txt` printed nothing (rc=1). `grep -i wake` finds nothing either.
Reading: `ci` prints `ci-wait-t3code.md` ("wait inside your turn, a bounded poll at a time ... one command that waits for the checks and returns, in the foreground, with the shell tool's longest timeout ... `gh pr checks <pr> --watch`, `glab ci status --live` ... PowerShell 5.1 and Git Bash ... A return by the tool's timeout is no result ... stop it by its id ... read the list of checks at the pushed head"). `ci-beside-gate` prints `ci-beside-gate-t3code.md` (CI first, then the gate, one after the other; outcomes kept: pipeline job as gate, red CR job with `gate <cr> --stop`, infra failure, failed gate, both done, early push, Known gaps bullet). `stack-gate` and `stack-make` print `stack-gate-t3code.md` (lease hold again after each return of the shell tool; "the CLI has no command that waits on a running gate"). `trouble-gate` prints `trouble-gate-t3code.md` ("A thread that completed is not woken ..."). For comparison, the same grep on origin/main's t3code output matched 2 lines in `ci`, 1 in `ci-beside-gate`, 1 in `trouble-gate`.
"The CLI has no command that waits on a running gate": `chantier gate --help` lists only `--stop`, `--first`, `--lease`, `--epoch`, `--batch`; no wait option. True.

## 2. claude and copilot print today's text (judged at 4e8ff0d)

`diff evidence/main-<host>/<topic>.txt evidence/<host>/<topic>.txt` for host in claude, copilot and topic in the five:
- `ci-beside-gate`, `stack-gate`, `stack-make`, `trouble-gate`: IDENTICAL on both hosts.
- `ci`: the only difference on both hosts is the marker lines (`2c2 --- references/topics/ci.md --- / --- references/topics/ci-wait.md ---` and one added marker `--- references/topics/ci.md ---` at line 6); every text line is unchanged and in the same order.

## 3. `host end-turn-background` with `T3CODE_THREAD_ID` set (judged at 4e8ff0d)

Command: `T3CODE_THREAD_ID=verifier-probe chantier host end-turn-background` (rc=0), saved as `evidence/host-end-turn-background-t3code.txt`:

```
host: t3code (this session)
end-turn-background: End a subagent's turn with nothing running in the background (untested)
  A thread that completed is not woken by its background task: the command's end and its printed lines reach no one.
  Never end the turn on a background wait: wait inside it with a bounded poll (`help ci`); stop your own background tasks before the final answer.
  Follow `delegate_task`'s completion notice instead of polling with `task_status`.
  This path was never tried for real here.
```

Three means, each at most 160 characters, mark `untested` kept, the sentence printed. `git diff --stat origin/main...HEAD -- skills/chantier/references/hosts/` shows `t3code.json | 3 ++-` only: the claude and copilot rows are not in the diff.

## 4. Shared cards (judged at 4e8ff0d)

`grep -n -i -E "end of the command wakes you|in its own background shell"` on `cr-driver.md`, `stack-driver.md`, `release-driver.md`, `topics/session-shell.md`, `topics/conflicts-early-push.md`: no match in any. (The wider pattern "wakes you|end your turn" hits only unrelated lines already on main: "Never end your turn to wait for a child/worker", and the `$CHANTIER` stop "end your turn with its error".)
Pointers: `cr-driver.md` line 13 and `release-driver.md` line 9 hold "`$CHANTIER host end-turn-background` and `help ci`"; `stack-driver.md` line 12 holds "`host end-turn-background`, `help ci` and `help stack-gate`".
Diff of those five files: one line each reworded as the specification gives (and `session-shell.md`'s clause replaced by "(`help ci`)", `conflicts-early-push.md`'s "side by side, each in its own background shell" replaced by "as `help ci-beside-gate` says").
Observation, not a failure: file sizes on main vs head are cr-driver 5178 -> 5159, release-driver 4850 -> 4876, stack-driver 4990 -> 5021 bytes. The specification asks each line to get shorter; two lines are slightly longer. The caps are held: `uv run --locked --group dev pytest -q skills/chantier/scripts/cli/tests/test_help_topics.py test_host_rows.py test_brief_bytes.py` at the head: `102 passed in 25.15s`.

## 5. Proof file `## end-turn-background` (judged at 4e8ff0d)

`grep -n -A14 "^## end-turn-background" docs/proofs/t3code.md` (lines 266-276): keeps "Untested."; "Seen (eval run 6, T3 Code): a Driver that ended its turn on a background CI wait was not woken when the command ended; the notice "Background shell command didn't finish before the previous session ended" was lost, three times in one Driver."; "Not tried: another T3 Code version; a background task that ends while its parent is still in a turn."; "Not tried: `t3_background_wait`. The cards do not name it; they say to poll only." The heading is unchanged. Covered by the new `test_the_t3code_turn_never_ends_on_a_background_wait_and_its_proof_says_what_was_seen` (passed in the run of claim 4).

## 6. PR body against the diff (judged at 4e8ff0d)

`gh pr view 544 --json headRefOid,isDraft,baseRefName`: `4e8ff0d5f9840d9c3dfe0bda2ac92376ca5bb660`, draft, base main. The Deliverables table, the host-map diagram, "Changes" and "Autonomous decisions" match the diff (17 files; `ci.md` loses its title and wait paragraph to `ci-wait.md`; `scenario/README.md` names the renamed test `test_every_topic_resolves_on_every_host`, matching the diff). "Grade 1, no CLI code": `git diff origin/main...HEAD --stat -- skills/chantier/scripts/cli/src` is empty. The claim that `gate` has no wait command is true (claim 1). CI: `gh pr checks 544`: macos, ubuntu, windows `just check`, `just eval-dry-run` and `just scenario (ubuntu-latest)` all pass.
Not re-run by me: the Driver's hand proof (shell tool's timeout at 5 s on a 40 s command, PowerShell 5.1 and Git Bash); the PR reports it with its limits (not `gh pr checks --watch` itself, no Linux or macOS) in Known gaps. The PR's `Verified at <sha7>` box and the long-gate line are the steering session's.

## Not claimed

- The local Windows long gate (`gate CR-559 scenario`) at this head: the Driver's run is in progress (log `20261202-220620.log`, `gates (github): 176/176 checks` so far, waiting earlier on CR-558's gate); I started none. It owes its pass before `handback ready`; this note does not cover it.
- A real T3 Code run of the bounded poll: the row stays `untested`, as the specification says.

## 7. Delta 4e8ff0d..55215b4, evidence plan redone at 55215b4 (judged at 55215b48a90abbded9fb8ae9ff5a7fafadda8656)

Method as above (worktree's CLI, `--no-sync`); outputs in `work/verifier/evidence/head2/`.

a. The five pages on three hosts (claims 1 and 2). Command: `chantier help <topic> --host <t3code|claude|copilot>` for `ci`, `ci-beside-gate`, `stack-gate`, `stack-make`, `trouble-gate`: 15 runs, all rc=0.
 - t3code: `grep -n -i -E "wakes you|end your turn|end the turn|in its own background shell" head2/t3code/*.txt` printed nothing (rc=1).
 - claude and copilot: `diff main-<host>/<topic>.txt head2/<host>/<topic>.txt`: IDENTICAL for `ci-beside-gate`, `stack-gate`, `stack-make`, `trouble-gate`; `ci` differs only by the marker lines (`2c2` `ci.md` -> `ci-wait.md`, and one added `--- references/topics/ci.md ---` at line 6), as at 4e8ff0d.
 - `cmp evidence/<host>/<topic>.txt evidence/head2/<host>/<topic>.txt` (the 4e8ff0d outputs): byte-identical for all 15, as expected since the move touches neither topics nor `topics.json`.
 - The remaining `in its own background shell` hit in the cards, `references/topics/ci-beside-gate.md:4`, is the claude and copilot page (`topics.json` lines 223-225: claude and copilot -> `ci-beside-gate.md`, t3code -> `ci-beside-gate-t3code.md`); `git diff origin/main...HEAD --stat -- skills/chantier/references/topics/ci-beside-gate.md` is empty, so it is today's text, which claim 2 requires unchanged.

b. Host row. `T3CODE_THREAD_ID=verifier-probe chantier host end-turn-background` rc=0, `head2/host-end-turn-background-t3code.txt`: the same four lines as at 4e8ff0d (`untested` kept, the sentence "This path was never tried for real here." printed); the only difference is the header word, `(batch-33)` instead of `(this session)`, from passing `--batch` this time. `git diff --stat origin/main...HEAD -- skills/chantier/references/hosts` is `t3code.json | 3 ++-`.

c. Cards free of the old words. `grep -rn -i -E "end of the command wakes you|in its own background shell" skills/chantier/references/*.md references/topics/*.md references/topics.json references/hosts/*.json`: one hit only, `topics/ci-beside-gate.md:4` (claude and copilot, unchanged vs main, above). None in `cr-driver.md`, `stack-driver.md`, `release-driver.md`, `session-shell.md`, `conflicts-early-push.md`.

d. Proof file. `sed -n 262,280p docs/proofs/t3code.md` at the head: `## end-turn-background` still reads "Untested.", keeps the eval run 6 observation, "Not tried: another T3 Code version ...", "Not tried: `t3_background_wait` ...". `git diff 4e8ff0d..55215b4 --stat` names no `docs/` file. `uv run --locked --group dev pytest -q skills/chantier/scripts/cli/tests/test_help_topics.py test_host_rows.py test_brief_bytes.py` at 55215b4: `102 passed in 13.80s` (includes `test_the_t3code_turn_never_ends_on_a_background_wait_and_its_proof_says_what_was_seen` and the brief byte caps).

e. Sizes against origin/main (`git show origin/main:<file> | wc -c` against `wc -c` in the worktree), the delta's own request:
 - `stack-driver.md`: main 4990 -> head 4988 bytes (smaller by 2).
 - `release-driver.md`: main 4850 -> head 4843 bytes (smaller by 7).
 This supersedes the observation of claim 4 (head 5021 and 4876 at 4e8ff0d, both larger than main): both are now smaller.
 Pointers kept: `stack-driver.md:12` is "- A long wait: `$CHANTIER lease stack hold --lease <n>`, then `help ci`, `help stack-gate`, `host end-turn-background`." (help ci, help stack-gate, host end-turn-background); `release-driver.md:9` is "- A long wait: `$CHANTIER lease <cr> hold --lease <n>`, then `help ci` and `host end-turn-background`." (help ci, host end-turn-background). The diff of the move changed only these two lines; the lease-hold command is intact in both. `stack-driver.md` dropped the "(a gate, CI)" parenthesis; `help ci` and `help stack-gate` still name both waits.

f. PR and gate. `gh pr view 544 --json headRefOid,isDraft` -> `55215b48a90abbded9fb8ae9ff5a7fafadda8656`, draft. `gh pr checks 544`: macos, ubuntu, windows `just check`, `just eval-dry-run`, `just scenario (ubuntu-latest)` all pass. Local long gate: `work/gates/20261202-223205.log`, first line `gate CR-559 branch chantier/batch-33/cr-559-t3-code-no-turn-ends-on-a-background-wai head 55215b48a90abbded9fb8ae9ff5a7fafadda8656`, last line `result: pass at 55215b48a90abbded9fb8ae9ff5a7fafadda8656` (I ran no gate). `git diff origin/main...HEAD --stat -- skills/chantier/scripts/cli/src` is empty: no CLI code.

## Not claimed (at 55215b4)

A real T3 Code run of the bounded poll (the row stays `untested`); the Driver's hand proof of the shell tool's timeout (reported in the PR's Known gaps); the PR's `Verified at` box, the steering session's.

## 8. Restack onto CR-558 (judged at 23187bd33976af8d51900b3f944de87b2e977e46)

Move: base origin/main (old head 55215b4, range 55ae4bba..55215b4) onto CR-558's branch (3ea9909); new head 23187bd, range 3ea9909..23187bd. Outputs in `work/verifier/evidence/head3/`.

a. The patch is the same. `git range-diff 55ae4bba..55215b4 3ea9909..23187bd`: both commits show `!` with only context lines changed in `stack-driver.md` (CR-558's "Start each worker with the agent and model of the `Team:` line..." line, now context where the old range showed "A PR you move stays a draft..."). `git diff -U0 55ae4bba 55215b4` and `git diff -U0 3ea9909 23187bd`, keeping only +/- lines: `diff head3/old.txt head3/new.txt` printed nothing (SAME_CHANGED_LINES, 151 lines each). `git diff --stat 3ea9909 23187bd`: 17 files, 132 insertions, 19 deletions, as before; `-- skills/chantier/scripts/cli/src` empty (no CLI code). `git status --short` empty.

b. Files the move touched, at 23187bd. `stack-driver.md:13` "- A long wait: `$CHANTIER lease stack hold --lease <n>`, then `help ci`, `help stack-gate`, `host end-turn-background`."; `release-driver.md:9` "- A long wait: `$CHANTIER lease <cr> hold --lease <n>`, then `help ci` and `host end-turn-background`."; `cr-driver.md:13` points to `host end-turn-background` and `help ci`. `grep -rn -i -E "end of the command wakes you|in its own background shell"` over the cards, topics, topics.json and hosts: one hit, `topics/ci-beside-gate.md:4`, the claude and copilot page, unchanged vs main. Sizes: stack-driver 5465 bytes at head and at its base 3ea9909 (`git show 3ea9909:... | wc -c` 5465): the long-wait line is shorter and CR-558's own growth on that file is the base's; release-driver 4892 (main 4850 at the old base: CR-558 added to it too). The spec's caps (cr 8,200, release 7,600, stack 7,400) hold: `test_brief_bytes.py` passed (below). Observation: against the new base the byte total of stack-driver.md is unchanged, not smaller; the line-level change of the spec (each shared line host-neutral) is as at 55215b4.

c. Help pages, 15 runs (`chantier help <topic> --host <t3code|claude|copilot>`, topics ci, ci-beside-gate, stack-gate, stack-make, trouble-gate), all rc=0. `grep -n -i -E "wakes you|end your turn|end the turn|in its own background shell" head3/t3code/*.txt`: no match (rc=1). `cmp evidence/head2/<host>/<topic>.txt evidence/head3/<host>/<topic>.txt`: byte-identical for all 15 (the outputs at 55215b4 and at 23187bd are the same). claude and copilot against origin/main: `ci-beside-gate`, `stack-gate`, `stack-make`, `trouble-gate` identical; `ci` differs only by the marker lines (2c2, one added marker at line 6), as in claim 2.

d. Host row. `T3CODE_THREAD_ID=verifier-probe chantier host end-turn-background` rc=0 (`head3/host.txt`): the same four lines as in claim 3 plus "This path was never tried for real here." with `(untested)` kept. `git diff --stat 3ea9909 HEAD -- skills/chantier/references/hosts`: `t3code.json | 3 ++-` only. Proof file: `git diff --stat 3ea9909 HEAD -- docs/proofs` 9 insertions, 1 deletion in `docs/proofs/t3code.md` (claim 5 unchanged; the guarding test passes).

e. Tests. `uv run --locked --group dev pytest -q skills/chantier/scripts/cli/tests/test_help_topics.py skills/chantier/scripts/cli/tests/test_host_rows.py skills/chantier/scripts/cli/tests/test_brief_bytes.py` at 23187bd: `102 passed in 25.87s` (includes the t3code proof test, the three-host topic resolution and the brief byte caps).

f. PR and gates. `gh pr view 544 --json headRefOid,isDraft,baseRefName`: `23187bd33976af8d51900b3f944de87b2e977e46`, draft, base `chantier/batch-33/cr-558-...` (the stack's base after the restack). `gh pr checks 544` at this moment: `just check (ubuntu-latest)` and `just eval-dry-run` pass; macos, windows and `just scenario (ubuntu-latest)` pending, so CI at this head is not yet complete. The local long gate's only pass is `work/gates/20261202-223205.log`, first line naming head 55215b48a90abbded9fb8ae9ff5a7fafadda8656, `result: pass at 55215b48...`: it is not a pass at 23187bd. I ran no gate (the patch is the same lines, claim 8a, but the tree differs by CR-558's changes); the gate at 23187bd is owed before `handback ready`, and this note does not cover it.

## Not claimed (at 23187bd)

The local long gate and the pending CI jobs at 23187bd; a real T3 Code run of the bounded poll (the row stays `untested`); the Driver's hand proof (the PR's Known gaps); the PR's `Verified at` box, the steering session's.

VERIFIED
