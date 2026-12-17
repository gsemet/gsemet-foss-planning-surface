# Studio's rules for a pruning campaign, written where an agent reads them

From the user, relayed by chantier's Chief of Staff, 2026-12-12. **Do this after chantier's release that ships the Pruning Driver is published** (chantier CR-632, merged 2026-12-12; the release is chantier's CR-630, still waiting for its closing cost eval). Until then, leave it in the inbox.

## Why
chantier now has a Pruning Driver: a role that removes useless tests from a project, with no loss of safety, and keeps the project's own rules. Its card is generic: it reads the project's rules (`AGENTS.md` and what it links) and recommends improvements before a campaign when they have gaps. Studio's rules for removing a test are today only in the note of its CR-450, in the archives (`changes/5-archives/261121-1528-450-mutation-testing/evidence/mutation-campaign-note.md`), so the Driver would not find them by itself.

## What to ask
Write, in Studio's `AGENTS.md` (or a page it links, such as `CONTRIBUTING.md`, "Mutation testing of src/core"), the rules a pruning campaign must follow, from that note:
- how a removal candidate is judged (zero-kill test, redundant test, not judged: load-time coverage only; a sample never decides a removal, the whole sub-folder does);
- a test that carries `@tests_req` is removed only if a kept test carries the same SwRS, in the same commit, and `just requirements-update` shows no loss;
- regression and boundary tests are kept even when redundant;
- merging near-duplicates keeps the intent of every assertion;
- the threshold: the mutation score of the touched sub-folder falls by at most 1 point, never under 80 % without the user's agreement (Studio's sample stood at 70.0 %: the user decides there);
- the commands: `just mutation-core [SAMPLE]` (background, hours), `just check-markers`, `just requirements-update`, `just check`.
The user may change any of these; the Driver recommends improvements before it starts.
