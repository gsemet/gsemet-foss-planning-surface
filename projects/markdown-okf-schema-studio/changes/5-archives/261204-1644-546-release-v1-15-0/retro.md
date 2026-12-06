# Retro, release 1.15.0

The version push, the tag, the Release VSIX run and Pages were green on the first attempt. What cost
time or needed a workaround before and after:

- [project] A package log written under `out/` went into the local VSIX, so it had to be removed and the package made again; `.vscodeignore` excludes only named folders of `out/`: exclude `out/**/*.log` (or everything in `out/` that is not shipped) and keep a check on the VSIX file list.
- [project] The release CR could not pass `ship`'s long gate: `chantier.yaml` names none (`refused: no long gate passed at 4ae77c2ce49ffa40430780fa0e39bf0309b032d3 (gate CR-546 <name>..., or --no-gate "<the project's rule>")`): name the project's long gate in `chantier.yaml`, or write the rule that exempts a release CR.
- [project] The guideline says the owner merges the version PR and a grant gave the merge to the steering session, so the PR body had to state the conflict: say in the release guideline that an owner's grant may delegate that merge.
- [project] The changelog's performance line stayed folded without figures (the spec allowed no performance claim, the guideline asks a highlight with figures): record the measured figures with a performance change when it merges, so the release can state them.
- [project] The guideline asks to poll both registries about once a minute and gives no command, while an agent may not write a sleep loop: add the one-command form to step 6, `curl -sS -f -o /dev/null --retry 9 --retry-delay 60 --retry-all-errors <url>`.
- [chantier] `take`, `handoff` and the briefs print the `uvx --from` CLI form while this batch had to run the live `uv run --no-sync --project` form, which every new Driver had to be told: print the form the batch really runs.
- [chantier] A `gh run watch` of a CI run longer than the shell tool's 10 minutes is moved to the background, where the CI card asks for a foreground wait, so it had to be stopped and started again: give the card the wait to use when the pipeline outlasts the tool's timeout.
