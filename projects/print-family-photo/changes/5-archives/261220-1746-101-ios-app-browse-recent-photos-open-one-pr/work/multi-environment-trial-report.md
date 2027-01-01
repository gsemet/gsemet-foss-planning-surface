# Multi-environment trial report: Board and Foreman on Windows, Driver on a Mac

Author: Chief of Staff of batch-01 (chantier 0.19.0), 2026-12-20. For chantier's multi-environment work
(CR `run-drivers-on-other-t3-code-environment`). Facts first, then proposals. No secret, link or personal
identifier is in this file.

## 1. Setup and outcome

- Board, Foreman and Chief of Staff on Windows; one Driver on a MacBook (Xcode) through a second T3 Code
  environment, reached with `t3_thread_send` / `t3_thread_launch` and an `environmentId`. A chantier
  `login` profile on the Mac pointed to the Board (plain HTTP on the LAN).
- One CR (CR-101, iOS app, SwiftUI) over 7 rounds; five spec amendments written mid-batch; cost to date
  at least 15.80 USD. Roles used: investigator, coder, inspector (Claude Sonnet 5.5 as Coder and
  Inspector; the Driver itself was switched to Gemini Neon in Antigravity for round 7 while idle).
- Final state: the user took over by hand in a debug session on the Mac, merged two PRs and tagged v1.0.0
  outside the rounds. The Board still said "coder r7" until the Chief of Staff recorded
  `order merged CR-101`. The batch was then paused (epoch 1), not closed.
- What the Board never recorded for CR-101: a long gate, a Verifier run, a linked PR, a verdict, a
  handback.

## 2. What worked

- A Driver on another machine can run the whole round loop (coder, inspector, commit, push) when its
  brief text is inline in its prompt.
- Switching an idle Driver's model to another provider (`t3_thread_configure`, Antigravity Gemini Neon)
  worked: it started its Coder and Inspector subagents and finished round 7 without trouble.
- A read-only Opus advisor on the pushed head found what the Driver's own media check missed.
- A debug session on the Mac, in a separate checkout with a local-only branch, then `git cherry-pick -x`
  of its commits by the Driver, was a clean handoff (worktree never shared at the same time).
- Declaring the project's gate as a recipe (`just longgate`) worked on the Mac when run by hand.

## 3. What did not work (in order of weight)

1. **Commands bound to the Board's machine.** `gate` and `push` are refused through a profile
   (client-side, NEVER_REMOTE). `push --profile local` on the Mac answered "unknown batch" (the Mac's
   client holds no batch state). `take` recorded a Windows worktree path, so `verdict`, `ship` and
   `handback ready` could not succeed from the Board (`no worktree at <path>`).
   Consequence: the PR was opened and pushed by hand (user-authorised), and no gate was recorded.
2. **Briefs copied by hand drifted.** The Mac cannot read Board paths, so the Foreman pasted briefs inline.
   Slips in rounds 1, 3, 4, 5, 6: a wrong PR URL, a mistyped line, "unchanged since round 4" while the
   Coder had started on a card rebuilt from memory, a facts block shortened by the Driver although the
   Foreman pasted it whole. The Driver also read the spec from its own copy on the Mac.
3. **Clocks and leases.** A stopped or waiting remote Driver shows "lease not confirmed" for hours;
   Driver and Board clocks differ, so a lease read as live or dead depending on the clock. `next`
   proposes `take --reclaim`, which the floor forbids.
4. **Round limit versus amendments.** Five mid-batch amendments each needed a raise of the round limit
   (3, 4, 5, 6, 7), each on the user's word. A spec may only be written while the Driver is stopped.
5. **No notice from a finished remote run.** A Driver ended a turn without reporting its Coder's result
   and had to be nudged; `t3_thread_wait` failed twice with HTTP 504; background polling returned faster
   than the clock moved.
