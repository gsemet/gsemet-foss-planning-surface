# Answers

Owner order (2026-12-02): « Corriges et refait un run. Il faut un support nickel de t3code ». Standing: no questions; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: the four points. Other hosts (Claude Desktop, Copilot) keep their text unchanged.
- Q2 Bounded in-turn poll: one command that waits for the check and returns, within the tool's own timeout; if the check is not done, the Driver polls again in a new command, never a loop that holds the turn past the timeout and never an end of turn.
- Q3 T3 steering wake default 30 minutes (from 15); a project's own `chantier.yaml` value still ranks above.
- Q4 `help stack` gets the two lines of the intent and nothing else.
- Q5 Tests: structure test on the t3code row text; one on the default.

Grilled enough: yes.
