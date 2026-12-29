# Review

## flowchart

<!-- COMMENT:t_65858c7b:start -->
<!-- COMMENT:t_b122b97d:start -->
<!-- COMMENT:t_4c2443e1:start -->
```mermaid
flowchart LR
  A[Draft] -->|send| B[Review]
  subgraph G [Team]
    C[Done]
  end
  B --> C
```
<!-- COMMENT:t_4c2443e1:end -->
<!-- COMMENT:t_b122b97d:end -->
<!-- COMMENT:t_65858c7b:end -->

<!-- COMMENT:t_65858c7b:thread
<target kind="diagram" diagram="1" element="box" id="B" start="2:23" end="2:30">
[Review]
</target>
<comment id="c_a6d11daa" name="Marie Dubois" date="2026-12-29T04:08:54.819Z">
On box B
</comment>
-->

<!-- COMMENT:t_b122b97d:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="B" start="2:12" end="2:20">
--&gt;|send|
</target>
<comment id="c_42b2e089" name="Marie Dubois" date="2026-12-29T04:08:56.502Z">
On arrow send
</comment>
-->

<!-- COMMENT:t_4c2443e1:thread
<target kind="diagram" diagram="1" element="subgraph" id="G" start="3:14" end="3:19">
[Team]
</target>
<comment id="c_d3afa19e" name="Marie Dubois" date="2026-12-29T04:08:58.051Z">
On group G
</comment>
-->

## sequence

<!-- COMMENT:t_85982616:start -->
<!-- COMMENT:t_63c6ea7d:start -->
<!-- COMMENT:t_09afc8e7:start -->
<!-- COMMENT:t_a16c0df3:start -->
<!-- COMMENT:t_56b54e14:start -->
<!-- COMMENT:t_1cd3c777:start -->
<!-- COMMENT:t_911204e5:start -->
```mermaid
sequenceDiagram
  title Order flow
  box Aqua Team
    participant A as Alice
    actor B as Bob
  end
  box transparent
    participant C
  end
  participant D
  A->>B: Hello
  B->>B: Think
  alt ok
    C->>D: Ship it
  end
  activate D
  Note over D: a note
  D-->>E: Bye
  deactivate D
```
<!-- COMMENT:t_911204e5:end -->
<!-- COMMENT:t_1cd3c777:end -->
<!-- COMMENT:t_56b54e14:end -->
<!-- COMMENT:t_a16c0df3:end -->
<!-- COMMENT:t_09afc8e7:end -->
<!-- COMMENT:t_63c6ea7d:end -->
<!-- COMMENT:t_85982616:end -->

<!-- COMMENT:t_85982616:thread
<target kind="diagram" diagram="1" element="box" id="A" start="4:19" end="4:26">
as Alice
</target>
<comment id="c_4a0faa83" name="Marie Dubois" date="2026-12-29T04:08:59.668Z">
On box A (alias)
</comment>
-->

<!-- COMMENT:t_63c6ea7d:thread
<target kind="diagram" diagram="1" element="box" id="B" start="5:13" end="5:18">
as Bob
</target>
<comment id="c_8b481c62" name="Marie Dubois" date="2026-12-29T04:09:01.235Z">
On box B actor, lower drawing
</comment>
-->

<!-- COMMENT:t_09afc8e7:thread
<target kind="diagram" diagram="1" element="box" id="E" start="18:8" end="18:8">
E
</target>
<comment id="c_26a62164" name="Marie Dubois" date="2026-12-29T04:09:02.785Z">
On box E (only named by a message)
</comment>
-->

<!-- COMMENT:t_a16c0df3:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="B" start="11:8" end="11:14">
: Hello
</target>
<comment id="c_4e47b8b9" name="Marie Dubois" date="2026-12-29T04:09:04.369Z">
On arrow A&gt;B labelled
</comment>
-->

<!-- COMMENT:t_56b54e14:thread
<target kind="diagram" diagram="1" element="arrow" from="B" to="B" start="12:8" end="12:14">
: Think
</target>
<comment id="c_b44e1579" name="Marie Dubois" date="2026-12-29T04:09:05.868Z">
On arrow to oneself B&gt;B
</comment>
-->

<!-- COMMENT:t_1cd3c777:thread
<target kind="diagram" diagram="1" element="arrow" from="C" to="D" start="14:10" end="14:18">
: Ship it
</target>
<comment id="c_dba94206" name="Marie Dubois" date="2026-12-29T04:09:07.401Z">
On arrow inside alt C&gt;D
</comment>
-->

