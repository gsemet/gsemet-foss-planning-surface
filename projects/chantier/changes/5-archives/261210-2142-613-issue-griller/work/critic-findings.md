# Spec critic findings (2026-12-10)

1. **claim** — "The flow" 4 and 7, "The host rows", Evidence matrix. The Griller's 24 h life rests on its watcher's end or expiry starting a turn of an idle session that has no user and no batch. The repository proves this on no host: T3 Code's `run-watcher` re-arm and its 30-minute `schedule_task` net are both tied to "while a batch runs or is paused", and Claude Code's and Copilot's rows are `untested`. Claude Code's `start-foreman` means also pass `initiation: "user_asked"`, which an owner's comment is not. Touches behaviour.
   Draft question: on which hosts may the Chief of Staff start an issue Griller in this CR?
   - A. T3 Code only (recommended); on the other hosts the `start-issue-griller` row says "not done here" and the Chief of Staff keeps CR-601's acknowledgement.
   - B. All three hosts, with untested rows, proved after merge.
   - C. T3 Code only, and the session is not kept idle: a new Griller per comment burst (reopens Q10).

2. **intent** — "`issues budget`", "The issue Griller's watcher", Q19/Q38. Each watcher expiry (every 30 minutes on the `Monitor` way of `t3code.json` and `claude-code.json`) wakes the Griller to re-arm, so up to 48 wakes in 24 h are priced into the issue's 5 $ on an Opus list. The budget can be spent, and the owner asked for a yes, with no answer given. Q19 asked for a limit "announced before it is passed", but the check runs only before an answer. AGENTS.md's Foreman-watcher paragraph records the same cost (41 timer wakes of 291). Touches behaviour.
   Draft question: what do the Griller's idle wakes count for?
   - A. They count, and the spec states the idle cost per 24 h in the docs and the limit notice (recommended).
   - B. The session ends much sooner than 24 h without a comment (reopens Q14).
   - C. They count and nothing more is said.

3. **intent** — "Label creation" and Documentation, Q36/Q27. Q36 wants the cost said when the listening is turned on, each live Griller's watcher included. CR-601's cost line still says "each /chantier comment wakes this session for one turn", and this spec does not change it. Touches behaviour (what `issues on` prints).
   Fix: `issues on`'s cost line gains the Griller sessions the listening starts (one per issue, up to `issues.budget` each before a yes, its watcher re-armed for 24 h).

4. **claim** — "The issue Griller's card", Start and "Which comments it answers". The card reads the thread with `gh issue view <n> --comments --json …` and tests `updated_at` = `created_at` and a `re:<comment id>`. The repository does not prove that this read gives an edit time or the REST comment id; CR-601's check uses `gh api repos/<o>/<r>/issues/comments/<id>` for exactly that. A REST list of the thread (`repos/o/r/issues/7/comments`) matches none of the capability's rules (`gh api repos/*/issues/comments/*`). Touches behaviour (Q37, Q39).
   Draft question: how does the Griller check "never edited" on the whole thread?
   - A. One more read and allow rule, shown at `issues on` (recommended).
   - B. One `gh api …/comments/<id>` per candidate comment, under CR-601's rule.
   - C. Trust the hub's filter for routed comments and check only those.

5. **inconsistency** — "`issues claim`"/"`issues budget`" against `hub/autostart.py:37` and `costs/t3code.py:127`. `session_key()` strips everything but `[A-Za-z0-9-]`, and T3 Code thread ids may carry `mcp:` (`own-session-id` row: "never shortened"). The store's `_resolve` matches only the exact id, the Claude uuid, or `mcp:` + id, so a stripped key may price as "spend not read". No behaviour change.
   Fix: `sessions` records the host's own transcript id as given, beside the lock key.

6. **inconsistency** — "The role, as data": `commands: [issues, summary, watch, access, host, help]`. The card runs `$CHANTIER seat` (the `writer:` line), and T3 Code's `message-chief` takes the Chief of Staff's `threadId` "from `seat`". No behaviour change.
   Fix: add `seat` to the role's commands.

7. **inconsistency** — "The host rows", `run-watcher`. Only the T3 Code and Copilot means gain the issue Griller's re-arm sentence. `claude-code.json`'s row re-arms "while a batch runs or is paused, else at the user's next message", which an issue Griller never has. No behaviour change.
   Fix: the Claude Code row gains the same sentence.

8. **inconsistency** — "The Chief of Staff" against `chief-of-staff.md:25-27` and `concepts.md:14`. The card's "never" line also forbids "or let another session" post, and `abandon` or a priority "but on the user's word". `concepts.md` says a comment carries no cost. The spec amends the line for the state comment and label only, calls the comment the user's word for `specify` only, and lets the budget notices name a cost. No behaviour change.
   Fix: the "never" line also excepts the issue Griller's answers; the topic says a checked owner's comment is the user's word for `triage`, `order add` and `abandon` too; `concepts.md` excepts the budget notices from "no cost".

9. **inconsistency** — header, "it changes no behaviour of A that A's tests pin, but the two named places". The spec also replaces A's label read (`gh api repos/<o>/<r>/labels/chantier`, whose refusal `test_issues_command.py` pins), A's card line ("until the issue Griller exists, only acknowledge"), A's docs sentence on the acknowledgement, and every `issues.json` write (through `hub/issues_file.py`). CR-601 is still in round 2. No behaviour change.
   Fix: name these four among the changed places, and say the docs sentence is removed.

10. **inconsistency** — "The role, as data" against `roles.yaml:5-12` and AGENTS.md. `kind: worker` with null wrappers and no `session_model`: the file marks a session by `session_model: true` (the Foreman, `kind: steering`), and AGENTS.md defines a worker as "a subagent a Driver starts", whose fast gate and whole host rows follow from the kind. No behaviour change.
    Fix: say how `models_of` stands beside `session_model`, and that the kind gives this role no worker rule.
