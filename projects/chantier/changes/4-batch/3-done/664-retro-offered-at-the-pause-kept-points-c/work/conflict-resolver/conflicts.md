# CR-664 restack: 5d5e29ff (base e846deba) onto 8f8f7212 (CR-666's head)
result: rebased, one commit, new head e8f7fb052b29a9c9420cf4b196c0e4467937b251, tree clean, not pushed
gate: `just check-changed chantier/batch-37/cr-666-offer-to-keep-a-user-s-correction-as-a-p` GREEN, 680 passed
also: test_help_topics.py and test_brief_bytes.py run whole, 54 passed
open: none

## skills/chantier/scripts/cli/tests/test_help_topics.py (the two totals)
Base side: TOPICS_TOTAL 382_900, REFERENCES_TOTAL 724_200 (CR-663's line, new in this base).
CR side: 384_800, 726_300 and CR-664's comment.
Choice: all comments; CR side's figures, which cover the sizes measured on the merged tree
(topics 384,761 bytes, references 726,297 bytes).

## skills/chantier/scripts/cli/tests/test_brief_bytes.py (no textual conflict, figure exceeded)
CR-666's and CR-664's card lines together make the Chief of Staff's brief 12,611 bytes, past 12_600.
Choice: BRIEF_BYTES["chief-of-staff"] 12_700, with one docstring line for CR-664, folded into the
replayed commit (this was the red test of the previous restack).
