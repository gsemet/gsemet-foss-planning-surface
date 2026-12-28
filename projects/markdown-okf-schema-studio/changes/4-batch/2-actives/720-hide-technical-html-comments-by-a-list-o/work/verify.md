# CR-720 verification: VERIFIED

Head: 954f4eea7027571b8d604009e22f203cbb8f1dbc

open: none

C1 to C26 hold, proven on the embedded sample application in Chromium, in a real VS Code 1.151.0 window,
and by render probes of the compiled head. Before and after: `verifier/evidence/before-after.md`.
To do by the PR's opener (not judged here): the PR 861 body at this head carries no image yet.

## How it was run

`<wt>` is the CR's worktree at `954f4eea` (clean before and after), `<work>` this folder. Probe scripts and
logs are in `<work>/verifier/`; run from there. Build: `npm run package:embed` and
`node scripts/embed-sample.mjs` in `<wt>`, both exit 0.

| Ref | Command | Exit, log |
| --- | --- | --- |
| R | `node --import <wt>/scripts/register-myst-patches.mjs probe-render.cjs <wt>` | 0, `probe-render.log` |
| K | `node probe-keys.cjs <wt>` (throwaway copy of the build, removed) | 0, `probe-keys.log` |
| N | `node --import <wt>/scripts/register-myst-patches.mjs probe-create.cjs <wt>` | 0, `probe-create.log` |
| E | `node probe-embed.cjs <wt> evidence` (Chromium, sample app on its own server) | 0, `probe-embed.log` |
| V | `node probe-vscode-launch.cjs <wt> <Code.exe 1.151.0>` (fresh profile, made-up folder) | `done`, no error notification, `probe-vscode.log` |

Gate at this head: note "before first push at 954f4ee: just check: pass"; `gates/check.log`, first line
`check: format passed (4.1 s)`, last lines `check: total wall time 1076.5 s`, `check: passed`;
`conflict-resolver/conflicts.md`: "`just check` at 954f4eea: passed". `handoff CR-720` shows no long gate
in chantier.yaml. Forge: `gh pr checks 861` at head `954f4eea` (draft, open): checks, static, static-unit,
static-windows, static-windows-unit, security, embed, equality 1-4, visual 1-4, viewer-graph, visual-scope
and report pass; integration, acceptance, perf, stress, toc-loop, release and pages are skipped (pull request).

## Claims

C1 VERIFIED @954f4eea. R: `empty list html === no list html true`, chips of markers, note, TODO and thread. V: setting not set, value `[]`, 6 chips.

C2 VERIFIED @954f4eea. R: list `[markspec:]`, own line, paragraph, heading, list item, table cell and 12 more containers: `chips=[] wrappers=0 visibleMarker=false`; a comment beside them keeps `comment:a note`; `middle paragraph kept true`. V: chips `a note for the reviewer`, `TODO: cite the source`; `'markspec' in the preview's visible text false`.

C3 VERIFIED @954f4eea. R: markers against built-in tool comments, `visible elements and data-line identical true` (reading and edit data). E: tag top and height `["H1 40 44","P 101 22","P 189 22"]` in both.

C4 VERIFIED @954f4eea. R: `see markspec:begin` and `MarkSpec:begin` keep chips; `[markspec:*]` keeps all three markers; `[markspec:end-list]` hides that one only.

C5 VERIFIED @954f4eea. R: list `[TODO, THREAD, COMMENT:]`, `html identical to empty list true`, TODO chips and the thread chip stay.

C6 VERIFIED @954f4eea. R: built-in tool comments under `[markspec:]`, `chips []`. `git diff --stat db8e5200..954f4eea -- test/core/render/commentMarkers.test.ts` prints nothing, so `tool comments stay hidden` is unchanged; CI `static-unit` pass.

C7 VERIFIED @954f4eea. R: `inline code shown true`, `fenced code shown true`, `include text shown, include marker chip true ["comment:kept"]`.

C8 VERIFIED @954f4eea. R: unset, text, number, null, object, `[1,""]`, `["   "]` read as `[]`; `[" markspec: "]` as `["markspec:"]`; `[1,"a",null," b "]` as `["a","b"]`. V: `"markspec:"`, `[1,""]`, `{"a":1}` in settings.json: 6 chips each.

C9 VERIFIED @954f4eea. R: chunked (20 chunks) list 0 chips, none 200, list 0, `[markspec:1]` 89; placement page `0 1`. K: chunk cache key, placement pageKey, shared render key and comparison baseline key: each test passes with the list in the key and fails (`exit 1, fail 1`) without it.

C10 VERIFIED @954f4eea. V: list changed with the document active: 2 chips; settings.json edited and saved as the active editor: 6 then 2; preview hidden behind `other.txt`: counters unchanged while hidden, `renderRequest` 2 and 2 chips when shown.

