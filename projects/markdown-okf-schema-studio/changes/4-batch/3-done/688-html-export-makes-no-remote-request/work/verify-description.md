# CR-688 description pass 2 on PR 820: VERIFIED

Head: 015252db67299e97123ea717984cd504b839b6ca
open: none
Judged: the body as posted on the forge (equal to `work/pr-body.md` but for the last newline). Wording: 0.

## Claims

D1 PASS @015252db, rendering, line breaks (failed in pass 1). `gh api repos/gsemet/markdown-okf-schema-studio/pulls/820
-H "Accept: application/vnd.github.html+json" --jq .body_html` (`scratch/body-pass2.html`): `grep -c -i "<br"` gives 0
(pass 1: 25 lines). The 8 sections, the table, the two code blocks (one Mermaid) and the 7 task boxes are there.

D2 PASS @015252db, the documentation change is mentioned (failed in pass 1). The posted "Changes" lists
"`docs/user/toolbar.md` and `docs/security-evidence.md`: one sentence each on the policy of the exported file and its
lack of remote references." `git diff 0a076aa7 015252db -- docs`: one added sentence in each, the file's security
policy and no remote reference (`toolbar.md`); its Content Security Policy and last guard, no remote request
(`security-evidence.md`).

Wording of pass 1, applied: the posted text reads "No value a chart writes is affected."

D3 to D7 carried from 015252d: same head, and the text they judged is unchanged. `git diff --no-index
--word-diff=porcelain scratch/pr-body.checked-1.md pr-body.md` shows only the D2 item and "concerned" -> "affected";
the rest is line joining.

D3 PASS @015252db, the rest renders.

D4 PASS @015252db, the other claims match the diff.

D5 PASS @015252db, facts and boxes have their proof; `headRefOid` is still `015252db`.

D6 PASS @015252db, review box.

D7 PASS @015252db, gaps and decisions.
