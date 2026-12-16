# Conflicts, rebase of CR-637 on origin/main (3 commits; only the first, e3adc944, conflicted)

- docs/chantier-web.md (renamed from web-board.md; main added the Batches section and one closing sentence): kept main's Batches section and its sentence "Batches on a phone is ..." and our new names: paths now `chantier-web/...`, folder link `docs/chantier-web/`; the old "The writer on a phone" cell stays as our side had it.
- docs/chantier-web/batches-pc.png, batches-phone.png (AU): took main's content (git show origin/main:docs/web-board/batches-*.png) at the new path.
- After the rebase, uncommitted in the worktree (needs a commit by the Driver): docs/chantier-web.md line 38 image link `web-board/batches-pc.png` -> `chantier-web/batches-pc.png` (main's section merged cleanly with the old path). forge/schemas.json showed CRLF in the worktree (stale checkout, .gitattributes already eol=lf); converted to LF, git index content unchanged.
- git grep for `web-board/`: none left outside release notes and evals results; no docs/web-board folder; no `Hub` / hub/schemas leftovers in skills.

Fast gate: `just check-changed origin/main` -> first run 4545 passed, 1 failed (test_event_types, schemas.json CRLF in the worktree); after the LF fix, test_event_types.py alone: 39 passed. The full gate was not rerun after the fix.
