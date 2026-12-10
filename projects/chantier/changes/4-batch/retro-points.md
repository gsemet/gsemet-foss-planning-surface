# Retro points, batch-34, second pause (2026-12-10): CR-598, CR-599

- [chantier] The user asked for the release commit "ready to release" by morning; the Release driver was refused the push of the release branch and the version PR (ask A-16, `release go`), so the morning found a local commit only, and the user answered "Oui il faut pousser pourquoi tu ne l'as pas fait ?".
  - evidence: events.jsonl 1677, 1678; order O-47; CR-599 work/next-steps.md
  - home: card line
  - count: 1 ask, about 6 h of waiting
  - why not code: the release card could say that an ask for a version PR by a set time covers its push, or the CoS could ask for that approval when the release is ordered
- [chantier] The Release driver's push approval and the version PR were refused with "--wait approval refused: CR-599 has no recorded PR", so the approval could not be recorded as a wait before the PR exists.
  - evidence: events.jsonl 1677; the Driver's hand-back
  - home: refusal
  - count: 1
  - why not code: `release go --wait approval` could accept a CR with no PR yet when the step is the push that opens it
- [chantier] One release took 6 Release Driver starts: report PR wait, push approval, merge, tag and publish approvals, and the tag itself, which only the steering session may run.
  - evidence: events.jsonl 1647 to 1749; CR-599 hand-backs
  - home: next: or state line
  - count: 6 starts
  - why not code: the approvals could be asked in one ask at the start (push, tag, publish), so fewer stops
