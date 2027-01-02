# Speed up chantier's slow tests

Speed up chantier's slow tests, keeping every check.

Second half of the CI time item (1-inbox/cut-ci-time), same request and same user answers. Measured on 2027-01-02 on the user's 16-core Windows machine at 81857c81: `just test` takes 595.9 s (5623 passed, 39 skipped), far above the ceiling AGENTS.md states. Slowest files by summed duration (s, tests over 1 s only): test_brief.py 183, test_board_config.py 162, test_brief_step.py 131, test_playbook_config.py 114, test_brief_bytes.py 97. Slowest single test: test_open_refuses_a_bad_chantier_yaml_at_its_line_and_moves_n..., 49 s.
