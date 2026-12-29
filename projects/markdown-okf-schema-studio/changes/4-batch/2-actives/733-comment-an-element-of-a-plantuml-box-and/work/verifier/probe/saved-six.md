# Review

## sequence

<!-- COMMENT:t_dde04110:start -->
<!-- COMMENT:t_c22dc690:start -->
<!-- COMMENT:t_355d8e69:start -->
<!-- COMMENT:t_535b9a5a:start -->
<!-- COMMENT:t_1901f993:start -->
<!-- COMMENT:t_e2a93da2:start -->
<!-- COMMENT:t_aaaa055d:start -->
<!-- COMMENT:t_b37f3714:start -->
<!-- COMMENT:t_f3dfff6e:start -->
<!-- COMMENT:t_a2c23af1:start -->
<!-- COMMENT:t_406136fb:start -->
<!-- COMMENT:t_4d48f981:start -->
<!-- COMMENT:t_909c2c94:start -->
```plantuml


@startuml
title Checkout
actor "Shop Visitor" as SV
participant API
database "Order DB" as db
box #LightBlue
participant Worker
end box
SV -> API : POST /cart
API -[#red]>> db : insert row
db --> API
API <-- Worker : ping
API ->> API : validate
[-> SV : wakes
Worker ->] : emits
group retry
  API -> Worker ++ : enqueue
  return done
end
@enduml
```
<!-- COMMENT:t_909c2c94:end -->
<!-- COMMENT:t_4d48f981:end -->
<!-- COMMENT:t_406136fb:end -->
<!-- COMMENT:t_a2c23af1:end -->
<!-- COMMENT:t_f3dfff6e:end -->
<!-- COMMENT:t_b37f3714:end -->
<!-- COMMENT:t_aaaa055d:end -->
<!-- COMMENT:t_e2a93da2:end -->
<!-- COMMENT:t_1901f993:end -->
<!-- COMMENT:t_535b9a5a:end -->
<!-- COMMENT:t_355d8e69:end -->
<!-- COMMENT:t_c22dc690:end -->
<!-- COMMENT:t_dde04110:end -->

<!-- COMMENT:t_dde04110:thread
<target kind="diagram" diagram="1" element="box" id="SV" start="5:7" end="5:20">
"Shop Visitor"
</target>
<comment id="c_bbebf94c" name="Anonymous" date="2026-12-29T16:22:28.658Z">
Note 1
</comment>
-->

<!-- COMMENT:t_c22dc690:thread
<target kind="diagram" diagram="1" element="box" id="API" start="6:13" end="6:15">
API
</target>
<comment id="c_1f5c7097" name="Anonymous" date="2026-12-29T16:22:29.308Z">
Note 2
</comment>
-->

<!-- COMMENT:t_355d8e69:thread
<target kind="diagram" diagram="1" element="box" id="db" start="7:10" end="7:19">
"Order DB"
</target>
<comment id="c_ba28643a" name="Anonymous" date="2026-12-29T16:22:29.891Z">
Note 3
</comment>
-->

<!-- COMMENT:t_535b9a5a:thread
<target kind="diagram" diagram="1" element="box" id="Worker" start="9:13" end="9:18">
Worker
</target>
<comment id="c_9b876d2a" name="Anonymous" date="2026-12-29T16:22:30.491Z">
Note 4
</comment>
-->

<!-- COMMENT:t_1901f993:thread
<target kind="diagram" diagram="1" element="arrow" from="SV" to="API" start="11:11" end="11:22">
: POST /cart
</target>
<comment id="c_ddaea434" name="Anonymous" date="2026-12-29T16:22:32.408Z">
Note 5
</comment>
-->

<!-- COMMENT:t_e2a93da2:thread
<target kind="diagram" diagram="1" element="arrow" from="API" to="db" start="12:18" end="12:29">
: insert row
</target>
<comment id="c_c40745e6" name="Anonymous" date="2026-12-29T16:22:32.825Z">
Note 6
</comment>
-->

