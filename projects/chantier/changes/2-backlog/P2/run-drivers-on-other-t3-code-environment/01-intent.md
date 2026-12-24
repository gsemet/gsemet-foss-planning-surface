# Run Drivers on other T3 Code environments, allocated by the Foreman

Let the Foreman start a Driver on one of the environments linked to the user, so that one machine no longer carries every Driver, and work bound to a platform (an iOS project, a GPU) runs where its tools are. The whole Driver runs there, workers included. The Board and the planning surface stay on the user's machine.

Where this text and an older answer differ, the latest answer in `02-answers.md` holds (Q43 and Q44 replace Q38).

## How an environment is chosen (Q40 to Q46)

- The user describes each environment in the configuration (the Board's Configuration page is their starting idea): its name, free tags in their own words ("windows", "mac", "gpu"), and its number of slots. chantier ships no tag, hardcodes none and guesses none.
- The Griller, when the grill shows a need, writes it in the CR in plain words ("this application needs a GPU").
- When a Driver is to start, the Foreman judges: what the work needs, the tags, the free slots. Tags advise; no rule matches them automatically, and no project or CR carries a mandatory tag.
- Slots are a hard limit: the Foreman never goes over them.
- The CLI shows the environments, their tags and their slots. It does not choose.
- An environment may also carry an optional free sentence, read by the Foreman ("my laptop, often closed in the evening").
- The slots of each environment and the limit on Drivers across the surface both count.
- When the only environment that fits is off or full, the CR waits, the Foreman tells the user why and goes on with the other CRs.
- The Foreman gives its reason, in one line, only when a Driver goes elsewhere than the main machine.

## What must work once the Driver is elsewhere (Q37)

- The Driver's machine observes (head, clean, pushed, the gate's result) and the Board records: `gate`, `push`, `verdict`, `ship` and `handback` work with a worktree on another machine.
- The brief reaches the Driver whole, with no hand copy, and the write guard knows the Driver's folders.
- An unreachable remote Driver, a lease that lapses while it waits, and clocks that differ are seen and said clearly.

## Out of scope

Spec amendments against the round limit, taking over by hand, the floor 10 incident. The limit on Drivers across the surface (`surface.slots`) has its own CR; this one must fit beside it. The small findings of the trial went to CR-670.

Evidence: `intake/request.md` (the user's words and the first study) and `02-answers.md` (a real trial, a Windows Board with a Mac Driver, CR-101 of an iOS project).
