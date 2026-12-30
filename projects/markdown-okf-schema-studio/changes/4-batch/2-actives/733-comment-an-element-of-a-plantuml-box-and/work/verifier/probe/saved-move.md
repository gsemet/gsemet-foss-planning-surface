# Review

## ctxclosed

A line of text written above the tag.
<context>

<!-- COMMENT:t_5407f683:start -->
<!-- COMMENT:t_2deda9e2:start -->
<!-- COMMENT:t_e4ce6eb4:start -->
```plantuml
@startuml
class CtxA
class CtxB
CtxA --> CtxB : inside
@enduml
```
<!-- COMMENT:t_e4ce6eb4:end -->
<!-- COMMENT:t_2deda9e2:end -->
<!-- COMMENT:t_5407f683:end -->

<!-- COMMENT:t_5407f683:thread
<target kind="diagram" diagram="1" element="box" id="CtxA" start="2:7" end="2:10">
CtxA
</target>
<comment id="c_ac92af80" name="Anonymous" date="2026-12-30T21:00:16.168Z">
Note 1
</comment>
-->

<!-- COMMENT:t_2deda9e2:thread
<target kind="diagram" diagram="1" element="box" id="CtxB" start="3:7" end="3:10">
CtxB
</target>
<comment id="c_ebc914dd" name="Anonymous" date="2026-12-30T21:00:16.834Z">
Note 2
</comment>
-->

<!-- COMMENT:t_e4ce6eb4:thread
<target kind="diagram" diagram="1" element="arrow" from="CtxA" to="CtxB" start="4:15" end="4:22">
: inside
</target>
<comment id="c_b9bff15f" name="Anonymous" date="2026-12-30T21:00:17.201Z">
Note 3
</comment>
-->

</context>

## ctxunder

Another line.
<context>
background for the agent
</context>

Then text

<!-- COMMENT:t_d578e0d3:start -->
<!-- COMMENT:t_05a42f76:start -->
<!-- COMMENT:t_a0a64a35:start -->
```plantuml
@startuml
class UnderA
class UnderB
UnderA --> UnderB : under
@enduml
```
<!-- COMMENT:t_a0a64a35:end -->
<!-- COMMENT:t_05a42f76:end -->
<!-- COMMENT:t_d578e0d3:end -->

<!-- COMMENT:t_d578e0d3:thread
<target kind="diagram" diagram="1" element="box" id="UnderA" start="2:7" end="2:12">
UnderA
</target>
<comment id="c_cf5ea630" name="Anonymous" date="2026-12-30T21:00:17.935Z">
Note 4
</comment>
-->

<!-- COMMENT:t_05a42f76:thread
<target kind="diagram" diagram="1" element="box" id="UnderB" start="3:7" end="3:12">
UnderB
</target>
<comment id="c_f44009e4" name="Anonymous" date="2026-12-30T21:00:18.701Z">
Note 5
</comment>
-->

<!-- COMMENT:t_a0a64a35:thread
<target kind="diagram" diagram="1" element="arrow" from="UnderA" to="UnderB" start="4:19" end="4:25">
: under
</target>
<comment id="c_e9d3f097" name="Anonymous" date="2026-12-30T21:00:19.084Z">
Note 6
</comment>
-->

## rule

Text above.

---

<!-- COMMENT:t_4c624d8d:start -->
<!-- COMMENT:t_d88ec7ee:start -->
<!-- COMMENT:t_00176d39:start -->
```plantuml
@startuml
component [RuleA]
component [RuleB]
[RuleA] --> [RuleB] : after rule
@enduml
```
<!-- COMMENT:t_00176d39:end -->
<!-- COMMENT:t_d88ec7ee:end -->
<!-- COMMENT:t_4c624d8d:end -->