6. **Evidence the Driver gave alone was unreliable.** It reported a 9:41 status bar and "simulator, no
   notification" while the published files showed the real clock, a French share sheet and a notification
   dialog. The Inspector approved an uncommitted interdiff, not the committed head, and in round 7 ran only
   lint and test.
7. **Mac passes, runner fails.** Three rounds (4, 5, 6) lost to timing assumptions valid only on the Mac
   (a fixed `sleep 2` before "Recording started", a dialog).
8. **Floor 10 incident.** A Coder ran `pkill -f` on its own probe and killed its own shells by PID; nothing
   of the user's was touched.
9. **Smaller points.** The first Inspector launch was refused because the Driver's prompt lacked the
   `Read <role>.md` line; `brief --epoch` is refused for coder and `brief cr-driver` needs `--lease`;
   `foreman set` recorded a wrong session id; a corporate network proxy blocked the Mac's model API
   calls until the user turned it off.
10. **Public repository leaks found late.** A corporate author e-mail on 13 commits of the PR branch,
    a real clock and French share-sheet entries in demo media. The advisor review ran only on the diff and
    published media; the CI logs of runs in progress could not be read.

## 4. Proposals

### Principles
1. The Board records, the environment executes.
2. Pull, do not paste: the Driver fetches its brief and the spec version from the Board; the Foreman sends
   only a pointer.
3. Server time only: a lease is "last seen N minutes ago" on the Board's clock; a parked (idle, waiting)
   state keeps it alive.
4. Attested evidence: a gate report carries command, head sha, exit code, test counts and a log link; the
   Board checks the sha against the pushed head.

### Model
- **Environment** (named): capabilities (`macos`, `xcode`, `gate`, `push`), worktree root, model per
  role. The local machine is the default environment, same code path (no regression).
- **Routing by requirement**: a CR declares `requires: [macos, xcode]`; the Foreman picks the environment.
- **`take` records `{env, path}`**; the Board never assumes the path exists locally.
- **`chantier push` stays a command, run where the worktree is**, with the policy inside the tool: only the
  CR's own branch, only `--force-with-lease=<branch>:<expected sha>` with the sha given by the Board, never
  `main`, valid lease, clean tree; a plain push when no rewrite is needed; it reports the head to the Board.
  Benefit: one stable command a user can allowlist once, instead of raw force flags the agent writes (a
  permission classifier has refused force-with-lease before). Not guaranteed: a wrapper that forces
  internally may still be judged by its effect.
- **Push observed**: the forge reader of the Board sees the new head; a Driver's report is cross-checked.
- **Long gate declarable two ways**: a command run in the environment, or a forge check
  (`ci:<job>`). The Board accepts either as the recorded gate.
- **Spec with one writer**: `order amend`; the brief carries the spec's hash; a Driver refuses a mismatch.
- **Human takeover**: `order adopt <cr>` (the user took over; the Board reads the forge and records the
  merge); a **pairing session** role with a separate checkout and a local branch, handed back by
  cherry-pick.
- **Independent media and privacy review** as a step (read-only advisor on the pushed head and the
  published artifacts), with a checklist: clock, locale, notifications, author e-mail, CI logs.
- **Security**: a token per role, scoped to a lease; TLS or a tunnel as soon as an environment is not on the
  same network; key rotation; no key in a URL.

### Rollout
0. Add the environment field and capabilities; show them in `status` (no behaviour change).
1. Server-time leases with a parked state; briefs and spec by pull.
2. Gate and push reports; CI accepted as a gate.
3. Routing by requirement, several environments in parallel, `adopt`, pairing session.
Test without a Mac with a fake remote environment (a second shell or a container) playing the Driver.

## 5. Open questions for chantier

- Where does the batch state live for a remote client: an API only, or a replicated copy?
- Should the Foreman or the Board create the worktree on a remote environment (a `prepare` step per
  environment)?
- How does a Driver on a non-Claude provider run the plugin's agents (Coder, Inspector)? It worked with
  Gemini Neon here because the roles were Claude subagents.
- What is the minimal evidence the Board needs to accept a gate it did not run?
