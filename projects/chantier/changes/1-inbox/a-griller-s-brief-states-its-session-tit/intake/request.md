# A Griller's brief states its session title and its start steps

A Griller's brief states its session title and the start steps, instead of pointing at `help titles`

2026-12-01, observed: a Griller session started by the Chief of Staff on the T3 Code host loaded its skill, ran `brief griller` and read it whole, then went straight to its subject and never renamed its session, so the session kept a free title that did not follow the rule of `help titles` (`[<code>] 💬 Project · Griller · <subject>`). The Griller brief's only line on it is a pointer: "Your seat and title: `help seat`, `help titles`". The Foreman does not have this gap: its prompt carries its title.

Wanted:
1. `brief griller` prints, in the brief itself, the session's current title by the rule (the machine's code, the icon, the project, `Griller`), and says to add the user's few words once the subject is known and to rename the session then, by the host's means (a host that cannot rename: nothing).
2. The brief names the start steps in order (seat, title, then the subject), as explicit steps and not a pointer.
3. A structure test checks that the brief of a Griller carries a title line built by the rule.

Scope: the Griller brief; the same line for any other role whose brief only points at `help titles`, if there is one and the change is the same one line.

Filed by the Chief of Staff on the owner's word (2026-12-01: « Ok met cette CR directement dans le batch en cours »).