<!-- COMMENT:t_4c624d8d:thread
<target kind="diagram" diagram="1" element="box" id="RuleA" start="2:12" end="2:16">
RuleA
</target>
<comment id="c_82764191" name="Anonymous" date="2026-12-30T21:00:19.751Z">
Note 7
</comment>
-->

<!-- COMMENT:t_d88ec7ee:thread
<target kind="diagram" diagram="1" element="box" id="RuleB" start="3:12" end="3:16">
RuleB
</target>
<comment id="c_7f177d64" name="Anonymous" date="2026-12-30T21:00:20.434Z">
Note 8
</comment>
-->

<!-- COMMENT:t_00176d39:thread
<target kind="diagram" diagram="1" element="arrow" from="RuleA" to="RuleB" start="4:21" end="4:32">
: after rule
</target>
<comment id="c_02d3045b" name="Anonymous" date="2026-12-30T21:00:20.817Z">
Note 9
</comment>
-->

---

## vega

```vega-lite
{"data":{"values":[{"a":"x","b":2}]},"mark":"bar","encoding":{"x":{"field":"a","type":"nominal"},"y":{"field":"b","type":"quantitative"}}}
```

<!-- COMMENT:t_86204011:start -->
<!-- COMMENT:t_cc369d94:start -->
<!-- COMMENT:t_80502d28:start -->
<!-- COMMENT:t_92c289fe:start -->
```plantuml
@startuml
Ann -> Ben : after chart
Ben --> Ann
@enduml
```
<!-- COMMENT:t_92c289fe:end -->
<!-- COMMENT:t_80502d28:end -->
<!-- COMMENT:t_cc369d94:end -->
<!-- COMMENT:t_86204011:end -->

<!-- COMMENT:t_86204011:thread
<target kind="diagram" diagram="1" element="box" id="Ann" start="2:1" end="2:3">
Ann
</target>
<comment id="c_921163a8" name="Anonymous" date="2026-12-30T21:00:21.517Z">
Note 10
</comment>
-->

<!-- COMMENT:t_cc369d94:thread
<target kind="diagram" diagram="1" element="box" id="Ben" start="2:8" end="2:10">
Ben
</target>
<comment id="c_d94cf3ae" name="Anonymous" date="2026-12-30T21:00:22.251Z">
Note 11
</comment>
-->

<!-- COMMENT:t_80502d28:thread
<target kind="diagram" diagram="1" element="arrow" from="Ann" to="Ben" start="2:12" end="2:24">
: after chart
</target>
<comment id="c_81144fc8" name="Anonymous" date="2026-12-30T21:00:23.418Z">
Note 12
</comment>
-->

<!-- COMMENT:t_92c289fe:thread
<target kind="diagram" diagram="1" element="arrow" from="Ben" to="Ann" start="3:5" end="3:7">
--&gt;
</target>
<comment id="c_e444cd7a" name="Anonymous" date="2026-12-30T21:00:23.801Z">
Note 13
</comment>
-->

## incforms

<!-- COMMENT:t_ffd443ea:start -->
<!-- COMMENT:t_112b16bb:start -->
```plantuml
@startuml
!include ./inc.puml
class Extra
Extra --> Foo : uses
@enduml
```
<!-- COMMENT:t_112b16bb:end -->
<!-- COMMENT:t_ffd443ea:end -->

<!-- COMMENT:t_ffd443ea:thread
<target kind="diagram" diagram="1" element="box" id="Extra" start="3:7" end="3:11">
Extra
</target>
<comment id="c_8fc40603" name="Anonymous" date="2026-12-30T21:00:24.767Z">
Note 14
</comment>
-->

<!-- COMMENT:t_112b16bb:thread
<target kind="diagram" diagram="1" element="arrow" from="Extra" to="Foo" start="4:15" end="4:20">
: uses
</target>
<comment id="c_fee2ce40" name="Anonymous" date="2026-12-30T21:00:25.151Z">
Note 15
</comment>
-->

An unclosed fence ends the page:

```text
left open