<!-- COMMENT:t_aaaa055d:thread
<target kind="diagram" diagram="1" element="arrow" from="db" to="API" start="13:4" end="13:6">
--&gt;
</target>
<comment id="c_b9673e18" name="Anonymous" date="2026-12-29T16:22:33.208Z">
Note 7
</comment>
-->

<!-- COMMENT:t_b37f3714:thread
<target kind="diagram" diagram="1" element="arrow" from="API" to="Worker" start="14:16" end="14:21">
: ping
</target>
<comment id="c_ac1531e8" name="Anonymous" date="2026-12-29T16:22:33.575Z">
Note 8
</comment>
-->

<!-- COMMENT:t_f3dfff6e:thread
<target kind="diagram" diagram="1" element="arrow" from="API" to="API" start="15:13" end="15:22">
: validate
</target>
<comment id="c_b0367138" name="Anonymous" date="2026-12-29T16:22:33.975Z">
Note 9
</comment>
-->

<!-- COMMENT:t_a2c23af1:thread
<target kind="diagram" diagram="1" element="arrow" from="[" to="SV" start="16:8" end="16:14">
: wakes
</target>
<comment id="c_dd7292ff" name="Anonymous" date="2026-12-29T16:22:34.357Z">
Note 10
</comment>
-->

<!-- COMMENT:t_406136fb:thread
<target kind="diagram" diagram="1" element="arrow" from="Worker" to="]" start="17:12" end="17:18">
: emits
</target>
<comment id="c_d10d8965" name="Anonymous" date="2026-12-29T16:22:34.740Z">
Note 11
</comment>
-->

<!-- COMMENT:t_4d48f981:thread
<target kind="diagram" diagram="1" element="arrow" from="API" to="Worker" start="19:20" end="19:28">
: enqueue
</target>
<comment id="c_12760550" name="Anonymous" date="2026-12-29T16:22:35.141Z">
Note 12
</comment>
-->

<!-- COMMENT:t_909c2c94:thread
<target kind="diagram" diagram="1" element="subgraph" start="8:5" end="8:14">
#LightBlue
</target>
<comment id="c_5e52af42" name="Anonymous" date="2026-12-29T16:22:36.258Z">
Note 13
</comment>
-->

## classes

<!-- COMMENT:t_53aeb141:start -->
<!-- COMMENT:t_eb3a755f:start -->
<!-- COMMENT:t_5b6b796b:start -->
<!-- COMMENT:t_c979b0d1:start -->
<!-- COMMENT:t_7212eb00:start -->
<!-- COMMENT:t_9e22ccdd:start -->
<!-- COMMENT:t_6a76b4bf:start -->
<!-- COMMENT:t_bb545819:start -->
<!-- COMMENT:t_43679b84:start -->
<!-- COMMENT:t_6ae2b9d9:start -->
<!-- COMMENT:t_6f38742c:start -->
<!-- COMMENT:t_767ea4e5:start -->
```{uml}
:caption: Domain

class "Order Line" as OL
interface Payable
enum Status {
  OPEN
  CLOSED
}
abstract class Base
package "Sales" {
  class Invoice {
    +total()
  }
}
Base <|-- OL
Payable <|.. Invoice
OL "1" *-- "many" Status : has
class Cart extends Base
Invoice -up-> Cart
```
<!-- COMMENT:t_767ea4e5:end -->
<!-- COMMENT:t_6f38742c:end -->
<!-- COMMENT:t_6ae2b9d9:end -->
<!-- COMMENT:t_43679b84:end -->
<!-- COMMENT:t_bb545819:end -->
<!-- COMMENT:t_6a76b4bf:end -->
<!-- COMMENT:t_9e22ccdd:end -->
<!-- COMMENT:t_7212eb00:end -->
<!-- COMMENT:t_c979b0d1:end -->
<!-- COMMENT:t_5b6b796b:end -->
<!-- COMMENT:t_eb3a755f:end -->
<!-- COMMENT:t_53aeb141:end -->

