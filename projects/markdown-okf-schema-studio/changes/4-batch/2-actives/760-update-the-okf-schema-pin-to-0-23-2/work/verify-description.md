# CR-760 description check

Result: VERIFIED, short pass on the reposted body of PR 928
Head: b66873f328de42d250856a3bdefe06f3305223eb
open: none

## Claims

Judged at b66873f328de42d250856a3bdefe06f3305223eb (`git rev-parse HEAD`, `gh pr view 928 --json headRefOid`: the same). No build or check run. `verify.md` is not touched.

D1 holds (was failed): the body renders.

- `gh api repos/gsemet/markdown-okf-schema-studio/pulls/928 -H "Accept: application/vnd.github.full+json" --jq .body_html`: no `<br>`. Summary and Impacts are each one paragraph. Headings, table, code spans, lists, task list and links render.
- `gh pr view 928 --json body` against `work/pr-body.md` (`diff --strip-trailing-cr -B`): the same.

The three Wording lines of the last check are applied (`git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md`): the `uv.lock` bullet, and "at b66873f32" on the Requirements and Local gates lines. That diff changes nothing else but the two unwrapped paragraphs.

The added "at b66873f32" has proof at that SHA: lint and update, `verify.md` C2; `uv lock --check`, C1; `just check`, C5.

D2 to D6 carried from b66873f: same head, same diff, no new fact in the text. CI read again: `gh pr checks 928`: every run job `pass`, push-only jobs `skipping`.

## Wording

None to change.
