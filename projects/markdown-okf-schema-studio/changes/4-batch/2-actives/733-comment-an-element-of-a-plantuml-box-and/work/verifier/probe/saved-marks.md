# Review

## wrongmatch

<!-- COMMENT:t_fa01ba8d:start -->
<!-- COMMENT:t_3a659b38:start -->
```plantuml
@startuml
!include inc.puml
Foo --> Bar
@enduml
```
<!-- COMMENT:t_3a659b38:end -->
<!-- COMMENT:t_fa01ba8d:end -->

<!-- COMMENT:t_fa01ba8d:thread
<target kind="diagram" diagram="1" element="box" id="Bar" start="3:9" end="3:11">
Bar
</target>
<comment id="c_3fa7de54" name="Anonymous" date="2026-12-29T16:23:27.003Z">
Note 1
</comment>
-->

<!-- COMMENT:t_3a659b38:thread
<target kind="diagram" diagram="1" element="arrow" from="Foo" to="Bar" start="3:5" end="3:7">
--&gt;
</target>
<comment id="c_91c1461b" name="Anonymous" date="2026-12-29T16:23:27.386Z">
Note 2
</comment>
-->

## declaredafter

<!-- COMMENT:t_631a0b71:start -->
<!-- COMMENT:t_e3c60647:start -->
```plantuml
@startuml
!include_once inc.puml
class Foo
class Bar
Bar --> Foo
@enduml
```
<!-- COMMENT:t_e3c60647:end -->
<!-- COMMENT:t_631a0b71:end -->

<!-- COMMENT:t_631a0b71:thread
<target kind="diagram" diagram="1" element="box" id="Bar" start="4:7" end="4:9">
Bar
</target>
<comment id="c_14f7c2c2" name="Anonymous" date="2026-12-29T16:23:28.286Z">
Note 3
</comment>
-->

<!-- COMMENT:t_e3c60647:thread
<target kind="diagram" diagram="1" element="arrow" from="Bar" to="Foo" start="5:5" end="5:7">
--&gt;
</target>
<comment id="c_58365c37" name="Anonymous" date="2026-12-29T16:23:28.670Z">
Note 4
</comment>
-->

## otherline

<!-- COMMENT:t_cc40d216:start -->
<!-- COMMENT:t_7dd776f8:start -->
<!-- COMMENT:t_edee8f17:start -->
```plantuml
@startuml
class Foo
!include inc.puml
Foo --> Baz
@enduml
```
<!-- COMMENT:t_edee8f17:end -->
<!-- COMMENT:t_7dd776f8:end -->
<!-- COMMENT:t_cc40d216:end -->

<!-- COMMENT:t_cc40d216:thread
<target kind="diagram" diagram="1" element="box" id="Foo" start="2:7" end="2:9">
Foo
</target>
<comment id="c_0dc5d5d4" name="Anonymous" date="2026-12-29T16:23:29.285Z">
Note 5
</comment>
-->

<!-- COMMENT:t_7dd776f8:thread
<target kind="diagram" diagram="1" element="box" id="Baz" start="4:9" end="4:11">
Baz
</target>
<comment id="c_4490b7ff" name="Anonymous" date="2026-12-29T16:23:29.936Z">
Note 6
</comment>
-->

<!-- COMMENT:t_edee8f17:thread
<target kind="diagram" diagram="1" element="arrow" from="Foo" to="Baz" start="4:5" end="4:7">
--&gt;
</target>
<comment id="c_7ce8bf7b" name="Anonymous" date="2026-12-29T16:23:30.319Z">
Note 7
</comment>
-->

## sameline

<!-- COMMENT:t_ccb57bf9:start -->
```plantuml
@startuml
class Foo
!include same.puml
class Other
@enduml
```
<!-- COMMENT:t_ccb57bf9:end -->

<!-- COMMENT:t_ccb57bf9:thread
<target kind="diagram" diagram="1" element="box" id="Other" start="4:7" end="4:11">
Other
</target>
<comment id="c_f83bb621" name="Anonymous" date="2026-12-29T16:23:31.219Z">
Note 8
</comment>
-->

## macros

