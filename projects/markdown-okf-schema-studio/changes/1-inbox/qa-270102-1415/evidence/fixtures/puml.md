# PlantUML elements

## Sequence

```plantuml
@startuml
box "Front" #LightBlue
participant Alice
actor Bob
end box
database Store
Alice -> Bob: hello
Bob -> Store: save
Store --> Alice: done
@enduml
```

## Class

```plantuml
@startuml
package shop {
  class Order {
    +total()
  }
  class Line
}
Order *-- Line : holds
@enduml
```

## File

```{uml} flow.puml
```

## State

```plantuml
@startuml
[*] --> Idle
state Busy {
  state Working
}
Idle --> Busy : start
@enduml
```
