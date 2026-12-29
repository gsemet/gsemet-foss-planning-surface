# Diagrams

## order

<!-- COMMENT:t_3de81691:start -->
```plantuml
@startuml
actor Visitor
participant Shop
database Orders
Visitor -> Shop : place order
Shop -> Orders : store
Orders --> Shop : order number
@enduml
```
<!-- COMMENT:t_3de81691:end -->

<!-- COMMENT:t_3de81691:thread
<target kind="diagram" diagram="1" element="arrow" from="Visitor" to="Shop" start="5:17" end="5:29">
: place order
</target>
<comment id="c_ef85d267" name="Anonymous" date="2026-12-29T16:27:52.912Z">
Is this idempotent?
</comment>
-->

## parts

<!-- COMMENT:t_51cb66bb:start -->
```plantuml
@startuml
component "Web app" as web
cloud "Hosting" {
  [Queue]
  [Worker]
}
web ..> Queue : publishes
Queue -> Worker : pulls
@enduml
```
<!-- COMMENT:t_51cb66bb:end -->

<!-- COMMENT:t_51cb66bb:thread
<target kind="diagram" diagram="1" element="box" id="Queue" start="4:4" end="4:8">
Queue
</target>
<comment id="c_6c782119" name="Anonymous" date="2026-12-29T16:27:53.544Z">
Which broker?
</comment>
-->

A closing paragraph.
