# Answers

2026-12-27, owner, in chat:

- A setting, not a fixed addition of `markspec:end-list` to the code.
- The user gives prefixes, for example `markspec:`, to hide `markspec:begin`, `markspec:end`, and so on.
- File it as a CR in this batch.
- Answer the reporter with the choice made.

Destination: running batch batch-16.

2026-12-27, asked by question, owner:

- Publish the drafted issue comment as written: yes ("Publier").
- Grilled enough, running batch: yes ("Oui, batch-16").

Destination: running batch batch-16.

2026-12-27, the specification's questions (next run of the spec-writer):

- Q1 name: `markdownOkfSchemaStudio.preview.hiddenComments` (owner).
- Q2 spaces: each entry is trimmed, dropped if empty (the proposal, taken by the Griller, told to the owner).
- Q3 scope: user and workspace settings, not per folder (owner).
- Q4: `StRS-MDOKFSTUDIO-REVIEW-004` stays unchanged (the proposal, taken by the Griller, told to the owner).
- Q5 embedded Studio: NOT accepted as proposed. The owner wants it added in this change: the web
  application that embeds Studio can pass the list too ("Non, l'ajouter"; the option read: the host
  application could also pass the list, the spec grows).

2026-12-27, owner, the two questions of the second spec run:

- Embedded Studio: the list is changeable after creation ("Modifiable ensuite": the option in
  `createStudio`, plus a method that changes the list without creating the Studio again).
- Copilot canvas: stays without a list in this change ("Oui").

2026-12-27, Griller: the third run's one question (an invalid value given to `setHiddenComments`) takes
the specification's proposal, ignore it and keep the previous list, as `setTheme` does. Told to the owner.
