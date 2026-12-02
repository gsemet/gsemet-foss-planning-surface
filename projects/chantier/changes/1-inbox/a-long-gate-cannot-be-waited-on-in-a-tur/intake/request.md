# A long gate cannot be waited on in a turn on T3 Code

On T3 Code a Driver cannot wait on a running long gate inside a turn. `gate` records its result only when its own command ends; no command waits on a gate that is already running (started in the background, or by another session). A Driver that must end its turn would lose the wake (T3 does not wake a thread on a background task), and a Driver that stays waits with a bounded poll that has nothing to poll.

Seen: CR-559's Driver (batch-33, 2026-12-02), who suggested this follow-up.

Wanted: a way to read or wait on a running gate's state from a short command (a bounded wait that returns when the gate ended or after a limit, with the result the gate recorded), host-neutral, so the T3 bounded in-turn poll of CR-559 covers the long gate too. Study first what `gate` records while it runs and when.