<!-- COMMENT:t_911204e5:thread
<target kind="diagram" diagram="1" element="subgraph" start="3:7" end="3:15">
Aqua Team
</target>
<comment id="c_e03f2018" name="Marie Dubois" date="2026-12-29T04:09:08.868Z">
On group box Team
</comment>
-->

## class

<!-- COMMENT:t_bc220d63:start -->
<!-- COMMENT:t_913713c9:start -->
<!-- COMMENT:t_abe15ebd:start -->
<!-- COMMENT:t_392e918a:start -->
<!-- COMMENT:t_30096608:start -->
```mermaid
classDiagram
  namespace Shapes {
    class Square["A square"]
    class Circle
  }
  class Animal {
    +int age
    +bark()
  }
  Square --> Circle : turns into
  Animal "1" <|-- "*" Dog
  bar ()-- Square
  note for Circle "round"
```
<!-- COMMENT:t_30096608:end -->
<!-- COMMENT:t_392e918a:end -->
<!-- COMMENT:t_abe15ebd:end -->
<!-- COMMENT:t_913713c9:end -->
<!-- COMMENT:t_bc220d63:end -->

<!-- COMMENT:t_bc220d63:thread
<target kind="diagram" diagram="1" element="box" id="Square" start="3:17" end="3:28">
["A square"]
</target>
<comment id="c_5f01d690" name="Marie Dubois" date="2026-12-29T04:09:10.469Z">
On box Square (bracket label)
</comment>
-->

<!-- COMMENT:t_913713c9:thread
<target kind="diagram" diagram="1" element="arrow" from="Square" to="Circle" start="10:21" end="10:32">
: turns into
</target>
<comment id="c_980bbb33" name="Marie Dubois" date="2026-12-29T04:09:12.167Z">
On arrow Square&gt;Circle
</comment>
-->

<!-- COMMENT:t_abe15ebd:thread
<target kind="diagram" diagram="1" element="arrow" from="Animal" to="Dog" start="11:10" end="11:21">
"1" &lt;|-- "*"
</target>
<comment id="c_fa110507" name="Marie Dubois" date="2026-12-29T04:09:13.734Z">
On arrow without label Animal&lt;|--Dog
</comment>
-->

<!-- COMMENT:t_392e918a:thread
<target kind="diagram" diagram="1" element="arrow" from="bar" to="Square" start="12:7" end="12:10">
()--
</target>
<comment id="c_34633ef9" name="Marie Dubois" date="2026-12-29T04:09:15.301Z">
On arrow interface link
</comment>
-->

<!-- COMMENT:t_30096608:thread
<target kind="diagram" diagram="1" element="subgraph" id="Shapes" start="2:13" end="2:18">
Shapes
</target>
<comment id="c_dd237f83" name="Marie Dubois" date="2026-12-29T04:09:16.901Z">
On group namespace Shapes
</comment>
-->

## state

<!-- COMMENT:t_dec6930c:start -->
<!-- COMMENT:t_4d7ff18d:start -->
<!-- COMMENT:t_6049a32a:start -->
<!-- COMMENT:t_297a1089:start -->
<!-- COMMENT:t_cb2dd99d:start -->
<!-- COMMENT:t_89f8f13f:start -->
```mermaid
stateDiagram-v2
  [*] --> Idle
  state "Long name" as L
  W : Waiting for a reply
  state Working {
    Busy --> Waiting : wait
    --
    Other
  }
  Idle --> Working : start
  Idle --> W
  W --> L
  state Pick <<choice>>
  Idle --> Pick
  state Split <<fork>>
  Pick --> Split
  state Meet <<join>>
  Split --> Meet
  Meet --> [*]
  note right of L : hi
```
<!-- COMMENT:t_89f8f13f:end -->
<!-- COMMENT:t_cb2dd99d:end -->
<!-- COMMENT:t_297a1089:end -->
<!-- COMMENT:t_6049a32a:end -->
<!-- COMMENT:t_4d7ff18d:end -->
<!-- COMMENT:t_dec6930c:end -->

<!-- COMMENT:t_dec6930c:thread
<target kind="diagram" diagram="1" element="box" id="Idle" start="2:11" end="2:14">
Idle
</target>
<comment id="c_3b3da8eb" name="Marie Dubois" date="2026-12-29T04:09:18.484Z">
On box Idle (no text)
</comment>
-->

