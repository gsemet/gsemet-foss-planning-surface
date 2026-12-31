# CR-706 verify: VERIFIED

Head: 8558425ac25589cf54cb1476c4aa690606036ed2
Base: dfb40f9f53eae0f156c653a25f71b6221cd4bc38 (PR https://github.com/gsemet/chantier/pull/769)
open: none
Not owed here: the local Windows `scenario` run (C21, the top of the stack's).
Left for the Driver: attach the pictures of C9 (`verifier/evidence/before-after.md`).

## Claims

Every claim is judged at 8558425 (`8558425ac25589cf54cb1476c4aa690606036ed2`). "Base" is a
detached worktree of dfb40f9, removed since. Scripts and outputs named below are in `verifier/`.
The prepared records are a temporary project under `scratch/`, removed since; its transcript is
`verifier/flow-c3.txt` (board keys replaced by `<key>`), made with `flow.py`.

C1 PASS (8558425): the old name is left only in history and in readers of old data.
`python -I verifier/search.py <checkout>` (ignores case; `-`, `_`, space or nothing; plural; split
over lines). Head, `verifier/search-head.txt`: `NAME: 16 outside history, in 11 files; 511 in
history folders`, `split over lines, outside history: 0`. Base: 2175 hits in 427 files. The 11
files: `evals/kit/audit.py`, `behaviour.py`, `dry_run.py`, three `behaviour-fixture` inputs,
`clients/web/js/model/receipt.js:38`, `core/steering.py:12`, two tests with an old-name case
(`test_board_activity_client.py:78`, `test_cost_receipt.py:139`). The `CoS` hits left are the word
"cost". File names: `behaviour-fixture/.../s-cos.jsonl` (old data) and `commands/cost/chief.py`
(internal). History untouched: `git diff dfb40f9 8558425 --stat -- docs/release-notes
evals/results` prints nothing; in `docs/proofs` only 3 headings `message-chief` ->
`message-site-manager`.

C2 PASS (8558425): `brief site-manager` in the temporary project: `Read
<scratch>/p/.git/chantier/briefs/p/batch-02/none-site-manager.md whole, first.`, exit 0; the brief
gives each agent's first line as `chantier <role> for the Site Manager, in the project <path>`.
`roles.yaml`: 6 first lines said "for the Chief of Staff" at base, 6 say "for the Site Manager" at
head. `brief chief-of-staff`: `error: brief: unknown role 'chief-of-staff'; roles: cr-driver, ...`,
exit 2.

C3 PASS (8558425): records written by the base CLI (a closed batch-01 with its stored receipt
label `Chief of Staff, steering the batch` and share `chief`; open batch-02 and batch-03 with
`actor` `chief-of-staff` and `chief_transcript` `uuid-old`), read by the head without error:
- `status --batch batch-02`: `steering direct (the Site Manager)` (base: `(the Chief of Staff)`).
- `log CR-102`: `site-manager add ...` for the stored `chief-of-staff`; note text stays as written.
- `cost`: `Site Manager, steering the batch: $2.180 (20 calls, 100%)`, `Site Manager, whole session`.
- Terminal client `live --once` on batch-03 (stored actors `chief-of-staff`, served by the head
  Board): `site-manager open`, `site-manager add CR-103`.
- Board: Costs shows both receipts as "Site Manager"; History 2 done; Dashboard "Outside the
  batches (grill, Site Manager)"; no page error. `project.state` still returns the stored receipt
  label; the web client maps it.
- Cost row type: rows are computed from transcripts, none is stored. An old type given to the head
  reader: `cost_label({'agent':'main','type':'chief-of-staff','grill':0})` ->
  `Site Manager, steering the batch`; `shown_actor('chief-of-staff')` -> `site-manager`.
`cost --batch batch-01` (closed) says `error: unknown batch batch-01` at base and head alike.

C4 PASS (8558425): on a copy of the real surface, remote removed (the real one is never served:
its Board pushes). Base then head Board, same `--clock`, no forge login: `costs.get`,
`dashboard.get` (all) and `history.get` (November, December) give identical JSON (36 closed
batches, 36 points, spent $117.7292 recorded). Page text of History, Costs, Dashboard
(productivity, spending) and an earlier receipt: 1394 lines each, equal once the two role labels
are folded; no page error. `git status` of the copy stayed clean after both. The real surface's
`git status` showed nothing made by the reading (its changes were there before, or are agents'
notes).

C5 PASS (8558425): head commands on the old batch write `actor` `site-manager`, e.g.
`{"actor": "site-manager", "kind": "chief", "cr": null, "transcript": "uuid-new"}`; cost rows are
computed with type `site-manager` (`commands/cost/sessions.py`, `_mark`). Old values stay.

C6 PASS (8558425):
- `audit.py --sandbox`, base and head, on a run the base kit made (`dry_run.py --case
  audit-cos-prompt --keep`: `dry run: 1 of 1 cases as expected`), the model judge turned off
  (`audit_nojudge.py`), cost on. Foreman steering: 404 lines each. Variant with direct steering
  (my edit of that scratch run): 407 lines each. In both, once the role label is mapped, the only
  line that differs is `| chantier now |` (`the same commit` / `differs: 8558425...`). Figures
  equal, e.g. `steering the batch: $0.001 (39 calls, 45%)`; the role table key `chief-of-staff`
  becomes `site-manager` with the same values.
- `behaviour.py`, base and head, on a saved real run made under the old name (real-foreman of
  2026-12-27, read only): exit 0 both, 51 files read both; equal apart from commit and date fields
  and the order of `s_list` (sorted by role name). Old name in the output: base 12, head 0.

C7 PASS (8558425): CI `just check` at this head passes (checks under C21); it runs
`test_roles_data.py::test_the_shipped_files_agree`. `gates/roles.txt` (no SHA of its own):
`roles: 22 roles, 17 wrappers on 2 hosts agree`.

C8 PASS (8558425): `log CR-706`: `before first push at 8558425: just mod: pass`; log
`gates/mod-rebase.txt` (137 pass, 0 fail; plugin validation passed with warnings).

C9 PASS (8558425): before (dfb40f9) and after (8558425) pictures made, 7 of Board pages and 13 of
diagrams (every changed `docs/*.svg`), in `verifier/evidence/` with `before-after.md`; the Driver
attaches them. Old name in each SVG's source: 2 to 21 before, 0 after. 60 Board shots compared by
pixel: the other differences are animation or sync timing.
Look: the 20 pair images and the 9 changed `docs/chantier-web/*.png` the PR carries were each
opened. No username, login name or home folder; paths shown are made-up (`/home/demo/...`). The
role reads "Site Manager" (`SM`, `site-manager`) after; nothing clipped. Known gap, listed in the
PR: `docs/direct-mode-session.png` and `docs/status-report-done.png` are unchanged.

C21 PASS (8558425): `gh pr checks 769`: `just check` (ubuntu 20m57s; windows 1/2 30m50s; 2/2
19m44s), `just eval-dry-run` (ubuntu 4m37s; windows 10m19s), `just scenario (ubuntu-latest)`
10m4s: all `pass`; run https://github.com/gsemet/chantier/actions/runs/52962360209; `headRefOid`
is this head. The local Windows `scenario` is owed by the CR on top of the stack, as the claim
says; not run here (`status`: `long gate owed: none`; the handoff's long gate box is open).

C22 PASS (8558425): no ceiling of `test_brief_bytes.py` is raised: its diff renames the key
`"chief-of-staff": 12_600` to `"site-manager": 12_600`; CI ran it. Measured by real `brief` at
base and head on one temporary project (`brief_sizes.py`, `brief-sizes.txt`): 21 briefs shrink by
4 to 22 bytes, the Site Manager's grows 12521 -> 12537 (+16, under its ceiling). The claim's
"figure" is read as the ceiling.

C23 PASS (8558425): the old-name batch-02 (opened by the base, `chief_transcript` `uuid-old`):
- `seat take s-new` without `--over`: `error: the seat is held by s-old (unknown): take it over
  only on the user's word, with --over s-old`; with it: `batch-02: Site Manager transcript
  uuid-new`; `chief_transcripts` then holds both.
- `close --yes`: `closed batch-02`, `Total: $3.05 of a $50 budget`, `Site Manager, steering the
  batch $3.05 (100%)`: the old transcript's calls are priced with the new one's (31 calls).

C24 PASS (8558425): brief facts `session title: [Battle] 💬 P · SM (Batch 02)` while the direct
batch runs, `session title: [Battle] 💬 P · SM` after the close; `help titles` gives both forms.

C32 PASS (8558425): the lone `chief` hits (592 outside history, 89 files, `lone-head.txt`) are
internal: record keys, the event kind `chief`, identifiers, CSS classes, i18n key names whose
values say "Site Manager", demo and scenario data, test names. No card, topic, doc, printed
message or client text shows it.

C33 PASS (8558425): `help` resolves the 8 renamed topics (`refused-push-site-manager`, `-more`,
`refused-rebase-site-manager`, `release-site-manager`, `-approve`, `-after`, `-auto`,
`stack-changes-site-manager`), exit 0; the old `refused-push-chief` is refused, exit 2.
`host message-site-manager` prints on claude, copilot and t3code. `links.py`: 392 links and 31
path pointers; the same 2 are broken at base and head. The web help topic's anchor in
`docs/use-cases.md` resolves (`c33.txt`).

C34 PASS (8558425): the PR's body, as posted, holds "Text for the release notes" with the four
points of "The switch": new name and command, old ones refused; start every session again; on
T3 Code run `scripts/install_t3code_skills.py` again; reword your own rule files.