<!-- COMMENT:t_53aeb141:thread
<target kind="diagram" diagram="1" element="subgraph" id="Sales" start="8:9" end="8:15">
"Sales"
</target>
<comment id="c_00b6c9de" name="Anonymous" date="2026-12-29T16:22:36.908Z">
Note 14
</comment>
-->

<!-- COMMENT:t_eb3a755f:thread
<target kind="diagram" diagram="1" element="box" id="OL" start="1:7" end="1:18">
"Order Line"
</target>
<comment id="c_6565cbe2" name="Anonymous" date="2026-12-29T16:22:37.558Z">
Note 15
</comment>
-->

<!-- COMMENT:t_5b6b796b:thread
<target kind="diagram" diagram="1" element="box" id="Payable" start="2:11" end="2:17">
Payable
</target>
<comment id="c_d4204297" name="Anonymous" date="2026-12-29T16:22:38.208Z">
Note 16
</comment>
-->

<!-- COMMENT:t_c979b0d1:thread
<target kind="diagram" diagram="1" element="box" id="Status" start="3:6" end="3:11">
Status
</target>
<comment id="c_9927e26e" name="Anonymous" date="2026-12-29T16:22:38.874Z">
Note 17
</comment>
-->

<!-- COMMENT:t_7212eb00:thread
<target kind="diagram" diagram="1" element="box" id="Base" start="7:16" end="7:19">
Base
</target>
<comment id="c_fde8ae64" name="Anonymous" date="2026-12-29T16:22:39.491Z">
Note 18
</comment>
-->

<!-- COMMENT:t_9e22ccdd:thread
<target kind="diagram" diagram="1" element="box" id="Cart" start="16:7" end="16:10">
Cart
</target>
<comment id="c_706d52c7" name="Anonymous" date="2026-12-29T16:22:40.108Z">
Note 19
</comment>
-->

<!-- COMMENT:t_6a76b4bf:thread
<target kind="diagram" diagram="1" element="box" id="Invoice" start="9:9" end="9:15">
Invoice
</target>
<comment id="c_1e327b0f" name="Anonymous" date="2026-12-29T16:22:40.707Z">
Note 20
</comment>
-->

<!-- COMMENT:t_bb545819:thread
<target kind="diagram" diagram="1" element="arrow" from="Base" to="OL" start="13:6" end="13:9">
&lt;|--
</target>
<comment id="c_c219c7cd" name="Anonymous" date="2026-12-29T16:22:41.074Z">
Note 21
</comment>
-->

<!-- COMMENT:t_43679b84:thread
<target kind="diagram" diagram="1" element="arrow" from="Payable" to="Invoice" start="14:9" end="14:12">
&lt;|..
</target>
<comment id="c_ca9ad8c7" name="Anonymous" date="2026-12-29T16:22:41.440Z">
Note 22
</comment>
-->

<!-- COMMENT:t_6ae2b9d9:thread
<target kind="diagram" diagram="1" element="arrow" from="OL" to="Status" start="15:26" end="15:30">
: has
</target>
<comment id="c_b0182777" name="Anonymous" date="2026-12-29T16:22:41.791Z">
Note 23
</comment>
-->

<!-- COMMENT:t_6f38742c:thread
<target kind="diagram" diagram="1" element="arrow" from="Cart" to="Base" start="16:12" end="16:18">
extends
</target>
<comment id="c_327e8edd" name="Anonymous" date="2026-12-29T16:22:42.157Z">
Note 24
</comment>
-->

<!-- COMMENT:t_767ea4e5:thread
<target kind="diagram" diagram="1" element="arrow" from="Invoice" to="Cart" start="17:9" end="17:13">
-up-&gt;
</target>
<comment id="c_345c741e" name="Anonymous" date="2026-12-29T16:22:42.507Z">
Note 25
</comment>
-->

## state

