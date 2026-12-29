// The verifier's own forms, one diagram of each of the six types (none copied from the tests' samples).
'use strict';
const lines = (...all) => all.join('\n');
const sequence = lines('```plantuml', '', '', '@startuml', 'title Checkout',
  'actor "Shop Visitor" as SV', 'participant API', 'database "Order DB" as db', 'box #LightBlue', 'participant Worker', 'end box',
  'SV -> API : POST /cart', 'API -[#red]>> db : insert row', 'db --> API', 'API <-- Worker : ping', 'API ->> API : validate',
  '[-> SV : wakes', 'Worker ->] : emits', 'group retry', '  API -> Worker ++ : enqueue', '  return done', 'end', '@enduml', '```');
const classes = lines('```{uml}', ':caption: Domain', '', 'class "Order Line" as OL', 'interface Payable', 'enum Status {', '  OPEN', '  CLOSED', '}',
  'abstract class Base', 'package "Sales" {', '  class Invoice {', '    +total()', '  }', '}',
  'Base <|-- OL', 'Payable <|.. Invoice', 'OL "1" *-- "many" Status : has', 'class Cart extends Base', 'Invoice -up-> Cart', '```');
const state = lines('```plantuml', '@startuml', 'state "Waiting for input" as W', '[*] --> W', 'state Active {', '  state Running',
  '  Running --> Paused : hold', '  Paused --> Running : resume', '}', 'W -right-> Active : go', 'Active --> [*] : quit', 'W : shows a prompt', '@enduml', '```');
const component = lines('```plantuml', '@startuml', 'component "Web App" as web', 'interface HTTP', '() "Public API" as papi',
  'cloud "AWS" {', '  [Queue] <<sqs>>', '}', '[Worker]', 'web ..> papi : uses', 'web - HTTP', '[Queue] -left-> [Worker] : pulls', '@enduml', '```');
const usecase = lines('```plantuml', '@startuml', 'left to right direction', ':Admin:', 'actor "Guest User" as guest',
  'rectangle "Portal System" {', '  (Log in) as UC1', '  usecase UC2 as "Export data"', '}', 'Admin --> (Manage users) : manages',
  'guest --> UC1', 'UC2 <.. UC1 : <<include>>', '@enduml', '```');
const deployment = lines('```plantuml', '@startuml', 'node "App Server" as app {', '  artifact war', '}', 'database "Main DB" as maindb',
  'queue Jobs', 'folder logs', 'app --> maindb : SQL', 'war ..> Jobs', 'Jobs --> logs : appends', '@enduml', '```');

const six = { sequence, classes, state, component, usecase, deployment };

// Further forms an author commonly writes.
const extra = {
  autonumber: lines('```plantuml', '@startuml', 'autonumber', 'Alice -> Bob : first', 'Bob -> Alice : second', '@enduml', '```'),
  lifecycle: lines('```plantuml', '@startuml', 'participant Zed order 20', 'participant Amy order 10', 'create Kid', 'Amy -> Kid : new',
    'Amy -> Zed : two\\nlines', 'Zed -> Amy', 'destroy Kid', 'Amy -> Amy', '== later ==', 'Amy -> Zed++ : on', 'Zed --> Amy-- : off', '@enduml', '```'),
  generics: lines('```plantuml', '@startuml', 'namespace net.core {', '  class Box<T>', '}', 'together {', '  class Red', '  class Blue', '}',
    'Red -- Blue : pairs', 'note on link', '  a link note', 'end note', 'Red : +paint()', 'Blue --|> net.core.Box', '@enduml', '```'),
  nostart: lines('```plantuml', 'class Left', 'class Right', 'Left --> Right : points', '```'),
};

const documentOf = (diagrams) => lines('# Review', '', ...Object.entries(diagrams).flatMap(([name, d]) => [`## ${name}`, '', d, '']), 'A closing paragraph.', '');

module.exports = { six, extra, documentOf, lines };
