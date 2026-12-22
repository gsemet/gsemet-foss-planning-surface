# Intent

Adding or removing a comment renumbers the page (`applyThreadChange`) without telling the records of `contentMorph.ts`. If a later full patch brings a block back to its former lines, a block may keep a wrong `data-line`, and an edit then writes at the wrong line. Seen only in a Chromium imitation, not in the Studio.

Reproduce it in the Studio first. If it reproduces, fix it so a block's `data-line` always matches its source line after any sequence of comment changes and patches, with a regression test. If it does not, prove why the Studio cannot reach it and leave a test that pins that.
