# CR-695 before and after

- Before: base `f9f3f08b56655dcfc823715423e16ae850d16665` (detached worktree, removed at the end of the pass).
- After: pushed head `66a494917dc167c2d1480695fba8b64b95a9795c`.

No screenshot: the change cannot be seen in the extension; every pair is command output.

| Pair | Shows | Reproduce |
|---|---|---|
| `before-f9f3f08-git.txt` / `after-66a4949-git.txt` | attributes of the 7 vendored files (7 without diff, then 2); diffs of changed pin and minified files; `git check-ignore` of the `.env` files | `node ../probe.js <checkout> <new scratch folder>` |
| `before-f9f3f08-vsce-ls.txt` / `after-66a4949-vsce-ls.txt` | `.env` files listed by the packaging tool, then left out | create the files listed in the before file, then `vsce ls` (before: `--no-dependencies`) |
| `new-tests-red-and-green.txt` | the CR's new tests fail on the base's three configuration files and with either `.vscodeignore` pattern removed, and pass on the head's | `node ../red.js <base checkout holding the head's compiled tests> <head checkout>` |

At the base, `vsce package` with those files present stops with `ERROR  .env files should not be packaged`
(exit 1); at the head, `npm run package` builds a 264-entry VSIX with no `.env` entry (`../package-head.log`).
