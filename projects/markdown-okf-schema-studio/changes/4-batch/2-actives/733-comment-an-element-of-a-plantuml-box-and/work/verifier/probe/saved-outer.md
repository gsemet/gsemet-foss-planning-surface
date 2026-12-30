# Review

## outer

<!-- COMMENT:t_301ae642:start -->
<!-- COMMENT:t_69245b58:start -->
<!-- COMMENT:t_73b0f2b8:start -->
<!-- COMMENT:t_be8b6944:start -->
<!-- COMMENT:t_79b4d63b:start -->
<!-- COMMENT:t_cc43fa9f:start -->
<!-- COMMENT:t_7f9eb0c8:start -->
<!-- COMMENT:t_4f30649b:start -->
<!-- COMMENT:t_44817342:start -->
<!-- COMMENT:t_bbd9bb56:start -->
<!-- COMMENT:t_7863b7f3:start -->
```plantuml
@startuml
[-> A : in
A ->] : out
?-> A : q
A -> A : self
[<- A : west
A <-] : back
[o-> A : circle
A -> B ++ : go
return ok
A -> B ++ : again
return
@enduml
```
<!-- COMMENT:t_7863b7f3:end -->
<!-- COMMENT:t_bbd9bb56:end -->
<!-- COMMENT:t_44817342:end -->
<!-- COMMENT:t_4f30649b:end -->
<!-- COMMENT:t_7f9eb0c8:end -->
<!-- COMMENT:t_cc43fa9f:end -->
<!-- COMMENT:t_79b4d63b:end -->
<!-- COMMENT:t_be8b6944:end -->
<!-- COMMENT:t_73b0f2b8:end -->
<!-- COMMENT:t_69245b58:end -->
<!-- COMMENT:t_301ae642:end -->

<!-- COMMENT:t_301ae642:thread
<target kind="diagram" diagram="1" element="box" id="A" start="2:5" end="2:5">
A
</target>
<comment id="c_6c0a8054" name="Anonymous" date="2026-12-30T21:01:03.301Z">
Note 1
</comment>
-->

<!-- COMMENT:t_69245b58:thread
<target kind="diagram" diagram="1" element="box" id="B" start="9:6" end="9:6">
B
</target>
<comment id="c_741212c0" name="Anonymous" date="2026-12-30T21:01:03.951Z">
Note 2
</comment>
-->

<!-- COMMENT:t_73b0f2b8:thread
<target kind="diagram" diagram="1" element="arrow" from="[" to="A" start="2:7" end="2:10">
: in
</target>
<comment id="c_7d59bb74" name="Anonymous" date="2026-12-30T21:01:05.118Z">
Note 3
</comment>
-->

<!-- COMMENT:t_be8b6944:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="]" start="3:7" end="3:11">
: out
</target>
<comment id="c_f6846333" name="Anonymous" date="2026-12-30T21:01:05.468Z">
Note 4
</comment>
-->

<!-- COMMENT:t_79b4d63b:thread
<target kind="diagram" diagram="1" element="arrow" from="?" to="A" start="4:7" end="4:9">
: q
</target>
<comment id="c_9409e6e2" name="Anonymous" date="2026-12-30T21:01:05.852Z">
Note 5
</comment>
-->

<!-- COMMENT:t_cc43fa9f:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="A" start="5:8" end="5:13">
: self
</target>
<comment id="c_40a7e505" name="Anonymous" date="2026-12-30T21:01:06.201Z">
Note 6
</comment>
-->

<!-- COMMENT:t_7f9eb0c8:thread
<target kind="diagram" diagram="1" element="arrow" from="[" to="A" start="6:7" end="6:12">
: west
</target>
<comment id="c_20d077da" name="Anonymous" date="2026-12-30T21:01:06.568Z">
Note 7
</comment>
-->

<!-- COMMENT:t_4f30649b:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="]" start="7:7" end="7:12">
: back
</target>
<comment id="c_9482440e" name="Anonymous" date="2026-12-30T21:01:06.951Z">
Note 8
</comment>
-->

