# Answers

- 2026-12-08, the user chose this item to be specified tonight for batch-34 ("Corps de PR, Fausse alerte C9, Base de stack, Test instable"), after a retro critic kept it. The kept point's wording: make the PR body readable by an outside reader at the first draft, preferably by lightening the check rather than adding card text. The filed request (`intake/request.md`) is the rest of the scope. The user was not grilled on details: put any question of behaviour or scope under Open questions rather than deciding it; implementation detail is yours.
- The user's standing preference (2026-12-08): "il faut guider l agent pas trop le contraindre" (guide the agent, do not constrain it too much).

## Answers to the writer's open questions (2026-12-08)

1. A wording fault found by the description pass: "Corrige et poste". A: the pass stays VERIFIED, the Driver applies the replacements and posts with no new pass.
2. Internal identifiers (CR number, batch name, `.agents/changes/` path): "Oui", they count as wording.
3. The Inspector's round audit lightened the same way: "Oui".
4. Form faults in proofs (a box left unchecked although its proof is recorded, a carried proof without its earlier SHA): "Simple formulation". They count as wording and do not block. This CHANGES the specification, which assumed they still fail. Wrong or unproven claims, missing gaps and Review items with no recorded pass still fail.

## Answers to the spec critic's behaviour findings (2026-12-08)

- Finding 4 (what the Driver reads before its first draft): the user did not choose; verbatim: "il y a peut etre trop de regle sur les PR, non ? de base les modele comme opus ou sonnet font deja d excelent PR. Donne moi la structure des regles et pkoi il y en a autant. propose d en supprimer et ne garder que ce qui  est necessaire pour des modeles comem opus ou sonnet". The scope is being reopened; the specification is on hold until the user decides.
- Finding 6 (a recorded proof whose line shows no SHA): "Formulation".
- Finding 7 (a project's own PR rules): "Non". A replacement there too, unless the project's rule itself says the fault refuses the PR.

## The scope after the before/after page (2026-12-08)

The user, verbatim: "la sortie de la PR actuelle en fait est tres bonne je ne veux pas vraiment changer. Donc dans ta proposition, tout ce qui est defini doit etre gardé. par contre le internal reference doit etre sortie de la section details collasapble.  par contre peut etre que l on peut garder ce modele mais alleger quand meme les regles pour le remplir et laisser l agent de faire tout seul. montre moi ce que tu proposes de retirer dans la carte elle meme (un diff)"

So: the template's sections all stay; "Internal references" moves out of the collapsed Details block; the rules for filling it are lightened and the agent is left to it. The diff is being shown; not yet approved.

## The user on the diff of the card (2026-12-08)

Verbatim: "la partie sur l inspection me semble un tout petit peu leger tu peux garder un certain nombre de point: langue, missing section (attention, je vois quil y a des section a none, un section vide ne doit pas apparaitre tout simplement), verifier que le ticket associé est bien present avec le bon verbe, le point 3 est a garder mais en allégés, les autres points aussi. peut etre la 9 tu peux l enlever. mais les check sont bien, fait en un version plus direct mais garde l essentiel de l existant"

So: the Inspector keeps its checks, written more directly; an empty section does not appear at all (no "None" sections); the ticket and its verb are checked. A second draft of `prototypes/pr-template.proposed.md` is shown for approval.

## Second audit draft (2026-12-08)

The user approved `prototypes/pr-template.proposed.md` as it stands ("Oui, l'appliquer"): the
specification is rewritten on that card (its rules, template comments, `Internal references` after the
fold, empty sections left out, and "The audit"). The Verifier's description pass follows the same rule.

## Spec-critic fixes for the writer (apply each, or say why not)

1. Limit the change to the Inspector audit topic to sentence faults; leave proof-form faults to the
   Verifier's description check.
2. A `minor` item names the section, the fault and the words to change, within the 300 characters
   `inspector.md` allows.
3. Name the pending CR `513-sc27-card-gates-process`, which also edits `inspector-audit.md` (the
   CUT_FROM ceiling of 1,249 in `test_help_topics.py`): the second to land owns the ceiling.
4. No card writes a `description pass NOT VERIFIED` note: name the real count source (the proof files
   and the `Wording:` lines) or drop "notes".

## The writer's questions on the second draft (2026-12-08)

- A posted description that does not render (broken fold or line breaks, an image link that leads
  nowhere): "Oui, refuser". The Verifier still refuses it, as today.
- A delivered change the description does not mention: "Non, ça bloque". It joins the "Blocking" line,
  beside a gap left out. Update the proposed card and the specification.
