# CR-752: before and after (text only, no visual change)

- Before: `9108e58b3a675fb83e4dfc76a06ff21500816541` (base), sources from `git archive 9108e58b3 src`, transpiled by `../build-base.js`.
- After: `80f865c4b9557bcca9650e8c717e068b633bb425` (head), the worktree's `out/`, built at 21:34:46, after the commit (21:34:11).

Reproduce, from the worktree:

1. `git -C <worktree> archive 9108e58b3 src | tar -x -C <work>/scratch/verify-base/tree`
2. `node <work>/verifier/build-base.js <worktree> <work>`
3. `node --import ./scripts/register-myst-patches.mjs <work>/verifier/<probe>.js`

`§` marks where the edit is written.

| File | Probe | Shows |
| --- | --- | --- |
| `c1-c7.txt` | `probe-c1-c7.js` | C1 to C7, base and head |
| `c8.txt` | `probe-c8.js` | the slash menu in a list item, base and head |
| `tests-on-base.txt` | head's two changed test files over the base sources | the new tests fail on the base |
| `pr-claims.txt` | `probe-pr.js` | the PR's Deliverables, Changes and Known gaps 1 to 3 |
| `footnote.txt`, `footnote-render.txt`, `footnote-sweep.txt` | `probe-footnote*.js` | Known gap 4 |
| `tables.txt` | `probe-tables.js` | table actions on several table shapes |
| `label.txt`, `followers.txt`, `label-html.txt`, `label-note.txt` | `probe-label.js`, `probe-followers.js`, `probe-label-html.js`, `probe-label-note.js` | the failed claim: a `(label)=` line directly under a block |
