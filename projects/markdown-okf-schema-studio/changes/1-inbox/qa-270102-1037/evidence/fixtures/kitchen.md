---
title: Kitchen sink
tags: [qa, demo]
priority: 2
draft: true
---

# Kitchen sink

[TOC]

A paragraph with **bold**, *italic*, ~~strike~~, `code`, a [link](other.md), a footnote[^1] and $E=mc^2$.

## Lists

- alpha
- beta
  - beta child
- gamma

1. one
2. two

- [ ] open task
- [x] done task

Pick one:

- (x) First option
- ( ) Second option

## Table

| Name | Qty |
| ---- | --: |
| apple | 3 |
| pear | 12 |

## Admonitions

:::{note}
A MyST note.
:::

> [!WARNING]
> A GitHub alert.

```{versionadded} 2.0
New thing.
```

::::{tab-set}
:::{tab-item} One
First tab.
:::
:::{tab-item} Two
Second tab.
:::
::::

::::{grid} 2
:::{grid-item-card} Card A
Body A
:::
:::{grid-item-card} Card B
Body B
:::
::::

```{list-table} Fruit
:header-rows: 1

* - Name
  - Qty
* - kiwi
  - 4
```

## Code and math

```python
def f(x):
    return x + 1
```

```{math}
\int_0^1 x\,dx
```

## Diagrams

```mermaid
flowchart LR
  Write --> Review --> Publish
```

```plantuml
@startuml
Alice -> Bob: hello
@enduml
```

```vega-lite
{"data":{"values":[{"a":"A","b":3},{"a":"B","b":5}]},"mark":"bar","encoding":{"x":{"field":"a","type":"nominal"},"y":{"field":"b","type":"quantitative"}}}
```

<!-- a plain comment -->
<!-- TODO: finish this -->

<details><summary>More</summary>
hidden text
</details>

The last paragraph.

[^1]: The footnote text.
