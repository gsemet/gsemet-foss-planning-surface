# Answers

## Q1 What moves to the other environment? (2026-12-15)
The whole Driver: its session, worktree, tests and gate run on one environment. Not only the heavy commands.

## Q2 Who chooses the environment? (2026-12-15)
The allocation is dynamic: the Foreman allocates an environment to each Driver according to the loads and the needs.

## Q3 How does a remote Driver reach the planning folder? (2026-12-15)
The user thought a copy of the planning folder on the other machine would be "a big brake" and asked what the Driver needs to write and whether the board could carry it. Finding: a Driver writes the CR's state through chantier commands (round, note, phase, ship, verdict, handback, lease, msg), which a logged-in client already runs on the board's server (`cli.run`); the rest is its `work/` folder files. So: no planning folder copy on the other machine; state commands go through the board.

## Q4 Where does the remote Driver's `work/` folder live? (2026-12-15)
On the other environment, local to the Driver (recommended option taken). Only what the commands carry (summary, PR link) reaches the board. The Driver's own workers (Verifier, Inspector) run there too. The Foreman does not read those files remotely.

## Q5 `push` and `gate` of a remote Driver (2026-12-15)
The user chose: allow them through the profile (not local runs on the other machine). Today a profile refuses both, because they must run where the worktree is. The spec must say how the command reaches the Driver's machine and keeps the rule that `push` is the one way to publish a branch, by the lease holder, and that no `cli.run` runs in a worktree that is not on the server. To be settled in the spec, with the user.

## Q6 Cost of a remote Driver (2026-12-15)
Count the environments too: `cost`, `close` and `status` read, read-only, the T3 Code store of each linked environment, so the batch's cost stays complete.

## Q7 How the Foreman chooses an environment, and priority (2026-12-15)
Not answered: the user asked to put the CR in P2 for now and leave it open (not grilled enough). Candidate criteria offered and not chosen: the load read from each environment, a per-environment cap of Drivers, a CR's needs (system, tools), an allow-list of environments in `chantier.yaml`. Also open: the effect of an environment going offline, the link to the per-surface cap CR (P1), and the models, logins and tools each environment needs.