<!-- COMMENT:t_44817342:thread
<target kind="diagram" diagram="1" element="arrow" from="[" to="A" start="8:8" end="8:15">
: circle
</target>
<comment id="c_73d0c2c1" name="Anonymous" date="2026-12-30T21:01:07.319Z">
Note 9
</comment>
-->

<!-- COMMENT:t_bbd9bb56:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="B" start="9:11" end="9:14">
: go
</target>
<comment id="c_0168aeea" name="Anonymous" date="2026-12-30T21:01:07.685Z">
Note 10
</comment>
-->

<!-- COMMENT:t_7863b7f3:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="B" start="11:11" end="11:17">
: again
</target>
<comment id="c_c017d1f7" name="Anonymous" date="2026-12-30T21:01:08.335Z">
Note 11
</comment>
-->

## twocircles

<!-- COMMENT:t_cf882478:start -->
<!-- COMMENT:t_232bba1d:start -->
<!-- COMMENT:t_6d9fc657:start -->
<!-- COMMENT:t_acc07441:start -->
```plantuml
@startuml
class Service
Service --() baz
class Client
Client --> Service
@enduml
```
<!-- COMMENT:t_acc07441:end -->
<!-- COMMENT:t_6d9fc657:end -->
<!-- COMMENT:t_232bba1d:end -->
<!-- COMMENT:t_cf882478:end -->

<!-- COMMENT:t_cf882478:thread
<target kind="diagram" diagram="1" element="box" id="Service" start="2:7" end="2:13">
Service
</target>
<comment id="c_b161c5a1" name="Anonymous" date="2026-12-30T21:01:09.335Z">
Note 12
</comment>
-->

<!-- COMMENT:t_232bba1d:thread
<target kind="diagram" diagram="1" element="arrow" from="Service" to="baz" start="3:9" end="3:12">
--()
</target>
<comment id="c_aa572586" name="Anonymous" date="2026-12-30T21:01:10.018Z">
Note 13
</comment>
-->

<!-- COMMENT:t_6d9fc657:thread
<target kind="diagram" diagram="1" element="box" id="Client" start="4:7" end="4:12">
Client
</target>
<comment id="c_0a0984cb" name="Anonymous" date="2026-12-30T21:01:10.718Z">
Note 14
</comment>
-->

<!-- COMMENT:t_acc07441:thread
<target kind="diagram" diagram="1" element="arrow" from="Client" to="Service" start="5:8" end="5:10">
--&gt;
</target>
<comment id="c_9d529313" name="Anonymous" date="2026-12-30T21:01:11.418Z">
Note 15
</comment>
-->

## falsebranch

<!-- COMMENT:t_420a4f72:start -->
<!-- COMMENT:t_239aafe7:start -->
<!-- COMMENT:t_41ff5a28:start -->
```plantuml
@startuml
class A
class B
!ifdef DEBUG
A --> B
!endif
!include wiring.puml
@enduml
```
<!-- COMMENT:t_41ff5a28:end -->
<!-- COMMENT:t_239aafe7:end -->
<!-- COMMENT:t_420a4f72:end -->

<!-- COMMENT:t_420a4f72:thread
<target kind="diagram" diagram="1" element="box" id="A" start="2:7" end="2:7">
A
</target>
<comment id="c_a771e831" name="Anonymous" date="2026-12-30T21:01:12.134Z">
Note 16
</comment>
-->

<!-- COMMENT:t_239aafe7:thread
<target kind="diagram" diagram="1" element="box" id="B" start="3:7" end="3:7">
B
</target>
<comment id="c_465b5128" name="Anonymous" date="2026-12-30T21:01:12.817Z">
Note 17
</comment>
-->

<!-- COMMENT:t_41ff5a28:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="B" start="5:3" end="5:5">
--&gt;
</target>
<comment id="c_12888b77" name="Anonymous" date="2026-12-30T21:01:13.185Z">
Note 18
</comment>
-->

A closing paragraph.
