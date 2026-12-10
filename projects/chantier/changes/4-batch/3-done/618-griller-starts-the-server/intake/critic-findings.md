# Spec critic findings on the unsplit specification that bear on this part (2026-12-10)

2. The Griller cannot always tell whether the seat's Chief of Staff is alive here (`list-sessions` rows list only `chief-of-staff`; Copilot "not known", Claude Code untested). Recommended, applied: ask the user once and follow the answer.
3. Take-over: a second session registering on a running board stops nothing today; a board is replaced only by `serve --restart` on the user's yes. Settled by the owner's own words (offline-Q1): the Chief of Staff takes the server and the Griller stops its own, under the one watcher-and-board yes.
5. The Griller watcher's end rule is not stated. Recommended, applied: after 2 h with nothing to tell, and when a Chief of Staff on this machine holds the seat and it cannot link again; the Griller restarts it at the user's next message, with no new question.
7. The host matrix marks were reversed: state each host's mark as the row holds it; the take-over wake is unproved on every host until the manual check runs there.
8. Say which printed line gives an isolated Griller its watch command; `TAKE_SEAT_FIRST` is not shown as its instruction.
