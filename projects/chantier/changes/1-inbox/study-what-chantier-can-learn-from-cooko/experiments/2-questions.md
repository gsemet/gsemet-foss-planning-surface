# Questions that wait for the human: cookout 276391cb against chantier 0.21.0

Read in the code; neither product was run. "W" = skills/chantier/scripts/cli/src/chantier/ ; "R" = skills/chantier/references/ ;
"P" = the planning surface's projects/. Measures: P/markdown-okf-schema-studio/changes/4-batch/{batch.json,events.jsonl}
(batch-16, T3 Code, running): the only full batch record found in the planning surface.

## One question, step by step

### cookout
1. The agent posts, naming the person. 2. The server makes an inbox item with its reason (inbox/index.ts, InboxReason).
3. The person has the page open: count in the title (page-title/index.ts), row in the Inbox. No browser or phone
notification was found in app/, packages/ or public/. 4. Open the row: the thread opens beside the list with a composer
(views/lib/inbox-conversation.tsx). 5. Type, send. 6. The agent gets it by `cookout watch` or the runner.
Human actions once the page is open: open, type, send. Same on a phone, if the board is reachable there.
Lost: nothing tells a person whose page is closed; an agent nobody runs is not woken; two failed wake runs = undelivered,
said in the thread. Stale: `thread_moved` protects AGENT replies only, and only with `--seen`
(messages/lib/server/thread-moved.ts, `author.kind !== "agent"` returns nothing). A person answering a dead question is not warned.
Approvals: joins and logins have a button/code page (views/lib/approval.tsx). Any other approval = typed text.
Message Action is a name only (decisions #97, "Implemented in: none yet"); #1287 has no comments and no code.

### chantier
1. Driver: `handback <cr> blocked question: ... [--wait answer="..."]`, then ends. 2. Foreman: `asks "question ..."`, line to the
Site Manager. 3. Site Manager words it in its session (no form while its batch runs: R/hosts/t3code.json:693,
claude-code.json:558). 4. User answers in that session, desktop or phone, by the host. 5. Site Manager writes
02-answers.md, `wait clear` if typed, order note (R/topics/driver-question.md). 6. Foreman takes the CR.
Human actions: open the thread, type, send. Starting from the Board: Notifications, read "Answer in: <title>", leave the Board,
find that thread by title, type, send. "Open" on a question opens the CR's folder, not the session (W/clients/web/js/inbox/entry.js).
Grill: text, then the host's form (4 or 5 questions), same on the phone.
Lost: batch-level asks never reach the page; an idle session with no watcher. Stale: see F2.

## Can the user answer or approve from the Board today?
- A question, approval, merge or block: NO in the web client. entry.js has Open, Snooze, Later, Discard; no op in W/board/api/ops.py.
- A start: YES. Dropping a CR on the running batch is "the user's go" (R/topics/watcher-board.md:6). Board write ->
  `board@1` journal line -> watcher -> Site Manager -> `order add`. The return path exists and is proven in use.
- A grill answer: built (`griller.send`, ops.py:240,307) but the button is off: GRILL_BUTTON=false (js/panel/griller.js:41),
  the owner's choice (CR-482, web-board-Q6).
- A terminal logged in with `chantier login`: any command through `cli.run` (ops.py:266), `wait clear` and `order` included.
- Decided before: CR-444. The user: "act" opens links only. Q16 (Fable advisor): answering, approving, merging from the
  board out of scope. CONSTITUTION.md:263: the Board never edits a batch, never messages an agent.
- Use of the existing path: `board@1` lines: chantier 3 running-batch; studio 2 running-batch + 12 moves.

## Measures (batch-16)
86 blocked hand-backs, hand-back to next take (or drop/merge), classed by their first words (my regex, approximate):
| class | n | median min | max min | with a typed wait |
|---|---|---|---|---|
| question / approval / decision | 15 | 1.5 | 552 | 2 |
| rounds | 33 | 3.1 | 697 | 0 |
| waits for CI or the stack | 14 | 70 | 195 | 0 |
| waits for a merge | 4 | 365 | 508 | 2 |
| other | 20 | 45 | 936 | 0 |
Typed waits: 4 in all, 4 never cleared.
Slow questions: CR-664 552 (overnight), CR-690 138, CR-684 59, CR-683 56. One question was still open. The rest: under 5 minutes.
Limit: the record does not say who answered (the user or the Site Manager), nor where the user was.

## Findings
F1. "What needs you" shows things that need nobody. needs.py:70-73 makes an entry of EVERY blocked CR. But
   handback-other.md:6: `blocked waits: <what>` "is for a thing already on its way that no one decides", take-back.md:6: "is no ask".
   14 CI/stack waits, 17 h in total, were therefore "Blocked" entries under "What needs you", each able to raise a browser
   notification and a surface-watch event (the watch tells needs_you), i.e. a paid wake of the Chief of Staff.
   Wording is free: of those 14, 3 begin "waits:", the others "waiting on/for", "awaiting", "CI pending": a prefix test misses most.
   It also hides too much: CR-661 and CR-662 were "waits: merge of #779", the user's own merge, and a release may say
   "waits: ..., then the user's word" (release-ship.md:5). So: have the hand-back record CI waits as `--wait pipeline`, and drop from
   the page only a CR whose open waits are all `pipeline`. The token gain is small: the watch wakes every 10 minutes anyway.
F2. Answered questions stay open. `take` clears no wait, by spec (CR-409 03-change-spec.md:230). needs.py:38 shows a wait until
   cleared. CR-690: asked 10:35, taken 12:54 with "A-29 answered", merged 18:36, wait never cleared: 5 h 42 as an open question.
   One case of two `answer` waits (the other CR was dropped). surface_events.py:85 `_moved` already knows the rule for asks; needs.py does not use it.
   cookout derives it: a nudge is unread only while nothing happened in the thread since (decision #83).
F3. Questions with no typed wait show as "Blocked"; batch-level questions show nowhere (A-50, A-51 `question batch repair`;
   budgets). CONSTITUTION.md:270-276 keeps them out of needs_you on purpose.
F4. SeatRecord holds `link` (records.py:277) and state.py:176 drops it. CR-444 Q5 said "no session address exists in the board".
   On T3 Code the link is `t3-thread://...`; safeUrl (format.js:53) accepts http(s) only; the live studio seat has link null.

## Refuting "answer from the Board" (the study's draft recommendation)
For: real gap; return path exists; cookout's best point here.
Against: most questions wait minutes; the slow ones are absence, which the Board cannot end: its notifications need an open page,
and not on plain HTTP (CR-444 Q9). The host already lets the user answer on the phone, in context. Two places to answer = a race, so
an answer must carry the wait id and be refused once it is cleared; with F2, the base it would rest on is wrong today. Two of 15
questions had a wait id. Plain HTTP + one shared private key = anyone holding the key speaks as the user. It wakes the Site Manager
like a typed answer: no token gain. So: F1 and F2 first, then try, `answer` waits only, never merge/approval/publish.

## Left
Nudges (3 and 10 days; chantier waits last hours, and the watch wakes every 10 minutes) ; server-kept read state (CR-444 Q7 chose the device; no
complaint found) ; threads, titles, closing ; offline alerts (seat liveness is the host's) ; join approval by code ; shortlinks (talk-to-user already links) ;
Message Actions (unbuilt).
Related, filed: 1-inbox/a-release-order-must-not-stall-overnight (8 h stall: the cause is rules, not the lack of a button), P2/autonomy-command.

## Not verified
No page or phone was opened. T3 Code's own phone notifications. Whether F1 caused a paid wake in practice: the surface watch is newer than most of batch-16.
