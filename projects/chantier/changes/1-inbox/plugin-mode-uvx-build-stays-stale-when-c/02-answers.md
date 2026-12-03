# Answers

Owner order (2026-12-03): « Ok corrige », after the verdict of eval run 7 (failed). Standing: « Stop les questions »; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: the stale plugin-mode `uvx` build of a checkout.
- Q2 Study first, on uv 0.13.6 and on the current uv, which remedy works; every claim comes from a command that was run, in a throwaway uv cache and a throwaway copy of the checkout. CR-562's `work/proofs.md` (proofs C and C2) already measured that `--refresh`, `--refresh-package` and `--reinstall*` do not rebuild, that `--no-cache` rebuilds for one call only, and that touching `pyproject.toml` outdates the checkout's venv. Not tried there, as far as the Chief of Staff read: uv's documented `tool.uv.cache-keys` setting in `pyproject.toml`; study it first.
- Q3 The remedy writes no repository file at run time, keeps the dev mode's `uv sync --locked --check` green after a code change that touches no dependency, hides no staleness, and adds no fallback.
- Q4 The user's shared uv cache is never cleaned by chantier.
- Q5 A plugin copy installed by a host, which changes only with its version, keeps working as today.
- Q6 Evidence: in a throwaway cache, a code change with no version bump is served by the next `uvx --from <checkout>` call, and the same check fails without the remedy.
- Q7 No remedy that works without breaking Q3: the specification says so and proposes the smallest one that at least tells the staleness (the CLI naming that its build is not its checkout's code).

Destination: running batch batch-33.
Spec critic: yes (it changes how every plugin-mode project runs the CLI).

Grilled enough: yes.
- Q8 (taken for the owner) A board, writer, hub or watcher started in plugin mode from a checkout reads the live checkout; no new notice, no automatic restart.
- Q9 (taken for the owner) A plugin-mode run and a dev run of one checkout count as the same build.
- Q10 (taken for the owner) Plugin-mode runs write gitignored `__pycache__` folders in the checkout, as dev runs do.
- Q11 (taken for the owner) `.git` is the mark of a checkout.
- Q12 (taken for the owner) The new scenario step stays, with its download.
- The effect the owner is told: every project that runs chantier from this checkout runs its code as it stands, as it already reads its cards.
- Q13 (taken for the owner, spec critic finding 6) Only uv is supported (`AGENTS.md`: one method, `uvx --from <source> chantier`). Accept that any wheel built from a git checkout outside a cache folder holds only a path (`uv build --wheel` and `uv tool install` on a checkout included); the specification says so, and says `pip`/`pipx` installs from a git URL were not tried and may not import.

## Spec critic fixes (all accepted, 2026-12-03)

1. Fold Q8-Q13 and the effect the owner is told into the decisions; record the `CACHEDIR.TAG` condition beside Q11; remove the "Questions for the Chief of Staff" section.
2. The new `AGENTS.md`, `CONTRIBUTING.md` and `board-restart.md` texts say that modules already loaded stay old, and that anything loaded or served later comes from the checkout as it then stands.
3. The scenario step gets one more case: a build from `git+file://<clone>` in the throwaway cache holds the package copy and no `.pth` file.
4. Name the existing scenario unit that takes the check (no new unit), and add `scenario/README.md` (its Coverage bullet, the unit's budget if needed) and the `scripts/` line of `CONTRIBUTING.md`'s tree to "What changes".
6. See Q13.
7. Evidence reruns, with the final hook at the PR's head, the cases tried only before it (linked worktree, path with a space and an accent, two checkouts side by side, the transition, an added dependency), commands and output in the PR, with no username and no home folder in what the PR shows.

Finding 5 concerns the specification of `eval-launch-syncs-the-frozen-checkout`, handled in that CR.
