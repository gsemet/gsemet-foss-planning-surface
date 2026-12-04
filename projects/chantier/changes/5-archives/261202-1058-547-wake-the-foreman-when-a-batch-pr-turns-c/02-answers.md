# Answers

The owner's request is in `intake/request.md`. The owner said "Stop les questions" for specs: each
point below is decided by the Chief of Staff with the cautious default, marked "taken for the owner"
(2026-12-02), and is the owner's to overturn.

1. **What the owner asked.** The hub and the server watch for a batch PR turning conflicting; the
   steering session is woken and its CR's Driver rebases the branch. (The owner's words, in
   `intake/request.md`.)
2. **Who is woken (taken for the owner).** The steering session's watcher, as for `checks-red`: the
   Foreman's in Foreman mode, the Chief of Staff's in direct mode. The hub never messages an agent
   and a Driver never watches the forge (the `AGENTS.md` rules stay). "Wake the Driver" is done by
   the steering session through the existing route to a Driver (message it, or restart it by the
   lost-Driver rule).
3. **Which PRs (taken for the owner).** Every open PR of the followed batch that the record holds
   neither merged, cancelled nor abandoned, drafts included (in a stack the upper PRs are drafts and
   are the ones a merge below leaves in conflict). Not the PRs of other batches or projects.
4. **When a line is written (taken for the owner).** One journal line when the forge shows the PR
   conflicting with its base, once per episode on the same head (the same dedup as `checks-red@1`,
   keyed on the PR and its head sha), again if it clears and conflicts again or its head moves and
   it is still conflicting. A state the forge has not computed yet (GitHub's "unknown") writes no
   line and is read again at the next cycle: no guess, no fallback.
5. **What the steering session does (taken for the owner).** On the line it has the CR's Driver (the
   stack driver for a stack) rebase the branch by the existing rebase route (rebase only,
   `--force-with-lease`, the CR's own branch); a refused rebase or push goes to the Chief of Staff's
   settles-alone routes as today. If the Foreman's silent restack after a merge is already running on
   that CR, it notes the line and sends nothing. The Chief of Staff settles no conflict content: a
   Driver that cannot resolve it hands back as today.
6. **A wake (taken for the owner).** The line wakes the steering session like `checks-red`, a block
   of the watcher, not a timer.
7. **GitLab (taken for the owner).** The same, with the connector's own conflict field; if GitLab's
   read cannot tell, the CR says so in its Known gaps and the line is written for GitHub only. No
   stand-in test.
8. **Order (declared by the Chief of Staff).** After CR-535 (the hub's missed-merge safety net): both
   edit `hub/batch_prs.py`, `hub/watch_lines.py` and the watcher page of the cards.
9. **Cost and risk.** A one-field read from the forge read the hub already makes: no new forge call.
   Tests parametrized in the existing hub and event-type test files. The `AGENTS.md` hub paragraph is
   edited only where its list ("one line per merge ... and nothing else") becomes false; the
   published API's docs and the planning-folder doc list the new line.
10. **Type name (taken for the owner).** `pr-conflicting@1`, the same four fields as `checks-red@1`,
    as the specification proposes. A published `name@1` never changes: the owner may overturn it
    before the Driver starts.
11. **A conflict that clears and returns on an unchanged head (taken for the owner).** Not told
    again: the key is the PR and its head sha, as `checks-red@1`. A Driver's rebase moves the head,
    so the usual episode is told. This corrects point 4's "again if it clears": the key wins.
12. **Which CRs are told (taken for the owner).** Every CR of the batch with an open PR the record
    holds, a working one included (point 3). A rebase already asked suppresses the steering
    session's note.
13. **Spec critic (taken for the owner).** None: the `AGENTS.md` edit is one list made false, not a
    rewrite.
