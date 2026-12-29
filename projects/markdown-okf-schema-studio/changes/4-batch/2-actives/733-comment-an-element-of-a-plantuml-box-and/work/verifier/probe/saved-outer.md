# Review

## outer

<!-- COMMENT:t_bd29565f:start -->
<!-- COMMENT:t_f9aae156:start -->
<!-- COMMENT:t_8cffdb05:start -->
<!-- COMMENT:t_a3aceb56:start -->
<!-- COMMENT:t_f33cea3f:start -->
<!-- COMMENT:t_cbdd1b3d:start -->
<!-- COMMENT:t_eba3b796:start -->
<!-- COMMENT:t_4185ba01:start -->
<!-- COMMENT:t_a6499b14:start -->
<!-- COMMENT:t_ea3aec09:start -->
<!-- COMMENT:t_09fa94db:start -->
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
<!-- COMMENT:t_09fa94db:end -->
<!-- COMMENT:t_ea3aec09:end -->
<!-- COMMENT:t_a6499b14:end -->
<!-- COMMENT:t_4185ba01:end -->
<!-- COMMENT:t_eba3b796:end -->
<!-- COMMENT:t_cbdd1b3d:end -->
<!-- COMMENT:t_f33cea3f:end -->
<!-- COMMENT:t_a3aceb56:end -->
<!-- COMMENT:t_8cffdb05:end -->
<!-- COMMENT:t_f9aae156:end -->
<!-- COMMENT:t_bd29565f:end -->

<!-- COMMENT:t_bd29565f:thread
<target kind="diagram" diagram="1" element="box" id="A" start="2:5" end="2:5">
A
</target>
<comment id="c_c6dee720" name="Anonymous" date="2026-12-29T16:24:04.365Z">
Note 1
</comment>
-->

<!-- COMMENT:t_f9aae156:thread
<target kind="diagram" diagram="1" element="box" id="B" start="9:6" end="9:6">
B
</target>
<comment id="c_6e4e621d" name="Anonymous" date="2026-12-29T16:24:04.966Z">
Note 2
</comment>
-->

<!-- COMMENT:t_8cffdb05:thread
<target kind="diagram" diagram="1" element="arrow" from="[" to="A" start="2:7" end="2:10">
: in
</target>
<comment id="c_3d6fc4ec" name="Anonymous" date="2026-12-29T16:24:06.049Z">
Note 3
</comment>
-->

<!-- COMMENT:t_a3aceb56:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="]" start="3:7" end="3:11">
: out
</target>
<comment id="c_2e08312c" name="Anonymous" date="2026-12-29T16:24:06.399Z">
Note 4
</comment>
-->

<!-- COMMENT:t_f33cea3f:thread
<target kind="diagram" diagram="1" element="arrow" from="?" to="A" start="4:7" end="4:9">
: q
</target>
<comment id="c_79e8bc72" name="Anonymous" date="2026-12-29T16:24:06.765Z">
Note 5
</comment>
-->

<!-- COMMENT:t_cbdd1b3d:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="A" start="5:8" end="5:13">
: self
</target>
<comment id="c_d1a6c529" name="Anonymous" date="2026-12-29T16:24:07.116Z">
Note 6
</comment>
-->

<!-- COMMENT:t_eba3b796:thread
<target kind="diagram" diagram="1" element="arrow" from="[" to="A" start="6:7" end="6:12">
: west
</target>
<comment id="c_c28b88ce" name="Anonymous" date="2026-12-29T16:24:07.465Z">
Note 7
</comment>
-->

<!-- COMMENT:t_4185ba01:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="]" start="7:7" end="7:12">
: back
</target>
<comment id="c_5b84b952" name="Anonymous" date="2026-12-29T16:24:07.832Z">
Note 8
</comment>
-->

<!-- COMMENT:t_a6499b14:thread
<target kind="diagram" diagram="1" element="arrow" from="[" to="A" start="8:8" end="8:15">
: circle
</target>
<comment id="c_67b3131b" name="Anonymous" date="2026-12-29T16:24:08.166Z">
Note 9
</comment>
-->

<!-- COMMENT:t_ea3aec09:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="B" start="9:11" end="9:14">
: go
</target>
<comment id="c_8acbcfcf" name="Anonymous" date="2026-12-29T16:24:08.515Z">
Note 10
</comment>
-->

<!-- COMMENT:t_09fa94db:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="B" start="11:11" end="11:17">
: again
</target>
<comment id="c_dd12adfa" name="Anonymous" date="2026-12-29T16:24:09.149Z">
Note 11
</comment>
-->

## twocircles

<!-- COMMENT:t_63fe95b6:start -->
<!-- COMMENT:t_89d72429:start -->
<!-- COMMENT:t_1348e137:start -->
<!-- COMMENT:t_6add0067:start -->
```plantuml
@startuml
class Service
Service --() baz
class Client
Client --> Service
@enduml
```
<!-- COMMENT:t_6add0067:end -->
<!-- COMMENT:t_1348e137:end -->
<!-- COMMENT:t_89d72429:end -->
<!-- COMMENT:t_63fe95b6:end -->

<!-- COMMENT:t_63fe95b6:thread
<target kind="diagram" diagram="1" element="box" id="Service" start="2:7" end="2:13">
Service
</target>
<comment id="c_94dfc562" name="Anonymous" date="2026-12-29T16:24:10.033Z">
Note 12
</comment>
-->

<!-- COMMENT:t_89d72429:thread
<target kind="diagram" diagram="1" element="arrow" from="Service" to="baz" start="3:9" end="3:12">
--()
</target>
<comment id="c_79eff794" name="Anonymous" date="2026-12-29T16:24:10.633Z">
Note 13
</comment>
-->

<!-- COMMENT:t_1348e137:thread
<target kind="diagram" diagram="1" element="box" id="Client" start="4:7" end="4:12">
Client
</target>
<comment id="c_55f8a22b" name="Anonymous" date="2026-12-29T16:24:11.215Z">
Note 14
</comment>
-->

<!-- COMMENT:t_6add0067:thread
<target kind="diagram" diagram="1" element="arrow" from="Client" to="Service" start="5:8" end="5:10">
--&gt;
</target>
<comment id="c_8cc01864" name="Anonymous" date="2026-12-29T16:24:11.949Z">
Note 15
</comment>
-->

## falsebranch

<!-- COMMENT:t_60ba8043:start -->
<!-- COMMENT:t_c450bca9:start -->
<!-- COMMENT:t_e6c8a81f:start -->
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
<!-- COMMENT:t_e6c8a81f:end -->
<!-- COMMENT:t_c450bca9:end -->
<!-- COMMENT:t_60ba8043:end -->

<!-- COMMENT:t_60ba8043:thread
<target kind="diagram" diagram="1" element="box" id="A" start="2:7" end="2:7">
A
</target>
<comment id="c_416c1fe9" name="Anonymous" date="2026-12-29T16:24:12.549Z">
Note 16
</comment>
-->

<!-- COMMENT:t_c450bca9:thread
<target kind="diagram" diagram="1" element="box" id="B" start="3:7" end="3:7">
B
</target>
<comment id="c_7a9ee320" name="Anonymous" date="2026-12-29T16:24:13.116Z">
Note 17
</comment>
-->

<!-- COMMENT:t_e6c8a81f:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="B" start="5:3" end="5:5">
--&gt;
</target>
<comment id="c_5a42e9e7" name="Anonymous" date="2026-12-29T16:24:13.465Z">
Note 18
</comment>
-->

A closing paragraph.
