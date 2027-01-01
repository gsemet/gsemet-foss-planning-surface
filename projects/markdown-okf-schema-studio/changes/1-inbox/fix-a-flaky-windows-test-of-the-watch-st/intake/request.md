# Fix a flaky Windows test of the watch stream

Flaky on Windows: the release-tools test test_watch_stream_killed_after_a_report_loses_nothing failed once in a local just check with a PermissionError, then passed alone and in a full rerun (seen during CR-759, outside its diff).