<!-- COMMENT:t_4d7ff18d:thread
<target kind="diagram" diagram="1" element="box" id="W" start="4:5" end="4:25">
: Waiting for a reply
</target>
<comment id="c_c0b95966" name="Marie Dubois" date="2026-12-29T04:09:20.051Z">
On box W (description)
</comment>
-->

<!-- COMMENT:t_6049a32a:thread
<target kind="diagram" diagram="1" element="box" id="L" start="3:9" end="3:19">
"Long name"
</target>
<comment id="c_4e2a9bed" name="Marie Dubois" date="2026-12-29T04:09:21.684Z">
On box L (state as)
</comment>
-->

<!-- COMMENT:t_297a1089:thread
<target kind="diagram" diagram="1" element="arrow" from="Busy" to="Waiting" start="6:22" end="6:27">
: wait
</target>
<comment id="c_252613d7" name="Marie Dubois" date="2026-12-29T04:09:23.301Z">
On arrow Busy&gt;Waiting
</comment>
-->

<!-- COMMENT:t_cb2dd99d:thread
<target kind="diagram" diagram="1" element="arrow" from="[*]" to="Idle" start="2:7" end="2:9">
--&gt;
</target>
<comment id="c_e69cfe2d" name="Marie Dubois" date="2026-12-29T04:09:24.950Z">
On arrow [*]&gt;Idle
</comment>
-->

<!-- COMMENT:t_89f8f13f:thread
<target kind="diagram" diagram="1" element="subgraph" id="Working" start="5:9" end="5:15">
Working
</target>
<comment id="c_bd95984e" name="Marie Dubois" date="2026-12-29T04:09:26.534Z">
On group Working
</comment>
-->

## er

<!-- COMMENT:t_7d99ac1c:start -->
<!-- COMMENT:t_900cce3b:start -->
<!-- COMMENT:t_b80ddf21:start -->
<!-- COMMENT:t_0d02377f:start -->
<!-- COMMENT:t_e1cbd539:start -->
<!-- COMMENT:t_766fde73:start -->
```mermaid
erDiagram
  subgraph G1 ["Sales"]
    CUSTOMER
    ORDER {
      string id PK
    }
  end
  p[Person]
  CUSTOMER ||--o{ ORDER : places
  ORDER }o..|| p : ""
```
<!-- COMMENT:t_766fde73:end -->
<!-- COMMENT:t_e1cbd539:end -->
<!-- COMMENT:t_0d02377f:end -->
<!-- COMMENT:t_b80ddf21:end -->
<!-- COMMENT:t_900cce3b:end -->
<!-- COMMENT:t_7d99ac1c:end -->

<!-- COMMENT:t_7d99ac1c:thread
<target kind="diagram" diagram="1" element="box" id="CUSTOMER" start="3:5" end="3:12">
CUSTOMER
</target>
<comment id="c_a2cb6f47" name="Marie Dubois" date="2026-12-29T04:09:28.218Z">
On box CUSTOMER
</comment>
-->

<!-- COMMENT:t_900cce3b:thread
<target kind="diagram" diagram="1" element="box" id="ORDER" start="4:5" end="4:9">
ORDER
</target>
<comment id="c_41802593" name="Marie Dubois" date="2026-12-29T04:09:29.800Z">
On box ORDER picked on an attribute
</comment>
-->

<!-- COMMENT:t_b80ddf21:thread
<target kind="diagram" diagram="1" element="box" id="p" start="8:4" end="8:11">
[Person]
</target>
<comment id="c_44ed743b" name="Marie Dubois" date="2026-12-29T04:09:31.400Z">
On box p (alias)
</comment>
-->

<!-- COMMENT:t_0d02377f:thread
<target kind="diagram" diagram="1" element="arrow" from="CUSTOMER" to="ORDER" start="9:25" end="9:32">
: places
</target>
<comment id="c_eddd1069" name="Marie Dubois" date="2026-12-29T04:09:32.984Z">
On arrow places
</comment>
-->

<!-- COMMENT:t_e1cbd539:thread
<target kind="diagram" diagram="1" element="arrow" from="ORDER" to="p" start="10:9" end="10:14">
}o..||
</target>
<comment id="c_dce38694" name="Marie Dubois" date="2026-12-29T04:09:34.566Z">
On arrow empty label ORDER-p
</comment>
-->

<!-- COMMENT:t_766fde73:thread
<target kind="diagram" diagram="1" element="subgraph" id="G1" start="2:15" end="2:23">
["Sales"]
</target>
<comment id="c_83ccb7bf" name="Marie Dubois" date="2026-12-29T04:09:36.081Z">
On group G1
</comment>
-->

A closing paragraph.