<!-- COMMENT:t_ff5022e5:start -->
<!-- COMMENT:t_2f3478e3:start -->
<!-- COMMENT:t_176e4d36:start -->
<!-- COMMENT:t_9222aa17:start -->
```plantuml
@startuml
!procedure $mk($n)
class $n
!endprocedure
!define HELPER class Defined
!$name = "Dyn"
$mk(Made)
HELPER
class $name
class Own
class Kept
Own --> Made
Own --> Kept : real
Kept --> $name
@enduml
```
<!-- COMMENT:t_9222aa17:end -->
<!-- COMMENT:t_176e4d36:end -->
<!-- COMMENT:t_2f3478e3:end -->
<!-- COMMENT:t_ff5022e5:end -->

<!-- COMMENT:t_ff5022e5:thread
<target kind="diagram" diagram="1" element="box" id="Own" start="10:7" end="10:9">
Own
</target>
<comment id="c_d8da2b1f" name="Anonymous" date="2026-12-29T16:23:32.636Z">
Note 9
</comment>
-->

<!-- COMMENT:t_2f3478e3:thread
<target kind="diagram" diagram="1" element="box" id="Kept" start="11:7" end="11:10">
Kept
</target>
<comment id="c_037d9aec" name="Anonymous" date="2026-12-29T16:23:33.269Z">
Note 10
</comment>
-->

<!-- COMMENT:t_176e4d36:thread
<target kind="diagram" diagram="1" element="arrow" from="Own" to="Made" start="12:5" end="12:7">
--&gt;
</target>
<comment id="c_e0903484" name="Anonymous" date="2026-12-29T16:23:33.653Z">
Note 11
</comment>
-->

<!-- COMMENT:t_9222aa17:thread
<target kind="diagram" diagram="1" element="arrow" from="Own" to="Kept" start="13:14" end="13:19">
: real
</target>
<comment id="c_c9ec9a4a" name="Anonymous" date="2026-12-29T16:23:34.035Z">
Note 12
</comment>
-->

## outside

```plantuml
@startuml
[-> A : in
A ->] : out
?-> A : q
A -> A : self
A ->? : lost
A <-] : back
return nothing
A -> B : go
return
@enduml
```

## statemarks

<!-- COMMENT:t_262535c5:start -->
<!-- COMMENT:t_c0c5a06e:start -->
<!-- COMMENT:t_cfdcbd18:start -->
<!-- COMMENT:t_03d7be13:start -->
<!-- COMMENT:t_35c87c77:start -->
<!-- COMMENT:t_fb5d37a6:start -->
<!-- COMMENT:t_4e34e5ff:start -->
<!-- COMMENT:t_3062ec2c:start -->
<!-- COMMENT:t_ad8e62b2:start -->
<!-- COMMENT:t_31947804:start -->
<!-- COMMENT:t_668fc01b:start -->
<!-- COMMENT:t_8d601fc9:start -->
<!-- COMMENT:t_4f34235f:start -->
```plantuml
@startuml
state c <<choice>>
state f <<fork>>
state j <<join>>
state e <<end>>
[*] --> Start
Start --> c
c --> f : yes
c --> e : no
f --> Left
f --> Right
Left --> j
Right --> j
j --> Done
@enduml
```
<!-- COMMENT:t_4f34235f:end -->
<!-- COMMENT:t_8d601fc9:end -->
<!-- COMMENT:t_668fc01b:end -->
<!-- COMMENT:t_31947804:end -->
<!-- COMMENT:t_ad8e62b2:end -->
<!-- COMMENT:t_3062ec2c:end -->
<!-- COMMENT:t_4e34e5ff:end -->
<!-- COMMENT:t_fb5d37a6:end -->
<!-- COMMENT:t_35c87c77:end -->
<!-- COMMENT:t_03d7be13:end -->
<!-- COMMENT:t_cfdcbd18:end -->
<!-- COMMENT:t_c0c5a06e:end -->
<!-- COMMENT:t_262535c5:end -->

<!-- COMMENT:t_262535c5:thread
<target kind="diagram" diagram="1" element="box" id="Start" start="6:9" end="6:13">
Start
</target>
<comment id="c_1f2defba" name="Anonymous" date="2026-12-29T16:23:35.869Z">
Note 13
</comment>
-->

<!-- COMMENT:t_c0c5a06e:thread
<target kind="diagram" diagram="1" element="box" id="Left" start="10:7" end="10:10">
Left
</target>
<comment id="c_e5e52a51" name="Anonymous" date="2026-12-29T16:23:36.519Z">
Note 14
</comment>
-->

