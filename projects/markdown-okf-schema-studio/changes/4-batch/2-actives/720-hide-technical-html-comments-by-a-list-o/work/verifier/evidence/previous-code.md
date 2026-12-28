# CR-720: the new tests on the previous code

Judged at `954f4eea7027571b8d604009e22f203cbb8f1dbc`, previous code `db8e52007b21210a1d6f0c206dcab422546edcf3`.

A throwaway copy of the previous sources under `<wt>/out/`, with `test/` and `examples/embed-vite/` of the
head over it, then `npm run compile` (22 type errors: the option, the method and the setting do not exist),
`npm run bundle`, and each changed test file with `node scripts/node-test.mjs unit <file>`. For the sample
application: `node scripts/embed-package.mjs` (its eval-allowlist check skipped in the copy, as the linked
dependencies change the input paths), `node scripts/embed-sample.mjs`, `node-test.mjs embed rendering.test.js`.
The copy was removed afterwards.

| Test file | Tests | Pass | Fail |
| --- | --- | --- | --- |
| core/render/hiddenComments | 10 | 3 (C1, C5, C6: unchanged behaviour) | 7 |
| core/configuration/previewConfiguration | 7 | 5 | 2 |
| session/hiddenComments | 7 | 0 | 7 |
| session/sharedRenders | 3 | 2 | 1 |
| session/reviewReqIncoming.requirements | 28 | 27 | 1 |
| session/diagReq.settings.requirements (stub line only) | 4 | 4 | 0 |
| host-web/hiddenComments | 8 | 0 | 8 |
| host-web/entry | 3 | 2 | 1 |
| security/package-contract | 20 | 19 | 1 |
| embed/rendering (sample application) | 6 | 5 | 1: scenario 15, `4 !== 1` chips |

Result: the renderer, session, web host and sample application tests for the list fail on the previous code.