<!-- COMMENT:t_333ab391:start -->
<!-- COMMENT:t_603eb4c5:start -->
<!-- COMMENT:t_e13b2762:start -->
<!-- COMMENT:t_91a8ff11:start -->
<!-- COMMENT:t_bdd80e59:start -->
<!-- COMMENT:t_2bf24c25:start -->
<!-- COMMENT:t_27a5fcd7:start -->
<!-- COMMENT:t_068e6ef7:start -->
<!-- COMMENT:t_8d2310e6:start -->
```plantuml
@startuml
state "Waiting for input" as W
[*] --> W
state Active {
  state Running
  Running --> Paused : hold
  Paused --> Running : resume
}
W -right-> Active : go
Active --> [*] : quit
W : shows a prompt
@enduml
```
<!-- COMMENT:t_8d2310e6:end -->
<!-- COMMENT:t_068e6ef7:end -->
<!-- COMMENT:t_27a5fcd7:end -->
<!-- COMMENT:t_2bf24c25:end -->
<!-- COMMENT:t_bdd80e59:end -->
<!-- COMMENT:t_91a8ff11:end -->
<!-- COMMENT:t_e13b2762:end -->
<!-- COMMENT:t_603eb4c5:end -->
<!-- COMMENT:t_333ab391:end -->

<!-- COMMENT:t_333ab391:thread
<target kind="diagram" diagram="1" element="box" id="W" start="2:7" end="2:25">
"Waiting for input"
</target>
<comment id="c_8a241e2a" name="Anonymous" date="2026-12-29T16:22:43.107Z">
Note 26
</comment>
-->

<!-- COMMENT:t_603eb4c5:thread
<target kind="diagram" diagram="1" element="subgraph" id="Active" start="4:7" end="4:12">
Active
</target>
<comment id="c_0f316722" name="Anonymous" date="2026-12-29T16:22:43.691Z">
Note 27
</comment>
-->

<!-- COMMENT:t_e13b2762:thread
<target kind="diagram" diagram="1" element="box" id="Running" start="5:9" end="5:15">
Running
</target>
<comment id="c_84da810c" name="Anonymous" date="2026-12-29T16:22:44.274Z">
Note 28
</comment>
-->

<!-- COMMENT:t_91a8ff11:thread
<target kind="diagram" diagram="1" element="box" id="Paused" start="6:15" end="6:20">
Paused
</target>
<comment id="c_a134ff4d" name="Anonymous" date="2026-12-29T16:22:44.858Z">
Note 29
</comment>
-->

<!-- COMMENT:t_bdd80e59:thread
<target kind="diagram" diagram="1" element="arrow" from="Running" to="Paused" start="6:22" end="6:27">
: hold
</target>
<comment id="c_fc732a5e" name="Anonymous" date="2026-12-29T16:22:45.191Z">
Note 30
</comment>
-->

<!-- COMMENT:t_2bf24c25:thread
<target kind="diagram" diagram="1" element="arrow" from="Paused" to="Running" start="7:22" end="7:29">
: resume
</target>
<comment id="c_4b5b701b" name="Anonymous" date="2026-12-29T16:22:45.540Z">
Note 31
</comment>
-->

<!-- COMMENT:t_27a5fcd7:thread
<target kind="diagram" diagram="1" element="arrow" from="[*]" to="W" start="3:5" end="3:7">
--&gt;
</target>
<comment id="c_0a9d8de2" name="Anonymous" date="2026-12-29T16:22:46.407Z">
Note 32
</comment>
-->

<!-- COMMENT:t_068e6ef7:thread
<target kind="diagram" diagram="1" element="arrow" from="W" to="Active" start="9:19" end="9:22">
: go
</target>
<comment id="c_95c59f27" name="Anonymous" date="2026-12-29T16:22:46.774Z">
Note 33
</comment>
-->

<!-- COMMENT:t_8d2310e6:thread
<target kind="diagram" diagram="1" element="arrow" from="Active" to="[*]" start="10:16" end="10:21">
: quit
</target>
<comment id="c_b26c699c" name="Anonymous" date="2026-12-29T16:22:47.124Z">
Note 34
</comment>
-->

## component