<!-- COMMENT:t_cfdcbd18:thread
<target kind="diagram" diagram="1" element="box" id="Right" start="11:7" end="11:11">
Right
</target>
<comment id="c_316e65a8" name="Anonymous" date="2026-12-29T16:23:37.152Z">
Note 15
</comment>
-->

<!-- COMMENT:t_03d7be13:thread
<target kind="diagram" diagram="1" element="box" id="Done" start="14:7" end="14:10">
Done
</target>
<comment id="c_90e42ec9" name="Anonymous" date="2026-12-29T16:23:37.718Z">
Note 16
</comment>
-->

<!-- COMMENT:t_35c87c77:thread
<target kind="diagram" diagram="1" element="arrow" from="[*]" to="Start" start="6:5" end="6:7">
--&gt;
</target>
<comment id="c_a20e64ce" name="Anonymous" date="2026-12-29T16:23:38.068Z">
Note 17
</comment>
-->

<!-- COMMENT:t_fb5d37a6:thread
<target kind="diagram" diagram="1" element="arrow" from="Start" to="c" start="7:7" end="7:9">
--&gt;
</target>
<comment id="c_9ef737ca" name="Anonymous" date="2026-12-29T16:23:38.419Z">
Note 18
</comment>
-->

<!-- COMMENT:t_4e34e5ff:thread
<target kind="diagram" diagram="1" element="arrow" from="c" to="f" start="8:9" end="8:13">
: yes
</target>
<comment id="c_838d8cca" name="Anonymous" date="2026-12-29T16:23:38.768Z">
Note 19
</comment>
-->

<!-- COMMENT:t_3062ec2c:thread
<target kind="diagram" diagram="1" element="arrow" from="c" to="e" start="9:9" end="9:12">
: no
</target>
<comment id="c_ad3a5e2a" name="Anonymous" date="2026-12-29T16:23:39.152Z">
Note 20
</comment>
-->

<!-- COMMENT:t_ad8e62b2:thread
<target kind="diagram" diagram="1" element="arrow" from="f" to="Left" start="10:3" end="10:5">
--&gt;
</target>
<comment id="c_c0176287" name="Anonymous" date="2026-12-29T16:23:39.502Z">
Note 21
</comment>
-->

<!-- COMMENT:t_31947804:thread
<target kind="diagram" diagram="1" element="arrow" from="f" to="Right" start="11:3" end="11:5">
--&gt;
</target>
<comment id="c_abc2bf23" name="Anonymous" date="2026-12-29T16:23:39.886Z">
Note 22
</comment>
-->

<!-- COMMENT:t_668fc01b:thread
<target kind="diagram" diagram="1" element="arrow" from="Left" to="j" start="12:6" end="12:8">
--&gt;
</target>
<comment id="c_59f1c6e5" name="Anonymous" date="2026-12-29T16:23:40.286Z">
Note 23
</comment>
-->

<!-- COMMENT:t_8d601fc9:thread
<target kind="diagram" diagram="1" element="arrow" from="Right" to="j" start="13:7" end="13:9">
--&gt;
</target>
<comment id="c_5d66e69b" name="Anonymous" date="2026-12-29T16:23:40.619Z">
Note 24
</comment>
-->

<!-- COMMENT:t_4f34235f:thread
<target kind="diagram" diagram="1" element="arrow" from="j" to="Done" start="14:3" end="14:5">
--&gt;
</target>
<comment id="c_102a0a39" name="Anonymous" date="2026-12-29T16:23:41.002Z">
Note 25
</comment>
-->

## ports

<!-- COMMENT:t_5f6e095c:start -->
<!-- COMMENT:t_d39a5d7a:start -->
<!-- COMMENT:t_4780fa1e:start -->
<!-- COMMENT:t_ced7cd71:start -->
<!-- COMMENT:t_dcf278e1:start -->
<!-- COMMENT:t_b5ad9d7a:start -->
<!-- COMMENT:t_6ea9bdf7:start -->
```plantuml
@startuml
component Box {
  portin p1
  portout p2
  component Inner
}
[Out] --> p1 : in
p2 --> [Sink]
p1 --> Inner
@enduml
```
<!-- COMMENT:t_6ea9bdf7:end -->
<!-- COMMENT:t_b5ad9d7a:end -->
<!-- COMMENT:t_dcf278e1:end -->
<!-- COMMENT:t_ced7cd71:end -->
<!-- COMMENT:t_4780fa1e:end -->
<!-- COMMENT:t_d39a5d7a:end -->
<!-- COMMENT:t_5f6e095c:end -->

