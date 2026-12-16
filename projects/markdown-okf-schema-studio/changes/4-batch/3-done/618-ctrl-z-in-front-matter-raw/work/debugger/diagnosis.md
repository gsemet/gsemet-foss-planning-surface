# CR-618 diagnosis: integration (1), step field-undo-keys, run 49867089310 at c2cb57f

## Verdict
The page fix works. The scenario is wrong: it expects two undo steps from two typing chunks that
Chromium records as ONE undo step.

## Evidence
1. The failing call is the SECOND undo, not the first. Stack frame `fieldUndoKeys.test.js:74:22` is
   `const afterTwo = await undoOneStep(driver, afterOne)` (emitted with `tsc -p . --outDir <scratch>`;
   line 72 is `afterOne`, 73 its assert, 74 `afterTwo`).
2. The text it waited to change from is "owner: Ada\n" = the box as opened (`base`). The assert at
   line 73 (`afterOne.length < typed.length`) had passed, so the first undo worked: the keys reach the
   field, `keepUndoInControl` -> `undoKeyInField` -> `document.execCommand("undo")` runs in the real
   VS Code webview, focus stays in the box (readField requires activeElement === box).
   The first undo took BOTH chunks (" abc def") away: afterOne === base. A second undo has nothing
   left in the box's undo stack, so the text never changes and `waitFor` runs its 10 s
   (13.6 s step = ~3.5 s of setup/typing + 10 s wait).
3. Probe `work/debugger/coalesce-probe.cjs` (plain Chromium, same typing: " abc", 600 ms, " def",
   600 ms, then execCommand undo twice) prints:
   typed "owner: Ada\n abc def" / undo1 "owner: Ada\n" / undo2 "owner: Ada\n".
   Blink merges consecutive typing in a textarea into one step; a 600 ms pause is not a boundary.
4. Probe `work/debugger/boundary-probe.cjs` (ArrowLeft then ArrowRight between the chunks, no pause):
   typed "...abc def" / undo1 "...abc" / undo2 "owner: Ada\n" / undo3 same / redo "...abc".
   A caret move closes the typing command: two steps.

## Why editKeys passes with the same two chunks
Not proven. The block editor textarea differs (keyup/select listeners, host round trip of every input,
`blockSourceEditor.ts` ~391-415), and something there plausibly ends the typing command. It is not
the page fix and not the harness (`undoOneStep`, `waitFor`, `press`, MOD are fine: the first undo was
seen by the same helpers). Ruled out: typing not landing (typed > base asserted), wrong focus,
key synthesis, execCommand unavailable in the webview.

## Fix (test only, test/integration/fieldUndoKeys.test.ts; no source change)
Put a real undo boundary between the two chunks, with keys (as a writer would):

    await typeText(page, " abc");
    await press(page, "ArrowLeft");
    await press(page, "ArrowRight");     // caret move closes the typing command (probe 4)
    await typeText(page, " def");

Drop the two 600 ms sleeps (they prove nothing). Keep the rest: afterOne = base + " abc", afterTwo =
base, redo -> afterOne. ArrowLeft/Right inside the box are not block navigation (caret is at the end,
mid-line; neither is Home/End/Ctrl), and keepUndoInControl ignores them. If editKeys-like parity is
wanted, apply the same change to the custom-editor pass (same `scenario` function, so one edit).
Optional hardening: fall back to `undoUntil(driver, base, 2)` for the second step so a merge of
steps cannot fail the scenario on chunk count; the assertions on redo and on "document untouched"
keep the CR's guarantee.

## Reproduce
`node work/debugger/coalesce-probe.cjs <worktree>` and `boundary-probe.cjs` (Chromium via
playwright-core of the worktree). The real-window run was not done locally (needs an unlocked desktop
and the half-suite launch); the CI log plus the compiled line number settle the step.
Re-verify with a heavy dispatch after the test edit (`integration (1)`).
