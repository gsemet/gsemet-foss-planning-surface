# Run a CR's Driver on another machine

Let a CR's Driver work from another machine the user has linked, from its start to a ready hand-back, so that one machine no longer carries every Driver, and work bound to a platform (an iOS project, a GPU) runs where its tools are. The whole Driver runs there, workers included. The Board and the planning surface stay on the user's main machine; only the code goes through git.

This is the first of five CRs cut from one grill (`02-answers.md`, Q50 and Q52). It is the whole path that works, proved by a real run on mediacenter:

- The Driver's machine observes (head, clean, pushed, the gate's result) and the Board records.
- The brief and the CR's files reach the Driver whole, with no hand copy, and the write guard knows its folders.
- A stack works when the main machine can build and test the project.

The others: `a-driver-elsewhere-holds-when-things-fail`, `describe-environments-foreman-chooses` (tags, slots, the Foreman's choice), `cost-of-a-driver-elsewhere`, `environments-in-the-configuration-page`.

Evidence: `intake/request.md` (the user's words and the first study) and `02-answers.md` (a real trial, a Windows Board with a Mac Driver, on an iOS project).
