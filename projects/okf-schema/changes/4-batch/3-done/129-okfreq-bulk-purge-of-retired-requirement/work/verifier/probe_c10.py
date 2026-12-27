"""C10 follow-up: the exact listing, and `okfreq move` lists the same kinds of mention."""

from probe_common import *  # noqa: F403

C = "SwRS-DEMO-CORE-{:03d}".format
# The C10 project as it was before its purge: the refusals base plus the non-blocking mentions.
base = SCRATCH / "refusals/base"
p = copy(base, "refusals/c10b")
write_req(p, C(3), "superseded", f"superseded_by: ../core/{C(7)}.md\n", f"\nSee {C(5)} and [it](../core/{C(5)}.md).\n")
write_req(p, C(5), "deprecated", f"relates_to: [{C(3)}]\n")
write_req(p, C(30), "proposed")
write_req(p, C(2), "proposed",
          f"external_id: {C(3)}\nexternal_url: https://tracker.example.com/{C(3)}\n"
          f"description: When asked, the tool SHALL follow https://tracker.example.com/item/{C(5)} today.\n",
          f"\nSee https://tracker.example.com/browse/{C(3)} and {C(30)}.\n")
(p / "docs").mkdir()
(p / "docs/note.md").write_text(f"# Note\n\nOld: {C(3)}\n", encoding="utf-8")
ok(p, "update-coverage", "requirements")
ok(p, "lint", "requirements")
before = snapshot(p)
result = run(p, "purge", "--path", "requirements")
F = f"requirements/tiers/swrs/core/{C(2)}.md"
lines = req(p, C(2)).read_text("utf-8").split("\n")
at = lambda needle: next(i for i, l in enumerate(lines, 1) if needle in l)
listed = ["  docs/note.md:3: " + C(3), f"  {F}:{at('external_id')}: {C(3)}", f"  {F}:{at('external_url')}: {C(3)}",
          f"  {F}:{at('description:')}: {C(5)}", f"  {F}:{at('/browse/')}: {C(3)}"]
got = result.stdout.split("Cited elsewhere, not changed: 5\n")[-1].splitlines()[:-1]
check("C10 preview not blocked (exit 0); listed: the doc with file and line, and the external/URL mentions",
      result.returncode == 0 and got == listed, f"{got} != {listed}")
check("C10 the longer ID is not listed or counted", C(30) not in result.stdout and snapshot(p) == before)
say("\n-- the same mentions, as `okfreq move` lists them")
result = run(p, "move", C(3), "--scope", "export", "--path", "requirements")
check("parity: move lists external_id, external_url and URL mentions too",
      all(f"{F}:{at(n)}:" in result.stdout for n in ("external_id", "external_url", "/browse/")))
result = run(p, "purge", "--path", "requirements", "--yes", show=False)
check("C10 --yes purges, the longer ID stays, the requirement that mentions is byte for byte unchanged",
      result.returncode == 0 and not exists(p, C(3)) and not exists(p, C(5)) and exists(p, C(30))
      and snapshot(p)[F] == before[F], result.stderr)
save("c10.log")
