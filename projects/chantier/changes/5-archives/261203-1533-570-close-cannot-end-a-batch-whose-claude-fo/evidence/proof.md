# CR-570 proof, round 2 (uncommitted tree on base 4e5c55ff, Windows)

`skills/chantier/scripts/cli/tests/test_close_stopped_unreadable.py`, made-up transcripts: 19 cases. At the head 19 pass. Against the base's source 18 fail and 1 passes: the control `[no-meta]`, a running agent passed as before, which keeps its path on both.

| Specification evidence | Test |
| --- | --- |
| 1. Foreman transcript gone | `test_stopped_passes_the_current_foreman_whose_transcript_cannot_be_read[gone]` |
| 2. Cut line; held Driver with no file | the same `[cut]`; `test_stopped_passes_a_held_driver_and_the_total_is_a_floor`; `test_a_held_qa_driver_with_no_transcript_is_named_by_its_order` |
| 3. Running agent and stack agent still refused | `test_no_flag_passes_a_running_agent_or_the_stack_agent` |
| 4. Live lease | `test_a_live_lease_keeps_an_unreadable_transcript[expiry]`, `[gate]`; `test_an_ended_lease_does_not_keep_it` |
| 5. Unread `.meta.json` | `test_unpriced_closes_past_an_unread_meta_json`, `..._on_t3_code`, `test_unpriced_keeps_the_total_when_only_the_chief_of_staffs_meta_json_is_unread` |
| Q4: no path in a close newly possible | `test_a_running_agent_passed_beside_an_unread_meta_json_keeps_no_path`, `test_two_running_files_of_one_agent_passed_by_its_name_keep_no_path` |
| 6. Copilot events | `test_unpriced_closes_past_copilot_events_that_cannot_be_decoded` |

`just check` passes (3694 passed, 39 skipped); `just eval-dry-run` passes (34 of 34); `just scenario --unit parallel` passes (325/325). The full `just scenario` was not rerun in round 2; in round 1 one board watcher check failed in the full run and another in the rerun of `surface-board` (`work/coder/r1.md`).
