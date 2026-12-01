# A batch's host cannot change: Claude Desktop batch resumed on T3 Code

## Reported

Reported on 2026-12-01 by the Chief of Staff of another project of this surface (`markdown-okf-schema-studio`, batch-11), who gave the owner's word for reporting it: « s'il y a un bug, dis-le à chantier ». The owner also asks why such a batch cannot simply be resumed on T3 Code. Version: checkout `b600ec4f`, 0.15.1.

## What happens

A batch opened on host `claude` (Claude Desktop) lost its Foreman with that session. Its next Foreman runs in a T3 Code thread. The batch keeps `claude`.

1. A batch's host cannot change: the briefs give Claude Desktop host rows to a T3 Code session, and no command moves a running batch to `t3code`.
2. The Foreman's watcher cannot start: the watcher's session key comes from the detected host (`T3CODE_THREAD_ID`), while the recorded Foreman transcript is the one the `claude` host row asks for (`$CLAUDE_CODE_SESSION_ID`). They never match; `status` prints `foreman watch: not running`.
3. Starting a Driver: the `claude` row `start-driver` says a background `Agent`, which T3 Code's own rules forbid in favour of `delegate_task`. The batch gets no T3 Code row. On the owner's word, that batch's Foreman will try `delegate_task`; the result is to be reported.

## Checked in the code (2026-12-01, `b600ec4f`)

- The batch's host is written at `open` only (`commands/opening_record.py`); no other assignment was found.
- `hub/autostart.py` `session_key` uses `own_transcript(detect_host())`; `commands/seat.py` records the Foreman transcript it is given; `references/hosts/claude-code.json` names `$CLAUDE_CODE_SESSION_ID`.
- chantier's own batch-32, recorded on `claude` and resumed on T3 Code, also has a Foreman watcher that does not work.

Point 3 was not run here.
