# audit trial on batch-33 at 5207dfd (paths shortened)
plain exit 1; --sandbox exit 1
## Checks

- PASS the steering session's transcript 8aaa539b-5564-4588-8826-c233313dc405 is found
- PASS the steering session's transcript mcp:launch:5e1303f6c0aac6ab5bbf93ea0f31b4a37c5ee007ff1e3eacaeebfd3058c2e673 is found
- PASS the 41 agents the batch's log records are found through T3 Code's store (41 found; 114 tasks walked, 144 of the provider's own subagents read)
- NOT SEEN 38 `agent` events of the log name no agent: not seen
- NOT SEEN [J1] 107 T3 Code tasks run the plugin's agent for their role, or the project's own: not seen, T3 Code records no agent type for a task
- NOT SEEN [J17] 112 T3 Code tasks stay within their context window: not seen, the window is set by the plugin's agent file (`autoCompactWindow`), and a T3 Code task runs none
- PASS [J1] 0cc4e1e2-f (T3 Code task) starts with a `chantier <role>` prompt (after T3 Code's prefix)
- PASS [J1] 0cc4e1e2-f is told to read its brief (`…-cr-driver.md`)

FAIL counts by rail (plain):
      4 [C14]
     28 [C16]
      1 [C7]
      7 [J12]
      1 [J13]
      2 [J14]
      8 [J1]
      1 [J24]
     19 [J3]
      1 [J4]
      6 [J6]
FAIL lines without rail:
Not audited lines: 0

--sandbox run table:
# Batch batch-33 on t3code (sandbox campaign)

## The run

| | |
| --- | --- |
| Campaign, run, date | real-foreman, run 0, 2026-12-02 |
| PR prefix | `[verifier trial batch-33]` |
| chantier at setup | 0.15.1, commit `5207dfd6` |
| chantier now | differs: `5207dfd6d502e311baab69a3e8aacdedfa1e3486` |
| Sandbox base | `-`; the workspace's root commit is NOT the base (`9081a1d9ca22e3b63083faea21a6d205eb48a86c`) |
| Batch | batch-33, mode stack, steered by the Foreman, host t3code |
| Models | foreman: claude-sonnet-5-5 (1) |
|  | T3 Code task: claude-sonnet-5-5 (5) |
|  | coder: claude-opus-5-5 (51), claude-sonnet-5-5 (7) |
|  | conflict-resolver: claude-opus-5-5 (12), claude-sonnet-5-5 (1) |
|  | cr-driver: claude-sonnet-5-5 (34) |
|  | debugger: claude-opus-5-5 (1) |
|  | inspector: claude-opus-5-5 (23), claude-sonnet-5-5 (42) |
|  | investigator: claude-opus-5-5 (4), claude-sonnet-5-5 (4) |
|  | release-driver: claude-sonnet-5-5 (2) |
|  | stack-driver: claude-sonnet-5-5 (5) |
|  | verifier: claude-opus-5-5 (20), claude-sonnet-5-5 (45) |
~/Projets/gsemet-foss-planning-surface/projects/chantier/changes/4-batch/2-actives/549-t3code-eval-campaign/work/scratch/vtrial/sandbox.md:325:- PASS the run was set up for the batch's host (t3code)
~/Projets/gsemet-foss-planning-surface/projects/chantier/changes/4-batch/2-actives/549-t3code-eval-campaign/work/scratch/vtrial/mm.md:325:- FAIL the run was set up for claude but the batch ran on t3code: it counts for neither
empty store stderr: T3 Code's store is not found (T3 Code's user data folder, or CHANTIER_T3CODE_DATA) stdout bytes 0
no folder stderr: T3 Code's store is not found (T3 Code's user data folder, or CHANTIER_T3CODE_DATA) stdout bytes 0
