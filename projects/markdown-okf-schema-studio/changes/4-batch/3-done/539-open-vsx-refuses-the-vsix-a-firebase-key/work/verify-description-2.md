# Description check, second pass

Head: bea28d0f3a14dd43962b840676a7904c4e26e0f1

Judged at bea28d0f3a14dd43962b840676a7904c4e26e0f1 (PR 596 headRefOid, `git rev-parse HEAD` in the worktree: same).

1. CI green box, "the pull request's own CI run could not start for this head": `gh pr checks 596` prints `no checks reported on the 'chantier/batch-11/cr-539-...' branch`; `gh pr view 596 --json statusCheckRollup` gives `[]`. Consistent. The cause "GitHub webhooks were degraded": githubstatus.com incidents list has `2026-12-02T16:26:01Z Incident with Webhooks and Actions` the same day. Consistent.
2. "the full CI workflow was dispatched by hand at this head (bea28d0) and is green": `gh run view 46935188461 --json headSha,conclusion,event,workflowName` gives headSha bea28d0f3a14dd43962b840676a7904c4e26e0f1, conclusion success, event workflow_dispatch, workflow CI. Jobs: visual-scope, static, static-windows, security, viewer-graph, visual, visual-2, report, checks all success; integration, acceptance, stress and others skipped (the description says "full CI workflow"; the heavy jobs were skipped in this run, the heavy run 46929643092 of cebe761 is cited separately). Holds, see wording point A.
3. "Packaging takes about 15 to 30 seconds longer": first pass measured the scan alone at 15.7 s (`verify-description.md` point 9); "about 15 to 30" covers it. Holds.
4. No regression: body keeps Summary, Deliverables, Changes, Impacts, Blast radius, Test plan, Known gaps, Autonomous decisions, Internal references. `gh pr view 596 --json body --jq .body | grep -n -i "CR-\|batch\|chantier"` gives only line 96, `CR-539 ovsx-secret (batch-11).`, under "Internal references". Body equals `work/pr-body.md` except one blank line.

Wording points (not blocking):
- A. The CI line reads: "also green are the earlier heavy run (...) and the pull request run of cebe761 are green": a doubled verb ("also green are ... are green"). Reword when the description is next edited. Also the dispatched run skipped the heavy jobs (integration, acceptance, stress); "full CI workflow" is true of the workflow, not of those jobs.

VERIFIED