<!-- COMMENT:t_5f6e095c:thread
<target kind="diagram" diagram="1" element="subgraph" id="Box" start="2:11" end="2:13">
Box
</target>
<comment id="c_2f21a816" name="Anonymous" date="2026-12-29T16:23:41.602Z">
Note 26
</comment>
-->

<!-- COMMENT:t_d39a5d7a:thread
<target kind="diagram" diagram="1" element="box" id="Out" start="7:2" end="7:4">
Out
</target>
<comment id="c_d4aab223" name="Anonymous" date="2026-12-29T16:23:42.186Z">
Note 27
</comment>
-->

<!-- COMMENT:t_4780fa1e:thread
<target kind="diagram" diagram="1" element="box" id="Sink" start="8:9" end="8:12">
Sink
</target>
<comment id="c_0de17329" name="Anonymous" date="2026-12-29T16:23:42.785Z">
Note 28
</comment>
-->

<!-- COMMENT:t_ced7cd71:thread
<target kind="diagram" diagram="1" element="arrow" from="Out" to="p1" start="7:14" end="7:17">
: in
</target>
<comment id="c_e131a13f" name="Anonymous" date="2026-12-29T16:23:43.386Z">
Note 29
</comment>
-->

<!-- COMMENT:t_dcf278e1:thread
<target kind="diagram" diagram="1" element="box" id="Inner" start="5:13" end="5:17">
Inner
</target>
<comment id="c_a6b34e66" name="Anonymous" date="2026-12-29T16:23:44.268Z">
Note 30
</comment>
-->

<!-- COMMENT:t_b5ad9d7a:thread
<target kind="diagram" diagram="1" element="arrow" from="p2" to="Sink" start="8:4" end="8:6">
--&gt;
</target>
<comment id="c_8b0edb08" name="Anonymous" date="2026-12-29T16:23:45.001Z">
Note 31
</comment>
-->

<!-- COMMENT:t_6ea9bdf7:thread
<target kind="diagram" diagram="1" element="arrow" from="p1" to="Inner" start="9:4" end="9:6">
--&gt;
</target>
<comment id="c_747f3240" name="Anonymous" date="2026-12-29T16:23:45.368Z">
Note 32
</comment>
-->

## circles

<!-- COMMENT:t_13a3a626:start -->
<!-- COMMENT:t_334984fb:start -->
<!-- COMMENT:t_e70003eb:start -->
<!-- COMMENT:t_b06af253:start -->
<!-- COMMENT:t_94d8a710:start -->
<!-- COMMENT:t_5cbe242a:start -->
```plantuml
@startuml
class Service
bar ()-- Service
Service --() baz
other ()-- Service
() declared
declared -- Client
class Client
@enduml
```
<!-- COMMENT:t_5cbe242a:end -->
<!-- COMMENT:t_94d8a710:end -->
<!-- COMMENT:t_b06af253:end -->
<!-- COMMENT:t_e70003eb:end -->
<!-- COMMENT:t_334984fb:end -->
<!-- COMMENT:t_13a3a626:end -->

<!-- COMMENT:t_13a3a626:thread
<target kind="diagram" diagram="1" element="box" id="Service" start="2:7" end="2:13">
Service
</target>
<comment id="c_f8df95a3" name="Anonymous" date="2026-12-29T16:23:45.968Z">
Note 33
</comment>
-->

<!-- COMMENT:t_334984fb:thread
<target kind="diagram" diagram="1" element="arrow" from="Service" to="baz" start="4:9" end="4:12">
--()
</target>
<comment id="c_af9f0f86" name="Anonymous" date="2026-12-29T16:23:46.802Z">
Note 34
</comment>
-->

<!-- COMMENT:t_e70003eb:thread
<target kind="diagram" diagram="1" element="box" id="declared" start="6:4" end="6:11">
declared
</target>
<comment id="c_a51b7372" name="Anonymous" date="2026-12-29T16:23:47.719Z">
Note 35
</comment>
-->

<!-- COMMENT:t_b06af253:thread
<target kind="diagram" diagram="1" element="box" id="Client" start="7:13" end="7:18">
Client
</target>
<comment id="c_d5b2c5a1" name="Anonymous" date="2026-12-29T16:23:48.352Z">
Note 36
</comment>
-->

