# A release order must not stall overnight on a question

Source: filed by the Site Manager at the surface Chief of Staff's request, 2027-01-01. The user's words were typed in that session and are relayed here, about 10:25 local: "Tu es encore resté bloqué cette nuit au lieu de tout finir alors que je avait donné l ordre de faire la release", then "C est une question des contrôle dans chantier qu'il faut trouver". Not for 0.21.0: no scope change, no delay to that release.

## Facts (local time, 2027-01-01)

Order at 02:02: "Fusionne toi et fait les release tout seul". Chantier 0.21.0 waited from about 02:04 to 10:16, Studio 1.19.0 from 03:10 to 10:16 (Studio `events.jsonl`: after the `blocked fix` hand-back of 02:10:26Z, only Foreman heartbeats until the merge record of 09:16:53Z).

## Causes found in the cards at 341c0353

1. `references/site-manager.md`, "Asks first" item 2: stopping "your own board or watcher too" needs the user's yes in this turn. `references/sync-checkout.md`: a pending sync before an eval means the operator does not start, and "No answer: the offer stands". This conflicts with "Never stop for a minor decision: a batch-delivering step that can be undone is decided".
2. `references/topics/release-stale.md` (last line) and `rails_release.py:151`: a release's `blocked fix` starts its fix only under `--grant-fixes`; else it is an ask. CR-716 had `"fixes": false`, and the release order (O-290) was recorded as approval of the merge and publication, without the grant ever being asked about or set.
3. `references/chief-of-staff.md`, "The watch": each wake tells what is new, else says nothing. No rule makes anyone look at a wait that lasts while the user is away and start what needs no user.

## Proposed, to grill with the user

1. Under a recorded release or "finish everything" order, the Site Manager stops and restarts its own Board and watcher for a due sync without asking, when they are the only holders and no gate runs; it tells it after.
2. A user's order to release on your own also lets the release's fixes be prepared (fix CR, its checks), within the budget and the three-fix limit. Merging the fix stays governed by what the user said. If a waiver is the other way out, offer it, but start the fix without waiting.
3. When everything waits on the user for more than 30 minutes, the Site Manager or Foreman lists what can move without them and starts it, or records why nothing can.

Unchanged: no publication with a red check, no skipped mandatory check, no budget exceeded without the user's word.

Related: `2-backlog/P2/autonomy-command`, `2-backlog/P3/night-watch-independent`, CR-707.

## Added 2027-01-01, relayed by the surface Chief of Staff

The user's words, about 10:30 local (typed in that session): "Quand je te donne l'autorisation d être autonome tu me liste les permisson que tu auras besoin et je te confirme tout ça et après tu vas au bout du bout".

Requirement: when the user grants autonomy, the steering session first lists, in one message, every permission it may need to reach the end (merges, publication, fixes and their merge, budget ceiling, stopping its own Board or watcher, closing the batch), with what stays forbidden. One yes covers the list and is recorded (approvals, grant with fixes, budget); then it goes to the end and asks again only for something outside the list.

To grill: whether a Chief of Staff may relay that yes for the merges and publications named in the list.

Overlaps `2-backlog/P2/autonomy-command` ("it names what would block, then goes on alone"): link the two.
