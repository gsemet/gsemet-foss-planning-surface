# Before and after: comment an element of a PlantUML diagram

Before: 68d5de919fd3f5b1fc4f3d3c511b9c22f09c9450 (base of the pull request).
After: 78337cd495beb1a9d44e5a05b573e5eefb9fdc2e (pushed head).

Both sides run the real session and preview page of the web host with the built-in engine, in headless Chromium, on the same two diagrams: a sequence (Visitor, Shop, Orders) and a component diagram (Web app, a Hosting cloud holding Queue and Worker). "dark" is the preview's own dark palette.

## Reproduce

From this folder's parent (`verifier/`), with each root built (`npm run compile && npm run bundle && npm run bundle:web-host`):

    node probe/shots.js <root of the head> after
    node probe/shots.js <root of the base> before

Run "after" first: it writes the commented document (`probe/saved-shots.md`) that both sides then open.

## Pairs (16 pictures, all captured)

| Before | After | What it shows |
| --- | --- | --- |
| before-pick-message-light.png | after-pick-message-light.png | a click on the message "place order": nothing, then outline and Comment button |
| before-pick-message-dark.png | after-pick-message-dark.png | the same, dark |
| before-pick-box-light.png | after-pick-box-light.png | a click on the component "Queue": nothing, then outline and Comment button |
| before-pick-box-dark.png | after-pick-box-dark.png | the same, dark |
| before-commented-sequence-light.png | after-commented-sequence-light.png | the commented document: no highlight, then the message highlighted |
| before-commented-sequence-dark.png | after-commented-sequence-dark.png | the same, dark |
| before-commented-component-light.png | after-commented-component-light.png | the commented document: no highlight, then the component highlighted |
| before-commented-component-dark.png | after-commented-component-dark.png | the same, dark |

## For the pull request body (6 pictures)

1. before-pick-message-light.png - "Before: a click on a message of a PlantUML sequence offers nothing (light)."
2. after-pick-message-light.png - "After: the message is outlined and offers Comment (light)."
3. before-pick-box-dark.png - "Before: a click on a component offers nothing (dark)."
4. after-pick-box-dark.png - "After: the component is outlined and offers Comment (dark)."
5. after-commented-sequence-light.png - "After saving: the commented message is highlighted (light)."
6. after-commented-component-dark.png - "After saving: the commented component is highlighted (dark)."

A highlight and a picked element for each of the six types, light and dark, are the coder's `evidence/c16/` (12 pictures, all opened). `ci-78337cd/` holds CI's own renders at 78337cd that were compared with them (v69 light, v78 dark) and with Mermaid's (v59 light, v60 dark).

## Look

All 16 pictures, and the CI renders opened (v59, v60, v69, v78), show no username and no home folder.
