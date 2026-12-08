# 04 Program: proposed CRs, ranked, and what is left to the owner

Nothing here is built or filed. The owner validates.

## In short

- The baseline (batches 32 and 33, 63 CRs): median **95 min** from go to ready. The target of D6,
  30 % less, is **66 min or under**.
- The time is mostly gates and CI: tests, dry run, long gate and CI wait hold about two thirds of
  a CR's path. Model time is under a fifth.
- Five levers that keep every gate before the PR reach an estimated **32 %**: just over the
  target, with no margin to speak of.
- With the CI-as-pre-push-gate lever (entry 4) added to those five, the estimate is **44 %**.
- Faster models and shorter briefs give little. The split of the web UI and the board is not
  recommended.

## The baseline of the four D6 figures

| figure | batches 32 and 33 | batch-32 | batch-33 |
| --- | ---: | ---: | ---: |
| median go-to-ready, min | 95 (25 to 353) | 158 | 94 |
| inspection rounds per CR | 1.91 (122 / 64) | 2.00 | 1.90 |
| NOT VERIFIED verdicts per CR | 0.64 (41 / 64; 20 on the description alone) | 0.60 | 0.64 |
| CRs with a red run on `main` after their merge | 0 of 63 | 0 of 5 | 0 of 58 |

Source: `01-timeline.md`. The go is the first dated STATUS step (batch-33's events are gone); a
later batch must be measured by the same rule, with `01-measure.py`.

## How the gains are estimated

`04-whatif.py` takes each batch-33 CR's minutes, removes what a lever removes, and takes the
median again (`work/gates/whatif.md`; batch-33's median is 94 min). It supposes that a minute off
the path is a minute off the CR, and that nothing else changes: no extra round after a miss, no
gain from a less loaded machine. **Read the figures as estimates, closer to a ceiling than to a
floor.** "Added" is the gain of the entry on top of the ones above it.

## The ranked program, by gain against cost

| # | name | title | lead | alone | added | total off the median |
| ---: | --- | --- | --- | ---: | ---: | ---: |
| 1 | worker-dry-run | Leave the eval dry run to the Driver's pre-push run and to CI | A | 11 min | 11 min | 11 min (12 %) |
| 2 | ci-shards | Split the Windows and macOS CI checks into two shards each | A | 8 min | 8 min | 19 min (20 %) |
| 3 | targeted-tests | Workers test what they changed; the whole suite runs before the push | A | 8 min | 7 min | 26 min (27 %) |
| 4 | ci-is-the-gate | Let CI be the pre-push gate, with a Windows dry-run job | A | 15 min | 15 min | 41 min (43 %) |
| 5 | one-long-gate | Run the local long gate once per CR, at the pushed head | A | 5 min | under 1 min | 41 min (44 %) |
| 6 | dry-run-parallel | Run the eval dry run's cases four at a time | A | 5 min | 0 after 1 and 4 | 41 min (44 %) |
| 7 | long-gate-in-ci | Run the Windows long gate as a CI job, not on the machine | A | 1 min | 3 min | 44 min (46 %) |

### Cost and precision guard of each entry

| # | size of the change | rules and cards it touches | standing cost | precision guard |
| ---: | --- | --- | --- | --- |
| 1 | very small: wording | Coder, Inspector and Verifier cards or their brief's gate line; no `AGENTS.md` rule (the dry run is asked of the Driver only) | none | the dry run still runs before the push and in CI. A red found later costs a round: rounds per CR, NOT VERIFIED, red `main` |
| 2 | small: `.github/workflows/ci.yml`, a way to split the tests | the job names: the required checks of the protected branch, and any card or rule that names a job | two more CI jobs per push; shards to keep even | same tests, same OSes: none lost. Red `main` |
| 3 | small to medium: the `imports` selection as a `just` recipe, and wording | `AGENTS.md` "Run `just check` before you hand back"; Coder and Inspector cards | the selection rule to keep true | the Driver's whole run and CI on three OSes stay. 10 of 27 past red files would have been seen one step later: rounds per CR |
| 4 | small to medium: a CI job, and wording | `AGENTS.md` pre-push rule; CR Driver card; the pipeline's job list | one more CI job; a red is found after the PR exists, with one more CI run (2 of 119 runs) | no failure in 119 recorded runs that only the local run would have caught, but one tied to the machine's environment (CR-515). Red `main`, rounds per CR |
| 5 | very small: wording | Coder and Inspector cards | none | the same gate at the head that ships. Rounds per CR |
| 6 | medium: `evals/kit/dry_run.py` | none | shared staged worlds to keep safe when cases run together | same cases: none lost |
| 7 | medium: `ci.yml`, the long gate's rule | `AGENTS.md` long-gate rule; `chantier.yaml`'s `long_gate`; Driver cards that run it | one more CI job of unknown length | Windows coverage stays, in CI. Its length on a runner is not measured: measure first |

Entries 5 to 7 are cheap or safe but add little once 1 to 4 are in. Entry 6 matters only if
entry 4 is refused: it then gives about 2 min after entries 1 and 3 (more, up to 57 % of the dry
run's time instead of 29 %, if the staged world can be built once and shared).

### Does it reach 30 %

| set | entries | estimated median (batch-33) | off the median |
| --- | --- | ---: | ---: |
| every gate stays before the PR | 1, 3, 6, 2, 5 | 64 min | 30 min, 32 % |
| the same, with CI as the pre-push gate | the above and 4 | 53 min | 41 min, 44 % |
| all seven | 1 to 7 | 50 min | 44 min, 46 % |

- **First set: yes, barely.** 32 % on estimates that lean high: expect it to fall short if the
  extra rounds of a targeted run, or uneven shards, take a few minutes back.
- **With entry 4: yes, with a margin.** It is the one choice that moves a safeguard, from before
  the PR to the PR's CI, and so is the owner's to make.
- The target is set against batches 32 and 33 together (95 min): 66 min or under. Both sets are
  under it in the estimate (64 and 53).

## Sinks outside the chosen leads, as questions to the owner

None of these is ranked (D2).

| sink | figure | question |
| --- | --- | --- |
| Verifier's NOT VERIFIED verdicts | 41 over 64 CRs, 20 of them on the PR's description alone; the Verifier holds 8.8 min per CR | Should the description's wording rules, or who checks them, get a study of their own? |
| Idle time inside a CR | Driver open doing nothing 2.5 min per CR (16 CRs); no agent of the CR 2.4 (7 CRs) | Is it worth finding what those CRs waited for? |
| Blocked hand-backs | 8 of 63 CRs; 1.9 min per CR on average | Anything to change, or are those waits the owner's own? |
| A stacked CR learns its base late | `ship` refuses, then the check, CI and the long gate run again (batch-33's retro: CR-516, 561, 562) | Should a CR be told its base before its pre-push gates? |
| Flaky checks of the long gate | 6 of 11 red local runs of batches 32 and 33 were green again at the same head, at 11.7 min a run | Should the flaky checks get a CR of their own? |
| A loaded machine | `just check` 4.0 min median in a batch against 2.8 idle; one run took 64 min | Is the number of slots worth measuring against the length of a gate? |
| The owner's merge wait | median 294 min, outside the measure (D1) | None asked; stated so that it is not forgotten |

## Not proposed

| lever | why |
| --- | --- |
| the split of the web UI and the board | at most about 4 min per CR, less than entry 3, for a versioned API, two versions, two releases and two CIs (`02-gates.md`) |
| a faster model for some roles | at most about 3 min per CR, precision cost not measured (`03-agents.md`) |
| shorter start briefs | well under half a minute per CR (`03-agents.md`) |
| dropping the Windows long gate with nothing in its place | loses Windows coverage; two red runs stay unexplained |
| fewer closing steps, smaller CRs | not chosen (D2) |

## What this study could not settle

- batch-33's `events.jsonl` was removed before the study, so the go and the steps come from the
  STATUS records, and lead D from the host's own records, a source the specification did not name.
- How long the Windows long gate takes on a CI runner.
- What the shards and the parallel dry run really give: both are computed, neither was tried.
- How many extra rounds a targeted run would cost.
