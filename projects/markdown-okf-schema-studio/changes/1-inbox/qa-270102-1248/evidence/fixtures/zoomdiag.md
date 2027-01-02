# Zoom diagrams

Body text for size comparison.

```mermaid
flowchart LR
  A[Start] --> B[Stop]
```

```plantuml
@startuml
Alice -> Bob : hello
@enduml
```

```vega-lite
{"data":{"values":[{"a":"x","b":2},{"a":"y","b":5}]},"mark":"bar","encoding":{"x":{"field":"a","type":"nominal"},"y":{"field":"b","type":"quantitative"}}}
```

![pic](pic.svg)
