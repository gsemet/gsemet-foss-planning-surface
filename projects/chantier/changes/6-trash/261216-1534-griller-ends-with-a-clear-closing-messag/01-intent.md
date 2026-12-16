# Griller: a clear closing message, and questions through the tool, in batches

Two changes to how a Griller talks to the user, both in the Griller's card (and the topics it reads). Not grilled yet.

1. **Closing message.** A Griller in a session of its own ends with a very clear message: either "my work is done, you
   can close this session", or "careful, X and Y remain before you close it". It names the CR's state in plain words
   (grilled, specified, placed: next batch, running batch with the Chief of Staff told, or left in the backlog; or not
   finished grilling) and what remains. Cause: sessions ended as done with no way to tell whether the CR was specified,
   planned or still being grilled.
2. **Questions through the tool, naturally.** The Griller always asks its questions through the host's question tool
   (`AskUserQuestion` on this host), several at once as a batch when it has several, never as a numbered list in the
   text that the user must answer by "1.A, 2.B", and never only after the user asks it to use the tool. It does so
   without being told.

User's words, 2026-12-16 (French): "il faut qu une session de griller dans une session separee se termine par un
message tres clair pour l utilisateur: mon travail est termine tu peux clore cette session, ou attention il reste X Y a
faire avant de clore cette session" and "il faut inciter le griller de toujours utiliser le tool pour poser des
questions en lot, parfois il me pond plusieurs questions et je dois dire 1.A, 2.B, ... ou lui demander d utiliser le
tool. il doit le faire naturellement".

Related: CR-652 (Griller shows more with HTML mocks), same card; share files, no dependency. Destination to ask.
