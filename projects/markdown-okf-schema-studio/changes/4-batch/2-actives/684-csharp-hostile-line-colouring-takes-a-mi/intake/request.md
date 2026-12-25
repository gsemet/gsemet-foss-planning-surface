# Colouring a short hostile C# line takes about a minute

Seen by the CR-678 Driver (2026-12-25) while bounding the length of coloured lines.

A C# line of 140 characters of the form `f(var .var .` takes about a minute to colour, on `main` and
with CR-678's change. A limit on the length of a coloured line cannot fix it without removing the
colours of ordinary lines. Not diagnosed.
