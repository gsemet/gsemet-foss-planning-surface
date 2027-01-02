# Includes

## include

```plantuml
@startuml
!include inc/common.puml
A -> B: include
@enduml
```

## many

```plantuml
@startuml
!include_many inc/nested/deep.puml
!include_many inc/nested/deep.puml
A -> B: many
@enduml
```

## once

```plantuml
@startuml
!include_once inc/nested/deep.puml
A -> B: once
@enduml
```

## sub

```plantuml
@startuml
!includesub inc/sub.puml!ONE
A -> B: sub
@enduml
```

## cycle

```plantuml
@startuml
!include inc/cycle_a.puml
A -> B: cycle
@enduml
```

## depth

```plantuml
@startuml
!include inc/d1.puml
A -> B: depth
@enduml
```

## missing

```plantuml
@startuml
!include inc/none.puml
A -> B: missing
@enduml
```

## url

```plantuml
@startuml
!include https://example.com/x.puml
A -> B: url
@enduml
```

## includeurl

```plantuml
@startuml
!includeurl https://example.com/x.puml
A -> B: includeurl
@enduml
```

## stdlib

```plantuml
@startuml
!include <C4/C4_Context>
A -> B: stdlib
@enduml
```

## includedef

```plantuml
@startuml
!includedef x
A -> B: includedef
@enduml
```

## import

```plantuml
@startuml
!import x.zip
A -> B: import
@enduml
```

## themefrom

```plantuml
@startuml
!theme amiga from https://example.com
A -> B: themefrom
@enduml
```

## theme

```plantuml
@startuml
!theme cerulean
A -> B: theme
@enduml
```

## emoji

```plantuml
@startuml
note over A : <:smile:>
A -> B: emoji
@enduml
```

## icon

```plantuml
@startuml
note over A : <&star>
A -> B: icon
@enduml
```

## outside

```plantuml
@startuml
!include ../outside.puml
A -> B: outside
@enduml
```

## absolute

```plantuml
@startuml
!include C:/Windows/win.ini
A -> B: absolute
@enduml
```

## uml file with include

```{uml} inc/uses.puml
```

## included doc

```{include} inc/part.md
```
