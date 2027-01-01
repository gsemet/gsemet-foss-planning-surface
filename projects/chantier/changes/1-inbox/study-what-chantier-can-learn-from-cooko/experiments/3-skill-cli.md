# Skill text and CLI output: cookout 276391cb against chantier 81857c81 (0.21.0)

Tokens = bytes x 0.37 (chantier's own ratio, measured on 640 help calls: archive 261227-0808-help-topics-by-real-use). Applied to cookout too, so its figures are estimates. cookout was not run.

## Measures
- cookout SKILL.md: 17,021 B (file on disk here; 16,916 in git), 2,838 words. Before the rewrite (7d6e3bff): 27,679 B, 2,936 words. Same old file with its link targets stripped: 17,625 B. So the cut is the 107 doc links; PR 1364 says itself the prose is only 3 % smaller.
- cookout documented JSON answers (docs/learn): whoami 207 B, post 184 to 439 B. 96 verbs, median reference section 652 B. Inbox with one 300-character mention: about 1.5 KB pretty JSON (built by hand from the documented shape, not captured).
- chantier run 15 (evals/results/cost-real-foreman-2027-01-01-run15.json), brief bytes per agent: coder 5,280; inspector 7,392; verifier 11,532; CR Driver 14,891 (includes the prompts of its workers). Driver help per agent: 39,558. cr-path alone 11,067.
- CR Driver highest text read: target 52,321 (run 13), 70,546 in run 14, 70,115 in run 15: missed twice.
- Help requests: 49 (run 13), 74, 82.
- worker-shell reads: 3 (run 13), 19 (run 14), 22 (run 15). Page file 1,186 B until 2026-12-28, 4,308 B since CR-699 (printed 4,749). 22 x 4,749 = 104,478 of 420,618 help characters, 25 %. Who: inspector 5 (23,818 / 4,749), coder 2, conflict resolver 3, retro critic 1, so verifier about 11.
- The section "The exception: a command over 4 minutes" is 3,098 B of the page. It says it is not for spec-writers, critics, investigators, demo drivers; their cards still send them to the page.
- help with no topic: 18,703 B, 202 topics; help --for cr-driver 2,349; --for site-manager 10,329; --for coder 221. 63 commands, --help sum 58,532 B.
- Refusals in run 15: 5; usage errors: 3 in 449 chantier commands (2 of them watch --batch, filed as inbox findings-of-eval-run-15 item 4).
- PR description pages: pr-template 2,579, pr-template-body 2,336, pr-audit 1,368, pr-images 2,251, pr-extras 1,836 = 10,370 B; 26 reads in run 15 for 5 Drivers.

## Check of the cards' commands against the CLI
Script compare/flagcheck.py: 261 files, 1,887 command spans, 465 with options, compared with each command's --help. 4 hits, all subcommand options of `summary set` (false hits). So no wrong option today: a test for it has no evidence.

## Price of candidate 1
3,098 B = 1,146 tokens; Sonnet write 2.5 $/M, about 10 later reads at 0.10 $/M: 0.004 $ a read, 0.09 $ for 22 reads, 0.5 % of run 15's 16.15 $. Real batches: 502 reads of this page in three weeks in the help study.

## Price of candidate 2
pr-audit repeats pr-template's rules: item 1 and 3 = first rule; 2, 4, 9 = second; 8 = gaps rule; 10 = last rule. Only 5, 6, 7 and the Blocking line are new. Merged: about 900 B and one call less per Driver. CR-615 split the audit for the Inspectors; CR-640 then took the Inspector's audit away but kept the list for the Driver and the description pass.