<!-- COMMENT:t_17ea9d55:start -->
<!-- COMMENT:t_85002b2d:start -->
<!-- COMMENT:t_bdcc6276:start -->
<!-- COMMENT:t_6cb494fd:start -->
<!-- COMMENT:t_7feae5af:start -->
<!-- COMMENT:t_aaae6a48:start -->
<!-- COMMENT:t_1ed0d346:start -->
<!-- COMMENT:t_c39752e7:start -->
<!-- COMMENT:t_24834f98:start -->
```plantuml
@startuml
component "Web App" as web
interface HTTP
() "Public API" as papi
cloud "AWS" {
  [Queue] <<sqs>>
}
[Worker]
web ..> papi : uses
web - HTTP
[Queue] -left-> [Worker] : pulls
@enduml
```
<!-- COMMENT:t_24834f98:end -->
<!-- COMMENT:t_c39752e7:end -->
<!-- COMMENT:t_1ed0d346:end -->
<!-- COMMENT:t_aaae6a48:end -->
<!-- COMMENT:t_7feae5af:end -->
<!-- COMMENT:t_6cb494fd:end -->
<!-- COMMENT:t_bdcc6276:end -->
<!-- COMMENT:t_85002b2d:end -->
<!-- COMMENT:t_17ea9d55:end -->

<!-- COMMENT:t_17ea9d55:thread
<target kind="diagram" diagram="1" element="subgraph" id="AWS" start="5:7" end="5:11">
"AWS"
</target>
<comment id="c_20ee1235" name="Anonymous" date="2026-12-29T16:22:47.723Z">
Note 35
</comment>
-->

<!-- COMMENT:t_85002b2d:thread
<target kind="diagram" diagram="1" element="box" id="web" start="2:11" end="2:19">
"Web App"
</target>
<comment id="c_be527f75" name="Anonymous" date="2026-12-29T16:22:48.307Z">
Note 36
</comment>
-->

<!-- COMMENT:t_bdcc6276:thread
<target kind="diagram" diagram="1" element="box" id="HTTP" start="3:11" end="3:14">
HTTP
</target>
<comment id="c_8099f01c" name="Anonymous" date="2026-12-29T16:22:48.891Z">
Note 37
</comment>
-->

<!-- COMMENT:t_6cb494fd:thread
<target kind="diagram" diagram="1" element="box" id="papi" start="4:4" end="4:15">
"Public API"
</target>
<comment id="c_490c6c4f" name="Anonymous" date="2026-12-29T16:22:49.491Z">
Note 38
</comment>
-->

<!-- COMMENT:t_7feae5af:thread
<target kind="diagram" diagram="1" element="box" id="Worker" start="8:2" end="8:7">
Worker
</target>
<comment id="c_f64dd450" name="Anonymous" date="2026-12-29T16:22:50.091Z">
Note 39
</comment>
-->

<!-- COMMENT:t_aaae6a48:thread
<target kind="diagram" diagram="1" element="box" id="Queue" start="6:4" end="6:8">
Queue
</target>
<comment id="c_a61582c7" name="Anonymous" date="2026-12-29T16:22:50.674Z">
Note 40
</comment>
-->

<!-- COMMENT:t_1ed0d346:thread
<target kind="diagram" diagram="1" element="arrow" from="web" to="papi" start="9:14" end="9:19">
: uses
</target>
<comment id="c_0c4630ee" name="Anonymous" date="2026-12-29T16:22:51.040Z">
Note 41
</comment>
-->

<!-- COMMENT:t_c39752e7:thread
<target kind="diagram" diagram="1" element="arrow" from="web" to="HTTP" start="10:5" end="10:5">
-
</target>
<comment id="c_d401103f" name="Anonymous" date="2026-12-29T16:22:51.391Z">
Note 42
</comment>
-->

<!-- COMMENT:t_24834f98:thread
<target kind="diagram" diagram="1" element="arrow" from="Queue" to="Worker" start="11:26" end="11:32">
: pulls
</target>
<comment id="c_30b291c2" name="Anonymous" date="2026-12-29T16:22:51.740Z">
Note 43
</comment>
-->

