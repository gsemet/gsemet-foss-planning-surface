# CR-720 verification: VERIFIED

Head: 2d9cffefff60173f5f6f557dc5a49da822c7a9cc

open: none

Delta pass after the stack restack of 954f4eea (base db8e5200) onto 6fbeae83. C6, C15, C16, C18, C21, C22 and
C26 judged again at 2d9cffe; the others carried. No local `just check` ran at this head: CI ran its steps (C18).

## The delta

`<wt>` is the CR's worktree at `2d9cffef` (clean; equal to `git ls-remote` of its branch), `<work>` this folder.

`git range-diff db8e5200..954f4eea 6fbeae83..2d9cffef`: one commit each; the only differences are the
`CHANGELOG.md` context (the base's two new lines) and one added space in
`test/security/package-contract.test.ts` (`hiddenComments = properties`). `git diff 6fbeae83..2d9cffef --
CHANGELOG.md`: one line added, the CR-720 `feat` line, every base line kept. `git diff --check
6fbeae83..2d9cffef`: nothing. What the base changed alone (`db8e5200..6fbeae83`) touches no claim.

CI at this head: `gh pr checks 861 --watch` ended `wait-end exit=0`
(`gates/ci-watch-verifier-2d9cffe.txt`); `gh run view 52357761187`: `headSha 2d9cffef...`, `success`. checks,
static, static-unit, static-windows, static-windows-unit, security, embed, equality 1-4, visual 1-4,
viewer-graph, visual-scope and report pass; integration, acceptance, perf, stress, toc-loop, release,
release-check, tag-release, pages and gallery are skipped (pull request). PR 861: head `2d9cffef`, base
branch at `6fbeae83`, open, draft, mergeable.

## How the carried claims were run (at 954f4eea)

`<wt>` was then at `954f4eea`. Probe scripts and logs are in `<work>/verifier/`; run from there. Build:
`npm run package:embed` and `node scripts/embed-sample.mjs` in `<wt>`, both exit 0.

| Ref | Command | Exit, log |
| --- | --- | --- |
| R | `node --import <wt>/scripts/register-myst-patches.mjs probe-render.cjs <wt>` | 0, `probe-render.log` |
| K | `node probe-keys.cjs <wt>` (throwaway copy of the build, removed) | 0, `probe-keys.log` |
| N | `node --import <wt>/scripts/register-myst-patches.mjs probe-create.cjs <wt>` | 0, `probe-create.log` |
| E | `node probe-embed.cjs <wt> evidence` (Chromium, sample app on its own server) | 0, `probe-embed.log` |
| V | `node probe-vscode-launch.cjs <wt> <Code.exe 1.151.0>` (fresh profile, made-up folder) | `done`, no error notification, `probe-vscode.log` |

## Claims

C1 VERIFIED @954f4eea. carried from 954f4ee: the CR's patch on what this proves is unchanged. R: `empty list html === no list html true`, chips of markers, note, TODO and thread. V: setting not set, value `[]`, 6 chips.

C2 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. R: list `[markspec:]`, own line, paragraph, heading, list item, table cell and 12 more containers: `chips=[] wrappers=0 visibleMarker=false`; a comment beside them keeps `comment:a note`; `middle paragraph kept true`. V: chips `a note for the reviewer`, `TODO: cite the source`; `'markspec' in the preview's visible text false`.

C3 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. R: markers against built-in tool comments, `visible elements and data-line identical true` (reading and edit data). E: tag top and height `["H1 40 44","P 101 22","P 189 22"]` in both.

C4 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. R: `see markspec:begin` and `MarkSpec:begin` keep chips; `[markspec:*]` keeps all three markers; `[markspec:end-list]` hides that one only.

C5 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. R: list `[TODO, THREAD, COMMENT:]`, `html identical to empty list true`, TODO chips and the thread chip stay.

C6 VERIFIED @2d9cffef. R at 954f4eea: built-in tool comments under `[markspec:]`, `chips []`. `git diff --stat 6fbeae83..2d9cffef -- test/core/render/commentMarkers.test.ts` prints nothing, so `tool comments stay hidden` is unchanged; CI `static-unit` pass (`check: unit passed`).

C7 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. R: `inline code shown true`, `fenced code shown true`, `include text shown, include marker chip true ["comment:kept"]`.

C8 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. R: unset, text, number, null, object, `[1,""]`, `["   "]` read as `[]`; `[" markspec: "]` as `["markspec:"]`; `[1,"a",null," b "]` as `["a","b"]`. V: `"markspec:"`, `[1,""]`, `{"a":1}` in settings.json: 6 chips each.

C9 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. R: chunked (20 chunks) list 0 chips, none 200, list 0, `[markspec:1]` 89; placement page `0 1`. K: chunk cache key, placement pageKey, shared render key and comparison baseline key: each test passes with the list in the key and fails (`exit 1, fail 1`) without it.

C10 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. V: list changed with the document active: 2 chips; settings.json edited and saved as the active editor: 6 then 2; preview hidden behind `other.txt`: counters unchanged while hidden, `renderRequest` 2 and 2 chips when shown.

C11 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. V: same list once normalized, showComments off and on, another preview setting: `renderRequest 2, shownRequest 2` throughout (only the last render is shown again).

C12 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. V: side by side, committed and current text shown, chips note and TODO only; list `[]` brings back the chips of both sides, list again hides them. Review comment beside `<!-- markspec:inline -->`: only that line changes and the thread block is added, the same structure as beside `<!-- toc -->`.

C13 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. V: `saved file = original with only the edited block (CRLF) true`, same for a block holding a hidden marker. E: LF and CRLF saves differ only in the edited block.

C14 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. R: `worker chips ["comment:a note","comment:notebook"]`, `workerRenders 1, fallbackRenders 0`; the next render without list shows the marker.

C15 VERIFIED @2d9cffef. `git diff 6fbeae83..2d9cffef -- package.json`: `markdownOkfSchemaStudio.preview.hiddenComments`, array of strings, default `[]`, order 27, no scope. CI `static` log at this head: `check: check-settings passed`, `check: contracts passed`, `check: security passed` (the suite of `package-contract.test.ts`, the file with the added space); `static-unit`: `check: unit passed`.

C16 VERIFIED @2d9cffef. CI `static` log at this head: `check: requirements-lint passed`, `check-requirement-ids: passed (0 ids added, 19 refs compared)`. `git diff --stat 6fbeae83..2d9cffef -- requirements/tiers/strs/review` prints nothing (StRS-REVIEW-004 unchanged). The scenarios' test markers, carried from 954f4ee (patch unchanged): REVIEW-024 S10 to S16, EMBED-009 S5 and EMBED-011 S5 all marked.

C17 VERIFIED @954f4eea (images). carried from 954f4ee: patch and images unchanged. `c17-before.png` (`db8e5200`): chips `markspec:begin table`, `markspec:end`, `markspec:end-list`, `a note for the reviewer`. `c17-after.png` (`954f4eea`): `a note for the reviewer` only. `file unchanged true` in both. No username or home folder.

C18 VERIFIED @2d9cffef. CI is green at this commit (above). `just check` ran there in CI, split over two Linux jobs: `static` log `check: passed` (every step but `unit` and `check-secrets`), `static-unit` log `check: unit passed`, `check: passed`; the `check-secrets` step is covered by the `security` job (pass; detect-secrets on the committed files). Logs: `verifier/ci-static-verifier-2d9cffe.log`, `verifier/ci-static-unit-verifier-2d9cffe.log`. No local run of `just check` at this head (`conflict-resolver/conflicts.md`: NOT run, low memory; narrow checks only), and no "before first push at 2d9cffe" note.

C19 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. E: no list 6 chips, `markspec:` at creation 2, `[]` 6; holds after `setText`, `refresh()` and the application emptying its array; two Studios `[6,2]`, `[5,6]`. N: absent and undefined give the three chips of the default. `node probe-host.cjs <wt>` (`probe-host.log`, exit 0): of 13 preview settings read through the web host, `keys that differ with a list ["hiddenComments"]`; other keys and sections answer `default`.

C20 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. N: `"markspec:"`, `""`, `[1]`, `["markspec:",1]`, `{}`, `null`, `0`: `TypeError: createStudio: \`hiddenComments\` must be a list of strings.`, `app asks 0, assets 0, page loads 0`; `["", " "]` accepted, hides nothing.

C21 VERIFIED @2d9cffef. CI `static` log at this head: `check: embed-api-check passed`; `git diff 6fbeae83..2d9cffef -- docs/embed/api.d.ts` adds `hiddenComments?: readonly string[]` and `setHiddenComments(prefixes: readonly string[]): void`.

C22 VERIFIED @2d9cffef. CI `embed` log at this head (`verifier/ci-embed-verifier-2d9cffe.log`): scenario 15 passes, `tests 32, pass 31, fail 0, skipped 1`, `ci-embed: passed`. My own walk, carried from 954f4ee: E, no console or page error.

C23 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. E: `['markspec:']` 2 chips, `['a note']` replaces (5), `[]` 6, `{"samePage":true,"onChange":0}`; same normalized list `0` mutations; theme unchanged; readonly, limited, readwrite each 6 then 2; Ctrl+Z after list changes restores the document.

C24 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. V (setting): editor kept with `Typed and kept.`, chips follow on close (6 after a change, 2 without). E (method): the same, `onChange` 1 after the edit, 0 without.

C25 VERIFIED @954f4eea. carried from 954f4ee: patch unchanged. E: `'markspec:'`, `[1]`, `['a',1]`, `undefined`, `null`, `{}` return undefined, chips 2, same page, 0 mutations; after `dispose()` the call returns undefined, 0 frames.

C26 VERIFIED @2d9cffef. `git diff --stat 6fbeae83..2d9cffef -- src/host-web/canvasClient.ts test/embed/copilotCanvas.test.ts test/embed/copilotCanvasWalks.test.ts` prints nothing; CI `embed` pass.

## Notes

- Not judged: the PR's description (it still names 954f4ee; the closing checks it).
- Look: no new or changed image in this pass; those in `verifier/evidence/` were opened at 954f4eea, none shows a username or home folder.
- Read in `src/session/hostEvents.ts` at 954f4eea, not run, not a claim of the specification: when the list changes in the
  same settings event as another preview setting and a block editor is open, the page is shown again only
  when the editor closes.
- One background task (the CI watch) ran and ended by itself; nothing is left running.