<!-- COMMENT:t_94d8a710:thread
<target kind="diagram" diagram="1" element="arrow" from="bar" to="Service" start="3:5" end="3:8">
()--
</target>
<comment id="c_17c4e1d3" name="Anonymous" date="2026-12-29T16:23:48.735Z">
Note 37
</comment>
-->

<!-- COMMENT:t_5cbe242a:thread
<target kind="diagram" diagram="1" element="arrow" from="other" to="Service" start="5:7" end="5:10">
()--
</target>
<comment id="c_c6aee710" name="Anonymous" date="2026-12-29T16:23:49.452Z">
Note 38
</comment>
-->

## diamond

<!-- COMMENT:t_f3fc22c4:start -->
<!-- COMMENT:t_9529b48f:start -->
<!-- COMMENT:t_d9fbf503:start -->
<!-- COMMENT:t_2bd69f98:start -->
<!-- COMMENT:t_fa3003a9:start -->
```plantuml
@startuml
diamond hub
class A
class B
class C
A --> hub : one
hub --> B : two
A -- B
(A, B) .. C
@enduml
```
<!-- COMMENT:t_fa3003a9:end -->
<!-- COMMENT:t_2bd69f98:end -->
<!-- COMMENT:t_d9fbf503:end -->
<!-- COMMENT:t_9529b48f:end -->
<!-- COMMENT:t_f3fc22c4:end -->

<!-- COMMENT:t_f3fc22c4:thread
<target kind="diagram" diagram="1" element="box" id="A" start="3:7" end="3:7">
A
</target>
<comment id="c_1bc69490" name="Anonymous" date="2026-12-29T16:23:50.718Z">
Note 39
</comment>
-->

<!-- COMMENT:t_9529b48f:thread
<target kind="diagram" diagram="1" element="box" id="B" start="4:7" end="4:7">
B
</target>
<comment id="c_7d20ed15" name="Anonymous" date="2026-12-29T16:23:51.318Z">
Note 40
</comment>
-->

<!-- COMMENT:t_d9fbf503:thread
<target kind="diagram" diagram="1" element="box" id="C" start="5:7" end="5:7">
C
</target>
<comment id="c_882f16f2" name="Anonymous" date="2026-12-29T16:23:51.935Z">
Note 41
</comment>
-->

<!-- COMMENT:t_2bd69f98:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="hub" start="6:11" end="6:15">
: one
</target>
<comment id="c_6cbd720e" name="Anonymous" date="2026-12-29T16:23:52.285Z">
Note 42
</comment>
-->

<!-- COMMENT:t_fa3003a9:thread
<target kind="diagram" diagram="1" element="arrow" from="hub" to="B" start="7:11" end="7:15">
: two
</target>
<comment id="c_d5208159" name="Anonymous" date="2026-12-29T16:23:52.651Z">
Note 43
</comment>
-->

## nsub

<!-- COMMENT:t_8675e29a:start -->
<!-- COMMENT:t_56d45876:start -->
<!-- COMMENT:t_861c66c9:start -->
<!-- COMMENT:t_61a43690:start -->
```plantuml
@startuml
namespace shop.cart {
  class Item
}
class Loose
Loose --> shop.cart.Item
@enduml
```
<!-- COMMENT:t_61a43690:end -->
<!-- COMMENT:t_861c66c9:end -->
<!-- COMMENT:t_56d45876:end -->
<!-- COMMENT:t_8675e29a:end -->

<!-- COMMENT:t_8675e29a:thread
<target kind="diagram" diagram="1" element="subgraph" id="shop.cart" start="2:11" end="2:19">
shop.cart
</target>
<comment id="c_832572dc" name="Anonymous" date="2026-12-29T16:23:54.335Z">
Note 44
</comment>
-->

<!-- COMMENT:t_56d45876:thread
<target kind="diagram" diagram="1" element="box" id="Loose" start="5:7" end="5:11">
Loose
</target>
<comment id="c_5d784c39" name="Anonymous" date="2026-12-29T16:23:54.935Z">
Note 45
</comment>
-->

<!-- COMMENT:t_861c66c9:thread
<target kind="diagram" diagram="1" element="box" id="Item" start="3:9" end="3:12">
Item
</target>
<comment id="c_5e3bfdff" name="Anonymous" date="2026-12-29T16:23:55.569Z">
Note 46
</comment>
-->

<!-- COMMENT:t_61a43690:thread
<target kind="diagram" diagram="1" element="arrow" from="Loose" to="Item" start="6:7" end="6:9">
--&gt;
</target>
<comment id="c_16919d4e" name="Anonymous" date="2026-12-29T16:23:55.934Z">
Note 47
</comment>
-->

