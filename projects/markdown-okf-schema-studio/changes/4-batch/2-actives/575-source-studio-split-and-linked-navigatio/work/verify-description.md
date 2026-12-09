# CR-575 description pass
Head: df0c08f6cd6516dca303152bdcadf642d25a4511

PR 657 body read with `gh pr view 657 --json body,headRefOid`: head df0c08f6 (judged at df0c08f6).

Claims checked OK (worktree at head, `ls`/`grep`): the four files named exist; `previewPairing.sourceStudioPair` in src/core/preview/pageLiveState.ts; anchorMode.ts handles it; workspace state key SOURCE_STUDIO_PAIR_RECORD_KEY in src/host-vscode/sourceStudioPair.ts; SwRS LIFE-199..203, 196, TOOLBAR-120, StRS LIFE-024 (+ LIFE-001, LIFE-010, TOOLBAR-013 edited) exist in the diff; probe file has 16 cases, no error; `gh pr checks 657` green at the head.

Guideline failures (.agents/guidelines/pull-request.guidelines.md):
1. Internal references in body text: "coder r2/r3", "inspector approved round 3 at 7449e85 (carried ...)", "verifier VERIFIED", "owner decision", `q20-probe-result.json` (a planning-folder file).
2. Deliverables has no visual (structural change: a sequence or flowchart needed).
3. Impacts: no before/after screenshots and no "No visual change" line; it says "No other visual change" while the split view itself changes.
4. Test plan "Local gates" box is unchecked, and the only recorded `just check` pass is at 4111ede7, not df0c08f.
5. Test plan "New or changed tests" line says "the pair is not made when its event handling is disabled": not a test-claim phrase, reads as history.
6. Known gaps is not a template heading (kept, acceptable if listed after Test plan); no "Internal references" section.

NOT VERIFIED