## usecase

<!-- COMMENT:t_3f68f38a:start -->
<!-- COMMENT:t_6f4e5dff:start -->
<!-- COMMENT:t_300e87f6:start -->
<!-- COMMENT:t_4af68d3f:start -->
<!-- COMMENT:t_535e1923:start -->
<!-- COMMENT:t_8c39d737:start -->
<!-- COMMENT:t_fda08711:start -->
<!-- COMMENT:t_2d546015:start -->
<!-- COMMENT:t_d824f875:start -->
```plantuml
@startuml
left to right direction
:Admin:
actor "Guest User" as guest
rectangle "Portal System" {
  (Log in) as UC1
  usecase UC2 as "Export data"
}
Admin --> (Manage users) : manages
guest --> UC1
UC2 <.. UC1 : <<include>>
@enduml
```
<!-- COMMENT:t_d824f875:end -->
<!-- COMMENT:t_2d546015:end -->
<!-- COMMENT:t_fda08711:end -->
<!-- COMMENT:t_8c39d737:end -->
<!-- COMMENT:t_535e1923:end -->
<!-- COMMENT:t_4af68d3f:end -->
<!-- COMMENT:t_300e87f6:end -->
<!-- COMMENT:t_6f4e5dff:end -->
<!-- COMMENT:t_3f68f38a:end -->

<!-- COMMENT:t_3f68f38a:thread
<target kind="diagram" diagram="1" element="subgraph" id="Portal System" start="5:11" end="5:25">
"Portal System"
</target>
<comment id="c_b48d84fc" name="Anonymous" date="2026-12-29T16:22:52.357Z">
Note 44
</comment>
-->

<!-- COMMENT:t_6f4e5dff:thread
<target kind="diagram" diagram="1" element="box" id="Admin" start="3:2" end="3:6">
Admin
</target>
<comment id="c_b67cd6c8" name="Anonymous" date="2026-12-29T16:22:52.973Z">
Note 45
</comment>
-->

<!-- COMMENT:t_300e87f6:thread
<target kind="diagram" diagram="1" element="box" id="guest" start="4:7" end="4:18">
"Guest User"
</target>
<comment id="c_4fdb95ef" name="Anonymous" date="2026-12-29T16:22:53.556Z">
Note 46
</comment>
-->

<!-- COMMENT:t_4af68d3f:thread
<target kind="diagram" diagram="1" element="box" id="Manage users" start="9:12" end="9:23">
Manage users
</target>
<comment id="c_3ad71829" name="Anonymous" date="2026-12-29T16:22:54.158Z">
Note 47
</comment>
-->

<!-- COMMENT:t_535e1923:thread
<target kind="diagram" diagram="1" element="box" id="UC1" start="6:3" end="6:10">
(Log in)
</target>
<comment id="c_0df2999a" name="Anonymous" date="2026-12-29T16:22:54.724Z">
Note 48
</comment>
-->

<!-- COMMENT:t_8c39d737:thread
<target kind="diagram" diagram="1" element="box" id="UC2" start="7:18" end="7:30">
"Export data"
</target>
<comment id="c_c9c05e64" name="Anonymous" date="2026-12-29T16:22:55.357Z">
Note 49
</comment>
-->

<!-- COMMENT:t_fda08711:thread
<target kind="diagram" diagram="1" element="arrow" from="Admin" to="Manage users" start="9:26" end="9:34">
: manages
</target>
<comment id="c_c0b2b649" name="Anonymous" date="2026-12-29T16:22:55.706Z">
Note 50
</comment>
-->

<!-- COMMENT:t_2d546015:thread
<target kind="diagram" diagram="1" element="arrow" from="guest" to="UC1" start="10:7" end="10:9">
--&gt;
</target>
<comment id="c_ae3a2388" name="Anonymous" date="2026-12-29T16:22:56.057Z">
Note 51
</comment>
-->

