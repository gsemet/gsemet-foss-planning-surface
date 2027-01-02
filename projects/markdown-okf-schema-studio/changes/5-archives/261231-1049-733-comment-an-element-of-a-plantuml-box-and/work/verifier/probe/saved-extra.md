# Review

## autonumber

<!-- COMMENT:t_6a5a4330:start -->
<!-- COMMENT:t_f4ff3cab:start -->
<!-- COMMENT:t_c913fe16:start -->
<!-- COMMENT:t_1919c3e7:start -->
```plantuml
@startuml
autonumber
Alice -> Bob : first
Bob -> Alice : second
@enduml
```
<!-- COMMENT:t_1919c3e7:end -->
<!-- COMMENT:t_c913fe16:end -->
<!-- COMMENT:t_f4ff3cab:end -->
<!-- COMMENT:t_6a5a4330:end -->

<!-- COMMENT:t_6a5a4330:thread
<target kind="diagram" diagram="1" element="box" id="Alice" start="3:1" end="3:5">
Alice
</target>
<comment id="c_e971a42a" name="Anonymous" date="2026-12-29T16:23:03.271Z">
Note 1
</comment>
-->

<!-- COMMENT:t_f4ff3cab:thread
<target kind="diagram" diagram="1" element="box" id="Bob" start="3:10" end="3:12">
Bob
</target>
<comment id="c_170ae9c0" name="Anonymous" date="2026-12-29T16:23:03.888Z">
Note 2
</comment>
-->

<!-- COMMENT:t_c913fe16:thread
<target kind="diagram" diagram="1" element="arrow" from="Alice" to="Bob" start="3:14" end="3:20">
: first
</target>
<comment id="c_ea94da3f" name="Anonymous" date="2026-12-29T16:23:05.038Z">
Note 3
</comment>
-->

<!-- COMMENT:t_1919c3e7:thread
<target kind="diagram" diagram="1" element="arrow" from="Bob" to="Alice" start="4:14" end="4:21">
: second
</target>
<comment id="c_9d701077" name="Anonymous" date="2026-12-29T16:23:05.387Z">
Note 4
</comment>
-->

## lifecycle

<!-- COMMENT:t_2ff8bbe5:start -->
<!-- COMMENT:t_0fe68e0d:start -->
<!-- COMMENT:t_25c05d51:start -->
<!-- COMMENT:t_31c70d61:start -->
<!-- COMMENT:t_348cb244:start -->
<!-- COMMENT:t_cc95402c:start -->
<!-- COMMENT:t_1f343145:start -->
<!-- COMMENT:t_51a125ee:start -->
<!-- COMMENT:t_aee7fae1:start -->
```plantuml
@startuml
participant Zed order 20
participant Amy order 10
create Kid
Amy -> Kid : new
Amy -> Zed : two\nlines
Zed -> Amy
destroy Kid
Amy -> Amy
== later ==
Amy -> Zed++ : on
Zed --> Amy-- : off
@enduml
```
<!-- COMMENT:t_aee7fae1:end -->
<!-- COMMENT:t_51a125ee:end -->
<!-- COMMENT:t_1f343145:end -->
<!-- COMMENT:t_cc95402c:end -->
<!-- COMMENT:t_348cb244:end -->
<!-- COMMENT:t_31c70d61:end -->
<!-- COMMENT:t_25c05d51:end -->
<!-- COMMENT:t_0fe68e0d:end -->
<!-- COMMENT:t_2ff8bbe5:end -->

<!-- COMMENT:t_2ff8bbe5:thread
<target kind="diagram" diagram="1" element="box" id="Amy" start="3:13" end="3:15">
Amy
</target>
<comment id="c_ac3e82c6" name="Anonymous" date="2026-12-29T16:23:06.021Z">
Note 5
</comment>
-->

<!-- COMMENT:t_0fe68e0d:thread
<target kind="diagram" diagram="1" element="box" id="Zed" start="2:13" end="2:15">
Zed
</target>
<comment id="c_799c2c42" name="Anonymous" date="2026-12-29T16:23:06.771Z">
Note 6
</comment>
-->

<!-- COMMENT:t_25c05d51:thread
<target kind="diagram" diagram="1" element="box" id="Kid" start="4:8" end="4:10">
Kid
</target>
<comment id="c_1a9a4a18" name="Anonymous" date="2026-12-29T16:23:07.521Z">
Note 7
</comment>
-->

<!-- COMMENT:t_31c70d61:thread
<target kind="diagram" diagram="1" element="arrow" from="Amy" to="Kid" start="5:12" end="5:16">
: new
</target>
<comment id="c_4bb27f51" name="Anonymous" date="2026-12-29T16:23:09.254Z">
Note 8
</comment>
-->

<!-- COMMENT:t_348cb244:thread
<target kind="diagram" diagram="1" element="arrow" from="Amy" to="Zed" start="6:12" end="6:23">
: two\nlines
</target>
<comment id="c_6bbf13a6" name="Anonymous" date="2026-12-29T16:23:09.672Z">
Note 9
</comment>
-->

<!-- COMMENT:t_cc95402c:thread
<target kind="diagram" diagram="1" element="arrow" from="Zed" to="Amy" start="7:5" end="7:6">
-&gt;
</target>
<comment id="c_3c752049" name="Anonymous" date="2026-12-29T16:23:10.054Z">
Note 10
</comment>
-->