## parallel

<!-- COMMENT:t_3124130c:start -->
<!-- COMMENT:t_b8d8d708:start -->
<!-- COMMENT:t_d7995cef:start -->
<!-- COMMENT:t_82e2944b:start -->
<!-- COMMENT:t_35278bb2:start -->
```plantuml
@startuml
class P
class Q
P --> Q : one
Q --> P : two
P --> Q : three
@enduml
```
<!-- COMMENT:t_35278bb2:end -->
<!-- COMMENT:t_82e2944b:end -->
<!-- COMMENT:t_d7995cef:end -->
<!-- COMMENT:t_b8d8d708:end -->
<!-- COMMENT:t_3124130c:end -->

<!-- COMMENT:t_3124130c:thread
<target kind="diagram" diagram="1" element="box" id="P" start="2:7" end="2:7">
P
</target>
<comment id="c_ea1a4908" name="Anonymous" date="2026-12-29T16:23:56.568Z">
Note 48
</comment>
-->

<!-- COMMENT:t_b8d8d708:thread
<target kind="diagram" diagram="1" element="box" id="Q" start="3:7" end="3:7">
Q
</target>
<comment id="c_14942ff9" name="Anonymous" date="2026-12-29T16:23:57.152Z">
Note 49
</comment>
-->

<!-- COMMENT:t_d7995cef:thread
<target kind="diagram" diagram="1" element="arrow" from="P" to="Q" start="4:9" end="4:13">
: one
</target>
<comment id="c_f6dbe0f4" name="Anonymous" date="2026-12-29T16:23:57.501Z">
Note 50
</comment>
-->

<!-- COMMENT:t_82e2944b:thread
<target kind="diagram" diagram="1" element="arrow" from="Q" to="P" start="5:9" end="5:13">
: two
</target>
<comment id="c_4a4fa718" name="Anonymous" date="2026-12-29T16:23:57.851Z">
Note 51
</comment>
-->

<!-- COMMENT:t_35278bb2:thread
<target kind="diagram" diagram="1" element="arrow" from="P" to="Q" start="6:9" end="6:15">
: three
</target>
<comment id="c_57e243a5" name="Anonymous" date="2026-12-29T16:23:58.218Z">
Note 52
</comment>
-->

## parallelinc

<!-- COMMENT:t_026706aa:start -->
```plantuml
@startuml
class P
class Q
P --> Q : one
!include link.puml
P --> Q : three
@enduml
```
<!-- COMMENT:t_026706aa:end -->

<!-- COMMENT:t_026706aa:thread
<target kind="diagram" diagram="1" element="box" id="Q" start="3:7" end="3:7">
Q
</target>
<comment id="c_cafbc738" name="Anonymous" date="2026-12-29T16:23:59.118Z">
Note 53
</comment>
-->

## conditional

<!-- COMMENT:t_9201a20d:start -->
<!-- COMMENT:t_82dcf230:start -->
<!-- COMMENT:t_a67dfef3:start -->
```plantuml
@startuml
!$legacy = %false()
!procedure $wire()
A --> B
!endprocedure
class A
class B
!if $legacy
A --> B
!endif
$wire()
@enduml
```
<!-- COMMENT:t_a67dfef3:end -->
<!-- COMMENT:t_82dcf230:end -->
<!-- COMMENT:t_9201a20d:end -->

<!-- COMMENT:t_9201a20d:thread
<target kind="diagram" diagram="1" element="box" id="A" start="6:7" end="6:7">
A
</target>
<comment id="c_307aa9f7" name="Anonymous" date="2026-12-29T16:24:00.585Z">
Note 54
</comment>
-->

<!-- COMMENT:t_82dcf230:thread
<target kind="diagram" diagram="1" element="box" id="B" start="7:7" end="7:7">
B
</target>
<comment id="c_9b1b6ad2" name="Anonymous" date="2026-12-29T16:24:01.217Z">
Note 55
</comment>
-->

<!-- COMMENT:t_a67dfef3:thread
<target kind="diagram" diagram="1" element="arrow" from="A" to="B" start="9:3" end="9:5">
--&gt;
</target>
<comment id="c_8b77eca1" name="Anonymous" date="2026-12-29T16:24:01.601Z">
Note 56
</comment>
-->

A closing paragraph.
