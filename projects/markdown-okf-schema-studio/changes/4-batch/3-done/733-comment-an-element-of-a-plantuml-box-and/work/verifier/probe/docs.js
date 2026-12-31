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

// Includes, macros and the marks that are never elements, in the verifier's own forms.
const uml = (...body) => lines('```plantuml', '@startuml', ...body, '@enduml', '```');
const marks = {
  wrongmatch: uml('!include inc.puml', 'Foo --> Bar'),
  declaredafter: uml('!include_once inc.puml', 'class Foo', 'class Bar', 'Bar --> Foo'),
  otherline: uml('class Foo', '!include inc.puml', 'Foo --> Baz'),
  sameline: uml('class Foo', '!include same.puml', 'class Other'),
  macros: uml('!procedure $mk($n)', 'class $n', '!endprocedure', '!define HELPER class Defined', '!$name = "Dyn"', '$mk(Made)', 'HELPER', 'class $name',
    'class Own', 'class Kept', 'Own --> Made', 'Own --> Kept : real', 'Kept --> $name'),
  outside: uml('[-> A : in', 'A ->] : out', '?-> A : q', 'A -> A : self', 'A ->? : lost', 'A <-] : back', 'return nothing', 'A -> B : go', 'return'),
  statemarks: uml('state c <<choice>>', 'state f <<fork>>', 'state j <<join>>', 'state e <<end>>', '[*] --> Start', 'Start --> c', 'c --> f : yes', 'c --> e : no',
    'f --> Left', 'f --> Right', 'Left --> j', 'Right --> j', 'j --> Done'),
  ports: uml('component Box {', '  portin p1', '  portout p2', '  component Inner', '}', '[Out] --> p1 : in', 'p2 --> [Sink]', 'p1 --> Inner'),
  circles: uml('class Service', 'bar ()-- Service', 'Service --() baz', 'other ()-- Service', '() declared', 'declared -- Client', 'class Client'),
  diamond: uml('diamond hub', 'class A', 'class B', 'class C', 'A --> hub : one', 'hub --> B : two', 'A -- B', '(A, B) .. C'),
  nsub: uml('namespace shop.cart {', '  class Item', '}', 'class Loose', 'Loose --> shop.cart.Item'),
  parallel: uml('class P', 'class Q', 'P --> Q : one', 'Q --> P : two', 'P --> Q : three'),
  parallelinc: uml('class P', 'class Q', 'P --> Q : one', '!include link.puml', 'P --> Q : three'),
  conditional: uml('!$legacy = %false()', '!procedure $wire()', 'A --> B', '!endprocedure', 'class A', 'class B', '!if $legacy', 'A --> B', '!endif', '$wire()'),
};
const marksFiles = {
  'inc.puml': lines('@startuml', "' shared", 'class Foo', '@enduml'),
  'same.puml': lines('@startuml', 'class Foo', '@enduml'),
  'link.puml': lines('@startuml', 'P --> Q : inc', '@enduml'),
};
Object.assign(module.exports, { marks, marksFiles });

module.exports.outer = {
  outer: uml('[-> A : in', 'A ->] : out', '?-> A : q', 'A -> A : self', '[<- A : west', 'A <-] : back', '[o-> A : circle', 'A -> B ++ : go', 'return ok', 'A -> B ++ : again', 'return'),
  twocircles: uml('class Service', 'Service --() baz', 'class Client', 'Client --> Service'),
  falsebranch: uml('class A', 'class B', '!ifdef DEBUG', 'A --> B', '!endif', '!include wiring.puml'),
};
module.exports.outerFiles = { 'wiring.puml': lines('@startuml', "' wiring", "' more", "' more", "' more", "' more", "' more", "' more", 'A --> B', '@enduml') };

// Delta pass: diagrams next to the forms that the newer default branch reads differently (context tags, rules, fences, Vega).
const move = {
  ctxclosed: uml('class CtxA', 'class CtxB', 'CtxA --> CtxB : inside'),
  ctxunder: uml('class UnderA', 'class UnderB', 'UnderA --> UnderB : under'),
  rule: uml('component [RuleA]', 'component [RuleB]', '[RuleA] --> [RuleB] : after rule'),
  vega: uml('Ann -> Ben : after chart', 'Ben --> Ann'),
  incforms: uml('!include ./inc.puml', 'class Extra', 'Extra --> Foo : uses'),
};
Object.defineProperty(move, 'wrap', { value: {
  ctxclosed: [lines('A line of text written above the tag.', '<context>', ''), lines('', '</context>')],
  ctxunder: [lines('Another line.', '<context>', 'background for the agent', '</context>', '', 'Then text', ''), ''],
  rule: [lines('Text above.', '', '---', ''), lines('', '---')],
  vega: [lines('```vega-lite', '{"data":{"values":[{"a":"x","b":2}]},"mark":"bar","encoding":{"x":{"field":"a","type":"nominal"},"y":{"field":"b","type":"quantitative"}}}', '```', ''), ''],
  incforms: ['', lines('', 'An unclosed fence ends the page:', '', '```text', 'left open')],
} });
Object.assign(module.exports, { move, moveFiles: marksFiles });
module.exports.documentOf = (diagrams) => lines('# Review', '', ...Object.entries(diagrams).flatMap(([name, d]) => {
  const [before, after] = diagrams.wrap?.[name] ?? ['', ''];
  return [`## ${name}`, '', ...(before ? [before] : []), d, ...(after ? [after] : []), ''];
}), ...(diagrams.wrap ? [] : ['A closing paragraph.', '']));