<!-- COMMENT:t_1f343145:thread
<target kind="diagram" diagram="1" element="arrow" from="Amy" to="Amy" start="9:5" end="9:6">
-&gt;
</target>
<comment id="c_57fa929f" name="Anonymous" date="2026-12-29T16:23:10.437Z">
Note 11
</comment>
-->

<!-- COMMENT:t_51a125ee:thread
<target kind="diagram" diagram="1" element="arrow" from="Amy" to="Zed" start="11:14" end="11:17">
: on
</target>
<comment id="c_5e59b260" name="Anonymous" date="2026-12-29T16:23:10.854Z">
Note 12
</comment>
-->

<!-- COMMENT:t_aee7fae1:thread
<target kind="diagram" diagram="1" element="arrow" from="Zed" to="Amy" start="12:15" end="12:19">
: off
</target>
<comment id="c_d9b07153" name="Anonymous" date="2026-12-29T16:23:11.221Z">
Note 13
</comment>
-->

## generics

<!-- COMMENT:t_b86c3845:start -->
<!-- COMMENT:t_c0d9ecf0:start -->
<!-- COMMENT:t_0570f91b:start -->
<!-- COMMENT:t_359e562d:start -->
<!-- COMMENT:t_2c8bf7fc:start -->
<!-- COMMENT:t_a8e7accd:start -->
```plantuml
@startuml
namespace net.core {
  class Box<T>
}
together {
  class Red
  class Blue
}
Red -- Blue : pairs
note on link
  a link note
end note
Red : +paint()
Blue --|> net.core.Box
@enduml
```
<!-- COMMENT:t_a8e7accd:end -->
<!-- COMMENT:t_2c8bf7fc:end -->
<!-- COMMENT:t_359e562d:end -->
<!-- COMMENT:t_0570f91b:end -->
<!-- COMMENT:t_c0d9ecf0:end -->
<!-- COMMENT:t_b86c3845:end -->

<!-- COMMENT:t_b86c3845:thread
<target kind="diagram" diagram="1" element="subgraph" id="net.core" start="2:11" end="2:18">
net.core
</target>
<comment id="c_8fb1c976" name="Anonymous" date="2026-12-29T16:23:12.088Z">
Note 14
</comment>
-->

<!-- COMMENT:t_c0d9ecf0:thread
<target kind="diagram" diagram="1" element="box" id="Red" start="6:9" end="6:11">
Red
</target>
<comment id="c_1cb2db9a" name="Anonymous" date="2026-12-29T16:23:12.670Z">
Note 15
</comment>
-->

<!-- COMMENT:t_0570f91b:thread
<target kind="diagram" diagram="1" element="box" id="Blue" start="7:9" end="7:12">
Blue
</target>
<comment id="c_f164fe70" name="Anonymous" date="2026-12-29T16:23:13.270Z">
Note 16
</comment>
-->

<!-- COMMENT:t_359e562d:thread
<target kind="diagram" diagram="1" element="box" id="Box" start="3:9" end="3:11">
Box
</target>
<comment id="c_7d7a7be1" name="Anonymous" date="2026-12-29T16:23:13.887Z">
Note 17
</comment>
-->

<!-- COMMENT:t_2c8bf7fc:thread
<target kind="diagram" diagram="1" element="arrow" from="Red" to="Blue" start="9:13" end="9:19">
: pairs
</target>
<comment id="c_9d9d3b05" name="Anonymous" date="2026-12-29T16:23:14.237Z">
Note 18
</comment>
-->

<!-- COMMENT:t_a8e7accd:thread
<target kind="diagram" diagram="1" element="arrow" from="Blue" to="Box" start="14:6" end="14:9">
--|&gt;
</target>
<comment id="c_87cc02fc" name="Anonymous" date="2026-12-29T16:23:14.621Z">
Note 19
</comment>
-->

## nostart

<!-- COMMENT:t_311e7338:start -->
<!-- COMMENT:t_0ae4286b:start -->
<!-- COMMENT:t_46f3d786:start -->
```plantuml
class Left
class Right
Left --> Right : points
```
<!-- COMMENT:t_46f3d786:end -->
<!-- COMMENT:t_0ae4286b:end -->
<!-- COMMENT:t_311e7338:end -->

<!-- COMMENT:t_311e7338:thread
<target kind="diagram" diagram="1" element="box" id="Left" start="1:7" end="1:10">
Left
</target>
<comment id="c_0ffa7e6d" name="Anonymous" date="2026-12-29T16:23:15.238Z">
Note 20
</comment>
-->

<!-- COMMENT:t_0ae4286b:thread
<target kind="diagram" diagram="1" element="box" id="Right" start="2:7" end="2:11">
Right
</target>
<comment id="c_273c6f40" name="Anonymous" date="2026-12-29T16:23:15.837Z">
Note 21
</comment>
-->

<!-- COMMENT:t_46f3d786:thread
<target kind="diagram" diagram="1" element="arrow" from="Left" to="Right" start="3:16" end="3:23">
: points
</target>
<comment id="c_a5320b00" name="Anonymous" date="2026-12-29T16:23:16.187Z">
Note 22
</comment>
-->

A closing paragraph.
