# Say clearly that the data was written by a newer version, in the web UI and the TUI

Asked by the user on 2026-12-11.

## What was seen

During batch-35, a board left running from before an update showed a raw error on its costs page:
newer data held a key (`issues`) that the loaded modules did not know. A restart fixed it.

## What the user wants

Do not handle that particular case. Instead, when the web UI or the TUI reads data written by a
newer version than its own, say so somewhere visible: some data was written by a newer version,
update and restart.

## Left to the specification

How a newer version is detected (whether the data carries a version today), and where the warning
shows in each client.
