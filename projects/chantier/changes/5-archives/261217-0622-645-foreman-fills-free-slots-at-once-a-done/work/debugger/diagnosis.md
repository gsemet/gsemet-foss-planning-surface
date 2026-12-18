# CR-645 long gate failure at 4abfe99: diagnosis

Reproduce: `just scenario` (unit `stack`), or read the transcript
scenario/results/scenario-20261216-194907-12300.md (grep `- [ ]`). Log: work/gates/20261216-194347.log.
Only 4 checks of unit `stack` failed (313/317); the log's "7 FAIL lines" are 4 FAIL lines plus gate summary lines.
All four are stale scenario expectations. The CLI behaves as the spec says. No CLI change needed.

## 1 and 2. The `take stack` words (spec part 3: "it holds no slot: start it now, even with every slot held")
`stack_upkeep.take_stack_words` now ends with `; it holds no slot: start it now, even with every slot held`.
The scenario compares the whole line, without the suffix. Transcript line 3625 and 4055 show the real line.
- scenario/run_scenario.py:8329-8330 (`stack_upkeep`, check "one CR handed back ready ... (CR-553)"):
  the expected string ends `"(`take stack --epoch <n>`)"`; make it
  `"(`take stack --epoch <n>`); it holds no slot: start it now, even with every slot held"`.
- scenario/run_scenario.py:8448-8449 (check "`status` prints one `stack: take stack now:` line ...", CR-337/534/553):
  same suffix on the expected string.
(Other `take stack now` uses, e.g. forge_hub ~3147 and line 9085's check, passed: they use endswith/startswith or other forms.)

## 3 and 4. "`next` names both CRs, the first one first" (scenario/run_scenario.py:11278-11279, new in this CR, section 7 of `hold_live`)
After `order hold a` then `order unhold a` on a queued CR, `order unhold` places it with `place_on_top`
(commands/park.py:106-124; spec part 6: "placed as `place_on_top` places the others"): above every other CR,
so a (CR-105) now comes AFTER b (CR-106). The new one-item take line lists `takeable` in batch order, so it reads
`...: CR-106, CR-105 (`take CR-106 --epoch 1`)` (transcript lines 8804 and 8841, both modes). The check expects
`f"{a}, {b}"`, an order assumption the CR's own part 6 makes false. Parallel and stack modes behave the same.
Fix (line 11278-11279): expect the order the unhold gave: `any(f"{b}, {a}" in x for x in out)`, and word the check
"`next` names both CRs, the unheld one after the other" (it is also named in the check titles of the two modes;
rename both at the one f-string).
Alternative, not recommended: change place_on_top; that is a spec decision (part 6), not a test fix.

## Not related
Lines in the transcript with `FAIL` at 26/35/13530/14139/17356/20859 are expected FAILs inside checks that pass (preflight, gate probes).
