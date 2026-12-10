# Spec critic findings (2026-12-10)

Checks done; here is the list.

1. **intent** — `03-change-spec.md`, "Decisions of the grill" last paragraph ("the writer's four questions"), area 6 ("is open (question 1)") and "Questions for the Chief of Staff" 1.
   Evidence: `02-answers.md` holds five settlements, and the fifth already answers it: on Claude Code and Copilot, offer only the retro critic list's first model with its cost, or no review.
   Touches behaviour: no. Fix: write settlement 5 into area 6 and the Decisions paragraph, and drop the open question.

2. **intent** — area 6, "starts the `retro-critic` … with the report's findings as its points".
   Evidence: the owner asked whether another model re-reads the report (study-driver-Q5). `references/retro-critic.md` only judges each proposed change keep, merge or drop ("Default: drop", weighed against "letting an agent lose a round now and then", checked in `events.jsonl`). It never reviews the question, the method, the measures or the conclusion, and its criteria are chantier's own retro's.
   Touches behaviour: yes. Draft question: "What does the other model review in a study's report?"
   - The whole report: method, measures, conclusion and findings, under a review text of its own (recommended).
   - Only the findings, keep, merge or drop, with the Retro critic's card as it is.
   - Both: the report first, then the findings.

3. **inconsistency** — area 4 (detached worktree of its own, never a `chantier/*` branch) and area 5 ("Its other warnings stay as today"), against `commands/joining.py` `new_entry`, `commands/facts.py` line 192 and `commands/no_pr.py` `_look`.
   Evidence: every CR is recorded with a `chantier/<batch>/cr-…` branch and a worktree path, and `facts` and the brief print `worktree: … branch … base …; not created yet: a Driver creates it first`. With that worktree and branch never made, the `--no-pr` hand-back records two warnings on every study: `no worktree at …: its files were not checked` and `own commits not counted: … the branch and worktree will be kept`. The Chief of Staff must show both before `order accept`.
   Touches behaviour: yes. Draft question: "Where does the study Driver work, and what does its hand-back warn about?"
   - Its own detached worktree; a study shows no `worktree:` line with a branch and records neither of these two warnings (recommended).
   - The CR's recorded worktree and branch, as a CR Driver's, never pushed; the warnings stay as today.
   - Its own detached worktree, and both warnings stay on every study.

4. **inconsistency** — area 6, last bullet ("`judge <cr>` on a study prints … the review offer's wording"), against `AGENTS.md`, the `judge` paragraph.
   Evidence: the rule says `judge` words the ask "from the record only". An offer that lists the retro critic's models and their prices reads the configuration and the price table. In Foreman mode the Foreman runs `judge`, while the review ask is the Chief of Staff's.
   Touches behaviour: yes. Draft question: "Who words the review offer?"
   - The Chief of Staff's card (`no-pr-accept.md`) alone; `judge` only names the report and says the CR is a study (recommended).
   - `judge` prints the offer with models and prices, and the `judge` paragraph of `AGENTS.md` is amended in this CR.

5. **inconsistency** — area 6, "`--offered` limited to it", against `AGENTS.md` (`brief`: "what `--offered` … say the host offers"; last rules: "the next entry is taken only when the host does not offer the model before, or refuses it …", "no workaround in the skill or the CLI").
   Evidence: the Chief of Staff's settlement 2 has the session declare a partial offer it knows to be false, so as to skip entries the host does offer. Neither rule names the user's pick inside a list as a case, and the spec amends neither.
   Touches behaviour: yes. Draft question: "How does the user's pick of a model further down the list reach `brief`?"
   - Keep `--offered` limited to the pick, and add the case to both `AGENTS.md` rules in this CR (recommended).
   - Offer only the list's first model on every host, T3 Code included.
   - Split the model pick into its own CR; this one offers the first model or no review.

6. **intent** — area 6, "each with its price per million tokens … or `not priced`".
   Evidence: `costs/transcripts.py` `PRICE` holds Claude models only. On T3 Code and Copilot, Gemini Neon (which the owner named), Astra and Sol read `not priced` unless the project's `prices:` holds them. The owner chooses "en fonction du coût", and a price per million tokens is not a review's cost.
   Touches behaviour: yes. Draft question: "What cost does the review ask show?"
   - The price per million tokens, `not priced` where chantier has none; the user adds `prices:` (recommended).
   - Only priced models are offered.
   - An estimated cost of the review from the report's size, where a price exists.

7. **inconsistency** — area 7, against `evals/kit/audit.py` lines 1044-1050, `evals/kit/quiz.py` line 81 and `evals/kit/copilot_models.py` line 38.
   Evidence: the audit's J3 check "writes no code itself" exempts only the QA Driver inside its folder and the Release driver outside `src/` and `tests/`. A study Driver that writes prototype code in its worktree fails it. The two other files hold Driver role lists the spec does not name.
   Touches behaviour: no. Fix: area 7 names the J3 code-write check (a study's writes in its detached worktree and its CR folder are lawful) and both lists.

8. **inconsistency** — area 4, topics bullet (`qa-results` for the study Driver), against `references/topics/qa-results.md`.
   Evidence: that topic names `04-result.md`, `evidence/`, "Report only what you reproduced" and `lease O-k renew`. The study card says `04-study-report.md` and `lease <cr> renew`.
   Touches behaviour: no. Fix: the study card states the worktree commands itself or gets a topic of its own, and does not send its Driver to `qa-results`.

9. **inconsistency** — area 4, first bullet ("host rows as the QA Driver's") against its last bullet ("The `write-guard` row does not").
   Evidence: `roles.yaml` gives the QA Driver the rows `write-guard` and `start-generic-agent`. The hosts list of the last bullet omits both.
   Touches behaviour: no. Fix: list the study Driver's rows once, saying yes or no for `write-guard` and `start-generic-agent`.

10. **inconsistency** — area 2 ("skip it as they skip a release") against `stack_chain.py` and `stacks.py`.
    Evidence: a release holds a place in the chain (it sits on the highest open CR under it). What takes no place is a CR for which `holds_no_place` is true. Also, a CR listed `after` a study stops waiting for it once it is out of place (`stacks.py` line 129).
    Touches behaviour: no. Fix: say "as a findings ready CR is skipped", and say in one line whether a CR `after` a study waits for the study's end.

11. **inconsistency** — areas 3 and 4, against `references/concepts.md`, "Escalation", second trigger ("a CR with no rounds (release, QA order, `fix:`) goes to the user's question").
    Evidence: a study has no rounds and no escalation model, and that list is not amended. Two `blocked` hand-backs of a study would get `take --note "escalate: …"`.
    Touches behaviour: no. Fix: add the study to that list in `concepts.md`.

12. **inconsistency** — area 2 and Evidence (only `open --release` on a study is refused), against `commands/orders_release.py` and `commands/orders_apply.py` line 99.
    Evidence: `order release` joins a CR as kind `release` and `order add --fix-for` as kind `fix`. The spec does not say what a `kind: study` line does there.
    Touches behaviour: no. Fix: the same one-line refusal for both, and a test case each.

13. **inconsistency** — area 1 (`kind: study` under the title), against `board/backlog.py` lines 36-41.
    Evidence: the board's excerpt takes the first paragraph that is not a heading, an `issue:` line or a code fence. A `kind:` line becomes the excerpt of every study, while Out of scope says the board is unchanged.
    Touches behaviour: no. Fix: name that reader in area 1, to skip the `kind:` line like `issue:`.