C11 VERIFIED @954f4eea. V: same list once normalized, showComments off and on, another preview setting: `renderRequest 2, shownRequest 2` throughout (only the last render is shown again).

C12 VERIFIED @954f4eea. V: side by side, committed and current text shown, chips note and TODO only; list `[]` brings back the chips of both sides, list again hides them. Review comment beside `<!-- markspec:inline -->`: only that line changes and the thread block is added, the same structure as beside `<!-- toc -->`.

C13 VERIFIED @954f4eea. V: `saved file = original with only the edited block (CRLF) true`, same for a block holding a hidden marker. E: LF and CRLF saves differ only in the edited block.

C14 VERIFIED @954f4eea. R: `worker chips ["comment:a note","comment:notebook"]`, `workerRenders 1, fallbackRenders 0`; the next render without list shows the marker.

C15 VERIFIED @954f4eea. `git diff db8e5200..954f4eea -- package.json`: `markdownOkfSchemaStudio.preview.hiddenComments`, array of strings, default `[]`, order 27, no scope; description 497 characters. `gates/check.log`: `check-settings passed`, `contracts passed`; CI `static` and `static-unit` pass.

C16 VERIFIED @954f4eea. `conflicts.md`: requirements-lint and requirements-ids-check passed; CI `static` pass. `git grep @tests_req`: REVIEW-024 S10 to S16, EMBED-009 S5 and EMBED-011 S5 all marked. `git diff --stat db8e5200..954f4eea -- requirements/tiers/strs/review` prints nothing (StRS-REVIEW-004 unchanged); the one StRS line changed is a child title in EMBED-001's links.

C17 VERIFIED @954f4eea (images). `c17-before.png` (`db8e5200`): chips `markspec:begin table`, `markspec:end`, `markspec:end-list`, `a note for the reviewer`. `c17-after.png` (`954f4eea`): `a note for the reviewer` only. `file unchanged true` in both. No username or home folder.

C18 VERIFIED @954f4eea. Gate and forge lines above: `just check` passed on the rebased head, all run CI jobs pass.

C19 VERIFIED @954f4eea. E: no list 6 chips, `markspec:` at creation 2, `[]` 6; holds after `setText`, `refresh()` and the application emptying its array; two Studios `[6,2]`, `[5,6]`. N: absent and undefined give the three chips of the default. `node probe-host.cjs <wt>` (`probe-host.log`, exit 0): of 13 preview settings read through the web host, `keys that differ with a list ["hiddenComments"]`; other keys and sections answer `default`.

C20 VERIFIED @954f4eea. N: `"markspec:"`, `""`, `[1]`, `["markspec:",1]`, `{}`, `null`, `0`: `TypeError: createStudio: \`hiddenComments\` must be a list of strings.`, `app asks 0, assets 0, page loads 0`; `["", " "]` accepted, hides nothing.

C21 VERIFIED @954f4eea. `gates/check.log`: `embed-api-check passed`; `git diff` of `docs/embed/api.d.ts` adds `hiddenComments?: readonly string[]` and `setHiddenComments(prefixes: readonly string[]): void`.

C22 VERIFIED @954f4eea. CI `embed` pass; `gates/ci-embed.log`: scenario 15 passes, `pass 31, fail 0, skipped 1`, `ci-embed: passed`. E: the same walk by my own probe, no console or page error.

C23 VERIFIED @954f4eea. E: `['markspec:']` 2 chips, `['a note']` replaces (5), `[]` 6, `{"samePage":true,"onChange":0}`; same normalized list `0` mutations; theme unchanged; readonly, limited, readwrite each 6 then 2; Ctrl+Z after list changes restores the document.

C24 VERIFIED @954f4eea. V (setting): editor kept with `Typed and kept.`, chips follow on close (6 after a change, 2 without). E (method): the same, `onChange` 1 after the edit, 0 without.

C25 VERIFIED @954f4eea. E: `'markspec:'`, `[1]`, `['a',1]`, `undefined`, `null`, `{}` return undefined, chips 2, same page, 0 mutations; after `dispose()` the call returns undefined, 0 frames.

C26 VERIFIED @954f4eea. `git diff --stat db8e5200..954f4eea -- src/host-web/canvasClient.ts test/embed/copilotCanvas.test.ts test/embed/copilotCanvasWalks.test.ts` prints nothing; CI `embed` pass.

## Notes

- Look: every image in `verifier/evidence/` was opened; none shows a username or home folder.
- Read in `src/session/hostEvents.ts`, not run, not a claim of the specification: when the list changes in the
  same settings event as another preview setting and a block editor is open, the page is shown again only
  when the editor closes.
- No background task was started; no probe process is left running; the base worktree of the before is removed.
