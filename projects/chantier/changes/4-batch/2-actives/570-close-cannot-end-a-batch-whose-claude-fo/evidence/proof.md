# CR-570 proof, round 1 (uncommitted tree on base 4e5c55ff, Windows)

`skills/chantier/scripts/cli/tests/test_close_stopped_unreadable.py`, made-up transcripts: 14 of 14 fail against the base's source, 14 of 14 pass at the head.

| Specification evidence | Test |
| --- | --- |
| 1. Foreman transcript gone | `test_stopped_passes_the_current_foreman_whose_transcript_cannot_be_read[gone]` |
| 2. Cut line; held Driver with no file | the same `[cut]`; `test_stopped_passes_a_held_driver_and_the_total_is_a_floor`; `test_a_held_qa_driver_with_no_transcript_is_named_by_its_order` |
| 3. Running agent and stack agent still refused | `test_no_flag_passes_a_running_agent_or_the_stack_agent` |
| 4. Live lease | `test_a_live_lease_keeps_an_unreadable_transcript[expiry]`, `[gate]`; `test_an_ended_lease_does_not_keep_it` |
| 5. Unread `.meta.json` | `test_unpriced_closes_past_an_unread_meta_json`, `..._on_t3_code`, `test_unpriced_keeps_the_total_when_only_the_chief_of_staffs_meta_json_is_unread` |
| 6. Copilot events | `test_unpriced_closes_past_copilot_events_that_cannot_be_decoded` |

`just check` passes (3689 passed, 39 skipped); `just eval-dry-run` passes (34 of 34). `just scenario` is not green: one board watcher check failed in the full run, another in the rerun of `surface-board`; details in `work/coder/r1.md`.
