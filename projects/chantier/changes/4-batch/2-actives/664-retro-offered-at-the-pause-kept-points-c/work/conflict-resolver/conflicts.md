# CR-664 restack: d8243f02 (base 19ec4d0d) onto e846deba (CR-666)
result: rebased, one commit, new head 5d5e29ff2282a6caa8f0ecb60c26bf23d5e13241, tree clean, not pushed
gate: `just check-changed chantier/batch-37/cr-666-offer-to-keep-a-user-s-correction-as-a-p` RED, 679 passed, 1 failed
failing: test_brief_bytes.py::test_each_roles_brief_starts_with_its_card_and_stays_within_its_figure[chief-of-staff]
failing line: chief-of-staff's brief is 12,611 bytes, past its figure 12,600: set BRIEF_BYTES["chief-of-staff"] to 12_700
not fixed (needs a commit): both CRs added to the card; the base had 12,585 of 12,600, CR-664 adds 26 bytes
note: e846deba's references/ is 724,164 bytes against its figure 723_800 (from git blob sizes, test not run there);
CR-664's REFERENCES_TOTAL below also covers those 364 bytes
open: none

## docs/how-chantier-works.svg, docs/how-chantier-works-texts.md (line 3 / desc)
Base side: "Sonnet 5.6". CR side: "When you ask for a retro at a batch's pause, ...".
Choice: both (CR's line with "Sonnet 5.6").

## docs/how-chantier-works-simple-foreman.svg, docs/how-chantier-works-simple-foreman-texts.md (line 3 / desc)
Same clash, same choice: both.

## skills/chantier/scripts/cli/tests/test_help_topics.py (the two totals)
Base side: TOPICS_TOTAL 382_900, REFERENCES_TOTAL 723_800 and CR-666's comment.
CR side: 384_600, 724_700 (measured on the old base) and CR-664's comment.
Choice: both comments; figures measured on the merged tree, rounded up to 100:
TOPICS_TOTAL 384_800 (384,761 bytes), REFERENCES_TOTAL 726_300 (726,297 bytes).
