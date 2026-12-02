# Description check of PR 544 (CR-559) at 55215b48a90abbded9fb8ae9ff5a7fafadda8656

Result: NOT VERIFIED (two small defects, both wording; the facts match).

Read: `gh pr view 544 --repo gsemet/chantier --json body,headRefOid,title`: headRefOid 55215b48a90abbded9fb8ae9ff5a7fafadda8656 (the head verified). Title "feat(hosts): T3 Code waits inside its turn, one bounded poll at a time": a Conventional Commit subject, no internal reference.

## Checked and true
- Sections, order and fold: Summary, Deliverables, Blast radius, Autonomous decisions, Known gaps visible; one `<details><summary>Details</summary>` holding Changes, Human decisions, Impacts, Test plan, Internal references (last); nothing after `</details>`. No Issues References (no `issue:` line), correct.
- Deliverables: table and Mermaid flowchart use real names from the diff (`topics.json` host maps, `ci-wait.md`, `ci-wait-t3code.md`, `hosts/t3code.json`, `end-turn-background`); the claude/copilot "unchanged" claim matches `git diff origin/main...HEAD` (only `ci.md` loses its title and wait paragraph to `ci-wait.md`; `ci-beside-gate.md`, `stack-gate.md`, `trouble-gate.md` untouched). The table's cells match the four T3 Code pages read in the worktree.
- Changes vs `git diff origin/main...HEAD --stat` (17 files): every file named or covered; `scenario/README.md` rename in Autonomous decisions; no CLI code (Blast radius "no CLI code" true: nothing under `scripts/cli/src`).
- Known gaps true: no gate-wait command (also verify.md claim 1); row stays `untested`; hand proof limits; the local long gate on Windows only, Linux/macOS by CI.
- Internal references holds "CR-559 t3-code-no-turn-ends-on-a-background-wai (batch-33)", the only CR name; `archive: not in the PR`, none named.
- Proofs and SHAs: `gh pr checks 544`: just check (macos, ubuntu, windows), eval-dry-run, scenario (ubuntu) all pass, same head (CI green at 55215b4 true). Gate log `work/gates/20261202-223205.log`: first line `gate CR-559 branch ... head 55215b48a90abbded9fb8ae9ff5a7fafadda8656`, last line `result: pass at 55215b48a90abbded9fb8ae9ff5a7fafadda8656` (long gate pass true). Review: STATUS.md `r3 approved at 4e8ff0d, committed as 55215b48`, the same patch as the head, so "approved at 55215b4" is consistent with the r2 pattern. Verified at 55215b4: verify.md section 7.

## Defects
1. Test plan, "Local gates" item: "(run at the earlier commit `4e8ff0d` and by the last round's author)" is an internal reference (a "round", an agent as the doer) in the body text outside Internal references, and the item says "at `55215b4`" while the run was at 4e8ff0d on the same tree. Fix: `Local gates at 55215b4 (carried from 4e8ff0d: the head differs by two card lines only): just check (Windows): 3462 passed, 39 skipped, release notes ok; ...`.
2. Summary (minor): "Driver" and "Foreman" are not defined on first use ("A Driver that ended its turn...", "7 of the Foreman's 20 wakes"), for a reader outside the team. Driver is a product term of this change (its cards change), so only the definition is missing (for example "a Driver, the agent that carries one change to its PR"); the Foreman's figure could say "7 of the 20 wakes of the session that steers the batch".

Both defects are text only; nothing the description claims is untrue.
