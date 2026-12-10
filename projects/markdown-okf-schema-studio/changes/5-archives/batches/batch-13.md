# batch-13

Opened 2026-12-09T10:08:39Z, closed 2026-12-10T09:21:26Z, stack, steered by Foreman, no budget, final cost $135.45. [batch-13.json](batch-13.json)

## Completion

| CR | Subject | Result | PR | Rounds | Cost |
| --- | --- | --- | --- | ---: | ---: |
| [CR-570](../261209-1340-570-missing-highlight/) | Highlight every comment range, in headings and bold-lead text too | merged | https://github.com/gsemet/markdown-okf-schema-studio/pull/649 | 1 | at least $4.26 |
| [CR-573](../261209-1614-573-auto-width-image-paragraphs/) | Auto width widens a linked image and a paragraph of several images | merged | https://github.com/gsemet/markdown-okf-schema-studio/pull/650 | 4 | at least $5.85 |
| [CR-578](../261209-2114-578-cyber-medium-1-file-access-and-url-bypas/) | Close the file-access and URL bypasses of cyber group 1 (MEDIUM) | merged | https://github.com/gsemet/markdown-okf-schema-studio/pull/659 | 5 | at least $11.66 |
| [CR-582](../261210-0617-582-fix-main-ci-deep-page-build-test/) | Fix the main CI: the 20,000-deep page-build test times out | merged | https://github.com/gsemet/markdown-okf-schema-studio/pull/663 | 2 | at least $5.28 |
| [CR-584](../261210-0804-584-release-v1-16-0/) | Release v1.16.0 | merged | https://github.com/gsemet/markdown-okf-schema-studio/pull/667 | 0 | at least $2.96 |
| [CR-571](../261209-1614-571-comment-on-a-title-captures-the-prev/) | Comment on a title: start marker after the # marks, old ones repaired | merged | https://github.com/gsemet/markdown-okf-schema-studio/pull/652 | 5 | at least $6.97 |
| [CR-580](../261209-2004-580-keep-frontmatter-view-state-across-navig/) | Keep frontmatter display choices when navigating between documents | merged | https://github.com/gsemet/markdown-okf-schema-studio/pull/662 | 3 | at least $4.83 |
| [CR-581](../261210-0617-581-pending-frontmatter-link-click/) | Follow a frontmatter link while its resolution is pending | merged | https://github.com/gsemet/markdown-okf-schema-studio/pull/661 | 4 | at least $13.89 |
| [CR-572](../261209-1614-572-mermaid-too-big/) | Mermaid diagrams: smaller by default and cleaner in every theme | merged | https://github.com/gsemet/markdown-okf-schema-studio/pull/654 | 4 | at least $11.63 |
| [CR-579](../261209-2219-579-keep-side-by-side-mode-across-navigation/) | Keep the side-by-side mode when navigating between documents | merged | https://github.com/gsemet/markdown-okf-schema-studio/pull/660 | 3 | at least $10.49 |
| [CR-583](../261210-0617-583-flaky-comment-write-save-timeout/) | Fix the comment-write save timeout of the integration run | merged | https://github.com/gsemet/markdown-okf-schema-studio/pull/665 | 2 | at least $8.45 |
| [CR-574](../261209-1614-574-new-skill-to-interact-with-documents/) | Review skill: an agent watches Markdown files and answers comments | merged | https://github.com/gsemet/markdown-okf-schema-studio/pull/651 | 3 | at least $6.01 |
| [CR-575](../261209-1614-575-source-studio-split-and-linked-navigatio/) | Split a Studio tab into a linked source/Studio pair | merged | https://github.com/gsemet/markdown-okf-schema-studio/pull/657 | 3 | at least $9.70 |
| [CR-577](../261209-1615-577-cyber-medium-4-recursion-and-data-expans/) | Bound recursion and data expansion in SVG, charts and context tags | merged | https://github.com/gsemet/markdown-okf-schema-studio/pull/656 | 3 | at least $5.92 |
| [CR-576](../261209-1347-576-cyber-high-csp-bypass-and-stored-xss-in/) | Close the CSP bypass of injectContentSecurityPolicy (cyber HIGH) | merged | https://github.com/gsemet/markdown-okf-schema-studio/pull/655 | 4 | at least $3.96 |

## Cost

- Total: $135.45, no budget
- Foreman $16.42 (12%), Drivers $42.41 (31%), workers $76.62 (57%)
- Most: CR-581 at least $13.89, CR-578 at least $11.66, CR-572 at least $11.63
- Foreman: 134 wakes, context 157,800 tokens on average, 266,315 at its peak
- Driver T3 Code task with its workers: $119.03 (4820 calls)
- Chief of Staff, steering the batch (outside the budget): $5.68 since the batch opened (202 calls)
- Chief of Staff, grill and specifications with the user (outside the budget): $6.63 since the batch opened (166 calls, 0 spec-writers, 0 spec critics)
- Chief of Staff, whole session: $13.65, context 190,440 tokens; compactions: not measured on this host
- Not counted: compaction calls, which leave no record (about $0.12 each)

## Retro

## 2026-12-10: CR-570, CR-571, CR-572, CR-573, CR-574, CR-575, CR-576, CR-577, CR-578, CR-579, CR-580, CR-581, CR-582, CR-583, CR-584 (critic: kept 3, dropped 8)

- [project] A blank line or duplicated heading in requirements/tiers/log.md after a rebase kept CI red and cost rounds and asks on CR-571, CR-572, CR-573 (and CR-581): make the log's rebase result valid by construction (one entry file per change, or a check-and-fix recipe run after every rebase).
- [chantier] `release go` refused the screenshot upload until the CRs below were merged, and after the release PR was recorded refused it again as "the user's to merge", so it took a grant order and several hand-offs, and the heavy run ran again once the pictures were added: judge the action asked (push, upload), keep go for merge, tag and publish.
- [chantier] After the merge, `handback --wait pipeline` was refused with "has no recorded PR": keep the merged release PR usable for a typed wait.

Release retro: ../261210-0804-584-release-v1-16-0/work/retro.md