<!-- COMMENT:t_d824f875:thread
<target kind="diagram" diagram="1" element="arrow" from="UC2" to="UC1" start="11:13" end="11:25">
: &lt;&lt;include&gt;&gt;
</target>
<comment id="c_c0d2ab31" name="Anonymous" date="2026-12-29T16:22:56.407Z">
Note 52
</comment>
-->

## deployment

<!-- COMMENT:t_f4a94428:start -->
<!-- COMMENT:t_e72db57a:start -->
<!-- COMMENT:t_24d72a43:start -->
<!-- COMMENT:t_540089e6:start -->
<!-- COMMENT:t_9b26f0e1:start -->
<!-- COMMENT:t_59eb083d:start -->
<!-- COMMENT:t_80c42e14:start -->
<!-- COMMENT:t_75efb5fb:start -->
```plantuml
@startuml
node "App Server" as app {
  artifact war
}
database "Main DB" as maindb
queue Jobs
folder logs
app --> maindb : SQL
war ..> Jobs
Jobs --> logs : appends
@enduml
```
<!-- COMMENT:t_75efb5fb:end -->
<!-- COMMENT:t_80c42e14:end -->
<!-- COMMENT:t_59eb083d:end -->
<!-- COMMENT:t_9b26f0e1:end -->
<!-- COMMENT:t_540089e6:end -->
<!-- COMMENT:t_24d72a43:end -->
<!-- COMMENT:t_e72db57a:end -->
<!-- COMMENT:t_f4a94428:end -->

<!-- COMMENT:t_f4a94428:thread
<target kind="diagram" diagram="1" element="subgraph" id="app" start="2:6" end="2:17">
"App Server"
</target>
<comment id="c_7a30c9bb" name="Anonymous" date="2026-12-29T16:22:57.074Z">
Note 53
</comment>
-->

<!-- COMMENT:t_e72db57a:thread
<target kind="diagram" diagram="1" element="box" id="maindb" start="5:10" end="5:18">
"Main DB"
</target>
<comment id="c_3c17edca" name="Anonymous" date="2026-12-29T16:22:57.790Z">
Note 54
</comment>
-->

<!-- COMMENT:t_24d72a43:thread
<target kind="diagram" diagram="1" element="box" id="Jobs" start="6:7" end="6:10">
Jobs
</target>
<comment id="c_28f5a177" name="Anonymous" date="2026-12-29T16:22:58.406Z">
Note 55
</comment>
-->

<!-- COMMENT:t_540089e6:thread
<target kind="diagram" diagram="1" element="box" id="logs" start="7:8" end="7:11">
logs
</target>
<comment id="c_972051d3" name="Anonymous" date="2026-12-29T16:22:58.974Z">
Note 56
</comment>
-->

<!-- COMMENT:t_9b26f0e1:thread
<target kind="diagram" diagram="1" element="box" id="war" start="3:12" end="3:14">
war
</target>
<comment id="c_ae1a96b7" name="Anonymous" date="2026-12-29T16:22:59.540Z">
Note 57
</comment>
-->

<!-- COMMENT:t_59eb083d:thread
<target kind="diagram" diagram="1" element="arrow" from="app" to="maindb" start="8:16" end="8:20">
: SQL
</target>
<comment id="c_38defe72" name="Anonymous" date="2026-12-29T16:22:59.890Z">
Note 58
</comment>
-->

<!-- COMMENT:t_80c42e14:thread
<target kind="diagram" diagram="1" element="arrow" from="war" to="Jobs" start="9:5" end="9:7">
..&gt;
</target>
<comment id="c_dbb04dd4" name="Anonymous" date="2026-12-29T16:23:00.257Z">
Note 59
</comment>
-->

<!-- COMMENT:t_75efb5fb:thread
<target kind="diagram" diagram="1" element="arrow" from="Jobs" to="logs" start="10:15" end="10:23">
: appends
</target>
<comment id="c_6ede9785" name="Anonymous" date="2026-12-29T16:23:00.622Z">
Note 60
</comment>
-->

A closing paragraph.
