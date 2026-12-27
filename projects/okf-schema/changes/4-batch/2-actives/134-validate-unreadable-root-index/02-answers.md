# Answers: validate reports the files that OKF 0.3 refuses

The user, 2026-12-27. Question: four cases that OKF refuses pass without a word: (1) frontmatter of the root index.md that cannot be read, (2) concept frontmatter closed by ---- instead of ---, (3) an index.md with no section of links, (4) a log.md with no date headings. Answer: "Avertir partout" (warn everywhere: no project valid today starts to fail, except with --strict).
Destination: running batch batch-04.
The user grants the merge of the verified PRs of this batch, with Linux and Windows green, and of its version PR (2026-12-27, "Vous, release comprise").

Settled by the Chief of Staff (technical):
- New warning codes, following the last one in use, one per case or grouped where the fix to make is the same. Each message names the file and says what to change.
- They come from the shared base checks, so okf-schema, okfkb and okfreq all report them, in validate and lint. Codes that make `kb validate` or `lint --check` fail today do not change: the new ones fail only with --strict.
- lint reports them and does not rewrite the text.
- The spec-writer lists the other rules of OKF 0.3 section 8, 9 and 11.1 that validate does not check. The ones of the same kind join as warnings if they need no choice from the user; the rest is named in the specification as out of scope.
- A bundle made by okf-schema init, okfkb and okfreq init, and this repository's own bundles and examples, get none of the new warnings.
- The documentation leftovers of intake/request.md are all in scope: docs/source/index.md, the "Known gaps" of okf-kb.md and okf-schema.md, the W4 row, the sentence on --strict. The vs-spec page stops listing the cases now reported.

Questions of the specification, settled by the Chief of Staff on 2026-12-27:
- Q1: its own change request, filed as non-utf8-file-traceback.
- Q2: change it here, only when one of W25 to W28 is present: the line no longer says "conformant". Exit codes do not change.
- `docs/source/how-to/bootstrap-knowledge-base.md`: the option that does not exist is removed here, it is one line.

Spec critic: yes, once: new warnings reach every user of three tools, and fail their --strict runs.

Spec critic (2026-12-27), 5 points, all applied by the Chief of Staff:
1. `validate-md` keeps its last line, `Validation passed: <n> warning(s).`: it never said "conformant".
2. `okfreq` leaves W27 out as it does W4, because `okfreq lint` writes the indexes itself; it reports W25, W26 and W28.
3. Split: here only the root index.md stops the traceback of a date that does not exist. Concepts and the other commands join non-utf8-file-traceback.
4. Four more human pages are listed.
5. The summary no longer says that questions are open.

Specification final, 2026-12-27: no open question. The go is the user's "fais les tout de suite".
