# Speed up chantier's slow tests

`just test` takes about 10 minutes on 16 cores and about 21 minutes on a CI runner. Make the slow tests fast (shared setup, fewer subprocesses, in-process calls) with the same checks: no test or assertion removed, and coverage compared before and after. Before and after times are given. See intake/request.md and 02-answers.md.
