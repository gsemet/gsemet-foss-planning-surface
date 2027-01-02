## Summary

In a full Vega chart, text with no colour of its own was drawn black, so on a dark theme the labels of a tree could hardly be read (contrast 1.27:1). The "Vega tree" example of the writing skill (the guide that teaches coding agents to write Markdown for Studio) also drew links that did not reach their nodes.

## Deliverables

| | Before | After |
| --- | --- | --- |
| Text mark of a full Vega chart with no `fill` | black in every theme | the text colour of the theme |
| "Vega tree" example, links | drawn away from the nodes | from the centre of the parent node to the centre of the child node |
| "Vega tree" example, labels | crossed by links once the links are right | parent labels above their node, leaf labels on the right |
| "Vega treemap" example, labels | black by default | black, set by the example |

The example draws its nodes with `x` and `y` swapped, so `linkpath` needs the same swap:

```yaml
- type: linkpath
  orient: horizontal
  shape: diagonal
  sourceX: source.y
  sourceY: source.x
  targetX: target.y
  targetY: target.x
```

## Changes

- `src/page/modules/vegaChart.ts`: the config of a full Vega chart gives text marks the theme foreground as `fill`. A `fill` on the mark, or `config.text.fill` in the specification, still wins. Vega-Lite charts, axes, legends and titles do not change.
- Writing skill: the tree and treemap examples, and the exception to "leave colours out".
- One requirement scenario, the chart user documentation and the changelog say the same.
- `AGENTS.md`: the line that describes `test/` no longer says it holds contract tests; they are in `sphinx/tests/`.
- Tests: unit tests of the text colour, and checks on the drawn tree (colour, contrast, link ends, no link across a label) in light, dark, exported HTML and Restricted Mode.

## Impacts

Labels of full Vega charts that set no colour change from black to the theme's text colour. This includes labels drawn on coloured marks, which become harder to read on a dark theme until their specification sets `fill`.

Studio does not rewrite the `linkpath` of your own specification.

The treemap and tree examples, before and after the change, at 850046a (carried from a896079: the rebases since kept the same change):

| | Before | After |
| --- | --- | --- |
| Light | ![before, light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/0815a735ec507aa82f75378a730021558fc87142/749-before-treemap-tree-light.png) | ![after, light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/0815a735ec507aa82f75378a730021558fc87142/749-after-treemap-tree-light.png) |
| Dark | ![before, dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/0815a735ec507aa82f75378a730021558fc87142/749-before-treemap-tree-dark.png) | ![after, dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/0815a735ec507aa82f75378a730021558fc87142/749-after-treemap-tree-dark.png) |

## Blast radius

Grade: 1. One function of the chart config, two examples and their tests; a plain `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code): unit and visual checks, at 850046a (carried from a896079: the rebases since kept the same change)
- [x] Requirements: SwRS updated, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check` once, at 850046a (carried from a896079: the rebases since kept the same change): one release test of another feature exceeded its time bound under load and passed alone; every other step passed
- [x] Review: the change at 850046a (carried from a896079); the `AGENTS.md` line, committed as 38601f6
- [x] CI green at 38601f6

## Human decisions

- The text of a full Vega chart with no colour of its own takes the theme's text colour.

## Autonomous decisions

- The parent labels of the tree example move above their nodes, and the treemap example sets black labels.
- The "Vega tree" example of the writing skill is taken to be the reported diagram.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
